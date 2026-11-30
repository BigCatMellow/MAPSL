from __future__ import annotations

from dataclasses import dataclass, field
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
from time import monotonic
from typing import Callable, Mapping, Sequence

from runtime.harness.hooks import HookDirective, HookOutcome
from runtime.harness.types import OperationResult, RetryDisposition
from runtime.state.observability import redact_sensitive_text

from .spec import EnvironmentSpec

_TIERS = ("quick", "normal", "full")


class ValidationTierError(ValueError):
    pass


@dataclass(frozen=True, slots=True)
class CommandOutcome:
    command: str
    found: bool
    returncode: int | None
    output: str

    @property
    def passed(self) -> bool:
        return self.found and self.returncode == 0

    def to_dict(self) -> dict[str, object]:
        return {
            "command": self.command,
            "found": self.found,
            "returncode": self.returncode,
            "output": self.output,
            "passed": self.passed,
        }


CommandExecutor = Callable[[str, Path], CommandOutcome]


DEFAULT_COMMAND_TIMEOUT_SECONDS = 600


def _default_executor(
    command: str,
    repo_root: Path,
    *,
    timeout: float = DEFAULT_COMMAND_TIMEOUT_SECONDS,
) -> CommandOutcome:
    # command is one EnvironmentSpec.validation.<tier> entry: operator-declared
    # trusted content (same trust boundary as setup_commands/maintenance_commands),
    # never caller/task-supplied input. shell=True is required because real tier
    # commands rely on shell syntax (e.g. "VAR=value some-command ..." env-var
    # prefixes) that plain argv execution cannot express.
    try:
        result = subprocess.run(
            command,
            shell=True,  # nosec B602
            cwd=repo_root,
            check=False,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except FileNotFoundError:
        return CommandOutcome(command=command, found=False, returncode=None, output="")
    except subprocess.SubprocessError as exc:
        return CommandOutcome(command=command, found=True, returncode=None, output=str(exc))
    output = (result.stdout or "") + (result.stderr or "")
    return CommandOutcome(
        command=command, found=True, returncode=result.returncode, output=output.strip()
    )


def _redact_outcome(outcome: CommandOutcome) -> CommandOutcome:
    """Apply the shared secret-redaction boundary regardless of which executor ran.

    Redaction must not depend on a particular `CommandExecutor` implementation
    remembering to call it, so it is applied here, once, to every outcome.
    """

    return CommandOutcome(
        command=outcome.command,
        found=outcome.found,
        returncode=outcome.returncode,
        output=redact_sensitive_text(outcome.output),
    )


@dataclass(frozen=True, slots=True)
class ValidationTierResult:
    tier: str
    environment_spec_hash: str
    passed: bool
    ran: tuple[CommandOutcome, ...] = field(default_factory=tuple)
    skipped: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, object]:
        return {
            "tier": self.tier,
            "environment_spec_hash": self.environment_spec_hash,
            "passed": self.passed,
            "ran": [outcome.to_dict() for outcome in self.ran],
            "skipped": list(self.skipped),
        }

    def to_operation_result(self) -> OperationResult:
        data = self.to_dict()
        if self.passed:
            return OperationResult.success(
                "VALIDATION_PASSED",
                f"All declared {self.tier} validation commands passed.",
                data=data,
                retry=RetryDisposition.SAFE,
            )
        failing = next((outcome for outcome in self.ran if not outcome.passed), None)
        summary = (
            f"{self.tier} validation command failed: {failing.command}"
            if failing is not None
            else f"{self.tier} validation did not complete."
        )
        return OperationResult.failure(
            "VALIDATION_FAILED",
            summary,
            data=data,
            retry=RetryDisposition.UNSAFE,
        )


def run_validation_tier(
    spec: EnvironmentSpec,
    tier: str,
    *,
    repo_root: str | Path,
    executor: CommandExecutor | None = None,
) -> ValidationTierResult:
    """Run one EnvironmentSpec-declared validation tier, stopping at first failure.

    Commands are declared, trusted operator/environment-authoring content (the
    same trust boundary `EnvironmentSpec.setup_commands` already relies on),
    not caller input. Output is best-effort secret-redacted before being kept
    as evidence.
    """

    if tier not in _TIERS:
        raise ValidationTierError(f"tier must be one of {_TIERS}, got {tier!r}")
    commands = getattr(spec.validation, tier)
    root = Path(repo_root).resolve()
    if not root.is_dir():
        raise ValidationTierError("repo_root must be a directory")
    run = executor or _default_executor

    ran: list[CommandOutcome] = []
    for index, command in enumerate(commands):
        outcome = _redact_outcome(run(command, root))
        ran.append(outcome)
        if not outcome.passed:
            return ValidationTierResult(
                tier=tier,
                environment_spec_hash=spec.sha256,
                passed=False,
                ran=tuple(ran),
                skipped=tuple(commands[index + 1 :]),
            )
    return ValidationTierResult(
        tier=tier, environment_spec_hash=spec.sha256, passed=True, ran=tuple(ran)
    )


def make_validation_hook(
    spec: EnvironmentSpec,
    tier: str,
    *,
    repo_root: str | Path,
    executor: CommandExecutor | None = None,
) -> Callable[[Mapping[str, object]], HookOutcome]:
    """Build a Hook callback that runs one declared validation tier on invocation.

    The returned callback ignores its Hook context; it exists to let trusted
    composition code register immediate (`tier="quick"`) or review-time
    (`tier="full"`) validation against one EnvironmentSpec at a chosen Hook
    event (e.g. `AFTER_WRITE`), per Harness Mechanics H4 / Environment &
    Reproducibility E4. It only narrows (DENY/ANNOTATE); it never grants
    authority the registry did not already have.
    """

    def _callback(_context: Mapping[str, object]) -> HookOutcome:
        result = run_validation_tier(spec, tier, repo_root=repo_root, executor=executor)
        if result.passed:
            return HookOutcome(
                HookDirective.ALLOW,
                annotations={"validation_tier": result.to_dict()},
            )
        failing = next((outcome for outcome in result.ran if not outcome.passed), None)
        reason = (
            f"{tier} validation command failed: {failing.command}"
            if failing is not None
            else f"{tier} validation did not complete."
        )
        return HookOutcome(
            HookDirective.DENY,
            reason=reason,
            annotations={"validation_tier": result.to_dict()},
        )

    return _callback


def deadline_executor(
    budget_seconds: float,
    *,
    executor: CommandExecutor | None = None,
    clock: Callable[[], float] = monotonic,
) -> CommandExecutor:
    """Bound a whole tier's wall clock, not only the gap between commands.

    The default executor receives the remaining budget as its subprocess
    timeout, so one hung command cannot outlive the tier. A command reached
    after the deadline is not started and reports an incomplete outcome
    (`returncode=None`), which never counts as passed. A supplied `executor`
    (tests, alternate runners) is called unchanged after the deadline check.
    """

    deadline = clock() + max(0.0, float(budget_seconds))

    def _run(command: str, repo_root: Path) -> CommandOutcome:
        remaining = deadline - clock()
        if remaining <= 0:
            return CommandOutcome(
                command=command,
                found=True,
                returncode=None,
                output="validation budget exhausted before this command started",
            )
        if executor is not None:
            return executor(command, repo_root)
        return _default_executor(command, repo_root, timeout=remaining)

    return _run


# Affected-artifact syntax checking: in-process, deterministic, no shell. It
# complements the declared tier (which may not cover JSON at all) and names the
# exact artifact that failed.
SYNTAX_CHECKED_SUFFIXES = (".py", ".json")
MAX_SYNTAX_ARTIFACTS = 2000
MAX_SYNTAX_ARTIFACT_BYTES = 10 * 1024 * 1024
GIT_ARTIFACT_TIMEOUT_SECONDS = 30


@dataclass(frozen=True, slots=True)
class ArtifactCheck:
    path: str
    state: str  # PASSED | FAILED | DELETED | NOT_CHECKED
    detail: str = ""
    sha256: str | None = None  # content actually parsed, when read

    def to_dict(self) -> dict[str, object]:
        return {
            "path": self.path,
            "state": self.state,
            "detail": self.detail,
            "sha256": self.sha256,
        }


@dataclass(frozen=True, slots=True)
class ArtifactSyntaxResult:
    complete: bool
    passed: bool
    checks: tuple[ArtifactCheck, ...] = ()
    reason: str = ""

    def to_dict(self) -> dict[str, object]:
        return {
            "complete": self.complete,
            "passed": self.passed,
            "checks": [check.to_dict() for check in self.checks],
            "reason": self.reason,
        }


def _check_one_artifact(root: Path, relative: str, *, must_exist: bool) -> ArtifactCheck:
    text = relative.strip()
    pure = PurePosixPath(text.replace("\\", "/"))
    if not text or pure.is_absolute() or ".." in pure.parts:
        return ArtifactCheck(text, "FAILED", "artifact path must be repo-relative")
    candidate = root / pure
    try:
        resolved = candidate.resolve()
        resolved.relative_to(root)
    except (OSError, ValueError):
        return ArtifactCheck(text, "FAILED", "artifact resolves outside the checkout")
    if not candidate.exists():
        if must_exist:
            return ArtifactCheck(text, "FAILED", "declared artifact is absent from the checkout")
        return ArtifactCheck(text, "DELETED", "artifact absent from the checkout")
    if pure.suffix.lower() not in SYNTAX_CHECKED_SUFFIXES or not resolved.is_file():
        return ArtifactCheck(text, "NOT_CHECKED", "no built-in syntax check for this artifact")
    try:
        if resolved.stat().st_size > MAX_SYNTAX_ARTIFACT_BYTES:
            return ArtifactCheck(text, "FAILED", "artifact too large to check")
        data = resolved.read_bytes()
    except OSError as exc:
        return ArtifactCheck(text, "FAILED", f"cannot read artifact: {type(exc).__name__}")
    digest = hashlib.sha256(data).hexdigest()
    try:
        if pure.suffix.lower() == ".py":
            compile(data, text, "exec", dont_inherit=True)
        else:
            json.loads(data.decode("utf-8"))
    except (SyntaxError, ValueError, UnicodeDecodeError) as exc:
        return ArtifactCheck(
            text, "FAILED", redact_sensitive_text(f"{type(exc).__name__}: {exc}"), digest
        )
    except (RecursionError, MemoryError, OverflowError) as exc:
        return ArtifactCheck(
            text, "FAILED", f"too complex to parse: {type(exc).__name__}", digest
        )
    return ArtifactCheck(text, "PASSED", sha256=digest)


def check_artifact_syntax(
    repo_root: str | Path,
    artifacts: Sequence[str] | None,
    *,
    must_exist: Sequence[str] = (),
) -> ArtifactSyntaxResult:
    """Parse each affected Python/JSON artifact; `None` means artifacts unknown.

    Unknown or over-cap artifact sets are incomplete, never passed. A path in
    `must_exist` (caller-declared) that is absent fails instead of reading as
    a deletion.
    """

    if artifacts is None:
        return ArtifactSyntaxResult(False, False, reason="affected artifacts unavailable")
    unique = tuple(dict.fromkeys(item for item in artifacts if item.strip()))
    if len(unique) > MAX_SYNTAX_ARTIFACTS:
        return ArtifactSyntaxResult(
            False, False, reason=f"more than {MAX_SYNTAX_ARTIFACTS} affected artifacts"
        )
    root = Path(repo_root).resolve()
    required = set(must_exist)
    checks = tuple(
        _check_one_artifact(root, item, must_exist=item in required) for item in unique
    )
    return ArtifactSyntaxResult(
        True, all(check.state != "FAILED" for check in checks), checks
    )


def _git_paths(root: Path, args: Sequence[str]) -> tuple[str, ...] | None:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=root,
            check=False,
            capture_output=True,
            timeout=GIT_ARTIFACT_TIMEOUT_SECONDS,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if result.returncode != 0:
        return None
    raw = result.stdout.decode("utf-8", errors="surrogateescape")
    return tuple(item for item in raw.split("\0") if item)


def changed_artifacts(
    repo_root: str | Path, *, base_revision: str | None = None
) -> tuple[str, tuple[str, ...] | None]:
    """Derive affected artifacts from Git: tracked changes since `base_revision`
    (default `HEAD`, i.e. uncommitted edits) plus untracked, non-ignored files.
    Paths are relative to `repo_root` (which may be a subdirectory of the
    worktree) and limited to it, matching how artifacts are then checked.

    Returns `(source, paths)`; `paths` is `None` when Git cannot answer, which
    callers must treat as incomplete rather than "nothing changed".
    """

    root = Path(repo_root).resolve()
    base = (base_revision or "HEAD").strip() or "HEAD"
    if base.startswith("-"):
        return (f"git:{base}", None)
    untracked = _git_paths(root, ["ls-files", "--others", "--exclude-standard", "-z"])
    if untracked is None:
        return ("git_unavailable", None)
    tracked = _git_paths(root, ["diff", "--relative", "--name-only", "-z", base, "--"])
    if tracked is None:
        has_head = _git_paths(root, ["rev-parse", "--verify", "-q", "HEAD"]) is not None
        if base_revision is None and not has_head:
            # No commits yet: every staged or untracked file is affected.
            staged = _git_paths(root, ["ls-files", "-z"])
            if staged is None:
                return ("git:no_commits", None)
            return ("git:no_commits", tuple(sorted(set(staged) | set(untracked))))
        return (f"git:{base}", None)
    return (f"git:{base}", tuple(sorted(set(tracked) | set(untracked))))


def git_head(repo_root: str | Path) -> str | None:
    """The checkout's `HEAD` commit, or `None` when Git cannot answer."""

    paths = _git_paths(Path(repo_root).resolve(), ["rev-parse", "--verify", "-q", "HEAD"])
    return paths[0].strip() if paths else None

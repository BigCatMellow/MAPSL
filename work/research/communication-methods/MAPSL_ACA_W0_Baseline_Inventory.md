# MAPSL-ACA — W0 provisional baseline inventory

**Status: BLOCKED on isolated repository creation.** Path inventory complete; semantic classification provisional, not independently reviewed or authorization to edit.

Baseline: [`47e918b011decc570613302c90945c4c2e070c44`](https://github.com/BigCatMellow/MAPSL/tree/47e918b011decc570613302c90945c4c2e070c44). Source: non-truncated GitHub recursive tree; 398 unique tracked paths, 111 Markdown files, 258 Python files. All 398 paths were transcribed and checked against the sorted-path FNV-1a fingerprint `defbc9ef` calculated from the connector result. This checks the path list, not blob equality.

## Dispositions

| Disposition | Count | Meaning |
| --- | ---: | --- |
| REWRITE | 74 | Candidate active prose; only after scope/semantic and consumer review. |
| PROTECT | 182 | Keep baseline bytes; do not edit in rewrite. |
| RETAIN | 5 | Keep state or historical claims; consider separate presentation only. |
| DEFER | 137 | Inspect embedded contracts or authority; no initial rewrite. |

`REWRITE` is a proposed classification, not a change approval. Any machine-consumed marker in a candidate document is protected until its consumer is inspected. The `SEPARATE EXPERIMENT` disposition is reserved for later baselines such as hcom and intrinsic inquiry; neither is in this primary tree.

## Work package counts

| Package | Files |
| --- | ---: |
| W0 | 31 |
| W1 | 8 |
| W2 | 18 |
| W3 | 6 |
| W4 | 13 |
| W5 | 5 |
| W6 | 23 |
| W7 | 9 |
| W8 | 148 |
| W9 | 137 |

## Path-level inventory

| Path | Owner | Proposed disposition | Profile | Preservation / review note |
| --- | --- | --- | --- | --- |
| `.claude/skills/pilot/SKILL.md` | W1 | REWRITE | P1/P4/P6 | Entry or invocation prose; preserve source routing and authority. |
| `.github/workflows/direct-push-alert.yml` | W8 | PROTECT | P2/P6/P8 | Preserve workflow configuration and checks; isolated repository setup handled separately. |
| `.github/workflows/migration-coverage.yml` | W8 | PROTECT | P2/P6/P8 | Preserve workflow configuration and checks; isolated repository setup handled separately. |
| `.github/workflows/opcmd-merge.yml` | W8 | PROTECT | P2/P6/P8 | Preserve workflow configuration and checks; isolated repository setup handled separately. |
| `.github/workflows/review-evidence.yml` | W8 | PROTECT | P2/P6/P8 | Preserve workflow configuration and checks; isolated repository setup handled separately. |
| `.github/workflows/semantic-eval-tests.yml` | W8 | PROTECT | P2/P6/P8 | Preserve workflow configuration and checks; isolated repository setup handled separately. |
| `.github/workflows/sync-wiki.yml` | W8 | PROTECT | P2/P6/P8 | Preserve workflow configuration and checks; isolated repository setup handled separately. |
| `.gitignore` | W8 | PROTECT | P2/P6/P8 | Exact configuration; no communication benefit from changing ignore behavior. |
| `AGENTS.md` | W1 | DEFER | P1/P4/P6 | Protected contract: explicit fork-local authority, exact obligation mapping and independent review before edits. |
| `README.md` | W1 | REWRITE | P1/P4/P6 | Entry or invocation prose; preserve source routing and authority. |
| `docs/CHECKS_AND_BALANCES.md` | W1 | REWRITE | P1/P4/P6 | Safety guidance; preserve risk tiers, evidence and authority. |
| `docs/CONTROL_PLANE_SETUP.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/FIRST_RUN.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/FRESH_INSTALL.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Capability-Status.md` | W6 | RETAIN | P6/P7/P2 | Status and history projection; preserve evidence and claims; later review only for active navigation prose. |
| `docs/wiki/Context,-Memory,-Skills-and-Capabilities.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Design-History-and-Recovered-Ideas.md` | W6 | RETAIN | P6/P7/P2 | Status and history projection; preserve evidence and claims; later review only for active navigation prose. |
| `docs/wiki/Development.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Emergence,-Triage-and-Learning.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Evaluation-and-Controlled-Improvement.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Execution,-Recovery-and-Worktrees.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/First-Task-Walkthrough.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Home.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Methods-and-Protocols.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Operator-and-Developer-Tools.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Orchestration-and-Worker-Routing.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Review,-Authority-and-Merge-Safety.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Runtime-Architecture-and-Controls.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Spiderweb-and-Information-Architecture.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Task,-Run-and-Flow-Lifecycle.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/What-MAPS_L-Is.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/Work-System-and-Research.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `docs/wiki/_Sidebar.md` | W6 | REWRITE | P6/P7/P2 | Onboarding/reference; preserve commands, source links, capabilities and limits. |
| `migration/PLAN.md` | W0 | PROTECT | — | Preserve provenance, migration obligations, historical records and inventory checker. |
| `migration/README.md` | W0 | PROTECT | — | Preserve provenance, migration obligations, historical records and inventory checker. |
| `migration/branch-evidence.md` | W0 | PROTECT | — | Preserve provenance, migration obligations, historical records and inventory checker. |
| `migration/check_inventory.py` | W0 | PROTECT | — | Preserve provenance, migration obligations, historical records and inventory checker. |
| `migration/history-evidence.md` | W0 | PROTECT | — | Preserve provenance, migration obligations, historical records and inventory checker. |
| `migration/operation-evidence.md` | W0 | PROTECT | — | Preserve provenance, migration obligations, historical records and inventory checker. |
| `migration/reconciliation.md` | W0 | PROTECT | — | Preserve provenance, migration obligations, historical records and inventory checker. |
| `migration/source-inventory.tsv` | W0 | PROTECT | — | Preserve provenance, migration obligations, historical records and inventory checker. |
| `migration/work-evidence.md` | W0 | PROTECT | — | Preserve provenance, migration obligations, historical records and inventory checker. |
| `playbook/AGI_STANDARD.md` | W2 | REWRITE | P1/P3/P4 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/CONTROL_PLANE.md` | W4 | REWRITE | P2/P7/P8 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/DECISIONS_AND_SAFETY.md` | W1 | REWRITE | P1/P4/P6 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/EMERGENCE.md` | W7 | REWRITE | P4/P9/P3 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/EXECUTION_INTEGRITY.md` | W4 | REWRITE | P2/P7/P8 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/HELPERS_AND_COMMUNICATION.md` | W3 | REWRITE | P5/P6/P1 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/INDEX.md` | W1 | REWRITE | P1/P4/P6 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/INFORMATION_CLASSES.md` | W1 | REWRITE | P1/P4/P6 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/INFORMATION_LIFECYCLE.md` | W4 | REWRITE | P2/P7/P8 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/MODEL_CAPABILITY_ROUTING.md` | W4 | REWRITE | P2/P7/P8 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/PROGRAM_STEERING.md` | W2 | REWRITE | P1/P3/P4 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/PROJECT_BOOTSTRAP.md` | W2 | REWRITE | P1/P3/P4 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/PROVIDER_AND_TOOL_GUIDANCE.md` | W4 | REWRITE | P2/P7/P8 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/REPAIR_AND_LEARNING.md` | W7 | REWRITE | P4/P9/P3 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/REQUEST_COMPILATION.md` | W2 | REWRITE | P1/P3/P4 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/RESEARCH.md` | W7 | REWRITE | P4/P9/P3 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/RISK_AND_CHANGE.md` | W1 | REWRITE | P1/P4/P6 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/ROADMAP_AND_PROJECTUPDATER.md` | W2 | REWRITE | P1/P3/P4 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/ROADMAP_TRAJECTORY_CHECK.md` | W2 | REWRITE | P1/P3/P4 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/SIMULATION_DESIGN.md` | W7 | REWRITE | P4/P9/P3 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/SOURCE_CATALOG.md` | W0 | PROTECT | — | Historical source catalog; retain provenance. |
| `playbook/SPIDERWEB_AUDIT.md` | W4 | REWRITE | P2/P7/P8 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/TASK_LIFECYCLE.md` | W2 | REWRITE | P1/P3/P4 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/TENTH_SEAT_REVIEW.md` | W5 | REWRITE | P1/P4/P5 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `playbook/WORKTREE_ISOLATION.md` | W3 | REWRITE | P5/P6/P1 | Active method; preserve obligations, exceptions, anchors, exact literal markers and owner boundaries. |
| `runtime/README.md` | W4 | REWRITE | P2/P7/P8 | Runtime explanatory prose; preserve component roles and actual supported behavior. |
| `runtime/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/acquisition_evidence.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/benchmark_results.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/cli.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/communication/README.md` | W4 | REWRITE | P2/P7/P8 | Runtime explanatory prose; preserve component roles and actual supported behavior. |
| `runtime/communication/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/communication/hcom_adapter.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/communication/hcom_lineage.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/communication/message_lineage.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/context_builder.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/context_delivery.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/context_evidence.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/context_retrieval_eval.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/context_retrieval_jev.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/context_retrieval_semantic.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/decision/README.md` | W4 | REWRITE | P2/P7/P8 | Runtime explanatory prose; preserve component roles and actual supported behavior. |
| `runtime/decision/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/decision/broker.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/decision/config.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/decision/jev.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/decision/judgments.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/decision/provider.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/decision/selection.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/environment/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/environment/fingerprint.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/environment/safety.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/environment/spec.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/environment/specs/maps-runtime-ci.json` | W8 | PROTECT | P2/P6/P8 | Schema, requirements or environment contract; retain machine-readable content. |
| `runtime/environment/validation.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/evaluation/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/evaluation/evaluator.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/evaluation/regression_case.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/flow_handoff.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/flow_release_check.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/flow_review.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/flow_start.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/flow_validation.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/harness/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/harness/adapters/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/harness/adapters/hcom.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/harness/binding_resolution.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/harness/config_ref.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/harness/contract.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/harness/hooks.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/harness/protocol.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/harness/service.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/harness/types.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/helpers/README.md` | W4 | REWRITE | P2/P7/P8 | Runtime explanatory prose; preserve component roles and actual supported behavior. |
| `runtime/helpers/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/helpers/aider.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/helpers/common.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/helpers/ollama.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/incident_taxonomy.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/integrity/README.md` | W4 | REWRITE | P2/P7/P8 | Runtime explanatory prose; preserve component roles and actual supported behavior. |
| `runtime/integrity/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/integrity/budget.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/integrity/cli.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/integrity/git_scope.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/no_progress.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/operational_learning.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/outcome_lesson_candidate.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/policy/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/policy/destructive_action_guard.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/policy/evaluator.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/policy/halt.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/policy/harness_guard.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/policy/memory_provenance_guard.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/policy/memory_trust_gate.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/policy/models.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/policy/write_scope_guard.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/recovery/README.md` | W4 | REWRITE | P2/P7/P8 | Runtime explanatory prose; preserve component roles and actual supported behavior. |
| `runtime/recovery/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/recovery/compatibility.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/recovery/production.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/recovery/store.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/recovery/supervisor.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/requirements-context-eval.txt` | W8 | PROTECT | P2/P6/P8 | Schema, requirements or environment contract; retain machine-readable content. |
| `runtime/requirements-jev.txt` | W8 | PROTECT | P2/P6/P8 | Schema, requirements or environment contract; retain machine-readable content. |
| `runtime/requirements.txt` | W8 | PROTECT | P2/P6/P8 | Schema, requirements or environment contract; retain machine-readable content. |
| `runtime/routing/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/routing/cli.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/routing/environment_reports.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/routing/langgraph_runtime.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/routing/router.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/routing/service.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/run_record.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/skills/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/skills/capability_policy.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/skills/catalog.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/skills/eval_corpora/exp_a_skill_routing_v1.json` | W9 | PROTECT | — | Frozen evaluation corpus. |
| `runtime/skills/eval_corpora/exp_a_skill_routing_v2.json` | W9 | PROTECT | — | Frozen evaluation corpus. |
| `runtime/skills/evaluation.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/skills/format.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/skills/gate.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/skills/gate_hardened.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/skills/lifecycle.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/smoke.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/__init__.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/authorized_operator_storage.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/base.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/common.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/environment.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/environment_contract.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/execution.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/harness_config.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/helper_recovery_lineage.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/integrity.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/integrity_scope.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/lesson_source.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/observability.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/operational_learning_storage.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/outcomes.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/policy.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/readiness.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/release_check.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/review.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/review_binding.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/run_lineage.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/run_lineage_trace.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/schema.sql` | W8 | PROTECT | P2/P6/P8 | Schema, requirements or environment contract; retain machine-readable content. |
| `runtime/state/skill_lifecycle_storage.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/store.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/state/submission_lineage.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/status.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/text_redaction.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/trust.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `runtime/wait_projection.py` | W8 | DEFER | P2/P6/P8 | Executable source; inventory comments, docstrings, diagnostics and prompt strings before later variant D; keep baseline bytes. |
| `scripts/check_coverage_note_pins.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/check_direct_push.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/check_dispatch_freshness.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/check_handoff_receipts.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/check_legacy_removal_readiness.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/check_review_evidence.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/check_spiderweb.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/check_stale_no_caller_docstrings.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/coordination_housekeeping.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/emergence.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/hooks/block-monitor-on-tests.example.json` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/install_maps.sh` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/opcmd_merge.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/portable_target_init.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/portable_target_preflight.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `scripts/run_tests_sharded.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `state/CURRENT.md` | W3 | RETAIN | P5/P6/P1 | State projection and continuation evidence; do not rewrite truth; future renderings only. |
| `templates/agi-check.md` | W2 | REWRITE | P1/P3/P4 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/context-packet.md` | W4 | REWRITE | P2/P7/P8 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/decision.md` | W2 | REWRITE | P1/P3/P4 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/handoff.md` | W3 | REWRITE | P5/P6/P1 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/portable-deployment/target-review-evidence.md` | W5 | REWRITE | P1/P4/P5 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/portable-deployment/target-roadmap.md` | W2 | REWRITE | P1/P3/P4 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/portable-deployment/target-task.md` | W2 | REWRITE | P1/P3/P4 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/project-brief.md` | W2 | REWRITE | P1/P3/P4 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/repair-record.md` | W7 | REWRITE | P4/P9/P3 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/research-brief.md` | W7 | REWRITE | P4/P9/P3 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/retrospective.md` | W7 | REWRITE | P4/P9/P3 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/review-evidence.md` | W5 | PROTECT | P1/P4/P5 | Exact machine-parsed review evidence fields; retain template syntax. |
| `templates/review.md` | W5 | REWRITE | P1/P4/P5 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/risk-register.md` | W2 | REWRITE | P1/P3/P4 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/roadmap.md` | W2 | REWRITE | P1/P3/P4 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/task-contract.example.json` | W8 | DEFER | P2/P6/P8 | Inspect actual consumer and schema before any text change. |
| `templates/task.md` | W2 | REWRITE | P1/P3/P4 | Template guidance only; preserve field names, enum values, required fields and examples used by tests. |
| `templates/worker-profiles.example.json` | W8 | DEFER | P2/P6/P8 | Inspect actual consumer and schema before any text change. |
| `tests/test_acquisition_evidence.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_agentic_security_baseline.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_agentic_security_hook_context.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_agents_contract_protection.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_authorized_operator_storage.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_benchmark_result_evidence_binding.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_benchmark_result_measurements.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_benchmark_results.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_bounded_helpers.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_budget_artifact_safety.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_check_coverage_note_pins.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_check_direct_push.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_check_dispatch_freshness.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_check_handoff_receipts.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_check_review_evidence.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_check_stale_no_caller_docstrings.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_cli_run.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_cli_skill.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_context_builder.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_context_builder_evidence_integrity_fixture.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_context_delivery.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_context_evidence.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_context_evidence_hardening.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_context_retrieval_jev.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_context_retrieval_semantic.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_context_retrieval_stage2.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_coordination_housekeeping.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_decision_judgments.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_decision_provider.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_dependency_cycle_readiness.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_destructive_external_action_guard.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_digital_fungus_routes.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_documentation_sprawl.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_emergence_capture.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_environment_e2e_verification.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_environment_fingerprint.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_environment_fingerprint_safety.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_environment_spec.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_environment_state_import_isolation.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_environment_validation.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_execution_integrity.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_exp_a_skill_routing.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_exp_b_skill_routing.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_flow_handoff.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_flow_release_check.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_flow_review.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_flow_start.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_frozen_regression_case.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_frozen_regression_case_taxonomy.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_harness_adapter_contract.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_harness_canonical_guard.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_harness_config_ref.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_harness_hcom_adapter.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_harness_hooks.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_harness_service.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_harness_types.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_hcom_adapter.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_hcom_lineage.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_helper_recovery_lineage.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_helper_recovery_lineage_sql.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_incident_taxonomy.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_langgraph_routing.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_legacy_removal_readiness.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_lesson_source_freshness.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_lesson_source_replay.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_maps_end_to_end_benchmark_fixture.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_memory_provenance_guard.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_memory_trust_gate.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_message_lineage.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_migration_coverage.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_migration_redaction_leaf.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_migration_review_binding.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_migration_wiki.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_no_progress.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_opcmd_merge.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_operational_learning.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_operational_learning_schema.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_operational_learning_storage.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_outcome_lesson_candidate.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_outcomes.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_policy_state.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_portable_target_init.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_portable_target_preflight.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_protocol_discoverability.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_recovery_composition_root.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_recovery_external_effect_ambiguity.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_recovery_production_trigger.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_recovery_supervisor.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_regression_evaluator.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_review_subject_binding.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_routing_cli.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_routing_environment_reports.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_routing_policy.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_run_environment_evidence.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_run_manifest_immutability.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_run_record.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_run_session_lineage.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_run_tests_sharded.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_runtime_review_hardening.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_scope_symlink_containment.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_sec5_learning_operator_route.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_skill_capability_manifest.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_skill_lifecycle.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_skill_lifecycle_storage.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_skills_catalog.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_skills_format.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_skills_quality_gate.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_skills_quality_gate_metadata.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_skills_selection_evaluation.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_smoke_install.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_spiderweb_audit.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_state_store.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_status.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_submission_run_lineage.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_submission_run_lineage_sql.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_task_environment_contract.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_task_event_atomicity.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_task_history_retention.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_trace_and_redaction.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_triage_status.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_trust.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_validation_boundaries.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_wait_projection.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tests/test_write_scope_guard.py` | W9 | PROTECT | — | Frozen baseline test or assertion; preserve expected behavior; add separate tests only after review. |
| `tools/digital_fungus.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `tools/project_wiki_links.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `tools/triage_status.py` | W8 | DEFER | P2/P6/P8 | Tooling/automation; inspect consumers and side effects; do not change behavior. |
| `work/README.md` | W6 | REWRITE | P6/P7/P2 | Navigation hub; link to canonical owner without duplicating authority. |
| `work/coordination/FRICTION_LOG.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/coordination/README.md` | W3 | REWRITE | P5/P6/P1 | Navigation hub; link to canonical owner without duplicating authority. |
| `work/coordination/standing-merge-authorization.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/evals/context-builder-evidence-integrity-v1.json` | W9 | PROTECT | — | Frozen benchmark, evaluator or incident case; retain baseline scoring and data. |
| `work/evals/context-builder-retrieval-stage2-v1.json` | W9 | PROTECT | — | Frozen benchmark, evaluator or incident case; retain baseline scoring and data. |
| `work/evals/lesson-source-freshness-dev-v1.json` | W9 | PROTECT | — | Frozen benchmark, evaluator or incident case; retain baseline scoring and data. |
| `work/evals/lesson-source-freshness-holdout-v1.json` | W9 | PROTECT | — | Frozen benchmark, evaluator or incident case; retain baseline scoring and data. |
| `work/evals/lesson-source-freshness.py` | W9 | PROTECT | — | Frozen benchmark, evaluator or incident case; retain baseline scoring and data. |
| `work/evals/maps-end-to-end-benchmark-v1.json` | W9 | PROTECT | — | Frozen benchmark, evaluator or incident case; retain baseline scoring and data. |
| `work/evals/skill-selection-v1.json` | W9 | PROTECT | — | Frozen benchmark, evaluator or incident case; retain baseline scoring and data. |
| `work/handoffs/README.md` | W3 | REWRITE | P5/P6/P1 | Navigation hub; link to canonical owner without duplicating authority. |
| `work/notes/2026-10-20-github-native-opcmd-merge.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/notes/2026-12-04-wiki-publication-process-retrospective.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/regression-cases/CASE-378fb326d2aceaa0cd3ceeb5ce314f8dba541a234a7331d86e6d31f24663e5c9.json` | W9 | PROTECT | — | Frozen benchmark, evaluator or incident case; retain baseline scoring and data. |
| `work/regression-cases/CASE-3da6464c1565c1b56915c181301cf57ec24c40253e6a2fe426843ee0276ad924.json` | W9 | PROTECT | — | Frozen benchmark, evaluator or incident case; retain baseline scoring and data. |
| `work/regression-cases/CASE-559ff1df61eb6c829b55c641b3ae0a4450f8dca9bfcc218e76df84fd53332a22.json` | W9 | PROTECT | — | Frozen benchmark, evaluator or incident case; retain baseline scoring and data. |
| `work/regression-cases/CASE-db2717314e8ec548dcac167e88a27c2282dd1be66ef6b0a8023de5931456e813.json` | W9 | PROTECT | — | Frozen benchmark, evaluator or incident case; retain baseline scoring and data. |
| `work/research/2026-11-26-rd-status.md` | W0 | PROTECT | — | Original research evidence/reference guide; preserve for comparison. |
| `work/research/2026-11-26-work-system-research.md` | W0 | PROTECT | — | Original research evidence/reference guide; preserve for comparison. |
| `work/research/README.md` | W7 | REWRITE | P4/P9/P3 | Navigation hub; link to canonical owner without duplicating authority. |
| `work/research/communication-methods/Clear_Communication_Methods_MAPSL.md` | W0 | PROTECT | — | Original research evidence/reference guide; preserve for comparison. |
| `work/research/communication-methods/README.md` | W7 | REWRITE | P4/P9/P3 | Navigation hub; link to canonical owner without duplicating authority. |
| `work/reviews/pr-2-review-evidence.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/reviews/pr-3-review-evidence.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/roadmaps/00-MASTER-MAPS-CAPABILITY-ROADMAP.md` | W2 | RETAIN | P1/P3/P4 | Current objectives, evidence, capability IDs and status; only separate presentation candidate after review. |
| `work/roadmaps/CAPABILITY_CHECKLIST.md` | W2 | RETAIN | P1/P3/P4 | Current objectives, evidence, capability IDs and status; only separate presentation candidate after review. |
| `work/roadmaps/README.md` | W2 | REWRITE | P1/P3/P4 | Navigation hub; link to canonical owner without duplicating authority. |
| `work/security/AGENTIC_THREAT_MODEL.md` | W5 | PROTECT | P1/P4/P5 | Threat model and evidence; preserve expected security properties and test corpus. |
| `work/tasks/atomic-flow-start.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/tasks/capability-completion-plan.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/tasks/e1-e3-environment-verification.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/tasks/e5-recovery-compatibility.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/tasks/framework-completion-orchestration.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/tasks/framework-operating-workflow.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/tasks/h4e4-validation-boundaries.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/tasks/l6-harness-config-identity.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/tasks/lesson-source-freshness.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/tasks/migration-runtime.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/tasks/research-work-system-mechanisms.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |
| `work/tasks/sec5-learning-operator-route.md` | W0 | PROTECT | — | Durable evidence or authority/status record; preserve exact source and historical meaning. |

## Verification and continuation

- VERIFIED: source revision, non-truncated tree, path count and matching path fingerprint.
- PROVISIONAL: dispositions and profiles inferred from path, prior architectural inspection and the rewrite plan. Exact embedded text and consumers have not been inspected for each file.
- BLOCKED: `BigCatMellow/MAPSL-ACA` returned 404 through the GitHub connector; local Git access failed DNS resolution. No destination branch, baseline byte comparison, rewrite or runtime tests completed.
- Next: owner creates isolated empty repo with Actions disabled. Import the exact pinned baseline, verify the remote commit and tree, then review the inventory before editing. Keep plan and evaluation assets off the control branch.
- No upstream repository writes made during W0.

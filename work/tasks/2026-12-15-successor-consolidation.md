# Consolidation of outstanding successor work

Status: candidate preparation; not accepted on main and not cut over.

Parent outcome: preserve and reconcile all seven open PRs plus their required
integration ancestry, verify the combined successor, obtain required independent
review and trusted main bootstrap, then reconcile PRs and cutover under the
owner's authority. No new feature work or change to review/merge policy.

## Pinned integration inputs

- [Foundation #1](https://github.com/BigCatMellow/MAPSL/pull/1): 0524f40163e7abe988cf373703b60cc2c43efcaf.
- [Runtime #2](https://github.com/BigCatMellow/MAPSL/pull/2): e407462d299c5c2e65b676e73584d94479967895.
- Framework integration: d246353d88c7dda11fb193516b165897570e4809 (22 additional commits).
- [Wiki #3](https://github.com/BigCatMellow/MAPSL/pull/3): 98bf6f638da6762ba9ed68a0a6994a1fd1c76aee, including #10.
- [Inquiry #4](https://github.com/BigCatMellow/MAPSL/pull/4): d3751d728579803445645253d47ba6d19ca90185.
- [Retrospective #5](https://github.com/BigCatMellow/MAPSL/pull/5): e337cc90829b325a32610e664c88b01ece69fb7d.
- [Reliability #6](https://github.com/BigCatMellow/MAPSL/pull/6): 47e918b011decc570613302c90945c4c2e070c44, including #8.
- [ACA research #9](https://github.com/BigCatMellow/MAPSL/pull/9): 7316057b942061a9ec5df2f22e672144e138ab11.
- Main: 6eab0d5dd65eac6b6f8f6e35d63eb76ab640f2d3. Its only divergent change was a migration checkpoint README; the successor README and current state supersede that checkpoint, with the old commit preserved in ancestry.
- MAPS_Lean main remains at pinned source 605ce610e0be3334d1da7af2a7c6f5912b6cc05f at inspection.

Use #9's tree as the base; incorporate the exact nine #4 research blobs and
latest #3 Home.md. Reconcile inventory pointers and research navigation.
All input histories remain reachable via the candidate's parents.

## Explicit exclusions and verification

The optional hcom-team branch at 7b33ca0a4e1b9841285738f346a986ac9518724f is
separate, divergent and not an open PR; preserve it for a scoped later
integration decision. Preview publication/audit branches are evidence/operations
branches, not product inputs. Research is preserved as research, not adoption.

Required: exact tree and ledger checks, integrated CI and smoke, independent
review of substantive head, trusted main bootstrap and actual protection.
Prior review receipts are historical; #10's one-time waiver does not extend
to the combined candidate. Do not fabricate review evidence. No direct main
push, admin override, publication or cutover performed by staging this candidate.

Live GitHub PR and CI facts supersede this pinned input record. Keep original
PRs open until their content and disposition are verified in the accepted
integration. No new parallel backlog.

## F01 corrective review

- Severity: BLOCKING (review finding medium / correctness).
- Owner: successor consolidation implementation session.
- Trigger: [independent review](https://github.com/BigCatMellow/MAPSL/pull/11#issuecomment-7744920967) of c83e24b7c5e2e21818cc6ce91c393a42e5a55be1; invalid note 2026-99-99 and row 2026-02-30 both returned exit 0 on the exact original script blob 4268eaf44eeac343e7264093c253b36601a24eb9.
- Correction: strict calendar validation before date comparison, UNKNOWN/nonzero on invalid evidence; bare-row retrieval distinguished from freshness; preserve linked row and exact revision comparison. No new authority or roadmap dates.
- Verification: corrected script blob dcfb653608a6c2bcb86a670c6ed44f9a49278b4e passed 15/15 disposable local CLI cases, including both failures, valid/stale, leap-year, malformed/mixed dates, missing dates, bare rows and exact/mismatched revision IDs. Full checkout unavailable (DNS); integrated CI and independent corrective review remain required.
- Rollback: retain prior exact candidate in Git history; do not accept rollback as resolving F01.
- Prevention: regression tests in `tests/test_check_dispatch_freshness.py` exercise the actual checker and fail on the previously accepted invalid evidence. Rebind the migration inventory and record review on the corrected head only.

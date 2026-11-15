# Domain review

Lacia's direct review for Owner of Atlas #109's second formulation defect, dated 2026-11-15. The ended research run at `6faebdb` is unchanged. This directory contains the subsequent review and a locally committed Atlas repair awaiting Owner's publication approval.

* [review.md](review.md): verdict, independent derivation, source attribution, repair and remaining analytic obligation.
* [source-comparison.md](source-comparison.md) and [provenance.json](provenance.json): exact excerpts, commit pins and input hashes.
* [atlas-c239c9d.md](atlas-c239c9d.md) and [atlas-8de03b0.md](atlas-8de03b0.md): unchanged historical snapshots; relative links refer to their original Atlas locations.
* [atlas-change.patch](atlas-change.patch) and [domain-record.md](domain-record.md): concrete proposed Atlas change and its dated record.
* [pr-update-draft.md](pr-update-draft.md): replacement PR #3 text and proposed integration.
* [validation.md](validation.md), [atlas-check.txt](atlas-check.txt) and [numerical-check.txt](numerical-check.txt): checks and delivery state.
* [collect-evidence.py](collect-evidence.py) and [verify-counterexample.py](verify-counterexample.py): evidence collection and numerical spot check. Run Python through `uv`; the latter declares its pinned mpmath dependency inline.

The principal counterexample is valid on the written joint domain. The source has the same gap under that reading; Fable made it explicit rather than introducing a new first-order kernel. A uniform massive neighbourhood repairs the support defect. Full angular Schwartz bounds and an explicit coefficient-realization conclusion prevent the repair from assuming the missing analytic result. The all-order scattering conjecture remains a separate task.

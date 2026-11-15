# PR 3 update draft

Target: [chimingchang/theoretical-physics-research-atlas#3](https://github.com/chimingchang/theoretical-physics-research-atlas/pull/3). This file is a draft; no PR mutation or Atlas push has been performed.

Title: **Correct problem 109 intertwiners and test-domain formulation**

## Replacement body

Problem 109's source-based formulation has two distinct defects. The original profile intertwiners have phase signs opposite to the cutoff construction, causing the recorded order-e² contradiction. The first self-contained revision also asserts coefficientwise invariance of a test domain defined by a joint-space zero neighbourhood. That neighbourhood can shrink as photon energy grows; a valid joint Schwartz packet then has an order-e photon-annihilation image that is flat at massive coincidence but nonzero arbitrarily close to it. The domain assertion fails before any renormalization choice or adiabatic-limit calculation.

The source already combines the joint-space support wording with the endomorphism assertion. The rewrite explicitly interpreted “supported away from” as vanishing on a neighbourhood and retained the assertion. The domain defect is therefore inherited under that reading, not a mistake in the research session. A stronger intended reading with one massive-only neighbourhood is plausible, but the source does not state its uniformity quantifier.

The dossier now specifies a massive zero neighbourhood independent of every photon and ghost variable, includes all angular derivatives in the Schwartz bounds, and makes realization of every intertwiner coefficient on that domain an explicit conclusion (0). The support repair excludes the reviewed counterexample. It does not silently certify the further Coulomb-phase multiplier estimates needed for full regularity. The angular specification also prevents a high-energy photon integral from destroying smoothness in a spectator angle. The existing adiabatic-limit, profile-covariance and BRST clauses use the resulting coefficient maps without an unspecified extension of their forms.

The earlier sign changes remain: ± in the Coulomb phase, with the upper sign for out, and +e²/2 in the scalar Weyl phase. The prior rewrite's consistent Dirac expansion, Hermitian ghost pairing and other supplied conventions are retained with their original provenance; this domain review does not claim an independent re-audit of those changes. The source's printed incoming sector-factor placement and the m²/m⁴ misprint are still not used as definitions.

A new dated domain record preserves the relevant previous wording verbatim, the pinned research result and this review. The earlier sign record is unchanged. Neither negative result settles the intended all-order scattering problem. ID 109, A precision, placement and significance ratings remain. The exact revised domain candidate is marked Status uncertain, because source-supported openness of the broader task does not establish equivalence to this precise version. The index, maintenance queue, review coverage and live counts agree: 61 supported-open and 27 uncertain main entries, with 128 main targets, four active subproblems and eight pending claims overall.

Validation: `uv run python scripts/check_atlas.py` passes; `git diff --check` passes. The five preserved old-text excerpts match `8de03b0` exactly. Direct analytic review confirms admissibility, first-order contraction, the angular factor, strict positivity and finite-span exclusion; an additional 90-digit numerical check verifies representative values and the transverse sign. The global Coulomb multiplier estimate and all-order scattering result remain explicit research obligations.

## Proposed integration

The prepared branch is `fix/109-uniform-domain` in `/private/tmp/atlas-109-domain-fix`, one local commit on `8de03b0`. Its concrete hash and patch are in [validation.md](validation.md) and [atlas-change.patch](atlas-change.patch).

After Owner approves the concrete diff, recheck that PR #3 is still open and that `yuriever:main` is still `8de03b0`. Then publish the prepared descendant as an ordinary fast-forward to that branch and replace the PR title/body with the text above. This updates PR #3 in place while preserving the earlier sign-fix commit. Do not force-push or alter the #23 or status-audit branches. If either remote base changed or the PR merged, prepare the appropriate integration separately and review its diff first.

Owner explicitly requested approval before publishing the Atlas change. No approval is needed for the separately authorized archival commit/push of the research review directory.

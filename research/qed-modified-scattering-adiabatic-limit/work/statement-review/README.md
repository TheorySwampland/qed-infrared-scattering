# Statement review

Material from the independent review of this unit's [result](../../output/result.md) and from the revision of the Physics Atlas #109 statement that followed, dated 2026-11-15. It was added after the exploration ended; the unit's research files are unchanged.

## Outcome

* An independent Codex session (GPT-6-Astra, maximum reasoning effort) confirmed the order-\(e^2\) counterexample to the literal statement. It classified the fault as a sign slip in Duch, arXiv:1906.00940v3, Definition 5.9, inherited by the Atlas, and found a second sign error in the scalar Weyl phase (5.75).
* A Claude Fable session (xhigh effort) rewrote #109 as a self-contained statement. Its intertwiners carry \(\pm\) (upper sign out) in the Coulomb factor of (5.74) and \(+e^2/2\) in the scalar Weyl phase of (5.75).
* The revision is Atlas commit [8de03b0](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/commit/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d), submitted upstream as [PR #3](https://github.com/chimingchang/theoretical-physics-research-atlas/pull/3). The Atlas keeps its own [review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/109-qed-modified-scattering-adiabatic-limit-review-2026-11-15.md).

## Not independently reviewed

While writing out the source's Section 3.2, the rewrite departed from two printed conventions:

* the Dirac mode expansion (3.16)–(3.17), which as printed gives \(\int d^3\vec x\,{:}J^0{:}=-Q\), against the asymptotic matching (5.33) and the first-order cancellation (6.10); the revised statement uses \(\psi=\sum_\sigma\int d\mu_m(p)\,(b\,u\,e^{-ip\cdot x}+d^*v\,e^{ip\cdot x})\);
* the ghost pairing (3.13), which as printed is anti-Hermitian; the revised statement uses \(i\epsilon_{ab}\).

The coordinating session rechecked both by direct calculation. Neither point has had an independent review; the Astra review predates the rewrite and does not cover them.

## File

| File | Content |
| --- | --- |
| [review-task.md](review-task.md) | Prompt of the review session, verbatim |
| [independent-sign.md](independent-sign.md) | Sign derivation of the review, written before it read the research claim |
| [review.md](review.md) | Full review report; local links made relative |
| [rewrite-task.md](rewrite-task.md) | Prompt of the rewrite session, verbatim |
| [rewrite-notes.md](rewrite-notes.md) | Notes of the rewrite, including its formula check against the source TeX |
| [pr.md](pr.md) | Title and body of the upstream PR as submitted |

Paths under `/tmp` and to local clones in the prompts and notes refer to working copies of 2026-11-15 that no longer exist.

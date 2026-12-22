Independent referee review of Physics Atlas #109, at maximum care. You are a referee, not a prover. Lacia (hc terminal t3g) coordinates this review for Owner.

## Claim under review

A research session claims that the fixed proposition of Atlas #109 is false as written. The Coulomb phase in Duch, arXiv:1906.00940v3, Definition 5.9 (equation (5.74)) has the opposite sign from the profile change forced by Definition 5.4 (the modifier (5.57)) and the cutoff product (5.66). A neutral electron-positron test state detects the discrepancy at order e^2, independently of the renormalization scheme. Reversing the Coulomb signs in (5.74), leaving (5.57) unchanged, is said to remove the obstruction.

## Material (read-only)

- Atlas statement: /Users/Reiko/Project/Research/TopicRef/theoretical-physics--problem-atlas--chimingchang/research/problems/109-qed-modified-scattering-adiabatic-limit.md
- Source TeX: /Users/Reiko/Project/Research/Topic/qed-infrared-scattering/research/qed-modified-scattering-adiabatic-limit/input/arxiv-1906.00940v3/source/ir_problem.tex (other cited sources are beside it in input/; the Duch-Dybalski review is input/arxiv-2307.06114v1)
- Claim: .../qed-modified-scattering-adiabatic-limit/output/result.md, full derivation in work/obstruction.md (same unit directory)

Do not modify anything under /Users/Reiko/Project. Write only inside /tmp/atlas-109-review/. Do not start other hc terminals or agents. Do not commit or push anything.

## Procedure

First derive the sign yourself from the source TeX, before reading the claim: how S_mod(eta', g_eps) relates to S_mod(eta, g_eps) through (5.57), (5.66) and the logarithmic asymptotics of Theorem 5.3, compared with V_out/V_in of Definition 5.9, (5.74)-(5.76), and with how they enter Theorem 5.10 and its proof, Theorem 6.1 and Conjecture 5.12 (5.94). Only then read result.md and obstruction.md and check them step by step.

## Questions

1. Is the sign discrepancy real? Check every sign and convention: the factor i and sign in (5.57); the definition of Phi and the sign of its log asymptotic in Theorem 5.3; charge-pair signs; the argument order of V_out(eta', eta) and V_in(eta, eta'); inverse/adjoint conventions; the Atlas's "factors act by pullback on test vectors"; the dilation identity; cancellation of the scheme-dependent second-order term; cancellation of the Weyl cross terms. Check whether the source's own proof of Theorem 5.10 uses a sign consistent with (5.74) or with (5.57), and at which order the source asserts the profile identity.
2. Classify the fault: (a) a sign slip or convention mismatch in the source that the Atlas inherited by making the v3 definitions normative; (b) an Atlas formulation error (misread argument order, pullback direction, etc.); (c) a genuine counterexample to the source's intended conjecture, i.e. no convention repair restores it. Check whether a later arXiv version, an erratum, or the Duch-Dybalski review states the intertwiner with a different sign (you may consult arXiv online).
3. Minimal correction: what exact change to the Atlas statement makes the proposition the one the source intends? Compare candidates (reverse the Coulomb signs in (5.74); swap profile arguments; change (5.57); anything else) and give the exact corrected formula(s) in the source's notation, so the Atlas can state the corrected Definition 5.9 explicitly. The research notes also suggest that the incoming sector-factor order in (5.78) merits correction; say whether that matters for the scattering clauses (5.94)-(5.95) as fixed in the Atlas.
4. Any other material defect of the Atlas statement that the same correction should address. Only material ones.

Do not try to prove the corrected proposition or settle its open status.

## Output

Write the review to /tmp/atlas-109-review/review.md with sections: Verdict (confirmed or not; classification), Independent sign derivation (with source equation and line references), Check of the claimed counterexample, Classification evidence, Minimal correction (exact formulas), Residual uncertainty. Then run:

hc send t3g "109 review done: <one-line verdict>. File: /tmp/atlas-109-review/review.md"

If stuck or blocked, report the blocker the same way.

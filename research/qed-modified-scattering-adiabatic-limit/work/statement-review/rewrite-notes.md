# 109 rewrite notes

Date: 2026-11-15. Worktree `/tmp/atlas-109-fix`, branch `fix/109-intertwiner-sign`, one commit `8de03b0` on top of `c239c9d` (amended from `2ad5383`). Nothing was pushed. The main clone and the research repositories were not touched.

## Result

- The #109 dossier is rewritten in the #66 form: question paragraph, "Specified proposition" with eight subsections, baseline, significance, well-posedness and open-status check. Every object is defined in the file. No "v3 fixed throughout, except", no "Correction relative to v3", no revision paragraph, no table of source sections.
- The record keeps the original proposition verbatim (checked programmatically against `c239c9d`), the pinned claim and the review findings. It gains one section, "Convention fixed in the rewrite", and a rewritten "Revision and scope".
- README.md, research/problems/README.md and the main table text are synchronized. Link titles are unchanged.
- `python3 scripts/check_atlas.py` passes (128 main, 4 subproblems, 8 pending). `git diff --check` passes.
- PR body draft updated: `/tmp/atlas-109-review/pr-draft.md`.
- Scope, quantifiers, ID, placement, precision A, ratings and Supported open are unchanged. No mathematical reason to change any of them was found.

## Needs Owner's attention

Two printed conventions in the source's Section 3.2 cannot be transcribed as they stand. Both were found in this session and were **not** part of the Astra review. The dossier fixes them, and the record says so with that provenance. A short independent check before the PR seems worthwhile.

1. **Dirac mode expansion, (3.16)–(3.17). Material.** As printed, ψ contains b* and d. Since [∫J⁰, ψ] = −ψ for J⁰ = ψ̄γ⁰ψ, the particle created by b* then has current charge −1, so ∫:J⁰: = −Q with Q = ∫ρ, ρ = b*b − d*d of (3.20). The source's (5.33) states that :J^μ: and J^μ_out/in have the same asymptote +v^μ ρ(mv), and the first-order cancellation (6.10), S^[1]_mod = i∫g(L − L_as), needs the same sign. With the printed expansions the two vertices add in the soft region, and Theorem 6.1(A) fails. The dossier uses ψ = Σ∫(b u e^{−ipx} + d* v e^{ipx}), for which ∫:J⁰: = +Q. This is equivalent to exchanging b and d in the printed expansions. The two readings differ by the sign of the asymptotic currents relative to the spinor current; that is a different proposition, not a relabelling.
2. **Ghost pairing, (3.13)–(3.14).** The printed form (f|g)_gh = ∫ε_ab f̄_a g_b is anti-Hermitian. Taking the adjoint of {c_1, c_2*} = δ gives {c_2, c_1*} = δ, but (3.14) gives −δ. The dossier uses iε_ab, and c_a† = −iε_ab c_b*. Only the ghost pairing changes; Q_BRST (3.21) is as printed. Any Hermitian choice with vanishing diagonal gives an isomorphic structure.

Consequence for the refutation: the research claim and the review use Theorem 6.1(A), so they read the Dirac field in the consistent way. Their conclusion about the printed intertwiner signs stands in that reading. Neither examined the strictly literal reading of (3.16)–(3.17). The record states this in one paragraph. The research unit's files are unchanged.

## Formula check against the TeX

Equation numbers were computed from the TeX and agree with the arXiv HTML anchors (S5.E74 and so on).

| Dossier object | Source | Result |
| --- | --- | --- |
| Metric, mass shell, measure, Fourier transform | Notation list, TeX 277–283 | As printed |
| Fock space, photon commutator, photon field | (3.11)–(3.15) | As printed |
| Electron operators, spinors | Not stated in the source | Normalized so that Q counts particles and (5.33) holds; numerically checked ūu = 2m, ūγ^μu = v̄γ^μv = 2p^μ, completeness, equal-time anticommutator |
| Dirac field | (3.16)–(3.17) | Changed, item 1 above |
| Ghost relations | (3.13)–(3.14) | Changed, item 2 above |
| ρ, dρ, Q | (3.20), TeX 289, 628 | As printed |
| Q_BRST | (3.21) | As printed; Q* = Q and Q² = 0 verified |
| Q_gh | No formula in the source | Supplied; commutators with c_a, c_a* verified |
| Physical quotient | (3.22) | Adapted to D_2, with Q_BRST D_2 as exact vectors |
| D_1, D_2 | (5.53)–(5.55), TeX 1384–1406 | As printed; "supported away from" read as vanishing on a neighbourhood |
| Scheme axioms A.1–A.10 | (2.6)–(2.14) | Stated compactly; A.8 and A.9 by reference, as in the source |
| Normalization freedom | (2.15)–(2.17) | As printed |
| Bogoliubov series | (2.18) | As printed |
| Profile, switching function, sector | Def. 5.1, Sec. 2.4, Def. 5.5–5.6 | As printed |
| Half-line currents, J_out/in, sector current | (5.18), (5.21), (5.23), (5.63) | As printed |
| Coulomb phase with cutoff, D = δ(x²)/4π | (5.37), (E.13) | As printed |
| Dollard modifiers | (5.57) | As printed, written with the density integral; equality with the J^μJ^ν form noted; consistent with the Magnus formula (B.2) |
| Sector operator, cutoff series | (5.65), (5.66) | As printed |
| Finite Coulomb phase | (5.38), Theorem 5.3(A) | As printed; independence of g comes from the proof, (5.43)–(5.44) |
| Kernels v^μ, v | (5.76) | As printed |
| Weyl factor V | (5.75) | +e²/2 instead of −e²/2 |
| Intertwiners | (5.74) | ± instead of ∓ |
| Profile identity | (5.94) | Argument order as printed |
| BRST clause | (5.95) and the sentence before it | Stated as form commutation, with descent as its consequence |

Both phases were rederived here from the cutoff ratios. With [a_μ, a_ν*] = −g_μν one gets [K_α, K_β] = −B(α, β), so e^{eK_η'} e^{−eK_η} = e^{e(K_η' − K_η)} e^{+e²B(η',η)/2}; the composition law holds only with this sign. The sector factors commute with the Weyl factors of the same profile, and the profile-independent pieces from the region |k| ~ ε cancel pairwise. The Coulomb factor of the outgoing ratio is exp(+ie²ΔC_out/2), and that of the incoming ratio at arguments (η', η) is exp(−ie²ΔC_in/2). The composition and adjoint identities stated in the dossier were verified for the corrected formulas.

## Choice made where the source is silent

- Spin basis: boosts of rest-frame spinors, stated "for definiteness".
- The field algebra F is generated by A_μ, ψ, ψ̄ only. Ghost symbols are not needed for T(L, …, L).
- A.8 is read as covariance under C, P and T separately, following the source's wording.
- The well-definedness of the cutoff matrix elements on D_2 is pinned to the source's Theorem 5.8, since D_2 is not contained in D_0.
- The remark that the cutoff ratios converge to the intertwiners is attributed to Theorem 5.10, "proved there for the scalar model without sector measure". The conjecture uses only the explicit formulas.
- Baseline: the second-order profile clause is described as a consistency check from the reviewed calculation, not as proved.
- Main-table scope label: "…; corrected profile-intertwiner signs", parallel to #66's "corrected relative-flux convention".

## Other source observation, not used

- (5.108) prints [Q_BRST, A_μ] = ∂_μ c; the conventions give i∂_μ c.
- 1801.10147v2, N.W has a factor i that (2.14) lacks. The dossier follows (2.14), which matches the equal-time commutator [J⁰, ψ] = −δψ.
- The right-hand side of (5.44) prints η twice where η, η' are meant.
- (5.41) and the second line of (5.78) are not reproduced, as instructed.

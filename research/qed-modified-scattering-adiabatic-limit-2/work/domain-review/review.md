# Atlas 109 domain review

Date: 2026-11-15. Reviewer: Lacia, working directly for Owner. No further agent was spawned. This is a new review of the ended research run at `6faebdb79de7c5ea949fba33e2c9e79a4a816ed7`, not an amendment of that run's input, output or derivation.

## Verdict

The first-order counterexample is correct for the authoritative input. It is a domain failure, independent of the renormalization scheme, and not an infrared divergence or a disproof of the intended all-order scattering construction.

The defect is not an invention of Fable's rewrite and is not a mistaken reading by the research session. The source itself combines a joint-space support condition with an endomorphism claim. The original Atlas at `c239c9d` imports that condition by reference. Fable's `8de03b0` makes the weaker, ordinary topological reading explicit and repeats the endomorphism claim. Fable's rewrite therefore inherits and fixes an insufficient reading of the source; it does not introduce a new first-order kernel or independently create this mechanism.

There is a credible stronger intended reading: the phrase about massive momenta being sufficiently close can mean a massive zero neighbourhood independent of every massless momentum. That reading excludes the example. It is an interpretation or repair, not a consequence of the written joint-space condition, nor a documented author clarification. The commented-out TeX formula is additional evidence of the weak support reading, but is not part of the published statement.

## Version comparison

The full snapshots are [atlas-c239c9d.md](atlas-c239c9d.md) and [atlas-8de03b0.md](atlas-8de03b0.md). [source-comparison.md](source-comparison.md) preserves exact line-numbered excerpts, including the source TeX comments. [provenance.json](provenance.json) pins commits and SHA-256 hashes. Programmatic comparison confirms that the research input equals `8de03b0` after normalizing its repository links; there is no mathematical change introduced by the research snapshot.

| Item | Exact location | Finding |
| --- | --- | --- |
| Original Atlas | `c239c9d`, dossier, normative-definition table | Selects Section 5.4, equations (5.53)–(5.55), for the test domain and Definition 5.9 for the intertwiners; the profile law acts by pullback on test vectors. It does not impose a separate uniform condition. |
| Published source | `ir_problem.tex:1390–1403`, Section 5.4 | First says that wave functions vanish when massive momenta are sufficiently close, then says more precisely that their supports are away from the displayed joint coincidence set. No photon-independent neighbourhood or positive separation constant is quantified. |
| Source comment | `ir_problem.tex:1399` | Writes `\supp h \cap (\Xi_n \times (\R\times S^2)^m) = \emptyset`. Disjoint closed support and diagonal in a noncompact product do not imply a positive distance or a massive cylinder. This is non-rendered evidence, not normative text. |
| Source endomorphism | `ir_problem.tex:1603,1623`, Theorem 5.10 | Explicitly claims a formal series in `L(D_2)[[e]]`. Lemma 5.11 repeats the issue at line 1664. The linear displacement at lines 1581–1582 and 1591 is the same as in the rewritten Atlas. |
| Fable | `8de03b0`, dossier lines 137–143, 281 | Says vanishing on a neighbourhood of the joint set and asserts every coefficient maps the domain into itself. The two sign changes start at order e² and cannot change the order-e calculation. |
| Rewrite provenance | Original `work/statement-review/rewrite-notes.md`, formula-check table | Explicitly records: `As printed; "supported away from" read as vanishing on a neighbourhood`. The earlier sign-review record makes the same statement under its supplied definition. |
| Corrected research | `6faebdb`, `output/result.md` and two profile-domain files | Uses exactly this joint-neighbourhood interpretation. Its qualification that a repaired problem remains unresolved is appropriate. |

In a metric space, positive distance from the joint diagonal would be a stronger condition than disjoint support. For the product Euclidean momentum metric it would in particular give a fixed massive gap. A massive-only open neighbourhood is weaker than a global positive gap, yet sufficient for the support argument below. These three readings must not be conflated.

## Independent calculation

Use m=1, p(x)=(sqrt(1+|x|²),x), p₀=(1,0), sector measures ρ₀=0 and ρ₁=δₚ₀. This is allowed. On two electrons the reference measure is 2δₚ₀. Let χ be a nonnegative compactly supported smooth function equal to one on the unit ball, and let β be a smooth nonnegative step, zero for t≤1 and one for t≥2. In a fixed ordered component with distinct electron spins and one spatial photon polarization, put

\[
F(x,y,r,\omega)=\chi(x)\chi(y)e^{-r^2}\beta(r|x-y|),
\qquad k=r(1,\omega),\quad r>0.
\]

The same formula for all real r is a permissible radial extension. It is identically zero for negative r and locally zero around x=y at every finite r. Non-smoothness of the norm at x=y is harmless because the step is locally zero there. In a derivative of the step, 1≤r|x−y|≤2; each inverse power of |x−y| is bounded by a power of r. Compact massive support and the Gaussian therefore control every joint Schwartz seminorm. It even satisfies the stronger angular-derivative convention proposed below, since it has no angular dependence.

The open set U={r|x−y|<1} contains the entire joint coincidence set and F vanishes on it. Canonical fermionic antisymmetrization exchanges the spin labels and massive arguments, preserving this zero set. Distinct spins do not impose spatial antisymmetry on the ordered coefficient. Thus the vector belongs to the written domain.

For the normalized real spacetime Gaussian

\[
\eta_a(z)=(a/\pi)^2e^{-a((z^0)^2+|\mathbf z|^2)},
\quad \eta=\eta_{1/4},\quad\eta'=\eta_{1/2},
\]

the specified Fourier convention gives Δ(r)=η̃′(k)−η̃(k)=e^(−r²)−e^(−2r²)>0. Both scalar phases start at order e², so the first coefficient is

\[
V_1=\int(d\rho-2\delta_{p_0})(p)\int d\mu_0(k)
\Delta(r)\frac{p^\mu}{p\cdot k}\{a_\mu^*(k)-a_\mu(k)\}.
\]

Project onto two electrons and zero photons. Only annihilation contributes. Since [aμ,a₁*]=δμ1δ₀ and p₀¹=0, the reference sector has no contribution to that polarization. The two electron density contributions add. With dμ₀=r dr dΩ/[2(2π)³], the ray factor 1/r cancels the radial measure factor. At x=d e₁, y=0, 0<d<1,

\[
u(d e_1,0)=-\frac{1}{2(2\pi)^3}
\left[d\int_{S^2}\frac{d\Omega}{\sqrt{1+d^2}-d\omega_1}\right]
\int_0^\infty (e^{-2r^2}-e^{-3r^2})\beta(rd)\,dr.
\]

The angular integral follows directly by integrating t=ω₁ from −1 to 1:

\[
2\pi\log\frac{\sqrt{1+d^2}+d}{\sqrt{1+d^2}-d}
=4\pi\operatorname{arsinh}d.
\]

Consequently

\[
u(d e_1,0)=-\frac{\operatorname{arsinh}d}{4\pi^2}I(d),
\qquad I(d)=\int_0^\infty(e^{-2r^2}-e^{-3r^2})\beta(rd)\,dr>0.
\]

The strict positivity follows on r≥2/d and is exact, including for arbitrarily small d. All integrals converge absolutely. Every derivative is dominated by a polynomial times a Gaussian on compact massive support. The bound

\[
I(d)\leq\int_{1/d}^{\infty}e^{-2r^2}\,dr
\leq\frac d4e^{-2/d^2}
\]

and analogous differentiated bounds imply infinite-order flatness. They do not imply a zero neighbourhood. The output is nonzero arbitrarily close to (0,0), with nonzero values persisting on open sets, so equality of wave functions almost everywhere cannot remove the obstruction.

The zero-photon ordered spin component of any finite sum of domain generators vanishes on the intersection of finitely many massive-diagonal neighbourhoods. That intersection is still a neighbourhood. The creation component has two photons and cannot cancel the zero-photon component. The result is therefore outside the domain as a Fock vector, not merely in one chosen representation of its wave function.

Replacing the spatial polarization by εⱼ(ω)=δⱼ1−ωⱼω₁ gives a ghost-number-zero transverse BRST-closed packet. Its angular factor is d∫(1−ω₁²)/(sqrt(1+d²)−dω₁)dΩ>0. Hence restriction to physical photons does not remove the mechanism.

The independent numerical quadrature in [verify-counterexample.py](verify-counterexample.py), run with `uv run verify-counterexample.py`, checks the angular coefficient and radial sign at d=1/2,1/4,1/8. [numerical-check.txt](numerical-check.txt) records it. Numerical evidence is only a consistency check; the sign and neighbourhood argument above are the proof.

## Check of the earlier bump construction

The other research derivation uses massive centres (±e₁/(2n)), bump radii 1/(100n²), photon radii near 10n, and amplitudes e^(−n⁴). Lacia checked the estimates rather than relying on its reported corroboration. On each bump the massive gap is at least 1/n−1/(50n²), so the joint set |p⃗₁−p⃗₂|(1+|r|)<1 is a zero neighbourhood. All derivative costs are polynomial in n and are absorbed by e^(−n⁴). The massive bumps are disjoint.

With reference w=(sqrt(2),0,0,1) and polarization 3, at a massive bump centre both electron third components vanish. The annihilation coefficient is

\[
c_n=-\frac{1}{(2\pi)^3}
\left[\int_0^\infty\chi(r-10n)(e^{-2r^2}-e^{-4r^2})\,dr\right]
\left[\int_{S^2}\frac{d\Omega}{\sqrt2-\omega_3}\right]<0.
\]

The second integral equals 4π log(sqrt(2)+1). Thus the centres give a sequence of nonzero output values approaching coincidence, consistent with the closed-form example. Both constructions are valid. No choice of renormalization constants or previous order-e² sign correction affects either calculation.

## Uniform-neighbourhood repair

For n massive variables let Δₙᴹ={P: p⃗ᵢ=p⃗ⱼ for some i≠j}. Require, for each generating packet, one open Uᴹ containing Δₙᴹ such that F(P,R,Ω)=0 for every P∈Uᴹ and every massless variable (R,Ω). The neighbourhood may depend on the packet. It is uniform over photon and ghost momenta, not a fixed-width tube at massive infinity.

Photon creation multiplies by a kernel while keeping P fixed. Photon annihilation integrates a function already identically zero for all integrated momenta at each P∈Uᴹ. Both therefore preserve Uᴹ, whenever their action exists in the stated function class. Density factors and Coulomb multipliers also keep P fixed. Finite sums and particle permutations preserve an appropriate finite intersection of neighbourhoods. This removes the exhibited support defect and preserves the previous compact massive, separated-packet examples, including the sign-refutation example.

It is a genuine restriction: the displayed counterexample belongs to the old joint domain and not to this one. Merely requiring compact photon support also excludes this example but is not invariant under photon creation by general Schwartz profiles. Taking an algebraic tensor-product domain would similarly need a separate invariance proof. A domain flat at coincidence is a different possible candidate, requiring estimates for all scattering forms on that enlarged domain. None follows automatically from density.

## Further analytic obligation

Support preservation does not prove full domain preservation. A correct formulation must either prove the analytic statement or make it an explicit conclusion. The proposed revision chooses the latter: property (0) requires the specified coefficient formulas to exist as endomorphisms of the new test domain. It is a conjunct, independent of the scheme, and is not a hypothesis that makes the scattering conjecture vacuous if it fails. The form law is evaluated only with the realized coefficient maps. No unspecified extension of a form is allowed.

The photon part is supported by direct estimates. For p=(E,x) and k=r(1,ω),

\[
E-x\cdot\omega\geq E-|x|=\frac{m^2}{E+|x|}.
\]

Normalized profiles give a smooth Schwartz radial quotient (η̃′(r,rω)−η̃(r,rω))/r. All massive and angular derivatives of pμ/(E−x·ω) have polynomial massive growth. Integration against r dr dΩ, differentiation under that integral, and creation multiplication therefore preserve joint Schwartz seminorms with finitely many seminorm losses. The scalar Weyl kernel has the same control: its numerator is O(r), its denominator is O(r²), and the measure contributes r. Compact sector measures with finite total variation preserve these bounds. Finite-order Weyl products produce only finitely many contractions and particle sectors.

The remaining delicate multiplier is

\[
C_s(p,q)=\frac{p\cdot q}{m^2}\Phi_s(\eta'-\eta,\eta'+\eta,p,q).
\]

The source's Theorem 5.3(A), TeX 1250–1254, states that h(p,q)Φₛ(p,q) is Schwartz when h is a massive two-variable Schwartz function supported outside coincidence. It also gives off-diagonal smoothness in the proof (1292). This is more than mere pointwise existence, and should be credited. It is not, as stated, a proof of every parameter-dependent, many-particle seminorm estimate required here. In particular, Uᴹ may narrow as other massive coordinates go to infinity, and general joint packets are not finite sums of separated tensors.

A sufficient estimate would be, for every multi-index α, finite Cα,Mα,Lα such that off coincidence

\[
|\partial_{x,y}^{\alpha}C_s(p(x),p(y))|
\leq C_\alpha\langle x,y\rangle^{M_\alpha}
(1+|x-y|^{-1})^{L_\alpha}.
\]

Taylor's theorem normal to each pair diagonal then gives arbitrary powers of separation from flatness of F, with weighted seminorm control uniform over all other variables. It absorbs any finite pole order, including products from a fixed coefficient. Alternatively, a continuous multiplier theorem on each appropriate closed support space, with its extension to the joint Schwartz space justified, would suffice. This review does not certify that global Coulomb estimate or all-order scattering convergence. It prevents either from being silently asserted on the strength of the support argument.

## Angular regularity

The old explicit definition controls Schwartz seminorms in real momentum and radial variables uniformly in angles, while separately asking for joint smoothness. That wording does not itself control angular derivatives at large radial momentum. The proposed definition makes all angular derivatives part of the Schwartz seminorms. This is a further explicit regularity restriction, not an assertion that Fable already wrote it. The main counterexample satisfies it and remains a valid refutation of the old domain.

Why the clarification matters: take two photon variables, with the first radial variable in disjoint shells r₁≈n and the second in a fixed compact radial interval. Put a Schwartz-small amplitude aₙ on each first shell, and a smooth angular bump bₙ(ω₂) on the second photon. The angular bumps can have arbitrarily narrow, disjoint supports accumulating at one direction. For finite r₁ the sum is locally finite; every real-variable derivative is rapidly decreasing uniformly in angles. Thus the old written seminorm condition is satisfied even if the angular derivatives of bₙ grow without bound as n→∞.

This can be made an actual annihilation example. On the vacuum massive sector, choose the allowed signed measure ρ₀=δ_w−δ_p₀ with w=(sqrt(2),0,0,1), and use spatial polarization 3 and the Gaussian profile difference above. Its angularly averaged annihilation kernel has one fixed nonzero sign on every radial shell. Let cₙ>0 be the magnitude of the resulting integrated coefficient, including aₙ. Choose the angular bump widths δₙ<cₙ² and, if needed, smaller than their pairwise separation. On the fixed surviving radial interval, the output is a sum of disjoint angular bumps of height cₙ and width δₙ. Its first angular derivatives are unbounded, so it is not smooth on the compact sphere. Symmetrizing the two input photons adds a term whose surviving radial support is at high energy, disjoint from the fixed interval; it cannot cancel this failure.

Full angular Schwartz control excludes this construction and permits dominated differentiation with respect to spectator angles. It does not establish the Coulomb multiplier estimate, which remains explicitly required in (0).

## Catalogue decision

The clean dossier keeps ID 109, its placement, A precision, the corrected phase signs, the scheme quantifier and the substantive scattering/BRST clauses. It selects the uniform massive neighbourhood, specifies full angular Schwartz regularity and moves coefficient realization into an explicit conclusion. The old sign record remains unchanged. A new dated domain record preserves the relevant old text verbatim, the new negative result and its provenance.

The revised exact candidate is marked Status uncertain. The source supports an unresolved broader scattering task, but no equivalence theorem transfers its status to the precise new domain, and no continuity topology was supplied for extending the limiting forms. This follows the distinction used in #66. A formulation pass means the required properties are explicit; it does not certify their truth. Existing significance ratings assess affirmative all-order completion and are retained, with no rating assigned to this domain refutation. The live supported-open/uncertain count changes by −1/+1; category sizes and stable IDs stay fixed.

## Integration and approval

The worktree is `/private/tmp/atlas-109-domain-fix`, branch `fix/109-uniform-domain`, based on `8de03b0`. PR #3 was checked through the GitHub connector: it is open against `chimingchang:main`, base `c239c9d`, from `yuriever:main` at `8de03b0`. The main branch and the #23/status-audit branches are not preparation targets.

After Owner approves this concrete revision, the preferred integration is one ordinary fast-forward of `yuriever:main` from `8de03b0` to the prepared descendant commit, with a replacement title and body for PR #3. This updates the existing PR and preserves its earlier sign-fix commit. No force push, rebase of another PR, or merge is needed. Before publishing, recheck the remote head; if it moved, integrate in an isolated worktree and obtain review for any changed diff. If PR #3 merged meanwhile, prepare a follow-up based on the new upstream head rather than blindly updating it.

No Atlas push or PR edit is authorized before this approval point. This boundary comes from Owner's explicit task instruction, not a skill or an automatic approval rejection. The separate research review directory is authorized for commit and push now. See [pr-update-draft.md](pr-update-draft.md), [validation.md](validation.md) and [README.md](README.md) for the concrete commit, diff and delivery state.

# Problem 109: domain obstruction and test-domain revision

Date: 2026-11-15. [Current dossier](../problems/109-qed-modified-scattering-adiabatic-limit.md) · [Main comparison table](../hep-th-open-problems-significance-2026-09-28.md#problem-109) · [Earlier sign review](109-qed-modified-scattering-adiabatic-limit-review-2026-11-15.md).

The first self-contained #109 revision has a scheme-independent domain obstruction at order e. A photon annihilation coefficient can take an allowed packet outside its specified test domain. This review confirms that calculation directly. The source has the same problem under its joint-support reading; the rewrite made that reading explicit. The current dossier selects a stronger test domain and requires its analytic realization as part of the proposition. Neither this negative result nor the repair settles all-order modified QED scattering.

## Source and version

* Original Atlas: [c239c9d, problem 109](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/problems/109-qed-modified-scattering-adiabatic-limit.md). Its definition table makes Section 5.4, equations (5.53)–(5.55), normative for the domain and Definition 5.9 normative for the intertwiners.
* First self-contained revision: [8de03b0, problem 109](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/problems/109-qed-modified-scattering-adiabatic-limit.md). The research input has identical mathematical content; its differences are link normalization.
* Research claim: [6faebdb, result](https://github.com/TheorySwampland/qed-infrared-scattering/blob/6faebdb79de7c5ea949fba33e2c9e79a4a816ed7/research/qed-modified-scattering-adiabatic-limit-2/output/result.md), [bump construction](https://github.com/TheorySwampland/qed-infrared-scattering/blob/6faebdb79de7c5ea949fba33e2c9e79a4a816ed7/research/qed-modified-scattering-adiabatic-limit-2/work/profile-domain-counterexample.md), and [closed-form check](https://github.com/TheorySwampland/qed-infrared-scattering/blob/6faebdb79de7c5ea949fba33e2c9e79a4a816ed7/research/qed-modified-scattering-adiabatic-limit-2/work/profile-domain-check.md). These are the ended run's unchanged records.
* Source: [Duch, 1906.00940v3, Section 5.4](https://arxiv.org/html/1906.00940v3#S5.SS4) and [Theorem 5.10](https://arxiv.org/html/1906.00940v3#S5.SS5). Exact line references below use the [archived TeX](https://github.com/TheorySwampland/qed-infrared-scattering/blob/6faebdb79de7c5ea949fba33e2c9e79a4a816ed7/research/qed-modified-scattering-adiabatic-limit-2/input/arxiv-1906.00940v3/source/ir_problem.tex).
* Rewrite provenance: [rewrite-notes.md](https://github.com/TheorySwampland/qed-infrared-scattering/blob/6faebdb79de7c5ea949fba33e2c9e79a4a816ed7/research/qed-modified-scattering-adiabatic-limit/work/statement-review/rewrite-notes.md) records that “supported away from” was read as vanishing on a neighbourhood.
* Review: Lacia checked the two constructions, the photon commutator, sector current, Gaussian transforms, angular coefficient, admissibility and finite-span issue directly, without spawning another agent. The angular-regularity observation below is from this review, not the research claim or the earlier sign review. This is an AI review outcome, not formal certification.

## Previous wording

The following relevant passages of `8de03b0` are preserved verbatim. They describe the superseded version. The full previous proposition remains available at the pinned link above. Its former assessment was:

@@OLD_STATUS@@

Its domain definition was:

@@OLD_DOMAIN@@

The intertwiner paragraph asserted:

@@OLD_ENDOMORPHISM@@

The profile clause was:

@@OLD_PROFILE@@

Its form-product interpretation was:

@@OLD_PRODUCT@@

## Source comparison and attribution

| Passage | Wording or assertion | Consequence |
| --- | --- | --- |
| TeX 1390 | Wave functions vanish when massive momenta are sufficiently close; more precisely, they are supported away from the following set | Suggests an intended massive separation, but does not quantify uniformity over massless momenta |
| TeX 1402, equation (5.55) | The set is \(\{(p_1,\ldots,p_n,k_1,\ldots,k_m):p_i=p_j\text{ for some }i\ne j\}\) | It is a joint-space set, not a massive-only neighbourhood |
| TeX 1399, commented out | `\supp h \cap (\Xi_n \times (\R\times S^2)^m) = \emptyset` | Supports the ordinary disjoint-support reading; the comment is not published normative text |
| TeX 1603, Theorem 5.10 | \(V_{\rm out/in}\in L(\mathcal D_2)\llbracket e\rrbracket\) | The endomorphism assertion is already in the source |
| Original Atlas `c239c9d` | Selects the source domain by reference | Inherits its ambiguity and the failure under the joint-support reading |
| Fable revision `8de03b0` | Vanishing on a neighbourhood of the joint set; every coefficient maps \(\mathcal D_2\) into itself | Makes the insufficient reading explicit and repeats the assertion |

An open neighbourhood in a noncompact product may narrow with photon energy. Disjoint closed support and diagonal do not imply positive separation. The source phrase about sufficiently close massive momenta also admits a stronger intended reading: one massive-only zero neighbourhood, independent of all photons and ghosts. That would exclude the example. It is not implied by the displayed joint-support condition, and no author clarification establishing that intention is asserted here.

The verdict is therefore a source domain ambiguity and endomorphism gap inherited by the rewrite under its explicit weak reading. It is not a research misreading of the authoritative input, nor a new kernel error created by Fable. The earlier sign correction changes only order-e² phases and is unrelated to this order-e obstruction.

## Reviewed calculation

Fix \(m=1\), \(p(x)=(\sqrt{1+|x|^2},x)\), \(p_0=(1,0)\), \(\varrho_0=0\) and \(\varrho_1=\delta_{p_0}\). Choose \(\chi\in C_c^\infty(\mathbb R^3)\), nonnegative and equal to one on the unit ball, and a nonnegative smooth step \(\beta\) equal to zero on \(( -\infty,1]\) and one on \([2,\infty)\). Use two distinct electron spins, one spatial photon polarization \(a_1^*\), and the packet

\[
F(x,y,r,\omega)=\chi(x)\chi(y)e^{-r^2}\beta(r|x-y|),
\qquad k=r(1,\omega).
\]

This is a smooth joint Schwartz function, extended by the same formula to real r. Every inverse separation factor from a derivative of the step is bounded by a power of r on its transition region, and the Gaussian absorbs it. The function vanishes on the open joint neighbourhood \(r|x-y|<1\). Fermionic antisymmetrization preserves the condition. Thus its Fock vector is in the previous domain.

For \(\eta_a(z)=(a/\pi)^2\exp[-a((z^0)^2+|\mathbf z|^2)]\), take \(\eta=\eta_{1/4}\), \(\eta'=\eta_{1/2}\). Their photon-shell Fourier difference is \(\Delta(r)=e^{-r^2}-e^{-2r^2}>0\). Both intertwiners have the same linear coefficient, with density \(d\rho-2\delta_{p_0}\). Project its action onto zero photons and the two-electron ordered spin component. Only annihilation contributes. The sector reference has zero spatial component, and \([a_\mu,a_1^*]=\delta_{\mu1}\delta_0\). Using \(d\mu_0=r\,dr\,d\Omega/[2(2\pi)^3]\) gives, for \(0<d<1\),

\[
u(d e_1,0)=-\frac{\operatorname{arsinh}d}{4\pi^2}
\int_0^\infty(e^{-2r^2}-e^{-3r^2})\beta(rd)\,dr\ne0.
\]

The angular integral is \(d\int_{S^2}d\Omega/(\sqrt{1+d^2}-d\omega_1)=4\pi\operatorname{arsinh}d\); the radial integral is strictly positive on \(r\geq2/d\). All integrals converge absolutely. Its tail is at most \((d/4)e^{-2/d^2}\), with corresponding derivative bounds. The output is smooth and flat at coincidence but nonzero arbitrarily close to it.

Every zero-photon spin component of a finite sum of old-domain generators vanishes on the intersection of finitely many massive neighbourhoods. The displayed component cannot do so. Its two-photon companion cannot cancel it. Thus both first intertwiner coefficients fail to map the old domain into itself. The transverse replacement \(a_1^*\mapsto\sum_j(\delta_{j1}-\omega_j\omega_1)a_j^*\) yields a BRST-closed version with the same nonzero radial factor and a strictly positive angular integral. The defect is not due to an unphysical photon polarization.

The earlier bump construction gives the same conclusion independently. Its disjoint massive bumps approach coincidence while their photon energies tend to infinity; their rapidly decreasing amplitudes control all derivatives, and the projected coefficients at their centres have one nonzero sign.

The direct conclusion is failure of the asserted endomorphism property. Since the forms were declared only on the old domain, their general profile pullback has no supplied domain justification. Some low-order forms admit natural larger domains; that observation does not supply an all-order extension prescription. This result does not exhibit an infinite adiabatic coefficient or a failure of profile covariance after a justified repair.

## Revision and analytic obligation

The current dossier requires a massive-only open \(U_M\supset\Delta_n^M\) such that \(F(P,r,\omega)=0\) for every \(P\in U_M\) and every massless variable. The neighbourhood may depend on the packet and need not have a fixed width at massive infinity. Creation, annihilation and density multiplication leave massive momenta fixed, so they preserve this zero set whenever their action has the required regularity. Finite spans preserve the condition by finite intersection. This excludes the exhibited packet and retains separated compact massive packets.

The revised Schwartz definition explicitly controls all angular derivatives as well. This is a further regularity specification: the old wording controlled real-variable seminorms uniformly in angles, which alone does not justify differentiating a photon annihilation integral in spectator angles. For example, a packet may place a rapidly decreasing amplitude on each disjoint high-energy photon shell and an increasingly narrow angular bump in a second photon. It is smooth locally in the full space and satisfies the old written real-variable bounds. Annihilating the first photon can sum those bumps into a function with unbounded angular derivatives. The amplitudes can be integrated against a fixed-sign intertwiner kernel using the allowed neutral signed measure \(\varrho_0=\delta_{(\sqrt2,0,0,1)}-\delta_{(1,0)}\), with no massive particles. Choosing each angular width smaller than the square of its integrated amplitude proves the derivative failure. Symmetrization has disjoint surviving radial support and cannot cancel it. Full angular Schwartz bounds exclude this possibility. The principal one-photon counterexample already has those stronger bounds.

The support repair is not a proof of every coefficient's Schwartz regularity. The new property (0) explicitly requires that the prescribed Fock coefficient formula exist and map the revised domain to itself. It is a conclusion of the proposition, independent of the scheme, not a conditional assumption. The scattering form law then uses those maps without an unspecified extension beyond the domain.

Photon kernels admit direct polynomial massive-momentum bounds from

\[
p^0-\vec p\cdot\omega\geq\frac{m^2}{p^0+|\vec p|},
\]

and the zero of \(\widetilde\eta'-\widetilde\eta\) removes their radial singularity. The finite Coulomb phase needs additional multiplier control. The source's Theorem 5.3(A), TeX 1250–1254, states a Schwartz multiplier property for two massive variables supported outside the diagonal. Its use for all parameter-dependent, many-particle packets and coefficient products must be justified. One sufficient route is polynomial growth of all derivatives with finite-order poles at coincidence; Taylor flatness of a Schwartz packet would absorb those poles. Neither pointwise finiteness nor preservation of a zero set establishes that estimate. This review does not claim to have proved that global estimate or the all-order scattering conjecture.

The phase signs, field conventions, scheme class and quantifier order, cutoff product, profile argument order and substantive scattering/BRST clauses are retained. Compact-photon calculations and the earlier sign refutation remain part of the historical record. The ended research run is not rewritten to make its counterexample disappear.

## Catalogue and assessment

The entry remains #109 in the main table, with precision A and a formulation pass for the specified revised version: every required property is explicit, including coefficient realization. This does not certify those properties. The source-supported broader scattering question remains open in the cited literature, but its status is not automatically inherited by the new exact domain formulation. Density supplies no extension theorem for forms without continuity. The exact-version assessment is therefore **Status uncertain**, with the analytic and source-equivalence tasks added to the maintenance queue.

The physics Tier 2 lower and mathematics Tier 2 upper assessments and their ranges are retained for affirmative all-order completion. They do not rate this formulation refutation. The main-table status totals change from 62 supported open and 26 uncertain to 61 supported open and 27 uncertain. The category totals remain 128 main targets, four active subproblems and eight pending claims, covering 140 stable IDs. The earlier dated sign record remains an unchanged record of that revision; this domain record supersedes its domain and current-status assessment.

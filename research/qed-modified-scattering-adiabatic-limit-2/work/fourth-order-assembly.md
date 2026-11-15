# Fourth-order limit on generic four-electron packets

The fourth-order modified scattering form has a switching-independent adiabatic limit between compact two-electron packets supported away from every same-side coincidence and every forward incoming–outgoing transfer, for every allowed Schwartz switching function. The result combines the microscopic hard complement, distinct-ray soft groups, mass-normalized same-ray groups, and sector conjugation. It concerns this particle channel and support class; it is not the full fourth-order statement on \(\mathcal D_2\), and it does not decide the all-order proposition.

This is the research team's synthesis of the linked derivations, **awaiting independent review**. No separate independent review has been performed.

## Precise scope

Let \(\Psi_{\rm in}\) and \(\Psi_{\rm out}\) have two electrons and no photons or ghosts, with finite spin sums and smooth compact massive wave functions. Write their momenta as \(p_1,p_2\) and \(p_3,p_4\). On the product support assume that all four velocities are distinct with a uniform separation. In particular, assume fixed positive margins for

\[
(p_1+p_2)^2-4m^2,\qquad
-(p_1-p_3)^2,\qquad -(p_1-p_4)^2,
\]

and for the other incoming–outgoing transfers obtained by exchanging the labels. The outgoing same-side pair is also separated. Such supports can be chosen around an ordinary nonforward elastic Møller configuration and are compatible with fermionic antisymmetrization. No exact conservation relation is imposed on a wave function; the full momentum delta is retained and tested.

Fix any allowed real Schwartz profile \(\eta\), any sector input from the proposition, and a real Schwartz \(g\) with \(g(0)=1\). Use a scheme satisfying A.1–A.10 and the known second-order vacuum and photon normalization conditions, together with zero on-shell electron mass correction in the revised Dirac convention. The latter is \(c_1=0\) in [the direct self-energy calculation](self-energy.md); the printed reference logarithmic matrix is not substituted for that revised calculation.

Under these assumptions,

\[
\lim_{\epsilon\downarrow0}
(\Psi_{\rm out}\mid[e^4]S^T_{\rm mod}(\eta,g_\epsilon)\Psi_{\rm in})
\tag{1}
\]

exists and is the same for every allowed switching function. Its value may depend on the profile, sector, and permitted finite normalization constants. The theorem asserts convergence, not an explicit closed formula for that value.

## Exhaustion of the coefficient

The modifiers preserve every massive momentum. A microscopic term that leaves an electron as a spectator therefore cannot meet these supports when the actual switching momenta are sufficiently small. First localize those momenta to a fixed neighborhood of zero. The exclusion is exact there; its complement is \(O(\epsilon^N)\) for every fixed \(N\) by tempered-distribution localization. This argument applies to arbitrary Schwartz switching, as detailed in [the self-energy tail extension](self-energy-tail.md).

For the sector-free product \(A_\epsilon=D_{o,\epsilon}S^T(g_\epsilon)D_{i,\epsilon}\), the surviving fourth-order terms are consequently:

* Microscopic fourth-order connected four-electron graphs.
* A microscopic third-order four-electron/one-photon tree contracted with a first-order modifier.
* A microscopic second-order hard Born graph multiplied by second-order pure modifier terms, including one first-order modifier on each side.
* A disconnected second-order vacuum bubble multiplying the modified second-order hard transition.

Terms with zero or one microscopic vertex leave an unchanged massive momentum and are excluded. Second-order processes other than the hard four-electron exchange likewise leave a spectator or cannot transfer hard momentum between both electrons. These exclusions are uniform with the soft modifier momenta retained: a single on-shell massive electron cannot absorb or emit a nonzero on-shell photon while conserving energy and momentum, and a small switching injection cannot bridge the fixed hard-transfer gap.

A connected four-electron graph with four QED vertices has two internal electron lines and two internal photon lines, hence one loop. Wick contraction classifies it as a box/crossed box, a vertex correction attached to a Born exchange, an external self-energy insertion, or a photon-polarization insertion in the exchanged photon. Normal ordering excludes one-vertex tadpoles. Local subgraph counterterms are the corresponding mass, field, photon, and vertex terms; a four-electron overall local counterterm is forbidden by the scaling degree. Each counterterm either belongs to its normalized self group or contributes a smooth local hard correction.

The only additional vacuum-disconnected term compatible with hard transfer is the fourth item above. The normalized second-order vacuum coefficient tends to zero by the established low-order result, and the compact nonforward Born coefficient is bounded and convergent. Their product therefore vanishes. Higher vacuum terms multiply the identity in this coefficient and cannot meet the external supports.

## Connected microscopic and modifier group

For a box, partition the loop integral into disjoint soft neighborhoods of its two photon tips and their complement. For a vertex correction use its one soft photon neighborhood. Keep the partition smooth in the compact external parameters. The external self-energy graph is treated as its full mass-normalized numerical self-energy symbol followed by its serial electron propagator; it is not assigned to the distinct-ray estimate.

| Group | Convergence mechanism | Derivation |
| --- | --- | --- |
| Primitive hard complement and local hard counterterm | Propagator intersections are transverse away from the removed tips and physical threshold; ultraviolet subtraction gives summable dyadic tails and smooth switching dependence | [Hard complement](fourth-order-hard.md) |
| Soft photon with two distinct external rays | Exact Dirac endpoint reduction and Gaussian matching include microscopic Feynman, mixed Wightman, Weyl, and Coulomb terms; their reference leaves a finite advanced cross phase | [Distinct-ray matching](fourth-order-pair.md) |
| Remainder of the distinct-ray replacement | Exact-minus-eikonal kernel gains one soft power, including all poles and \(|k|\sim\epsilon\); hard delta shift is controlled after massive testing | [One-soft estimate](one-soft-boundary.md), [switching tail](one-soft-tail.md) |
| Same-ray external self-energy and its mixed/Weyl terms | Mass normalization allows hard-factor freezing; the full causal threshold symbol matches a half-ray spectral model whose real and finite switching-dependent parts cancel exactly; uniform Schwartz estimates remove the insertion-tail restriction | [Self-ray group](self-energy.md), [switching tail](self-energy-tail.md) |

The distinct-ray proof uses formal labels on ray endpoints. Coefficients with two different labels and coefficients with one repeated label partition the soft photon contractions. Thus the pair and self groups do not count the same term twice. The two possible soft corners of a box are covered by the disjoint momentum partition, with the original graph weight retained. Direct and exchange Born pairings carry their original fermion signs throughout.

The Gaussian identity is applied to the unpartitioned reference currents first. Only afterward is the regular reference complement separated from the microscopic soft comparison. This preserves the advanced-support argument; a momentum-truncated propagator is not incorrectly treated as an advanced propagator.

Each group has a finite switching-independent limit. Their finite sum proves the sector-free version of (1).

## Sector conjugation

Write \(R_\epsilon=\exp(e r_\epsilon)\), where \(r_\epsilon\) is its specified linear photon generator, and restore

\[
S_{\rm mod}=R_\epsilon A_\epsilon R_\epsilon^{-1}.
\]

At order four,

\[
[e^4]S_{\rm mod}
=A_\epsilon^{[4]}+[r_\epsilon,A_\epsilon^{[3]}]
+\frac12[r_\epsilon,[r_\epsilon,A_\epsilon^{[2]}]]
+\frac16[r_\epsilon,[r_\epsilon,[r_\epsilon,A_\epsilon^{[1]}]]].
\tag{2}
\]

On the present support and after actual-injection localization, the final term and the non-Born components of the double commutator leave a massive spectator and vanish. The localized-away part tends to zero superpolynomially. The hard Born component commutes with \(r_\epsilon\): it has no active photon and preserves total charge, while the sector's massive dependence is only through that charge. Photon spectator terms in this component give the same commutation. The only sector correction left to control is the single commutator with the radiative third-order coefficient.

The [uniform radiative estimate](radiative-uniform.md) controls this term before taking any limit. After massive testing, the complete emitted or absorbed one-photon coefficient of \(A_\epsilon^{[3]}\) is bounded by a constant at small photon energy, uniformly in \(\epsilon\). Its microscopic and dressing eikonal denominators have the same boundary prescription and opposite coefficients; their paired numerator is a smooth first-order difference in \(k-q_{\rm soft}\). Thus the estimate includes the inner region and is stronger than separate \(C/(r+\epsilon)\) bounds on the uncancelled terms.

The sector coefficient is bounded by \(C/(r+\epsilon)\), uniformly over its compact velocity support and with a factor given by the measure's finite total variation. The photon shell measure therefore gives the integrable majorant

\[
C\frac{r}{r+\epsilon}\,dr\,d\omega.
\tag{3}
\]

The inner region \(r\lesssim\epsilon\) contributes \(O(\epsilon)\); fixed nonzero momenta have the usual switching-independent limit, and the profile controls the remaining photon tail. Dominated convergence proves the sector correction has a finite switching-independent limit. This completes (1) for every allowed compact signed sector input.

## Boundary of the result

The support assumptions are materially stronger than \(\mathcal D_2\). They exclude cross-channel equal velocities and forward transfer, not merely same-side coincidence. The proof treats two-electron external states with no photons or ghosts, and only a single perturbative order. The [uniform self-ray tail estimate](self-energy-tail.md) removes the earlier compact-Fourier switching restriction without changing these external-state restrictions.

No full fourth-order profile covariance or BRST identity follows solely from (1). Those identities involve other particle contents when their intertwiners or charges act on the test vectors. The broader estimates in the unit give routes toward some of those terms, but are not silently included in this theorem.

The subsequent [channel covariance calculation](profile-fourth-order-channel.md) and its [Schwartz-tail extension](profile-fourth-order-tail.md) prove the actual fourth-order profile identity on this same generic external channel, for arbitrary allowed profiles and switching. That conclusion uses additional radiative and relative-mode estimates, not existence alone.

The next extension should address either the remaining forward/external-momentum regions at order four, or the actual QED realization of the [two-soft forest kernel](two-soft-forest.md). At all orders a single scheme, all soft regions, profile boundary layers, and the dressed BRST-current estimate still require a unified argument.

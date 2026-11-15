# Many exchange branches and an internal hard cut

The common-scale power count for any number of interparticle photon colors is marginal for every microscopic/Weyl/Coulomb placement. The first genuinely new nested case beyond two colors is a softer photon attached to a hard cluster with an internal on-shell state. A physical two-electron cut of a hard box does not itself generate an additional leading soft endpoint: the full same-prescription Feynman product remains a smooth distribution family when the soft insertion is removed.

This note proves that internal-cut statement and the hard two-photon Compton example, and isolates the analytic hypothesis needed for arbitrary larger hard clusters. It does not claim an all-order forward theorem. All photons considered here connect the two different physical electron lines; same-line self photons and charged loops are excluded.

## Count every endpoint placement

Give \(N\) interparticle photons distinct colors. Each color has exactly one endpoint on each physical charged line. An endpoint may be microscopic or an incoming/outgoing asymptotic endpoint. A quadratic Coulomb placement supplies the same pair of asymptotic ray denominators with the prescribed symmetric photon kernel.

On line \(a\), let \(m_a\) be its number of microscopic endpoints. The other \(N-m_a\) endpoints are asymptotic. The exact line factors have the following count.

| Microscopic endpoint count | Charged factors | Asymptotic factors | Total soft degree cost |
| --- | --- | --- | --- |
| \(m_a=0\) | Identity massive transition | \(N\) ray denominators | \(N\) |
| \(m_a\geq1\) | \(m_a-1\) electron propagators and one final mass-shell delta | \(N-m_a\) ray denominators | \(N\) |

The final delta is retained at its actual shifted momentum, and appears only if that line has a microscopic endpoint. It is not added to the identity transition in the first row. Each photon contributes degree \(+2\), whether its distribution is Feynman, Wightman, or symmetric Coulomb. Thus the common-scale degree of every complete \(N\)-color placement is
\[
2N-N-N=0.
\tag{1}
\]
This is an exact graph count. It does not prove that each raw product has a uniform normalized seminorm at every scale boundary.

Suppose \(m\) colors are softer than a hard cluster. A microscopic soft endpoint placed outside the entire hard charged word may supply an additional inverse soft electron denominator. An asymptotic endpoint always supplies its individual ray denominator. A soft endpoint inserted inside a hard word does not supply an inverse soft power if the corresponding hard current-insertion distribution is uniformly smooth in the insertion momentum. Under that stated analytic condition, if \(i\) soft microscopic endpoints are internal to the retained hard cluster, the soft quotient has degree
\[
d_{\rm soft}\geq i.
\tag{2}
\]
The marginal case therefore has every microscopic soft endpoint on an external end of the actual hard transition. Its endpoint momenta are the actual incoming and outgoing hard momenta, not a frozen incoming pair.

A numerical cancellation of a hard partial momentum sum does not by itself create an empty hard prefix. Interparticle colors have distinct independent momenta and each occurs only once on a given charged line. Such a cancellation is an internal hard on-shell surface, which must be handled as a distribution in the hard variables. This differs from the identically empty photon prefix produced when a same-line self photon closes.

## The hard mixed cluster is not generally empty

With two hard colors, both may have microscopic endpoints on line 1 and asymptotic endpoints on line 2. Their incoming/outgoing Wightman orientations permit
\[
p+k=p'+k',\qquad k^2=k'^2=0.
\tag{3}
\]
This is ordinary Compton support. The argument that a single nonzero real photon cannot connect two equal-mass on-shell states does not remove this two-color cluster.

For hard photon energies in compact annuli, its two electron denominators are nonzero: an intermediate momentum differs from an on-shell external electron by a nonzero real photon. The actual final-shell constraint is a nondegenerate radial coarea because \(1-\mathbf v_{p'}\cdot\mathbf n'\) stays positive. Thus this hard cluster, with its independent switching injections retained, is a smooth distribution family in additional softer momenta. It need not vanish.

A softer photon inserted between the two microscopic Compton vertices therefore has no new inverse-soft pole. A softer endpoint outside them has the ordinary incoming or outgoing endpoint pole. Its outgoing reference momentum is \(p'\) from (3). The modifier density at the other line stays on its actual side of this hard recoil kernel.

This covers the first hard mixed example at \(N=3\). It also explains why a proof for arbitrary \(N\) must retain complete hard multi-photon kernels rather than discard every hard MA color separately.

## An internal two-electron cut at \(N=3\)

Now take the two hard colors to form a microscopic box, and insert a third, softer photon \(\ell=\lambda L\) between internal electron segments. Let
\[
P=p_1+p_2,\qquad P^2\geq4m^2+\delta,
\tag{4}
\]
on the compact incoming support. Same-side massive separation supplies such a positive \(\delta\). The hard loop variable \(r\) has electron denominators
\[
D_1(r)=r^2-m^2+i0,\qquad
D_2(r)=(P-r)^2-m^2+i0.
\tag{5}
\]
The two-electron physical cut is the common positive-energy shell in (5). Hard photon transfers are kept away from zero.

An internal insertion on both lines gives the pairs
\[
\frac1{D_1(r)D_1(r+\ell)},\qquad
\frac1{D_2(r)D_2(r+\ell)}.
\tag{6}
\]
In the second expression \(D_2(r+\ell)=(P-r-\ell)^2-m^2+i0\). The two members of each pair have the same prescription. Feynman parameterization gives
\[
\begin{aligned}
E_1&=(r+(1-a)\ell)^2-m^2+a(1-a)\ell^2,\\
E_2&=(P-r-(1-b)\ell)^2-m^2+b(1-b)\ell^2,
\end{aligned}
\qquad a,b\in[0,1],
\tag{7}
\]
and replaces (6) by \((E_1+i0)^{-2}(E_2+i0)^{-2}\), integrated over \(a,b\).

Put \(r'=r+(1-a)\ell\). Then these are ordinary shell functions with
\[
P_{\rm eff}=P+(b-a)\ell,\quad
m_a^2=m^2-a(1-a)\ell^2,\quad
m_b^2=m^2-b(1-b)\ell^2.
\tag{8}
\]
Condition (4) keeps the entire parameter square away from its effective two-particle threshold for small \(\lambda\).

At \(\ell=0\), the two normals are \(2r\) and \(2(r-P)\). Dependence on their common shell would imply \(r=P/2\) and \(P^2=4m^2\), contrary to (4). In the rest frame \(P=(M,\mathbf0)\), the cut is
\[
r^0=M/2,\qquad |\mathbf r|=\kappa=\sqrt{M^2/4-m^2},
\]
and its coarea Jacobian is explicitly
\[
\left|\det\frac{\partial(D_1,D_2)}
{\partial(r^0,|\mathbf r|)}\right|=4M\kappa>c.
\tag{9}
\]
A finite atlas therefore uses \((E_1,E_2,z_1,z_2)\) as hard-loop coordinates, uniformly for \(a,b\) and small softer momenta. The singular factor becomes the fixed tensor
\[
(u_1+i0)^{-2}\otimes(u_2+i0)^{-2}
\tag{10}
\]
with a smoothly varying test and Jacobian. The parameter integral preserves the resulting finite-seminorm bounds.

On this cut a hard photon connects two equal-mass future momenta; its transfer is spacelike, and the exclusion of zero transfer makes its propagator smooth nearby. Independent switching injections perturb (7)–(9) smoothly and remain independent. The hard total momentum delta is tested using external packet coordinates rather than used to correlate internal switching slots.

Consequently the internal hard insertion has no inverse power of \(\lambda\). A soft annulus contributes
\[
d^4\ell\,D_F(\ell)\sim\lambda^2.
\]
The internal–internal insertion therefore has degree at least two. If only one endpoint is internal and the other is an external ray endpoint, that endpoint costs \(\lambda^{-1}\), leaving degree at least one. The latter ray pole is controlled in coordinates independent of the hard coarea chart.

This result preserves the physical two-electron cut. It does not remove it from the dispersive kernel.

## Why a separately extracted cut fails

The same statement is false for a cut term selected before the causal grouping. For example,
\[
\delta(D_1(r))\,
[D_1(r+\ell)+i0]^{-1}
\tag{11}
\]
can scale as \(\lambda^{-1}\) after \(\ell=\lambda L\). Such a term singles out one component of the full product in (6). Its apparent internal soft endpoint is canceled or reorganized by the remaining components of that same-prescription boundary value.

Thus soft projection should retain the complete hard causal kernel and its physical cut. A scheme that first expands into separate cut pieces would need an additional recombination identity across those pieces. No Gaussian modifier for the intermediate velocities is justified by (11) alone.

At the two-particle threshold \(P^2=4m^2\), (9) degenerates. The present lemma does not cover that boundary. It is excluded for the two-electron cut under consideration by the stipulated compact same-side separation.

## Endpoint projection and reference

Under a valid hard insertion estimate, only the marginal placements in (2) remain at the softer face. Their complete microscopic attachment sum gives the incoming and outgoing eikonal currents of the actual hard transition. Its mixed, pure Weyl and Coulomb placements supply the prescribed full one-color reference. Denote this operation by \(\mathfrak\Gamma_e\); it is an unintegrated Schur multiplication at the actual pair \((p',p)\), as in [forward-box.md](forward-box.md).

For one softer color the required face identity is
\[
\operatorname{Face}_e M_E
=\mathfrak\Gamma_e M_{E\setminus\{e\}},
\tag{12}
\]
with all original switching slots and endpoint labels retained. Internal insertions covered by (2) vanish on this face. Equation (12) is not the assertion that a hard kernel is pointwise smooth across its physical cut: the \(N=3\) example proves the needed statement in distribution topology.

The Gaussian reference colors commute as numerical endpoint multipliers only after the endpoints have been evaluated on their actual sides. The complete \(N\)-color Gaussian coefficient is the product of its one-color quadratic references. Distinguishable colors carry no additional \(1/N!\); that factor enters when physical identical photons are identified.

An inclusion–exclusion reconstruction can then be written with independently labeled reference colors,
\[
F_E=\sum_{A\subset E}(-1)^{|A|}
\mathfrak\Gamma_A M_{E\setminus A}.
\tag{13}
\]
This is a conditional forest design here. A proof must establish the compatible face identities for all hard clusters before using (13) as an all-order convergence theorem. It must also retain the contact terms supplied by the empty hard kernel.

## Exact remaining analytic requirement

For general hard multi-exchange clusters, the missing statement is a uniform finite-order distribution estimate for all current insertions and their independent softer/source momenta. Schematically, for hard scale \(R\),
\[
\sup_{|u|\leq cR}
|\langle\partial_u^\alpha H_{\rm hard}(u),f\rangle|
\leq C_\alpha R^{-|\alpha|}
\mathfrak p_\alpha(f),
\tag{14}
\]
after the hard scale degree is extracted, with a uniform version at every harder-scale hierarchy. The tests include the independent hard loop variables, massive packet variables, and source slots needed to retain the physical cuts. Products with the remaining soft endpoint poles and final shell deltas must be controlled in the same atlas. Merely knowing that the unrestricted hard amplitude is tempered does not imply (14).

The explicit results above supply (14) near the first physical two-electron box cut and for the first hard mixed Compton cluster. They do not yet supply it for an arbitrary intersection of several hard charged cuts, hard real-photon shells, and external on-shell constraints. Higher charged intermediate thresholds, overlapping hard subclusters, and changes in the independent hard shell coordinates require an actual causal/forest construction. They are not covered just by the distinct-ray no-pinch theorem for a smooth attachment.

If (14), the complete-branch product bound, and the polarized compatibility of (12) hold at every hierarchy, the marginal count (1) and repeated Hadamard division give the expected smallest-scale estimate
\[
\|F_{E,\boldsymbol\rho,\epsilon}\|
\leq C\rho_{\min}
\left(1+|\log\rho_{\max}|+
\sum_j\left|\log\frac{\rho_j}{\rho_{j+1}}\right|\right)^P.
\tag{15}
\]
That implication is the familiar scale summation; establishing its hard-cluster premises is the new work at arbitrary \(N\).

The first internal two-electron cut is therefore not a counterexample or a new leading soft factor. It identifies the correct topology: keep the full causal hard kernel, and prove its softer-current insertion bounds as distributions before applying the endpoint forest.

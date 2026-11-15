# BRST bound with disjoint charged blocks

Date: 2026-11-15. Status: restricted extensions of [the distinct-ray power bound](brst-ray-power.md), using the independently switched charged estimates in [normalization-scheme.md](normalization-scheme.md) and their compatible scheme construction in [joint-normalization.md](joint-normalization.md). The results concern actual switched block products on smooth compact hard kernels. They do not replace a self block by an on-shell constant before testing its adjacent propagator.

Three classes are treated: externalmost self chains with the full ghost packet; an initial block zone with all incident photon momenta of order \(\epsilon\), including a current insertion inside a block; and a subthreshold ghost preceding some self blocks. The above-threshold mixed-scale current problem remains open. These new derivations await independent review.

## Analytical input and common scope

At fixed perturbative order, the normalized two-open-fermion kernels obey, on a compact on-shell base-momentum set,

\[
U_{p,0}(\epsilon A)=O_{\mathcal D'}(\epsilon^{1-\kappa}),
\qquad
U_{p,s}(\epsilon A)=O_{\mathcal D'}(\epsilon^{1-s-\kappa})\quad(s\geq1),
\tag{1}
\]

where \(s\) counts removed photon fields and \(\kappa>0\) may be chosen arbitrarily small at that fixed order. The estimates hold with finite seminorms in all independent relative switching injections \(A\), uniformly with any fixed finite number of tangential base-momentum derivatives. Choosing a smaller exponent loss is an estimate in the same normalized scheme, not a new counterterm adjustment.

For a base momentum \(P\) in a compact positive-timelike region below the electron mass shell, the no-photon kernel also obeys

\[
|\langle U_{P,0}(\epsilon\cdot),\phi\rangle|
\leq C|P^2-m^2|^{1-\kappa}\left|\int\phi\right|
+C\epsilon^{1-\kappa}P_M(\phi).
\tag{2}
\]

The exponent in the first term can be chosen separately if necessary; taking a common slightly larger loss \(\kappa\) is harmless. No corresponding uniform assertion above the mass shell is used.

The hard factor is smooth with compact momentum support. Numerical charged blocks are disjoint, have independent relative and total injections, and are joined by simple serial electron propagators. Overlapping blocks and a singular factor sharing their injection variables are excluded. Outside the initial block zone the soft graph is the class of the distinct-ray power note, with \(N\) paired soft photons. Normalized endpoint switching tests have fixed compact Fourier support. All transformations below preserve their smooth correlated-test character; factorization of the switching test is never assumed.

## Externalmost self chain

Order the self blocks on a ray from the external on-shell state toward the hard kernel. Suppose every block occurs before every ordinary soft-photon or ghost endpoint on that ray. For block \(j\), let \(A_j\) be its relative injections, \(B_j\) its total injection, and set

\[
C_j=B_1+\cdots+B_j,\qquad C_0=0.
\]

The exact triangular changes are

\[
A'_{j,1}=A_{j,1}+C_{j-1},\qquad
A'_{j,l}=A_{j,l}\ (l>1),
\tag{3}
\]

followed by

\[
Q'_1=Q_1+C_R,\qquad Q'_i=Q_i\ (i>1)
\tag{4}
\]

for the first and subsequent soft endpoints after the \(R\) blocks on that ray. The inverse is

\[
B_j=C_j-C_{j-1},\qquad
A_{j,1}=A'_{j,1}-C_{j-1},\qquad Q_1=Q'_1-C_R.
\]

These are fixed triangular linear maps with unit absolute Jacobian. They retain all injection coordinates, including the total injection of each block.

The \(j\)-th numerical kernel is now exactly \(U_{j,p,0}(\epsilon A'_j)\), with the original on-shell base \(p\). Its adjacent serial propagator is

\[
\epsilon^{-1}V_{j,\epsilon}(C_j)
=\frac{i(\slashed p+\epsilon\slashed C_j+m)}
{(p+\epsilon C_j)^2-m^2+i0}.
\]

Each \(V_{j,\epsilon}\) is a uniformly bounded distribution family on compact total-injection support, by rectifying its energy coordinate. Every subsequent ray prefix satisfies

\[
\epsilon C_R+\sum_{l\leq i}(\sigma_l k_l+\epsilon Q_l)
=\sum_{l\leq i}(\sigma_l k_l+\epsilon Q'_l).
\tag{5}
\]

Therefore both its exact denominator and its numerator are independent of all \(C_j\). After finite spinor matrix contractions are expanded, the singular factors have the tensor structure

\[
\left(\bigotimes_jU_{j,p,0}(\epsilon A'_j)\right)
\otimes\left(\bigotimes_j\epsilon^{-1}V_{j,\epsilon}(C_j)\right)
\otimes G_{\epsilon,\mathrm{cell}}(Q',K).
\tag{6}
\]

The transformed switching and hard factors supply a joint correlated smooth test for (6). Applying these distributions successively is legitimate; there is no product of unrelated singular distributions in one injection variable.

Let \(\kappa_*\) be the sum of the chosen losses of all blocks on all rays. The ghost-cell bound from the distinct-ray note is \(C\sigma_c\). Equations (1) and (6) multiply it by \(\epsilon^{-\kappa_*}\). Hence

\[
|\mathcal E_\epsilon|
\leq C\epsilon^{-\kappa_*}(1+|\log\epsilon|)^N,
\]

and the actual derivative-switching contribution obeys

\[
\boxed{
|\mathfrak D_\epsilon|
\leq C\epsilon^{1-\kappa_*}(1+|\log\epsilon|)^N
\longrightarrow0\quad\text{if }\kappa_*<1.
}
\tag{7}
\]

This includes ghost momenta \(|k|\gg\epsilon\) and all relative scales of the later soft graph. Because every self block is externalmost, no block receives \(p+k\), and no translation by \(k/\epsilon\) enters its normalized test. The restriction on block placement is the reason the argument works for the full ghost packet.

## Initial block zone at the switching scale

The tensor argument permits more than zero-photon self blocks. On each external ray choose an initial zone of disjoint charged blocks. Let block \(j\) have \(s_j\) removed photon fields. Every photon attached to a removed field in this zone is required to have momentum \(k_e=\epsilon K_e\) with \(K_e\) in a fixed compact set. Such photons can join two blocks, including blocks on the same ray, or can be uncontracted external half-edges. The marked ghost may be one of these external half-edges, including a ghost attached to a current vertex inside a block.

All larger-scale soft endpoints remain after this zone on their respective rays. Denote the number of photon edges internal to the zone by \(N_0\), and its number of external massless half-edges by \(M\). Then

\[
\sum_j s_j=2N_0+M.
\tag{8}
\]

At each vertex augment the normalized switching injection by the signed sum of its photon phases,

\[
\widehat Q_v=Q_v+\sum_{e\text{ at }v}\sigma_{ve}K_e.
\tag{9}
\]

For fixed photon variables this is an affine translation of every independent vertex injection. Pass to the relative injections and total injection of each block using the \(\widehat Q_v\), then use cumulative block totals and the first-subsequent-endpoint shift (3)–(5). All these changes remain invertible when the photon variables are retained. Their Jacobians are one and their coefficients are bounded independently of \(\epsilon\), because every \(K_e\) here is bounded.

The numerical factors are now \(U_{p,s_j}(\epsilon A'_j)\), each independent of the serial totals and the \(K_e\). The serial propagators depend only on independent cumulative totals. Photon Feynman, Wightman, or principal-value factors are fixed distributions in their own \(K_e\) variables. External half-edge packets are integrated on their own blown-up null cones. All correlations have moved into the smooth joint test.

This gives a direct tensor-product construction even through inner photon origins. It does not need a distinct-velocity condition for a photon joining two blocks within this switching-scale zone. Disjointness of the numerical blocks and retention of all injection variables are essential.

A charged block together with one serial propagator contributes

\[
\epsilon^{1-s_j-\kappa_j}\epsilon^{-1}
=\epsilon^{-s_j-\kappa_j}.
\]

Each internal zone photon contributes \(\epsilon^2\), and each external massless half-edge contributes \(\epsilon^2\). By (8), the complete zone therefore has the power

\[
\epsilon^{-\sum_j s_j-\kappa_*}
\epsilon^{2N_0}\epsilon^{2M}
=\epsilon^{M-\kappa_*}.
\tag{10}
\]

The remaining distinct-ray graph contributes at most \((1+|\log\epsilon|)^N\). If the marked ghost lies in the zone, \(M\geq1\), so

\[
\boxed{
|\mathcal E_{\epsilon,\mathrm{zone}}|
\leq C\epsilon^{M-\kappa_*}(1+|\log\epsilon|)^N,
\qquad
|\mathfrak D_{\epsilon,\mathrm{zone}}|
\leq C\epsilon^{1+M-\kappa_*}(1+|\log\epsilon|)^N.
}
\tag{11}
\]

If the marked ghost is in the subsequent ray graph, the zone need not contain an external half-edge. Combining its factor with the tested ghost estimate gives instead \(\epsilon^{1+M-\kappa_*}(1+|\log\epsilon|)^N\) for the actual BRST remainder. At fixed order the losses can be chosen below the positive power in either case.

For a single current block, the map (9) is particularly transparent. If its removed-photon vertex is \(j\), the ghost phase shifts \(Q_j\) by \(\sigma K\). With \(n\) block vertices, choose

\[
A'_i=Q_i+\sigma K\delta_{ij}\quad(i<n),\qquad
B'=\sum_{i=1}^{n}Q_i+\sigma K.
\tag{12}
\]

If \(j=n\), only the total is shifted. The current kernel is \(U_{p,1}(\epsilon A')=O(\epsilon^{-\kappa})\), independent of \(B'\). This is a use of the \(s=1\) estimate, not an inference from the \(s=0\) self estimate. Its adjacent serial pole costs \(\epsilon^{-1}\), and the ghost measure supplies \(\epsilon^2\). A current insertion inside a block is therefore covered at \(|k|=O(\epsilon)\). Formula (12) does not control \(|k|/\epsilon\to\infty\).

## One fixed null half-edge

The next extension keeps a ghost momentum fixed while testing the other variables. This avoids differentiating a self kernel in its normal-to-mass-shell parameter.

The many-ray no-pinch argument extends to one fixed nonzero null half-edge. Its event construction and the virtual-edge stationarity equations remain unchanged. The difference is that no stationarity equation is imposed in the fixed ghost momentum. A cluster energy balance can now have one additional summand \(\pm p_a\cdot k\), only at the event carrying the ghost endpoint.

Consider a non-origin event component in the future timelike cone. At its earliest event, every incident virtual null momentum directed away from the event is future directed. Unless that event carries the fixed ghost endpoint, the positive rest-frame energy sum contradicts the active-prefix balance. At its latest event, every such momentum is past directed, giving the analogous negative-sum contradiction unless this event also carries the ghost endpoint.

There is only one fixed half-edge. Thus both extrema would have to be the same event. Then the component has no nonzero null edge, and its remaining balance would require \(p_a\cdot k=0\), impossible for timelike \(p_a\) and nonzero null \(k\). Components in the past cone have the same argument with the extremal order reversed. Components without the marked half-edge are already excluded by the original theorem. Other fully tested external half-edges have zero events and do not change this reasoning.

This proves the required nonvanishing cone condition in the virtual and switching variables with the ghost momentum as a parameter. At a scale boundary, the argument applies in the class containing the ghost; other classes either omit prefixes beyond a harder ghost or reduce to the original graph. Compactness gives uniform normalized distribution bounds over the closed ratio cube and the compact ghost angular support. Small exact recoil is covered by the same stability argument. Inner-scale ghost variables are already controlled by independent switching injections.

The restriction to one fixed external half-edge matters. With two untested external null momenta, separate earliest and latest events could receive the two external contributions, and this proof would no longer exclude a non-origin component.

## Subthreshold ghost before a self block

Return to zero-photon self blocks, but allow the marked elementary ghost vertex to occur before or between those blocks in the initial ray zone. No ordinary soft-photon endpoint occurs before the end of that zone. On the affected ray assume that the hard side of the ghost vertex carries

\[
P_k=p-k,
\]

and restrict the compact soft ghost support so that \(P_k\) stays future timelike. For small \(k\neq0\),

\[
0<P_k^2<m^2,\qquad m^2-P_k^2=2p\cdot k\asymp r,
\quad k=r(1,\omega).
\tag{13}
\]

This is the subthreshold sign of momentum flow. The opposite sign \(p+k\) is not covered by the same argument.

Split into \(r\lesssim\epsilon\) and \(r\gtrsim\epsilon\), with smooth overlapping cutoffs. The first region is contained in the initial-zone theorem: its one ghost half-edge supplies (11).

In the outer region choose the overlap constant so that the serial propagators after the ghost are uniformly gapped on normalized compact switching support. Their denominators obey

\[
|(P_k+\epsilon C)^2-m^2|\geq c r,
\]

and they cost at most \(r^{-1}\). Their derivatives in \(C\) have no worse extracted scale because each derivative brings \(\epsilon/r\), which is bounded there.

Let \(\kappa_-\) be the total loss of self blocks before the ghost and \(\kappa_+\) the loss of those after it. The preceding blocks are handled by (3) with base \(p\), contributing \(\epsilon^{-\kappa_-}\). For every later block absorb only preceding switching totals into its relative variables and keep the base \(P_k\). Equation (2) and \(r\geq c\epsilon\) give

\[
U_{P_k,0}(\epsilon\cdot)=O_{\mathcal D'}(r^{1-\kappa_j}),
\]

so one later block with its gapped serial propagator costs at most \(r^{-\kappa_j}\). No translation by \(k/\epsilon\) is made.

The first subsequent ordinary soft endpoint again absorbs the final switching total. The remaining soft graph still sees the fixed ghost momentum in its cumulative prefixes, but its normalized product is controlled by the one-fixed-half-edge lemma. Test that graph first, holding \(k\) as a parameter. Its output is a smooth test in the independent block relative and total variables, with uniformly bounded seminorms. Apply the block estimates next, and only then integrate the ghost packet. This order does not require normal derivatives of \(U_{P_k,0}\) with respect to \(P_k^2\).

The ghost-cell and endpoint count now yields

\[
|\mathcal E_{\epsilon,\mathrm{cell}}|
\leq C\epsilon^{-\kappa_-}r^{1-\kappa_+}.
\tag{14}
\]

The factor \(r\) includes the ghost measure and its elementary ray propagator. Virtual and ghost scales may have arbitrary relative order; ghost dominance over all virtual momenta is not assumed. Summing the ghost bins is finite if \(\kappa_+<1\), and the other soft scales give the usual logarithms. Combining the outer and inner ghost regions proves

\[
\boxed{
|\mathfrak D_\epsilon|
\leq C\left(
\epsilon^{1-\kappa_-}
+\epsilon^{2-\kappa_--\kappa_+}
\right)(1+|\log\epsilon|)^N
\longrightarrow0
}
\tag{15}
\]

whenever \(\kappa_-<1\), \(\kappa_+<1\), and \(\kappa_-+\kappa_+<2\). Choosing the total loss below one is a convenient sufficient choice. Blocks on other rays are included in \(\kappa_-\), since their bases remain on shell.

This treats a genuine mixed hierarchy: \(r/\epsilon\) may tend to infinity, the ghost can be smaller or larger than the exchanged virtual scales, and later self blocks are evaluated at a variable subthreshold base. The full-matrix source estimate (2), rather than mere pointwise mass normalization, is what makes the estimate possible.

## Remaining marked-block problem

Two cases remain distinct from the proved classes.

* If an elementary ghost precedes a self block with effective base \(p+k\), the base is above the mass shell. The source estimate (2) does not cover that parameter region. Rebasing to \(p\) translates a relative variable by \(k/\epsilon\), so the fixed compact normalized test estimate is lost when \(r\gg\epsilon\). No inference to an \(r^{1-\kappa}\) bound is made here.
* If a hard relative ghost momentum enters a current vertex inside a general numerical block, the \(s=1\) bound is a simultaneous small-injection estimate. At \(r\gg\epsilon\), (12) produces a mixed-scale test concentrated near a nonzero relative current momentum. A separate anisotropic current-kernel or threshold estimate is needed, even if one can control an adjacent zero-photon self block.

Self blocks genuinely interwoven with ordinary soft-photon endpoints have the same issue: their incoming off-shellness contains independent virtual momentum combinations. Those combinations cannot be absorbed by a bounded switching-variable transformation when their scales exceed \(\epsilon\). Overlapping numerical blocks, singular hard kernels sharing the injection variables, and arbitrary switching tails also remain outside the combined ray estimate.

The sector endpoint cancellation in [brst.md](brst.md) is unchanged and remains essential: every estimate above applies to the derivative-current bracket carrying the explicit \(\epsilon\). The new bounds enlarge the controlled BRST family but do not prove the full all-order clause or the finite self/Weyl matching required for scattering convergence.

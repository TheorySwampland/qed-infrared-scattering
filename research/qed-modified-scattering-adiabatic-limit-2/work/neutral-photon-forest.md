# Neutral photon kernel and soft forest

Ward identities and the causal infrared induction give stronger joint-zero bounds for connected pure-photon numerical kernels than the generic weak-adiabatic estimate. In particular, the two- and four-current kernels have a degree-four polynomial jet and a remainder of infrared index six. This is an independently switched statement, before restricting any external momentum to the photon shell. It also yields a direct bound on the finite-cutoff region where all active photon energies are comparable with the switching scale.

For regular hard blocks, the same Ward identities give one scale power at every soft photon port, componentwise for all four polarizations. Consequently closed neutral insertions are strictly subleading when attached to massive eikonal rays. A separate collinear analysis is required to turn these results into a full pure-photon scattering theorem. The derivations below await independent review.

## Connected numerical kernel

Let \(t_h^{[n]}\) be the connected vacuum numerical distribution with \(h\) current arguments and \(n-h\) neutral interaction arguments:

\[
\bigl(\Omega\mid
T(J^{\mu_1}(x_1),\ldots,J^{\mu_h}(x_h),
\mathcal L(x_{h+1}),\ldots,\mathcal L(x_n))
\Omega\bigr)_{\rm conn}.
\tag{1}
\]

Its overall translation delta is removed in momentum space. Thus all infrared indices below refer to its \(4(n-1)\) independent Fourier arguments, as in the definition of the underlined IR-index in the [pinned weak-adiabatic source](../input/arxiv-1801.10147v2/source/weak_adiabatic.tex), label `def:IR1`.

Use a single scheme satisfying the Ward and discrete-symmetry axioms and the vacuum/two-photon central conditions used in [joint-normalization.md](joint-normalization.md). Specifically, the vacuum jet through degree four and the two-photon jet through degree two vanish at joint zero. No additional high-degree UV normalization is imposed here. Odd \(h\) vanishes by charge conjugation.

For every fixed order and every \(\kappa>0\), the derived connected-kernel indices are

\[
d(0)=6,\qquad d(2)=4,\qquad d(h)=h
\quad\text{for even }h\geq4,
\]

\[
t_h^{[n]}(q)=O^{\rm dist}(|q|^{d(h)-\kappa}).
\tag{2}
\]

There are more precise local expansions,

\[
\begin{aligned}
t_0^{[n]}(q)&=P_6^{[n]}(q)+O^{\rm dist}(|q|^{8-\kappa}),\\
t_2^{[n]}(q)&=P_4^{[n]}(q)+O^{\rm dist}(|q|^{6-\kappa}),\\
t_4^{[n]}(q)&=P_4^{[n]}(q)+O^{\rm dist}(|q|^{6-\kappa}),
\end{aligned}
\tag{3}
\]

where \(P_j\) is homogeneous of degree \(j\), with the corresponding tensor indices. These are momentum-space Taylor jets. They are not new local counterterms of degree \(j\), and no violation of the ultraviolet extension-degree bound is involved.

## Cut induction

The connected-photon induction is the same causal construction used in the joint-normalization note, with a stronger index. Its analytic ingredients are the mass-gap support statement, the massless product estimate `lem:IR_index_product_general`, and the splitting theorem `thm:split` in the pinned weak-adiabatic source.

A cut containing a massive cross contraction vanishes in a neighborhood of joint zero external arguments. All cross-contracted particles in a vacuum product carry positive energy in one cut direction; their total cannot approach zero if one is massive. This statement concerns the present neutral vacuum kernels, with no on-shell charged base momentum. It does not assert a gap at the charged electron shell.

The remaining cut is made entirely of photons. Resolve its two lower-order sides into \(c\geq2\) connected neutral components joined by \(r\geq c-1\) cut photons. Let \(h_a\) be the number of current ports of component \(a\), counting its cut endpoints. Then

\[
\sum_{a=1}^c h_a=h+2r.
\tag{4}
\]

Every participating component has at least one cut endpoint. Furry symmetry consequently gives even \(h_a\geq2\). The massless cut estimate, keeping all injections independent, gives degree at least

\[
\sum_a d(h_a)+2r-4(c-1).
\tag{5}
\]

The term \(2r\) is the photon shell measure, and \(-4(c-1)\) accounts for the component momentum deltas after only one overall delta is removed. This is a distributional product/pushforward estimate, not an absolute-value estimate of virtual propagators. At each fixed order the small losses from lower kernels can be chosen with sum below the desired \(\kappa\).

The extension of the source's two-factor estimate to these \(c\) components can be seen directly from its proof. Keep each component's relative injections independent and use \(c-1\) independent component totals. Replace each remaining total delta by the source's continuous light-cone primitive \(s\), of homogeneous degree two, followed by \(\square^3\). Each cut photon is bounded in energy by an included endpoint component's total: all cross lines of a given side carry the same positive-energy direction, and omitting one overall total leaves at least one endpoint constraint for every edge. The normalized cut integrations are therefore compact. The \(r\) shell measures contribute \(2r\), the \(c-1\) continuous primitives contribute \(2(c-1)\), and the wave operators remove \(6(c-1)\), giving (5). Relative-injection derivatives in the continuous representations of the lower distributions remain independent throughout. This supplies the finite-seminorm bound behind the index count, including cut graphs with cycles.

Let \(b\) be the number of two-port components and \(L=r-c+1\geq0\). Since \(d(h_a)-h_a=2\) precisely for \(h_a=2\), (5) becomes

\[
h+4L+2b.
\tag{6}
\]

This gives the required stronger cut indices:

* For \(h\geq6\), (6) is at least \(h\).
* For \(h=4\), a tree cut \(L=0\) has exactly one four-port component and otherwise two-port components. Because \(c\geq2\), \(b\geq1\), giving index at least six. A cut with \(L\geq1\) has index at least eight.
* For \(h=2\), a tree cut contains only two-port components and has index at least \(2+2c\geq6\). If \(L=1\), there is one four-port component and at least one two-port component, giving index at least eight. Larger \(L\) gives at least ten.
* For \(h=0\), the relation \(\sum_a(h_a-2)=2L-2\) forces \(L\geq1\). If every component has two ports, \(b=c\geq2\), giving at least eight. Introducing a component of higher valence only raises the minimum.

Disconnected factors not linked to the distinguished causal component cancel in the connected construction; disconnected restoration is handled separately, with its own component deltas. This is why the claim is stated for connected kernels rather than assigning the same index to an arbitrary product of them.

## Splitting and Ward jet

The source's splitting theorem turns a cut of integer IR-index \(D\) into a local momentum polynomial of degree below \(D\), plus an \(O^{\rm dist}(|q|^{D-\kappa})\) remainder. Lower-product terms in the causal construction have the same cut bounds. Thus the cut estimates above supply such an expansion for \(t_h^{[n]}\).

For the current ports, A.10 has zero right-hand side because all remaining arguments are neutral:

\[
\ell_i^{\mu_i}t_{\mu_1\ldots\mu_h}=0.
\tag{7}
\]

Every homogeneous polynomial jet below the remainder order satisfies (7) separately. Multiplication of the remainder by \(\ell_i\) increases its distributional order of vanishing by one, so it cannot cancel a lower-degree polynomial.

If \(n>h\), use one residual interaction injection to eliminate total momentum conservation. All \(h\) current-port momenta are then independent. A polynomial transverse in a port vanishes when that port is zero. Repeated Hadamard division therefore gives at least one power of each of the \(h\) ports; its total degree is at least \(h\). The exact antisymmetric version is derived in [neutral-ward-detail.md](neutral-ward-detail.md).

If \(n=h\), the connected block is the single charged current loop with no internal photon. Massive denominators make it smooth near joint zero after its permitted ultraviolet extension. There are only \(h-1\) independent ports. Ward division gives those \(h-1\) powers; for even \(h\), Lorentz tensor parity excludes a homogeneous polynomial of odd degree \(h-1\), giving the remaining power. This supplies the pure-current base case without pretending that its final momentum is independent.

For even \(h\), every Lorentz-covariant Taylor tensor has even momentum degree: an odd degree would require an invariant tensor with an odd total number of vector indices. Applying this observation and the existing central conditions to the cut expansions gives exactly (3). For \(h\geq6\), Ward removes every polynomial below degree \(h\), yielding (2). The odd kernels vanish throughout. This closes the fixed-order induction without a new choice of finite normalization constants.

## Switching-scale photon boundary

The stronger index has an actual finite-cutoff consequence that requires no unproved external-shell trace. Consider a fixed neutral numerical kernel with \(h\) active external photon legs and restrict all their energies to \(0\leq |k_i|\leq C\epsilon\). Test against fixed radial-angular wave packets, which may be nonzero at zero energy and may have arbitrary Krein polarizations.

Put \(k_i=\epsilon K_i\) and write every microscopic injection as \(q_j=\epsilon Q_j\). Integrate the overall momentum delta using one total injection variable, rather than restricting the numerical distribution to the external shell first. It contributes \(\epsilon^{-4}\). The remaining independent numerical arguments are affine translates of the remaining \(Q\)'s by bounded \(K_i\). The rescaled switching tests have uniformly bounded finite seminorms on this bounded \(K\) region. Hence (2) applies before the photon integrations.

Each photon shell measure contributes \(\epsilon^2\). The whole simultaneous boundary therefore obeys

\[
\boxed{
O\!\left(\epsilon^{2h+d(h)-4-\kappa}\right).
}
\tag{8}
\]

For \(h=2\) this is \(O(\epsilon^{4-\kappa})\); for \(h=4\), \(O(\epsilon^{8-\kappa})\). The vacuum case has \(\epsilon^{2-\kappa}\). Photon angular derivatives are not used: the packets are bounded parameters during the independent-injection pairing.

For Schwartz switching, a uniform argument is needed because the photon support itself moves with \(\epsilon\). Decompose all normalized injection variables into common dyadic shells \(\max_j|Q_j|\asymp M\), with \(M=1,2,4,\ldots\). On the part inside the fixed actual-injection chart, put \(Q_j=MZ_j\) and \(\lambda=\epsilon M\). The numerical arguments now scale by \(\lambda\), while \(k_i/\lambda=K_i/M\) remains in a fixed compact set. The numerical kernel and its total delta contribute \(\lambda^{d(h)-4-\kappa}\). Crucially, the physical photon measures remain \(\epsilon^{2h}\), not \(\lambda^{2h}\). Jacobians, shell partitions, and the finite distribution-order test derivatives cost only a fixed power \(M^A\). At least one Fourier switching factor is evaluated at size \(M\), so the complete shell is bounded, for arbitrary \(N\), by

\[
C_N\epsilon^{2h}\lambda^{d(h)-4-\kappa}M^{A-N}.
\]

Choose \(N\) large and sum the shells to recover (8). Outside the actual-injection chart, temperedness supplies a finite joint test seminorm. Convolution with the switched tests, translated by \(\epsilon K_i\), has rapid tails uniformly for bounded \(K_i\); arbitrary Schwartz decay beats the finite powers of \(\epsilon^{-1}\) in that seminorm. Thus this complement is negligible to any prescribed order after the photon measures are included. This argument uses a uniform injection convolution estimate, not a fixed-scalar scaling lemma applied to a moving state.

Formula (8) controls the common zero-energy boundary. It does not address a photon of fixed nonzero null momentum with injections tending to zero, nor a proper soft subset next to a singular hard photon configuration.

On the charge-zero subspace, the sector operator is a c-number photon Weyl operator determined by \(\varrho_0\). Its conjugation of the microscopic series shifts photon fields by a classical free cloud; the inverse Weyl factor cancels disconnected self-contractions. A cloud leg in the simultaneous region has shell measure \(\epsilon^2\) and an independent half-line denominator of order \(\epsilon^{-1}\). For \(h\) active external photon legs and \(c\) cloud legs, the same argument gives

\[
O\!\left(\epsilon^{2h+c+d(h+c)-4-\kappa}\right),
\tag{9}
\]

for each nontrivial even neutral port number \(h+c\geq2\). This exponent is positive, including \(h=0,c=2\). Compact support and finite total variation of \(\varrho_0\) make the half-line estimates uniform. To include Schwartz tails, include each cloud's own independent injection \(Q_{R,j}\) in the same common \(M\)-shell. Its half-line denominator becomes \(\lambda^{-1}(p\cdot(K/M-Z_{R,j})\pm i0)^{-1}\), a uniformly bounded distribution in its independent energy coordinate. Testing these cloud factors first raises only the finite joint injection seminorm and contributes \(\lambda^{-c}\). The shell bound is therefore \(\epsilon^{2(h+c)}\lambda^{d(h+c)-4-c-\kappa}M^{A-N}\), whose sum gives (9). The source measure is compact in \(p\), and the profile multipliers preserve the needed seminorms. The off-chart tensor distributions are tempered in the independent microscopic and cloud injections, giving the same uniform rapid-tail argument. This is a sector extension of the simultaneous-boundary estimate, not a proof of the complete sector scattering form.

## Regular hard photon block

Suppose a selected hard block, including its assigned UV forest terms, is smooth on the relevant partial soft faces and satisfies (7) there. The port momentum at finite switching is

\[
\ell_i=\sigma_i k_i-\epsilon Q_i,
\]

not the physical photon momentum \(k_i\) alone. The Ward homotopy supplies one factor of \(\ell_i\) at each independent soft port. In a pure-current block, eliminate the port of largest assigned scale and use the absent odd Taylor jet to obtain the same product of scales. Consequently, with \(r_i=\max(|k_i|,\epsilon)\),

\[
H=\left(\prod_{i\in\mathrm{soft\ ports}}r_i\right)
\widetilde H
\tag{10}
\]

on every ordered scale sector, with the required finite normalized derivatives of \(\widetilde H\) bounded. This componentwise statement covers unphysical external polarizations. The detailed homotopy and conservation argument are in the companion Ward note.

For a connected photon-only graph of such derivative vertices, a completely soft component with \(L\) independent photon loops and \(E\) external soft ports has superficial degree at least

\[
4L-2I+(2I+E)=4L+E.
\tag{11}
\]

Both ends of every internal soft photon provide a momentum power. Equation (11) explains the improved neutral infrared behavior, but is a power count rather than a theorem about every massless collinear distribution product.

An amputated connected neutral block with \(h\) all-soft ports attached through photon propagators to massive eikonal rays instead has common-scale degree

\[
4h-4-2h-h+d(h)=h+d(h)-4.
\tag{12}
\]

This is two for a normalized two-port insertion, four for a four-port block, and at least eight thereafter. For a proper soft subset at a regular hard block, there is no all-soft conservation delta; the Ward power gives two positive powers per soft attachment. Thus these closed neutral insertions do not create a new marginal Gaussian ray factor in the regular-hard class. Product estimates at their junctions and treatment of singular hard blocks remain separate requirements.

The four-port lowest charged loop is a fully controlled hard base: it has no massless internal propagator, the only possible constant UV ambiguity is removed by Ward, and its massive Feynman-parameter denominator is bounded away from zero near joint port zero. Higher pure-current loops are superficially convergent. Graphs in which every joining photon is restricted to a compact soft four-momentum region introduce no further ultraviolet singularity through those photon factors, since their position-space distributions are smooth. The remaining ultraviolet issue lies in hard-photon subgraphs and their Ward-compatible grouping.

An individual spatially filtered two-port block can retain a gauge-invariant \(F^2\) jet, even if the complete Lorentz-covariant photon two-point function is normalized by \(\pi(0)=0\). That jet must be retained and matched with the complementary part. Assigning degree four separately to every hard-filtered two-port graph would change the argument's hypotheses. The full causal induction above avoids that unsupported allocation by using the complete kernels.

## Three-photon self-energy cut

For the translation-invariant proper two-point function, a photon-only cut joins two amplitudes with one current leg and \(r\) real photon legs. Furry symmetry makes \(r\) odd. The one-photon reducible chain is not a proper self-energy cut, so the first such cut has \(r=3\).

For two smooth derivative blocks, work in the rest frame \(q^2=s>0\). Their amplitudes are bounded by \(s^{(r+1)/2}\), and the massless \(r\)-body phase space scales as \(s^{r-2}\). Thus their tensor cut has degree \(s^{2r-1}\) in that frame. Ward and Lorentz covariance factor the tensor as

\[
\rho_{\mu\nu}(q)=(q_\mu q_\nu-g_{\mu\nu}s)\rho(s),
\qquad \rho(s)=O(s^{2r-2}).
\tag{13}
\]

For \(r=3\), \(\rho(s)=O(s^4)\). Explicitly, the scalar three-body measure is \(\Phi_3(s)=s/(256\pi^3)\) in the proposition's on-shell normalization. Polynomial tensor moments obey the same scaling. A subtracted dispersion integral of the leading \(s'^4\) term has a nonanalytic part proportional to

\[
s^4\log(-s-i0).
\tag{14}
\]

The remaining terms are analytic low-energy jets. This explains the first massless nonanalyticity of the scalar vacuum-polarization function; it is much softer than an electron self-energy threshold. The free external current indices may be contracted with unphysical photon tests: no external transverse-polarization assumption was used to obtain the covariant tensor (13).

For arbitrary higher neutral amplitudes on either side of the cut, the required on-shell amplitude bounds must themselves be justified. An isotropic distributional bound (2) is not enough to insert those amplitudes into the cut. Thus (13)–(14) are proved here for the smooth derivative-block class, including the first two-four-port bridge, not asserted for an unexamined all-order cut graph.

## Null-shell limit still to control

Positive joint-zero degree does not automatically give the finite-switching trace at a fixed nonzero null external momentum. A boost sending that momentum to size \(\sqrt\epsilon\) makes the independent injection tests anisotropic. The finite distribution-order seminorms in an isotropic \(O^{\rm dist}\) estimate can then lose powers of \(\epsilon\). It would be invalid to count only the two free Lorentz indices and ignore those test-function losses.

There is a useful special case: for polynomial derivative blocks and a positive massless cut measure, the light-front rescaling can be carried out inside the explicit integral without rescaling the independent source tests. The [neutral collinear calculation](neutral-collinear.md) treats the first four-port bridge and the diagonally switched local degree-four jet. More general massless neutral propagator graphs need an analogous uniform cut or causal-splitting estimate, including their partial collinear faces.

The completed part of the neutral route is therefore the stronger all-order independently-switched kernel induction, the common zero-energy boundary bound, and the regular-hard port gain. The first remaining analytic obstruction to a full pure-photon scattering form is the nonzero-null collinear trace with switching retained, followed by singular charged hard thresholds and arbitrary UV hard-block assembly. None is removed merely by invoking a plane-wave Euler–Heisenberg action.

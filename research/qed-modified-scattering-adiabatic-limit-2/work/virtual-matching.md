# Virtual soft matching at fourth order

For a compact nonforward four-electron wave-packet configuration, each fourth-order soft corner joining two distinct external rays has the two-denominator structure controlled by [the one-soft boundary estimate](one-soft-boundary.md). The full momentum-conservation delta function does not force correlated soft switching injections after the massive wave packets are tested. An exact Gaussian reference calculation also identifies the required pair cancellation and a finite advanced cross phase.

These are reductions of the fourth-order problem, not a proof of the complete fourth-order limit. The remaining microscopic matching includes external self-energy terms, the full operator-product expansion, and the regions outside the chosen compact soft corner. The derivations are research results awaiting independent review.

Subsequent work closes those matching steps on a restricted generic four-electron support class in [the fourth-order assembly](fourth-order-assembly.md). The derivation below is retained as the initial reduction and as the explicit diagnosis of the same-ray pinch.

## Channel and support

Consider one Born pairing for Møller scattering, with incoming momenta \(p_1,p_2\) and outgoing momenta \(p_3,p_4\). Assign the charged lines as \(1\to3\) and \(2\to4\); the exchange Born term is treated with the other assignment. Restrict the product of incoming and outgoing packets to a compact set with all four velocities distinct and both relevant hard photon transfers bounded away from zero. A sufficiently small soft-momentum cutoff then leaves the hard photon propagator smooth. Threshold and other hard singularities are excluded from this local calculation.

The condition on all four velocities is stronger than \(\mathcal D_2\), which separately excludes coincidences among incoming particles and among outgoing particles. This note does not extend the estimate through cross-channel equalities that may occur on the full domain.

At order \(e^4\), the distinct-ray soft corners are organized as follows.

| Ray pair for the chosen Born pairing | Microscopic graph class |
| --- | --- |
| \((1,2),(1,4),(3,2),(3,4)\) | A soft corner of a box or crossed-box graph |
| \((1,3),(2,4)\) | A vertex-correction graph |
| Two soft insertions on one external ray | External self-energy graph; a separate denominator structure |

The vacuum-polarization insertion on the hard exchanged photon is not a one-soft-photon corner of this type. In the spacelike hard-transfer region it belongs to the regular hard analysis after its usual local normalization. No graph count in this table is intended to suppress the fermion exchange signs or the multiplicities supplied by the time-ordered expansion.

## Independent switching injection after wave-packet testing

Give each of the four interaction vertices its own Fourier switching momentum \(q_v=\epsilon Q_v\), using multilinearity before returning to a diagonal switching test. Momentum conservation in a connected microscopic graph supplies

\[
\delta^{(4)}\!\left(P+\sum_vq_v\right),
\qquad
P=p_3+p_4-p_1-p_2.
\tag{1}
\]

The virtual loop momentum cancels from this total delta function. It must be retained until the external packets are tested.

The map \(P:H_m^4\to\mathbb R^4\) is a submersion wherever at least two of the four velocities differ. Indeed, a covector \(\alpha\) annihilating its differential would satisfy

\[
\alpha_0\frac{\mathbf p_j}{p_j^0}-\boldsymbol\alpha=0
\quad\text{for every }j.
\]

If two velocities differ, this forces \(\alpha_0=0\), hence \(\boldsymbol\alpha=0\). On the compact support one may therefore use local coordinates \((P,z)\) and a finite partition of unity. Equation (1) fixes \(P=-\sum_vq_v\); the remaining massive momenta, Jacobian, spinors, and wave packets are smooth functions of \((\epsilon Q,z)\).

In particular, the two switching variables at the soft vertices remain independent integration variables. The delta function has been absorbed by four external momentum coordinates, not used to set \(Q_b=-Q_a\). This is why the independent-injection hypothesis in the local boundary estimate is available for these wave-packet corners.

The argument does not apply unchanged to plane-wave matrix elements or to singular restrictions of external wave packets. It also does not remove internal delta distributions from arbitrary higher-order subgraphs.

## Exact numerator reduction

At an outgoing electron endpoint, the on-shell Dirac equation gives

\[
\overline u(p)\gamma^\mu(\slashed p+\slashed\ell+m)
=2p^\mu\overline u(p)+\overline u(p)\gamma^\mu\slashed\ell.
\tag{2}
\]

At an incoming endpoint,

\[
(\slashed p+\slashed\ell+m)\gamma^\mu u(p)
=2p^\mu u(p)+\slashed\ell\gamma^\mu u(p).
\tag{3}
\]

For a soft photon joining two distinct external rays, choose its orientation and write the two adjacent electron momenta as \(p_a+\ell_a\), \(p_b+\ell_b\), where

\[
\ell_a=\sigma_a k+q_a,\qquad
\ell_b=\sigma_b k+q_b,
\]

with signs and local switching-momentum conventions fixed by the chosen routing. The leading numerator from (2)–(3) is \(4p_a\cdot p_b\) times the Born spinor kernel. The remaining numerator vanishes to first order in \((k,q)\). The hard exchanged propagator and the hard vertex factors are smooth on the chosen support, so replacing their shifted arguments by their zero-soft arguments has the same first-order remainder property.

Thus the local microscopic kernel is a finite sum of terms of the form

\[
\frac{N_{ab}(k,\epsilon Q,z)}{k^2+i0}
\frac1{2p_a\cdot\ell_a+\ell_a^2+i0}
\frac1{2p_b\cdot\ell_b+\ell_b^2+i0},
\tag{4}
\]

where the smooth numerator includes the tested momentum-conservation Jacobian. Factors of \(i\), charge, and fermion exchange retain their original graph values; (4) specifies the analytic denominator structure rather than replacing the complete graph weight by an unsigned expression.

Subtract from (4) its leading eikonal denominator product, with the leading endpoint numerator. The difference splits into the denominator difference of [the boundary lemma](one-soft-boundary.md) and smooth numerator/hard-factor differences vanishing to first order. Both have a finite, switching-independent local limit for compact Fourier switching support. The dependence \(p_j=p_j(-\epsilon\sum Q,z)\) does not invalidate the lemma: in an outer shell \(k=rK\), \(\epsilon=rt\), it is a smooth \(O(r)\) perturbation of the compact separated velocity parameters; in the inner shell it is an \(O(\epsilon)\) perturbation.

This proves the existence of the local remainder **after subtracting the specified eikonal reference kernel**. Showing that the actual modifier expansion supplies precisely that subtraction, with all weights and prescriptions, is still a matching step.

## Hard delta shift in the reference kernel

A Dollard vertex preserves each massive momentum. Consequently a reference term with two soft asymptotic vertices multiplying a Born kernel has the hard delta function

\[
\delta^{(4)}\!\left(P+\sum_{v\in\mathrm{hard}}q_v\right),
\tag{5}
\]

rather than (1). These distributions cannot be equated before testing external momenta.

After the preceding submersion reduction, the difference between (1) and (5) changes the smooth tested hard factor by \(O(\epsilon)\), uniformly for compact \(Q\). It likewise changes the external velocity parameters by \(O(\epsilon)\). The unsubtracted distinct-ray eikonal kernel has an \(O(1)\) bound on each dyadic soft shell, including its pole distributions, and an \(O(1)\) inner-shell bound; these are the same uniform distribution families used in the boundary lemma before the \(O(r)\) subtraction. There are \(O(1+|\log\epsilon|)\) outer shells. Hence this particular delta-shift error is

\[
O\!\left(\epsilon(1+|\log\epsilon|)\right)\longrightarrow0.
\tag{6}
\]

The argument uses distribution seminorm bounds after smooth wave-packet testing, not absolute integrability of propagator poles. The same reasoning permits smooth \(O(\epsilon)\) changes of hard anchors. Profile factors satisfy \(\widetilde\eta(\ell)=1+O(|\ell|)\); changing them to one in the local leading singular kernel instead produces an integrable \(O(r)\) shell remainder. It may change a finite answer and is not an assertion of profile independence.

## Exact Gaussian reference identity

This calculation isolates the pair cancellation that the microscopic matching must reproduce. It is valid for fixed real c-number currents and does not assume a QED adiabatic limit.

Let \(A(j)=\int j^\mu A_\mu\), and use the commutator distribution \(D_{\rm comm}=D_{\rm ret}-D_{\rm adv}\), so that the stated oscillator conventions give

\[
[A(j),A(h)]=i\Delta(j,h),\qquad
\Delta(j,h)=\int j^\mu(x)g_{\mu\nu}D_{\rm comm}(x-y)h^\nu(y)\,dx\,dy.
\]

Write \(d(j,h)\) for the same bilinear expression with \(D=(D_{\rm ret}+D_{\rm adv})/2\). The terminating Magnus expansion gives

\[
U(j):=T\exp(ieA(j))
=\exp(ieA(j))\exp\!\left(-\frac{ie^2}{2}d(j,j)\right).
\tag{7}
\]

Define \(D_{\rm full}(j)=U(j)^{-1}\), retaining all particle pairs in the quadratic phase. For switched outgoing and incoming ray currents \(j_o=gJ_o\), \(j_i=gJ_i\), BCH gives exactly

\[
\begin{aligned}
D_{\rm full}(j_o)U(j_o+j_i)D_{\rm full}(j_i)
&=\exp\!\left[-ie^2\left(d(j_o,j_i)-\tfrac12\Delta(j_o,j_i)\right)\right]\\
&=\exp\!\left[-ie^2d_{\rm adv}(j_o,j_i)\right].
\end{aligned}
\tag{8}
\]

All linear photon operators and all same-side quadratic pairs cancel. The remaining factor is an advanced contraction of an outgoing ray with an incoming ray. A sector Weyl conjugation acts trivially on this c-number remainder when the hard transition preserves total charge, because the sector current is the same on its two sides.

For strictly time-separated unsmeared half-rays the advanced cross contraction vanishes. For the actual Schwartz-smeared rays it need not vanish, but it has a finite switching-independent limit. To prove this, parameterize outgoing and incoming proper times by \(t\geq0\) and \(-s\leq0\). Their separation is \(tv+su+Z\). The convolution of the absolute profile values is rapidly decreasing in \(Z\). On the past light cone, write \(W=(-r,r\omega)\). Uniformly on compact future timelike velocity sets,

\[
|W-tv-su|_{\rm E}\geq c(t+s+r).
\]

The advanced cone measure is proportional to \(r\,dr\,d\omega\), so for every sufficiently large \(N\),

\[
\int (|\eta|*|\check\eta|)(Z)\,
D_{\rm adv}(tv+su+Z)\,dZ
\leq C_N(1+t+s)^{2-N},
\tag{9}
\]

where \(\check\eta(Z)=\eta(-Z)\). The bound is integrable in \((t,s)\) for \(N>4\). Since \(|g_\epsilon|\leq\|g\|_\infty\), dominated convergence removes the two switching factors. This part allows arbitrary Schwartz profiles and switching functions; no compact Fourier support is required.

Equation (8) is a reference-source identity. Its application to a microscopic hard process requires deriving the ray-current replacement from the full graph sum; the Dirac and delta-shift reductions above provide part of that derivation on separated-ray soft corners.

## Self-energy obstruction to completing the matching

The actual Dollard phase omits each particle's self-pair. Let

\[
d_{\rm self,s}=\sum_a q_a^2d(j_{s,a},j_{s,a}).
\]

Replacing \(D_{\rm full}\) in (8) by the actual normal-ordered phase gives, in the naive c-number source model,

\[
D_{\rm actual}(j_o)U(j_o+j_i)D_{\rm actual}(j_i)
=\exp\!\left[-ie^2d_{\rm adv}(j_o,j_i)
-\frac{ie^2}{2}(d_{\rm self,o}+d_{\rm self,i})\right].
\tag{10}
\]

The extra self functional is not absent from the microscopic calculation by Gaussian algebra alone. Cancelling it by hand would be a nonlocal reference-model prescription; it has not been identified with an allowed local Epstein–Glaser normalization.

An actual external self-energy graph has two serial electron denominators, schematically

\[
\frac1{(p+q_1+q_2)^2-m^2+i0}\;
\frac1{(p\pm k+q_1)^2-m^2+i0}\;
\frac1{k^2+i0}.
\tag{11}
\]

The first denominator is \(O(\epsilon^{-1})\) under the adiabatic scaling and is independent of the loop momentum. It is not the distinct-ray denominator pair of the boundary lemma. Mass normalization removes the leading on-shell mass insertion. The residual near-shell self-energy and its logarithm must then be combined with the ordinary Weyl self-contractions and the rest of the switched external-leg contribution. The normal ordering of the Coulomb factor does not remove the Weyl self-contraction.

There is an explicit reason that summing the two eikonal attachment orders does not make the existing boundary lemma apply. With compatible boundary prescriptions, the elementary identity

\[
\frac1{z_1(z_1+z_2)}+\frac1{z_2(z_1+z_2)}
=\frac1{z_1z_2}
\tag{12}
\]

turns the ordered same-ray pair into a product with opposite loop-momentum signs. On an outer annulus let \(x=p\cdot K\), \(t=\epsilon/r\), and write the projected switching injections as \(a,b\). The resulting model is

\[
K_t(x,a,b)=\frac1{(x+ta+i0)(-x+tb+i0)}.
\tag{13}
\]

Restrict the test support to \(a+b\geq c>0\), so that no additional singularity in the total injection is involved. Partial fractions give

\[
tK_t=\frac1{a+b}
\left\{\frac1{x+ta+i0}+\frac1{-x+tb+i0}\right\}
\longrightarrow
-\frac{2\pi i}{a+b}\delta(x)
\tag{14}
\]

as a distribution. Thus this family has a nonzero \(1/t\) term. The hyperplane \(p\cdot K=0\) meets a nonempty spacelike portion of the annulus, so the phenomenon occurs away from the photon origin and does not disappear by cutting out \(K=0\). At equal velocities the two massive normals are parallel and the prescriptions pinch; the uniform \(O(1)\) annular bound used for distinct rays is false for this unsubtracted model.

Equation (14) is an obstruction to an estimate, not a counterexample to the modified scattering conjecture. It identifies a power contribution that must be cancelled before the logarithmic soft analysis. The cancellation has to use the actual mass-normalized microscopic external-leg term and the stated normal-ordered modifier, rather than a coincident-velocity limit of the distinct-ray lemma.

Thus there is a definite next calculation: derive the mass-normalized switched external self-energy kernel attached to a nonzero Born process and identify its cancellation with the actual modifier terms. The source's second-order self-energy result is a useful input, but multiplying it by a cutoff-dependent hard process requires an estimate rather than an assertion of factorization.

## Current conclusion

The separated-ray part has a workable local path: preserve all switching injections, push forward the total momentum delta over smooth external packets, subtract the explicit eikonal kernel, and apply the pole-inclusive remainder estimate. The Gaussian calculation identifies the finite advanced remainder and isolates exactly where self-pair normal ordering changes the comparison.

No contradiction with the revised proposition follows. Nor has the complete \(e^4\) coefficient been shown to converge. Besides the self-energy matching, the proof still needs full graph weights and boundary prescriptions, control of arbitrary Schwartz switching tails and the full \(\mathcal D_2\) momentum domain, and treatment of the complementary hard regions. At higher orders nested and overlapping soft regions introduce additional requirements beyond this one-loop reduction.

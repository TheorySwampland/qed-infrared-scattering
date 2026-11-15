# One soft loop with independent switching injections

A local distributional estimate controls the difference between two exact massive denominators and their eikonal approximations, including the photon light cone and the Coulomb region. Unlike the earlier unit's [restricted remainder estimate](../../qed-modified-scattering-adiabatic-limit/work/soft-convergence.md), this estimate does not remove neighborhoods of the propagator poles. It requires two distinct timelike velocities and independent switching variables at the two massive denominators. Its application to the complete modified QED coefficient remains unproved.

The derivation below is a research result awaiting independent review. It is a local lemma for a specified kernel, not a proof of the all-order proposition.

The later [Schwartz-tail argument](one-soft-tail.md) extends the compact-switching test assumption below, subject to polynomial growth bounds on the hard factor. The compact version is retained here because its local coordinate proof isolates the pole geometry.

## Kernel and claim

Use Euclidean norms to describe compact supports and scales, while every scalar product in a propagator is Minkowskian. Let \((p_1,p_2)\) range over a compact subset of \(H_m^2\) disjoint from \(p_1=p_2\). Fix signs \(\sigma_i\in\{+1,-1\}\) and fixed boundary-value prescriptions on the massive denominators. For readability all prescriptions below are written \(+i0\); the argument also allows either sign independently.

Write

\[
\ell_i=\sigma_i k+\epsilon Q_i,\qquad
L_i=2p_i\cdot\ell_i,\qquad
D_i=L_i+\ell_i^2,
\]

and define, as a distribution in \((k,Q_1,Q_2)\),

\[
\Delta_\epsilon=
\frac1{k^2+i0}
\left\{
\frac1{(D_1+i0)(D_2+i0)}
-\frac1{(L_1+i0)(L_2+i0)}
\right\}.
\tag{1}
\]

Let \(F\in C_c^\infty(\mathbb R^8)\) and let \(h(k,q_1,q_2)\) be smooth, with compact support in sufficiently small \(k\). Then the pairing

\[
I_\epsilon=\langle\Delta_\epsilon,
F(Q_1,Q_2)h(k,\epsilon Q_1,\epsilon Q_2)\rangle
\tag{2}
\]

has a finite limit as \(\epsilon\downarrow0\). Its dependence on \(F\) in the limit is only through \(\int F\). In particular, for product Fourier switching tests of compact support, normalized so that each Fourier integral is one, this local remainder has a switching-independent limit.

The sufficiently small bound on \(|k|\) may depend on the compact velocity and \(Q\) supports. Neither the claim nor its proof covers arbitrary Schwartz tails in \(Q\), correlated injections obtained by imposing extra delta distributions on the \(Q_i\), coincident velocities, or an additional singular hard kernel.

## Distributional parameter lemma

We use the elementary pullback fact that a product of one-variable boundary values is a smooth family of distributions when the defining functions have linearly independent differentials at every simultaneous singularity, uniformly on the compact set in question. Locally use the defining functions as coordinates; the assertion becomes smooth dependence of a test function and a Jacobian paired with a fixed tensor product of \((u\pm i0)^{-1}\). A partition of unity gives a uniform finite test-function seminorm bound. For a smooth family \(T_a\),

\[
T_a-T_0=a\int_0^1(\partial_aT)_{sa}\,ds
\tag{3}
\]

therefore gives an \(O(a)\) estimate in the distribution topology on that compact set. This is a distribution seminorm estimate; no absolute-value bound on the pole kernels is asserted.

## Outer scale

On a dyadic annulus set \(k=rK\), with \(1/2\leq |K|\leq2\), and put \(t=\epsilon/r\in[0,1]\). The scaled product is

\[
T_{r,t}(K,Q)=
\frac1{K^2+i0}
\prod_{i=1}^2
\frac1{a_i(t)+r b_i(t)+i0},
\]

\[
a_i(t)=2p_i\cdot(\sigma_i K+tQ_i),\qquad
b_i(t)=(\sigma_i K+tQ_i)^2.
\tag{4}
\]

The family \(T_{r,t}\) is smooth in \((r,t)\) near \(r=0\), uniformly for \(0\leq t\leq1\) on the stated compact supports:

* For \(t>0\), each massive denominator has a nonzero differential in its own independent \(Q_i\) block. The photon denominator has no \(Q\) component. At \(K^2=0\), its differential is nonzero because this is an annulus. All relevant subsets of these differentials are independent.
* At \(t=0\), a nonzero null \(K\) cannot satisfy \(p_i\cdot K=0\) for timelike \(p_i\). Thus a photon pole and a massive eikonal pole do not intersect. The two massive eikonal poles have independent differentials because \(p_1,p_2\) are distinct future timelike vectors of equal mass.
* Compactness makes these rank conditions uniform, including as \(t\to0\). Small \(r\) preserves the conditions for the perturbed denominators.

Equation (3) now gives

\[
T_{r,t}-T_{0,t}=O_{\mathcal D'}(r)
\quad\text{uniformly for }t\in[0,1].
\tag{5}
\]

Each product in (1) scales as \(r^{-4}\): two powers from the photon and one from each massive propagator. The integration measure \(d^4k\) contributes \(r^4\). Consequently the contribution of (1) from one annulus, tested against any uniformly bounded smooth compact family, is \(O(r)\). This includes the intersection of the two massive poles, which is the potential region omitted by a pointwise denominator bound.

Summing annuli of radii \(r=2^{-j}r_0\), with \(\epsilon\leq r\leq\delta\), gives

\[
\sum_{\epsilon\leq r\leq\delta} O(r)=O(\delta),
\tag{6}
\]

uniformly as \(\epsilon\downarrow0\). It is essential to estimate the difference before summing: either unsubtracted product has only an \(O(1)\) shell bound.

## Inner scale

For \(|k|\lesssim\epsilon\), put \(k=\epsilon K\). The scaled massive denominators are

\[
2p_i\cdot(\sigma_iK+Q_i)
+\epsilon(\sigma_iK+Q_i)^2.
\tag{7}
\]

Here \(K\) ranges over a compact set that includes zero. The photon distribution \((K^2+i0)^{-1}\) can no longer be treated as a pullback through a submersion at \(K=0\). Instead retain \(K\) as a coordinate. Use one component of each independent \(Q_i\), for example its time component, to make the two expressions in (7) new coordinates. Their derivatives are \(2p_i^0+O(\epsilon)\), bounded away from zero on the compact support.

The resulting distribution is the tensor product

\[
(K^2+i0)^{-1}\otimes(u_1+i0)^{-1}\otimes(u_2+i0)^{-1}
\]

in those coordinates, with the remaining \(Q\) coordinates regular. It is a smooth distribution family in \(\epsilon\), including at zero. Subtracting its value at zero gives \(O_{\mathcal D'}(\epsilon)\). Once again the \(\epsilon^{-4}\) kernel scaling cancels \(d^4k=\epsilon^4d^4K\). The whole inner contribution is therefore \(O(\epsilon)\).

This controls the region in which the photon momentum and switching injections have the same size, including the photon origin and both massive poles. Independent switching variables are a substantive hypothesis, not a dispensable notational convenience.

## Limit and scope

Outside a fixed ball \(|k|<\delta\), the same distributional transversality gives convergence as \(\epsilon\to0\). The limit has no \(Q_i\) dependence in its propagators or in \(h(k,0,0)\), so integrating \(Q\) supplies \(\int F\). Equations (6) and (7) make the remaining small-ball contribution uniformly \(O(\delta)\). Letting \(\delta\to0\) proves (2) and defines the locally extended eikonal-subtracted kernel at \(k=0\).

Smooth numerator or hard-factor errors that vanish to first order in \((k,\epsilon Q)\) obey the same annular and inner estimates: after scaling they supply respectively a factor \(r\) or \(\epsilon\) multiplying a uniformly bounded distribution family. This statement requires uniform smooth seminorm bounds for the hard factor.

The full QED application requires proving that the actual sum of microscopic and modifier terms produces (1), with admissible independent insertion tests and regular hard factors, in every relevant one-soft region. It also requires control of Schwartz tails, self-energy configurations, singular hard subgraphs, and overlapping or nested soft loops. This lemma supplies a local estimate for that program; it supplies none of those missing identifications by assumption.

# Transporting a hard threshold through the ray forest

A hard coefficient need not be a smooth function if its singular variable is an external coordinate that can absorb the soft recoil by a small diffeomorphism. In that case the threshold distribution can be held fixed while the recoil is moved onto the wave packets and the soft denominator family. The regular-ray forest estimate then survives, with finitely more external derivatives in its bound.

This is a distributional extension of [the regular external-ray theorem](all-order-ray-forest.md), awaiting independent review. It includes the explicit one-invariant threshold model below. It does not assert that every renormalized QED hard kernel has this form, or that an arbitrary off-shell mass-shell restriction exists.

## A fixed distributional hard coefficient

Let \(x\) range in a compact external coordinate patch \(X\), and let \(U\in\mathcal D'(X)\) have finite order \(J\) there. Let \(K_{\epsilon}(x;z)\) be a normalized soft kernel, where \(z\) denotes the internal soft and independent switching variables. Suppose its pairings and their external derivatives obey

\[
\sup_{x\in X,\ |\alpha|\leq J}
\left|\partial_x^\alpha
\langle K_\epsilon(x;\cdot),\phi(x,\cdot)\rangle\right|
\leq C\,a_\epsilon\,P_M(\phi)
\tag{1}
\]

for a finite smooth test seminorm. Define the combined pairing by

\[
\mathcal I_\epsilon(\phi)
=\left\langle U(x),
x\longmapsto\langle K_\epsilon(x;z),\phi(x,z)\rangle
\right\rangle.
\tag{2}
\]

The inner pairing is smooth in \(x\). The finite-order bound for \(U\) and (1) give

\[
|\mathcal I_\epsilon(\phi)|\leq C_U C\,a_\epsilon P_M(\phi).
\tag{3}
\]

This defines a distribution on \(X\times Z\). It is a sequential, distribution-valued pairing, not an unexamined product of two arbitrary distributions. No derivative of \(U\) is estimated pointwise.

It also agrees with a common boundary-value regularization when the hard regularizations \(U_\nu\to U\) are bounded in one compact distribution-order norm and the regularized soft pairings converge in the corresponding external \(C^J\) seminorm. Split the joint error into the soft \(C^J\) error paired with \(U_\nu\), and \(U_\nu-U\) paired with the fixed limiting smooth function. Both tend to zero. These are the uniform conditions that must be checked when identifying the construction with a particular hard subgraph; arbitrary iteration of unrelated distributional limits is not asserted.

The normalized ray kernels have precisely the external-derivative bounds used in (1), on compact separated momentum sets. In particular, the factor \(a=\rho_{\min}\) obtained after the forest subtraction is preserved under the finite external derivatives needed by \(U\). Hence a *fixed* hard distribution can replace the smooth hard factor in those estimates.

## Recoil transport hypothesis

The microscopic hard coefficient is usually evaluated at shifted momenta. A sufficient nontrivial structure is

\[
H_b(x,z)=a_b(x,z)\,(F_b(\cdot,z)^*U)(x),
\tag{4}
\]

for each branch \(b\) of the attachment group. Here:

* \(a_b\) is smooth with bounded derivatives on the localized support.
* \(F_b(\cdot,z):X\to X\) is a smooth local diffeomorphism after slightly enlarging the chart.
* Its displacement and normalized-soft-variable derivatives are \(O(\rho_{\max})\), and all required derivatives of it and its inverse are uniformly bounded.
* Removing a soft subset makes the maps agree with those of the corresponding lower attachment group. In particular, their leading restrictions at each soft face are compatible with the actual modifier placement.

The pullback in (4) includes the standard inverse-Jacobian rule when paired. Change variables separately in each term to \(x'=F_b(x,z)\). The hard distribution is now the same \(U(x')\) in every branch; the inverse Jacobian, shifted external packet, and amplitude are absorbed into its soft test factor. The selected ray momenta in the soft kernel become smooth functions

\[
p_a=p_a(F_b^{-1}(x',z)).
\]

They are uniformly small smooth recoil perturbations of the original compact ray parameters. Their derivatives with respect to normalized soft variables carry the corresponding small scales. Thus the normalized no-pinch margin is preserved for a sufficiently small soft neighborhood, by [the parameter stability argument](many-ray-pinch.md). The transformed kernel is again a smooth distribution family in \(x'\) and the normalized scale parameters.

At a soft-subset face, the transport maps and test factors reduce to the common lower-group transport. The leading Dirac projection and the Gaussian branch factorization therefore still apply. The color inclusion–exclusion sum vanishes on every face. Repeated Hadamard division gives the same \(\rho_{\min}\) factor, now with a bound after all \(|\alpha|\leq J\) derivatives in \(x'\). Equation (3) then proves the same scale summability after pairing with \(U\).

For cross-side reference colors, retain their exact unintegrated kernels during subtraction, as in the regular-ray proof. In reconstruction a removed reference color does not recoil the hard core, so the remaining branch's transport map is independent of that color. Its variables can therefore still be integrated first, yielding its bounded smooth advanced phase evaluated on the transported remaining ray parameters. Multiplication by this smooth factor is harmless in (2).

All algebraic reconstruction identities can first be applied with \(U\) smooth and then extended by (2)–(3), since the map in \(U\) is linear and continuous in its compact distribution topology. No product of two copies of the hard threshold distribution is introduced.

These statements extend the local forest conclusion to (4), with the same compact switching and ray-support assumptions. They do not assert the transport hypothesis for a general hard kernel.

## Explicit two-particle invariant coordinate

Let \(p_1,p_2\in H_m\) be a compact incoming pair with distinct velocities, and set

\[
s(p_1,p_2)=(p_1+p_2)^2.
\]

Writing \(p_i=(E_i,\mathbf p_i)\), its Cartesian derivatives are

\[
\partial_{\mathbf p_1}s
=2E_2(\mathbf p_1/E_1-\mathbf p_2/E_2),
\qquad
\partial_{\mathbf p_2}s
=2E_1(\mathbf p_2/E_2-\mathbf p_1/E_1).
\tag{5}
\]

The velocities differ exactly when the massive momenta differ. Therefore \(s\) is a submersion on this pair support. Near a value \(s_* >4m^2\), choose external coordinates

\[
x=s-s_*,\qquad y=\text{the remaining regular coordinates}.
\]

Let \(U\in\mathcal D'(\mathbb R_x)\) be any distribution localized near zero. A hard threshold of the form \(a(p)U(s(p)-s_*)\), with the other factors smooth, is therefore an admissible hard distribution on the wave-packet manifold.

If the core's total momentum is shifted by a soft recoil \(R\), its invariant becomes

\[
(p_1+p_2+R)^2-s_*
=x+2P(x,y)\cdot R+R^2,
\qquad P=p_1+p_2.
\tag{6}
\]

Keep \(y\) unchanged and define

\[
F_R(x,y)=\bigl(x+2P(x,y)\cdot R+R^2,y\bigr).
\tag{7}
\]

Its derivative in \(x\) is \(1+O(|R|)\). It is a diffeomorphism on the enlarged compact chart for sufficiently small \(R\), and its inverse has uniformly bounded derivatives. Since \(R\) is a sum of the actual microscopic endpoint recoils, its normalized derivatives are of the required soft orders. Setting any recoil subset to zero gives the corresponding lower-group map. Thus (7) verifies the transport hypothesis rather than assuming smoothness of \(U\).

Examples of permitted \(U\) include a threshold power \(\theta(x)x^\lambda\) where locally integrable, its specified distributional continuation, \(\log|x|\), a boundary value \((x+i0)^{-j}\), and \(\delta^{(j)}(x)\). The result is not restricted to bounded or continuous hard coefficients. The physical issue is whether the actual hard amplitude has the form (4), not how singular the one-variable \(U\) is.

The same argument applies to several threshold coordinates when their gradients on the tested external manifold are linearly independent. Their recoil map has derivative equal to the identity plus a uniformly small matrix. Dependent threshold coordinates require a separate analysis and are not covered by this extension.

## What has been removed

For the transport class, smoothness of the hard coefficient itself is no longer required. The forest estimate controls the external derivatives of the soft pairing, and the hard distribution acts afterward. This includes a clean tangential hard threshold inside an allowed massive wave-packet region, not merely the smooth interior away from every threshold.

Several important cases remain outside the result:

* A dependence on external off-shell normal variables that cannot be absorbed into tested tangential coordinates is not covered. An on-shell restriction of such a distribution must first be justified.
* A hard singularity sharing a degenerating variable with a soft propagator need not satisfy the small-diffeomorphism condition. Opposing pole prescriptions cannot be dismissed by calling one factor a parameter distribution.
* Forward transfer and dependent intersections of threshold surfaces may defeat the proposed external coordinates; the explicit forward forest remains a separate calculation.
* No general decomposition of all renormalized QED hard kernels into the class (4) has been proved here.

The achieved extension is therefore precise: regular-ray forest cancellation survives a hard threshold that can be transported by the stated smooth external-coordinate maps, with finite distribution order replacing pointwise hard derivatives. It narrows the hard-kernel gap but does not close the full scattering construction.

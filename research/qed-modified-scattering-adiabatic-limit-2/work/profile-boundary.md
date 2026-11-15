# Relative profile mode at zero photon energy

The relative dressing modes converge in photon norm, but generally fail to converge in the topology that controls the radial boundary value at zero photon energy. This gives a concrete reason that a limit of scattering forms on fixed test vectors does not by itself justify the profile-covariance identity on moving dressing vectors. An infrared weighted form bound would supply the missing continuity.

The mode calculation and sufficient criterion below await independent review. The boundary functional used to demonstrate the distinction is not asserted to occur in a QED coefficient and is not a counterexample to the proposition.

## Relative mode and its two limits

Let \(d(k)=\widetilde\eta'(k)-\widetilde\eta(k)\), so \(d\in\mathcal S(\mathbb R^4)\) and \(d(0)=0\). Suppress the harmless current prefactor and write the outgoing or incoming mode as

\[
j_\epsilon(p,k)
=\int d^4Q\,F(Q)
\frac{d(k-\epsilon Q)}{p\cdot(k-\epsilon Q)\pm i0},
\qquad
\int F(Q)\,d^4Q=1,
\tag{1}
\]

where \(F=\widetilde g/(2\pi)^4\) with the chosen Fourier convention. On the positive light cone away from its tip,

\[
j_0(p,k)=\frac{d(k)}{p\cdot k}.
\tag{2}
\]

The [relative-mode estimate](profile-fourth-order-tail.md) proves that \(j_\epsilon\) is uniformly bounded at small photon energy and rapidly decreasing at large energy, with every fixed number of massive-momentum derivatives on a compact timelike set. It also proves convergence to (2) for every nonzero photon momentum.

For each fixed \(\epsilon>0\), equation (1) is a convolution of a tempered boundary value with a Schwartz function. It is smooth as a function of all four components of \(k\). Hence its radial-angular boundary value

\[
j_\epsilon(p,0,\omega)
\]

is independent of \(\omega\in S^2\). In contrast, write \(k=r n_\omega\), \(n_\omega=(1,\omega)\). Equation (2) has the boundary value

\[
j_0(p,0,\omega)
=\frac{D d(0)[n_\omega]}{p\cdot n_\omega},
\tag{3}
\]

which is generally direction dependent. Both are admissible radial-angular smooth functions in the prescribed test domain. Their angular boundary values need not approach one another.

For example, take \(p=(m,\mathbf0)\) and two profiles differing by a nonzero spatial translation in direction 1. Then, with a nonzero constant \(b\) fixed by the Fourier sign convention,

\[
Dd(0)[n_\omega]=b\omega_1,
\qquad
j_0(p,0,\omega)=\frac b m\omega_1.
\tag{4}
\]

Define the radial trace functional

\[
\mathcal L(f)=\int_{S^2}\omega_1 f(0,\omega)\,d\Omega.
\tag{5}
\]

Every \(j_\epsilon\) has angularly constant trace, whereas the limiting mode (4) does not. Consequently

\[
\mathcal L(j_\epsilon)=0,
\qquad
\mathcal L(j_0)=\frac{4\pi b}{3m}\ne0.
\tag{6}
\]

Thus the convergence cannot hold in any test-function topology in which (5) is continuous. It is insufficient to say that both functions belong to \(\mathcal D_1\) and that the corresponding photon vectors converge in Hilbert norm.

The shrinking region can also be seen by setting \(k=\epsilon K\). Its leading mode is

\[
j_\epsilon(p,\epsilon K)
\longrightarrow
\int d^4Q\,F(Q)
\frac{Dd(0)[K-Q]}{p\cdot(K-Q)\pm i0}.
\tag{7}
\]

This smooth convolution retains the switching function at finite \(K\). It agrees with the outer directional limit only after the further large-\(|K|\) limit. The boundary layer has finite amplitude and shrinking photon measure.

## Weighted convergence

On a compact timelike set, for every fixed massive derivative \(\partial_p^\alpha\) and any rapid-decay order, the same Cauchy-transform estimates give

\[
|\partial_p^\alpha(j_\epsilon-j_0)(p,rn_\omega)|
\leq C
\begin{cases}
1,&0<r\leq\epsilon,\\
\epsilon/r,&\epsilon<r\leq1,\\
\epsilon(1+r)^{-N},&r\geq1.
\end{cases}
\tag{8}
\]

For the outer small-energy region, expand the normalized Cauchy transform in \(\epsilon/r\). The profile satisfies \(d(k)=O(r)\), so the \(O(\epsilon/r^2)\) difference of the constant-profile transform costs only \(O(\epsilon/r)\). The profile remainder in the companion estimate has this same power. Its large normalized-injection pole lies in a Schwartz tail and is controlled by that Cauchy-transform estimate, rather than by a pointwise denominator expansion. Massive derivatives do not change the power because \(p\cdot n_\omega\) is bounded below on the chosen compact timelike set.

For \(0<\delta<1\), the photon measure \(d\mu_0\) is proportional to \(r\,dr\,d\Omega\), and (8) implies

\[
\boxed{
\sup_p\bigl\|r^{-\delta}
\partial_p^\alpha(j_\epsilon-j_0)(p,\cdot)
\bigr\|_{L^2(d\mu_0)}
\leq C_{\delta,\alpha}\epsilon^{1-\delta}.
}
\tag{9}
\]

Indeed, the inner squared norm is bounded by \(\int_0^\epsilon r^{1-2\delta}dr\). The outer small-energy squared norm is bounded by \(\epsilon^2\int_\epsilon^1r^{-1-2\delta}dr\). Both are \(O(\epsilon^{2-2\delta})\). At \(\delta=0\), the corresponding bound is \(O(\epsilon\sqrt{1+|\log\epsilon|})\) for the norm. Fixed polynomial weights at large photon energy are allowed by choosing \(N\) large enough.

The exponent restriction \(\delta<1\) is exactly the integrability threshold for a bounded radial mode in this weighted norm. The calculation proves that the nonconvergent trace in (6) is invisible to every such weighted norm.

## Derivative tangent to the energy boundary

The weighted convergence survives more differentiation than a raw radial-derivative norm would permit. Let \(\Omega_a\) denote smooth rotation vector fields on \(S^2\), and use the radial vector field \(r\partial_r\). These vector fields are tangent to the boundary \(r=0\). For any fixed finite product \(Z^\beta\) of them, (8) retains the same powers with \(\partial_p^\alpha Z^\beta(j_\epsilon-j_0)\) on its left.

In the inner region write \(k=\epsilon K\). The radial vector field becomes \(|K|\partial_{|K|}\), and the rotation fields remain rotations. The convolution in (7) and its finite derivatives are bounded on compact \(K\), while the limiting mode has smooth radial-angular derivatives. No inverse power of \(\epsilon\) is produced by these tangent vector fields. In the outer region, each \(r\partial_r\) or rotation preserves the \(\epsilon/r\) estimate of the Cauchy remainder. The rapid-decay estimate at large energy also persists. Consequently

\[
\sup_p\bigl\|r^{-\delta}
\partial_p^\alpha Z^\beta(j_\epsilon-j_0)(p,\cdot)
\bigr\|_{L^2(d\mu_0)}
\leq C_{\alpha,\beta,\delta}\epsilon^{1-\delta},
\qquad 0<\delta<1.
\tag{9a}
\]

This does not imply the same estimate for \(\partial_r\) without its factor \(r\). Such a derivative resolves the shrinking layer and can cost \(\epsilon^{-1}\).

For general test vectors in the stated \(\mathcal D_1\), use rotation derivatives only in a fixed small photon-energy neighborhood. Multiply their vector fields by a smooth cutoff equal to one near \(r=0\) and zero for \(r\geq r_0\). On compact massive support, the defining smoothness of the test vectors controls every such finite derivative on the compact radial-angular set. This introduces no extra assumption of globally Schwartz angular derivatives at arbitrarily large photon energy. The relative modes themselves have rapid decay after these derivatives by the Schwartz profile estimates.

## A sufficient form estimate for covariance

Fix a perturbative order and compact massive supports separated from the coincidence set. For each finite photon number, let \(X_{\delta,J,N}\) be a norm formed from finitely many massive-momentum derivatives through order \(J\), a supremum over that compact support, and the photon \(L^2\) norm with weights

\[
\prod_a r_a^{-\delta}(1+r_a)^N,
\qquad 0<\delta<1.
\tag{10}
\]

No photon angular or radial derivatives enter this norm. Smooth radial-angular test vectors of the stated compact massive class have finite norm. At every fixed dressing order, creation of finitely many relative modes and contraction with finitely many existing photon slots are continuous in these weighted norms, with appropriately chosen finite \(J,N\). The creation estimate is a tensor-product norm estimate; the contraction estimate is Cauchy–Schwarz with the reciprocal weight. Equation (9) therefore controls the change of the relative photon modes in each such term. Smooth massive phase coefficients must also have their stated finite-derivative limits, as in the existing profile-intertwiner analysis.

Suppose, in addition to the fixed-vector limits, that the relevant cutoff scattering coefficients obey uniform form bounds

\[
|B_{n,\epsilon}(u,v)|
\leq C_n X_{\delta,J,N}(u)X_{\delta,J,N}(v)
\tag{11}
\]

on the finite collection of particle sectors required by the order under consideration. The constants may depend on the selected compact massive support and order, but not on \(\epsilon\). Let \(u_\epsilon\to u\) and \(v_\epsilon\to v\) be the relative-dressing vectors in this norm. Then

\[
\begin{aligned}
&|B_{n,\epsilon}(u_\epsilon,v_\epsilon)
-B_{n,\epsilon}(u,v)|\\
&\quad\leq C_n X(u_\epsilon-u)X(v_\epsilon)
+C_n X(u)X(v_\epsilon-v)
\longrightarrow0.
\end{aligned}
\tag{12}
\]

Taking the already assumed fixed-vector limit on the remaining term justifies passage through the coefficient of the exact cutoff profile identity. At fixed order that identity has finitely many terms, so (12) proves the corresponding covariance identity if (11) is available for all of them.

This is a sufficient criterion, not an assertion that (11) holds for arbitrary QED coefficients. The restricted second-order weighted estimate and third-order radiative estimate used in the existing fourth-order channel calculation are concrete realizations of the required type of control. They are stronger than existence of scalar limits on fixed vectors.

There is a useful weaker sufficient requirement. Enlarge \(X\) by finitely many of the boundary-tangent derivatives just described, applied in each soft photon variable. Equation (9a), the product rule, and the same contraction estimate still give convergence of the moving relative-dressing vectors in this enlarged norm. Hence (12) remains valid if the scattering form bound needs these derivatives. A normalized photon-annulus distribution estimate naturally differentiates in \(r\partial_r\) and angular variables, so this version can be applicable even when a photon \(L^2\) estimate without derivatives fails at a mixed absorption/emission resonance. Establishing that form bound and summing its annuli is still required; the mode estimate alone does not perform those steps.

## Consequence for the research target

The switching-tail lemma and this profile calculation concern different limits. A fixed scalar coefficient can pass from compact switching tests to Schwartz tests by temperedness and dilation. Relative dressing instead changes the external photon wave function in a boundary layer whose zero-energy trace can remain different. It cannot be absorbed into that fixed-test argument without additional information.

The useful all-order target is therefore an infrared weighted form bound such as (11), or a direct estimate excluding the corresponding boundary contacts. The trace example isolates the missing continuity without suggesting that such a contact is present in QED. General profile covariance remains a separate analytic conclusion until that estimate is proved.

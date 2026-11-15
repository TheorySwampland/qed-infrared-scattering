# Polynomial denominator bound and massive domain tail

For each fixed graph covered by [the many-ray no-pinch theorem](many-ray-pinch.md), its compact normalized denominator bounds can be chosen with only polynomial losses in massive energy and inverse same-side separation. The small exact-recoil radius can likewise be chosen to shrink only polynomially. Every wave function in the stated \(\mathcal D_2\) domain absorbs such losses, even when its zero neighborhood around coincidence becomes arbitrarily narrow at large momentum.

This establishes a denominator and domain extension, not the full QED tail theorem. It applies to the normalized graph families with the independent switching injections and branch structure specified in the no-pinch theorem. It does not supply missing hard-kernel bounds, soft-forest gains, self-ray estimates, or control of other singular loci. The derivation awaits independent review.

## Parameter

Fix a finite graph, attachment ordering, incoming/outgoing assignment, and an allowed microscopic, mixed, or dressing branch. The electron mass \(m>0\) stays fixed. No estimate uniform as \(m\to0\), or uniform in the number of vertices, is asserted.

Let \(P\) denote the Cartesian three-momenta of all massive rays and let

\[
E(P)=1+\sum_a p_a^0,
\qquad
d(P)=\min_{a\ne b,\ s_a=s_b}|\mathbf p_a-\mathbf p_b|,
\qquad \delta(P)=\min(1,d(P)).
\tag{1}
\]

If there is no same-side pair, set \(\delta=1\). Energies are \(p_a^0=\sqrt{m^2+|\mathbf p_a|^2}\). The open parameter set \(\Omega\) has \(d(P)>0\). Only same-side diagonals enter (1); cross-channel equality of an incoming and an outgoing momentum is permitted by the many-ray theorem and is not assigned an inverse-distance loss here.

Write \(z\) for all normalized internal photon and independent switching variables. For the outer estimate, photon variables lie in fixed closed annuli and switching variables in a fixed closed ball. Let \(\vartheta\) collect the adjacent scale ratios and the switching ratio in their closed cubes. The normalized defining functions \(f_j(P,z,\vartheta)\) are the photon quadratic forms and the cumulative or individual ray linear forms of that theorem. They are polynomial in \(p_a^0,\mathbf p_a,z,\vartheta\). Keeping the mass-shell equations as additional polynomial constraints avoids any issue with the square roots.

The actual test supports need not be semialgebraic: they are placed inside these fixed semialgebraic annuli and balls. This enlarges the domain on which the estimate is proved.

## Quantitative cone margin

The no-pinch theorem excludes a vanishing sum of active conormals with the allowed signs. For Feynman and cumulative massive factors the coefficients are nonnegative; for the photon shell or principal-value factors in an allowed mixed branch they may have either sign. Normalize the coefficients by

\[
\sum_j|\lambda_j|=1,
\]

retaining the required sign restrictions. Define the combined margin

\[
\mathcal H(P,z,\vartheta,\lambda)
=\left(
\left|\sum_j\lambda_jd_zf_j\right|^2
+\sum_j|\lambda_jf_j|^2
\right)^{1/2}.
\tag{2}
\]

This is preferable to minimizing only on the active set. If \(\mathcal H=0\), every nonzero coefficient is active and the gradient sum vanishes, contradicting the theorem. Thus (2) is positive on the full normalized coefficient set. It simultaneously controls the cone margin and the size of the pole neighborhoods in which that margin remains useful.

For \(0<t\leq t_0\), impose

\[
E(P)\leq t^{-1},\qquad
|\mathbf p_a-\mathbf p_b|\geq t
\quad\text{for all same-side pairs}.
\tag{3}
\]

Choose \(t_0\) small enough that these sets are nonempty. Together with the compact normalized variables, ratio cube, coefficient normalization, and mass-shell equations, (3) defines a compact semialgebraic set \(K_t\). Put

\[
\kappa(t)=\min\left(1,\min_{K_t}\mathcal H\right)>0.
\tag{4}
\]

The function \(\kappa\) is semialgebraic. For example, its graph is described by the existence of a minimizer and the statement that no point of the same fiber has a smaller value; quantifier elimination preserves semialgebraicity. The mathematical input is the semialgebraic projection/infimum property and the one-variable growth dichotomy. A primary research source stating both is [D. P. Hoang, *Łojasiewicz-type inequalities and global error bounds for nonsmooth definable functions in o-minimal structures*, Proposition 2.6 and Lemma 2.10](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/3540F08DC6A40478C9BBAE50FE95D179/S0004972715000726a.pdf/lojasiewicz-type-inequalities-and-global-error-bounds-for-nonsmooth-definable-functions-in-o-minimal-structures.pdf), *Bull. Aust. Math. Soc.* 93 (2016), 99–112, DOI 10.1017/S0004972715000726.

The growth dichotomy gives \(\kappa(t)=c_0t^q+o(t^q)\), with \(c_0>0\) and rational \(q\), near zero. Since \(0<\kappa\leq1\), one may choose an integer \(N\geq0\) and \(c>0\) such that

\[
\kappa(t)\geq ct^N.
\tag{5}
\]

No explicit numerical exponent is needed for fixed-order Schwartz estimates. It depends only on the finite graph, normalization boxes, and mass; it could in principle be extracted from a quantifier-elimination description of (4).

For arbitrary \(P\in\Omega\), take \(t\) to be a fixed sufficiently small multiple of \(\delta(P)/E(P)\). Then (3) holds and (5) gives

\[
\boxed{
\mathcal H\geq c E(P)^{-N}\delta(P)^N.
}
\tag{6}
\]

This is an actual polynomial lower bound, not a compactness assertion with unspecified momentum dependence.

## Distribution seminorm and recoil radius

Set \(\gamma(P)=cE(P)^{-N}\delta(P)^N\). Localize any chosen collection of singular factors to \(|f_j|\leq c_1\gamma(P)\). For normalized coefficients supported on this collection, the second term in (2) is at most \(\gamma(P)^2/2\), after fixing \(c_1\) sufficiently small. Consequently

\[
\left|\sum_j\lambda_jd_zf_j\right|
\geq c_2\gamma(P).
\tag{7}
\]

Use smooth pole cutoffs with this width. Their derivatives cost finite powers of \(\gamma^{-1}\), and derivatives of the defining polynomials cost finite powers of \(E\). For a product of boundary values, introduce the positive or signed oscillatory parameters appropriate to its prescribed branch. On the near-pole part, the phase gradient is bounded below by (7) times the sum of absolute parameter values. Repeated integration by parts in \(z\) gives inverse powers of this sum. A fixed number of integrations makes its integral convergent; the number depends on the finite graph and denominator powers, not on \(P\). The resulting constants contain only finite powers of \(E\) and \(\gamma^{-1}\). Factors outside their pole neighborhoods are ordinary smooth functions with the same type of polynomial bound.

It follows that, for each fixed finite set of parameter derivatives, there are finite \(A,B,M\) such that the normalized distribution family \(T_{P,\vartheta}\) obeys

\[
\boxed{
|\langle\partial_P^\alpha\partial_\vartheta^\beta
T_{P,\vartheta},\phi\rangle|
\leq C E(P)^A\delta(P)^{-B}
\max_{|\nu|\leq M}\|\partial_z^\nu\phi\|_\infty.
}
\tag{8}
\]

The bound is uniform on the full normalized ratio cube. Full linear independence of all defining functions is not asserted or required; cumulative gradients can repeat. The controlled inverse quantity is the allowed conormal sum, used in the integration-by-parts operator.

For exact recoil, the normalized defining functions change by a term of the form \(\rho_{\max}R_j\), with \(R_j\) and its needed derivatives bounded polynomially on the normalized support. The vector whose norm appears in (2) changes by at most \(C\rho_{\max}E^a\delta^{-b}\), where \(a=b=0\) suffices for the direct quadratic recoil with fixed velocity parameters. Thus a permissible radius is

\[
\boxed{
\rho_*(P)=cE(P)^{-A_*}\delta(P)^{B_*},
\qquad A_*,B_*<\infty.
}
\tag{9}
\]

For \(\rho_{\max}\leq\rho_*(P)\), the perturbed margin is at least half the original one, and (8) holds for the exact denominators and their prescribed finite derivatives. Polynomially controlled momentum-coordinate changes can be included by increasing \(A_*,B_*\). An arbitrary smooth coordinate change with uncontrolled momentum dependence cannot be included this way.

The fixed-photon inner construction has the same mass-parameter conclusion. Keep each lowest-class photon distribution in its own \(K_e\) block. Its nonzero conormals, with arbitrary directions allowed at \(K_e=0\), form a closed semialgebraic cone after adjoining the zero covector. Normalize the sum of their covector norms and the massive coefficients to one. Replace the photon terms in (2) by these covectors and retain the massive activity terms. The independent-injection inner argument in the many-ray note excludes zero of this combined margin. Compact minimization and (5) therefore again give (6). The fixed photon distributions have finite order; their localized Fourier estimates away from their conormal directions follow by nonstationary integration by parts and cost only powers of the angular separation. Applying the product construction with the polynomial separation (6) gives the same form of (8). The photon origin is not treated as a regular point of \(K_e^2\).

## Flatness of the test domain

Let \(F(P,R,\omega)\) be a test wave function, where \(R\) denotes the massless radial variables and \(\omega\) their directions. Assume the stated Schwartz bounds in \((P,R)\), uniform in \(\omega\), and that \(F\) vanishes on a neighborhood of every relevant same-side coincidence set. For every massive/radial multi-index \(\alpha\), and every \(M,N\geq0\),

\[
\boxed{
|\partial_{P,R}^\alpha F(P,R,\omega)|
\leq C_{\alpha,M,N}\,
p_{M,|\alpha|+N}(F)
\langle P,R\rangle^{-M}\delta(P)^N.
}
\tag{10}
\]

Here \(p_{M,L}\) is a finite Schwartz seminorm involving derivatives of order at most \(L\), uniformly in the angular parameters. Its precise equivalent normalization is immaterial.

For the proof, suppose \(d(P)<1\) and choose a pair realizing the minimum in (1). Let \(\pi P\) replace the two selected three-momenta by their mean and leave every other variable unchanged. Put \(n=P-\pi P\), so \(|n|=d(P)/\sqrt2\). Every derivative of \(F\) vanishes at \((\pi P,R,\omega)\), since this point belongs to the diagonal and the packet is zero in a neighborhood of it. Taylor's formula along the normal segment gives

\[
\partial^\alpha F(P,R,\omega)
=\frac1{(N-1)!}\int_0^1(1-s)^{N-1}
(n\cdot\partial_P)^N
\partial^\alpha F(\pi P+sn,R,\omega)\,ds.
\tag{11}
\]

The segment has length below one, so its Schwartz weights are uniformly comparable with the weight at \((P,R)\). The integral supplies the factor \(d(P)^N\). If \(d(P)\geq1\), the usual Schwartz bound proves (10). Only finitely many pairs are present, so choosing the nearest one costs a fixed constant.

The argument never uses a uniform radius of the zero neighborhood. In fact, infinite-order flatness on each diagonal already suffices. The neighborhood may shrink faster than any power at infinity; (10) remains controlled by the ordinary higher Schwartz seminorms.

## Dyadic completion

Distance to a union of diagonals is not smooth. For a smooth partition on \(\Omega\), use instead

\[
s(P)=\left(1+\sum_{a\ne b,\ s_a=s_b}
|\mathbf p_a-\mathbf p_b|^{-2}\right)^{-1/2}.
\tag{12}
\]

With a fixed convention counting each pair once, \(s\asymp\delta\), and

\[
|\partial_P^\alpha s(P)|\leq C_\alpha s(P)^{1-|\alpha|}.
\]

This follows by differentiating the sum in (12), whose derivative of order \(j\) is bounded by a constant times its \(1+j/2\) power, and applying the chain rule. If no pair is present, set \(s=1\).

Decompose into energy pieces \(\langle P,R\rangle\asymp2^j\) and separation pieces \(s(P)\asymp2^{-l}\). The localized packet \(F_{jl}\) satisfies, for every fixed derivative order \(L\),

\[
\max_{|\alpha|\leq L}\|\partial^\alpha F_{jl}\|_\infty
\leq C p_{M,L+N}(F)\,
2^{-Mj}2^{(L-N)l}.
\tag{13}
\]

The factor \(2^{Ll}\) accounts for derivatives of the separation cutoffs; the normal Taylor estimate supplies \(2^{-Nl}\). Any fixed polynomial volume factors from the massive on-shell measure can be absorbed into the energy exponent of a local kernel estimate.

Suppose a fixed-order local denominator pairing has the bound (8), or a bound with a smooth hard factor and its required derivatives growing polynomially in \(E\) and \(s^{-1}\). On the \((j,l)\) piece its loss is at most \(C2^{Aj+Bl}\). Equation (13) makes the pairing bounded by

\[
C p_{M,L+N}(F)
2^{(A-M)j}2^{(B+L-N)l}.
\tag{14}
\]

Choose \(M>A+1\) and \(N>B+L+1\). The double series is absolutely summable. Consequently the normalized eikonal denominator families extend continuously from compact massive supports away from coincidence to full massive \(\mathcal D_2\) wave packets. Any compact-piece parameter limit controlled by the same polynomial bound passes through the dyadic sum.

For sesquilinear forms, apply the argument to the incoming and outgoing wave functions separately, or to their tensor product. The relevant diagonal union is the union of the two same-side coincidence sets. No flatness at incoming–outgoing equality is supplied or needed by this lemma.

## Physical separation

The Cartesian separation in the domain also absorbs the usual velocity and Coulomb invariants. Let \(p=(E_x,x)\), \(q=(E_y,y)\), and \(E_* =\max(E_x,E_y)\). The Hessian of \(E(x)=\sqrt{m^2+|x|^2}\) has smallest eigenvalue \(m^2/E(x)^3\). Along the segment from \(x\) to \(y\), its energy is at most \(E_*\). Hence

\[
\left|\frac{x}{E_x}-\frac{y}{E_y}\right|
\geq\frac{m^2}{E_*^3}|x-y|.
\tag{15}
\]

Also,

\[
p\cdot q-m^2
=\tfrac12\bigl(|x-y|^2-(E_x-E_y)^2\bigr)
\geq\frac{m^2}{2E_*^2}|x-y|^2,
\]

which implies

\[
\sqrt{(p\cdot q)^2-m^4}
\geq\frac{m^2}{E_*}|x-y|.
\tag{16}
\]

Thus inverse velocity gaps and inverse Coulomb rapidity factors cost only finite powers of energy and Cartesian separation. They fall within (10)–(14) whenever they concern the same-side pairs excluded by \(\mathcal D_2\).

## Limit of the extension

The normalized eikonal family has the global mass-parameter estimate (8). Exact recoil is controlled only in the parameter-dependent soft neighborhood (9). The complement \(\rho_{\max}>\rho_*(P)\) is not automatically covered by this proof. A full QED application must either give a polynomial estimate there by a separate hard-region argument or combine a global finite-cutoff polynomial bound with the rapid decay of the packets.

For the latter option, the relevant elementary observation is that \(E/s\) has rapid decay against these packets: for every prescribed power \(J\), (10) bounds the packet by \((E/s)^{-J}\) times an arbitrarily strong remaining integrable energy weight. Regions where \(E/s\gtrsim\epsilon^{-a}\) therefore beat any fixed inverse power of \(\epsilon\). This observation becomes a complete tail argument only after the required finite-cutoff kernel seminorm bound is provided. It is not supplied by compact convergence alone.

Likewise, this note does not absorb singularities at hard thresholds, self-ray pinches, constrained switching injections, or sector coincidences not excluded by the actual state domain. It makes no new angular-derivative assumption: (10) uses exactly massive/radial Schwartz derivatives uniformly in the angles. If a separate hard-kernel estimate needs additional external photon angular derivatives with controlled large-momentum growth, those bounds must be established rather than inferred here.

The achieved conclusion is a quantitative replacement for the compact massive-momentum hypothesis in the distinct-ray denominator analysis. The remaining full-scattering task is to prove the requisite polynomial bounds for the complete renormalized hard factors and the complementary soft/hard regions.

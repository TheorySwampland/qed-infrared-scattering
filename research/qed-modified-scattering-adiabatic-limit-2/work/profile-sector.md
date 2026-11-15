# Profile and sector route

Status: exploratory result, 2026-11-15. The revised proposition is not settled by this route. The sector calculation below finds no additional algebraic obstruction. A third-order profile-difference reduction is obtained on a compact spectral subclass, using the source's low-order weighted estimate and the relative-dressing convergence stated in the revised proposition. No third-order scattering limit is assumed in that reduction. The extension from this subclass to every Schwartz test vector is not claimed here.

## Source and scope

The normative input is [the revised proposition](../input/109-qed-modified-scattering-adiabatic-limit.md). The local reference is [Duch, 1906.00940v3](../input/arxiv-1906.00940v3/source/ir_problem.tex), especially the labels `thm:intertwiners`, `lem:intertwiners`, `thm:adiabatic_first_second`, and `lem:first_order_bounds`. The old unit's [BRST note](../../qed-modified-scattering-adiabatic-limit/work/brst.md) already records the failure of radial-angular Schwartz convergence for profile boundary layers; that observation is not a new result of this unit.

The formulas here use the revised signs. The source's printed intertwiner signs are not substituted for them.

## Sector algebra

On a fixed massive-particle configuration, write

\[
r=\sum_i q_i\delta_{p_i},\qquad h=\varrho_0+\Bigl(\sum_iq_i\Bigr)\varrho_1,
\qquad t=r-h.
\]

The operator-valued version has the same algebra: all these density measures commute. For a real signed measure \(\nu\), set

\[
C_\nu^\mu(k)=\int \nu(dp)\frac{p^\mu}{p\cdot k},\qquad
Z(F)=\int d\mu_0(k)\,[F^\mu(k)a_\mu^*(k)-\overline{F^\mu(k)}a_\mu(k)].
\]

The photon CCR give

\[
[Z(F),Z(G)]
=-\int d\mu_0(k)\,g_{\mu\nu}
\bigl(F^\mu\overline{G^\nu}-\overline{F^\mu}G^\nu\bigr).
\]

This sign includes the minus sign in \([a_\mu,a_\nu^*]=-g_{\mu\nu}\delta_0\).

Away from zero photon momentum, the outgoing, incoming, and sector photon factors have Weyl arguments \(r\widetilde\eta\), \(-r\widetilde\eta\), and \(-h\widetilde\eta\), where the notation includes the kernel \(p/(p\cdot k)\). Thus the outgoing relative dressing has four ordered Weyl arguments

\[
-h\widetilde\eta',\quad r\widetilde\eta',\quad
-r\widetilde\eta,\quad h\widetilde\eta.
\]

Their sum is \(t(\widetilde\eta'-\widetilde\eta)\). In the BCH commutator sum, the two same-profile terms vanish. The four remaining terms have density factor

\[
-r\otimes r+r\otimes h+h\otimes r-h\otimes h=-t\otimes t.
\]

The additional minus sign from the photon commutator therefore produces exactly

\[
\exp\left(\frac{e^2}{2}\int t(dp_1)t(dp_2)\,
v(\eta',\eta,p_1,p_2)\right).
\]

This is the revised Weyl phase, including the two charge–sector cross terms and the sector–sector term. The calculation establishes the limiting Weyl algebra; controlling the cutoff limit still uses the relative-dressing estimates. It does not by itself justify taking a limit of the four individually infrared-singular factors.

There is no extra singularity at coincident sector velocities in this Weyl phase. If the supports of \(\nu\) lie in a compact subset \(K\subset H_m\), then, for \(k=rn\), \(n=(1,\omega)\),

\[
p\cdot n\geq \inf_{p\in K}(p^0-|\vec p|)>0,
\qquad
\left|\partial_\omega^\alpha C_\nu(rn)\right|
\leq \frac{C_{K,\alpha}\|\nu\|_{\rm TV}}r.
\]

Since \(\widetilde\eta'-\widetilde\eta=O(r)\), the relative Weyl argument is bounded at \(r=0\), smooth in radial-angular variables, and rapidly decreasing at infinity. The antisymmetric numerator in \(v\) is also \(O(r)\); together with \(d\mu_0\propto r\,dr\,d\omega\), this makes its radial integrand bounded at zero. Differentiating in either massive momentum preserves local integrability on compact sets, including \(p_1=p_2\). The Coulomb factor has a different velocity-diagonal singularity, but it contains only the Wick-ordered particle density and no sector measure.

Finally,

\[
k_\mu C_t^\mu(k)=t(H_m)=0.
\]

Consequently the relative Weyl generator commutes with the free BRST charge. The density phase does too. This explains directly why arbitrary finite signed sector measures satisfying the stated mass conditions preserve the algebraic BRST property of the profile intertwiners.

## Compact spectral reduction at third order

Fix profiles \(\eta,\eta'\) and a switching \(g\) whose Fourier transforms have compact support. Take test vectors with compact massive and photon momentum support, with their massive support separated from the coincidence set. These are admissible members of \(\mathcal D_2\); photon wave functions may be nonzero at zero energy. The sector input remains any allowed compact finite signed measure.

Use a scheme satisfying the source's second-order normalization conditions. Write

\[
A_\epsilon=S^T_{\rm mod}(\eta,g_\epsilon),\qquad
A'_\epsilon=S^T_{\rm mod}(\eta',g_\epsilon),\qquad
A'_\epsilon=L_\epsilon A_\epsilon R_\epsilon,
\]

where \(L_\epsilon,R_\epsilon\) are the exact relative-dressing brackets from the proposition. Superscripts \(j\) below denote coefficients of \(e^j\).

The input estimates are:

* \(A_\epsilon^1\Psi\to0\) and \(A_\epsilon^2\Psi\to A^2\Psi\) in the positive Fock norm, from the source's first- and second-order theorem.
* \(L_\epsilon^j\Psi\to L^j\Psi\), \(R_\epsilon^j\Psi\to R^j\Psi\), and the analogous adjoint limits, from relative-dressing convergence. Here \(L=V_{\rm out}(\eta',\eta)\), \(R=V_{\rm in}(\eta,\eta')\).
* For \(0<\delta<1\), the source's first-order weighted bound is

    \[
    \|A_\epsilon^1\chi\|_{\delta,M}
    \leq C\epsilon^\delta\|\chi\|_{\delta,M+1}.
    \]

    These seminorms differentiate only the massive momenta and multiply by \(\prod_j|k_j|^\delta\). They do not differentiate soft photon energies.

The last feature is decisive. The zero-integral profile difference makes the first-order relative Weyl coefficient uniformly bounded, together with its massive-momentum derivatives, even in its \(|k|\sim\epsilon\) boundary layer. One way to see this is to use the convolution representation

\[
\int\frac{d^4q}{(2\pi)^4}\,\widetilde g(q)
\frac{\widetilde\eta'(k-\epsilon q)-\widetilde\eta(k-\epsilon q)}
{p\cdot(k-\epsilon q)\pm i0}.
\]

For \(|k|=O(\epsilon)\), the numerator and denominator scale by the same power of \(\epsilon\). For \(|k|\gg\epsilon\), the positive mass-shell denominator is bounded away from zero relative to \(|k|\); the transition region is controlled by the same convolution. The argument is uniform for massive momenta in compact sets and for their derivatives. Integration against the compact sector measure preserves the bound. Thus \(R_\epsilon^1\Psi\) is uniformly bounded in the seminorms used above.

In this compact spectral setting, all vectors involved in the two successive first-order operations have momentum support in a common compact set. Approximate energy-momentum conservation bounds the microscopic outputs, while the compact Fourier profiles bound photons from the asymptotic factors. On such a set the weighted seminorm controls the Fock norm: the relevant radial integral is \(\int_0^K r^{1-2\delta}\,dr<\infty\). It follows that

\[
A_\epsilon^1 R_\epsilon^1\Psi\longrightarrow0,
\qquad (A_\epsilon^1)^2\Psi\longrightarrow0
\]

in Fock norm. Formal Krein unitarity gives

\[
(A_\epsilon^2)^*=-A_\epsilon^2+(A_\epsilon^1)^2,
\]

so the second-order adjoints converge strongly on the fixed compact spectral test vectors as well.

Expand the exact factorization at order three:

\[
\begin{aligned}
A_\epsilon'^3-A_\epsilon^3={}&L_\epsilon^3+R_\epsilon^3
+L_\epsilon^2R_\epsilon^1+L_\epsilon^1R_\epsilon^2\\
&+L_\epsilon^1A_\epsilon^2+A_\epsilon^2R_\epsilon^1\\
&+L_\epsilon^2A_\epsilon^1
+L_\epsilon^1A_\epsilon^1R_\epsilon^1
+A_\epsilon^1R_\epsilon^2.
\end{aligned}
\]

The final line vanishes as a form. The middle sandwich is controlled by the weighted estimate just given; the other two terms use \((A_\epsilon^1)^*=-A_\epsilon^1\), convergence on fixed vectors, and boundedness of relative-dressing vectors. For the second line, moving the second-order coefficient onto a fixed bra or ket reduces the claim to the strong limits already available.

The remaining pure relative-dressing contribution vanishes at order three. Indeed, the two limiting Weyl factors are inverse, and all Coulomb density phases commute with them. Thus

\[
LR=\exp\left(\frac{ie^2}{2}\int {:}r(dp_1)r(dp_2){:}
\frac{p_1\cdot p_2}{m^2}
\sum_{s={\rm out,in}}
\Phi_s(\eta'-\eta,\eta'+\eta,p_1,p_2)\right)
\]

has only even coefficients. Put \(F=L^1=-R^1\). Therefore

\[
\boxed{\quad
\lim_{\epsilon\downarrow0}
(\Psi\mid(A_\epsilon'^3-A_\epsilon^3)\Psi')
=(F^*\Psi\mid A^2\Psi')-(\Psi\mid A^2F\Psi').
\quad}
\]

The right side is the form commutator \([F,A^2]\). Both occurrences of \(F\) act on admissible fixed test vectors.

This is a difference theorem, not an existence theorem for \(A_\epsilon^3\). If the third-order forms have a limit for one profile in this subclass, they have a limit for every other profile in the subclass, with exactly the third-order covariance required by the proposition. If they diverge, their divergent part is common to these profiles. The conclusion is conditional on the relative-dressing convergence and the quoted low-order estimates, not on third-order scattering existence.

## Remaining analytic step

The compact spectral argument is useful because it avoids claiming that norm convergence alone permits insertion of arbitrary moving vectors. Extending it to all Schwartz data requires uniform polynomial estimates in the massive momenta and rapid-decay estimates for the photon tails; these have not been established in this note.

At order four a genuinely new term is

\[
L_\epsilon^1 A_\epsilon^2 R_\epsilon^1.
\]

Both vectors adjoining the second-order scattering coefficient now move with the cutoff. Strong convergence on fixed vectors and the first-order weighted lemma no longer settle it. A second-order estimate on the same infrared-weighted spaces, or a direct soft-kernel estimate, is the next concrete target. An all-order proof would need the corresponding hierarchy of estimates. The existence of scalar forms on fixed \(\mathcal D_2\) vectors does not provide that hierarchy automatically.

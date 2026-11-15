# Profile covariance obstruction

Status: candidate disproof of the literal pinned proposition, derived on 2026-11-15; awaits review. The obstruction is a relative sign in the normative Definition 5.9, already visible at order \(e^2\). It does not establish a failure of the intended all-order convergence conjecture after a sign repair.

## Source

All references below are to [Duch, arXiv:1906.00940v3, local source](../input/arxiv-1906.00940v3/source/ir_problem.tex).

* Lines 1416–1430, `eq:def_modifiers`: the QED Dollard modifier has Coulomb factor \(\exp(+i e^2 C_\alpha/2)\) for **both** \(\alpha=\mathrm{out},\mathrm{in}\).
* Lines 1490–1497, `eq:mod_S_op`: \(S_\mathrm{mod}=R A_\mathrm{out} S A_\mathrm{in}R^{-1}\), where \(A_\alpha=S^\mathrm{as}_\alpha\).
* Lines 1567–1598, `eq:dfn_intertwiner`: \(V_\mathrm{out}(\eta',\eta)\) has Coulomb factor with sign \(-i\), while \(V_\mathrm{in}(\eta',\eta)\) has sign \(+i\).
* Lines 1798–1803, `eq:S_op_mod_V`: covariance uses \(V_\mathrm{out}(\eta',\eta)S_\mathrm{mod}(\eta)V_\mathrm{in}(\eta,\eta')\). Reversing the incoming profile arguments reverses its phase, so the two specified phases **add with negative sign**.
* Lines 1217–1262, `eq:def_rel_coulomb_phase`, `eq:phi_finite`, `eq:phi_div_limit`: phase definition and logarithmic asymptotic.
* Lines 1937–1944, Theorem `thm:adiabatic_first_second` (A): \(S_\mathrm{mod}^{[1]}(\eta,g_\epsilon)\Psi\to0\) in Hilbert norm. This is independent of renormalization because the first time-ordered product is fixed.

The web HTML also contains the pinned formulas: [Section 5.5](https://arxiv.org/html/1906.00940v3#S5.SS5). The source is decisive; no inferred correction of its signs is used here.

## Admissible choice

Set \(m=1\). This also avoids relying on the apparent dimensional typo in the general-mass coefficient printed in `eq:phi_div_limit`.

Choose \(\varrho_0=0\), \(\varrho_1=\delta_{(1,0,0,0)}\). Restrict to the charge-zero subspace containing one electron and one positron. There \(\widehat\varrho=0\), so \(R=1\). All operators under consideration preserve electric charge. No sector-current estimate or interpretation of the incoming \(R\)-factor typo in the source theorem is needed.

Choose a real even \(h\in C_c^\infty(\mathbb R^4)\) with \(h(0)=1\), and let \(\eta\) be its inverse Fourier transform. Then \(\eta\) is a real even normalized Schwartz profile with compact Fourier support, fitting the simplifying assumptions used in the source’s low-order proof. Set

\[
\eta_\lambda(x)=\lambda^{-4}\eta(x/\lambda),\qquad \lambda>1.
\]

Choose a real even Schwartz switching function \(g\), with \(g(0)=1\). Both profiles and the switching function are admissible. Their Fourier transforms are real and even. Therefore the scalar symplectic phase \(v(\eta_\lambda,\eta,p,q)\) in `eq:dfn_intertwiner_V` is identically zero.

Choose a normalized state

\[
\Psi=\int d\mu_1(p)d\mu_1(q)\,
f(p,q)b^*(\sigma,p)d^*(\tau,q)\Omega,
\]

where \(f\) is smooth, compactly supported, nonzero, and supported in a product of disjoint neighborhoods of two different massive momenta. Then \(\Psi\in\mathcal D_2\), and its inner product is positive definite. Fixed electron and positron spin labels suffice.

## Phase dilation

Write

\[
C_\alpha(\eta,g)
=\int_{H_1^2}:d\rho(p)d\rho(q):\,(p\cdot q)
\Phi_\alpha(\eta,\eta,g,p,q).
\]

The scaling of the smeared half-line currents is

\[
j_\alpha(\eta_\lambda,p;x)=\lambda^{-3}j_\alpha(\eta,p;x/\lambda).
\]

Together with \(D_0^D(\lambda z)=\lambda^{-2}D_0^D(z)\), the changes of variables \(x=\lambda X\), \(y=\lambda Y\) give the exact identity

\[
\Phi_\alpha(\eta_\lambda,\eta_\lambda,g_\epsilon,p,q)
=\Phi_\alpha(\eta,\eta,g_{\lambda\epsilon},p,q).
\]

For \(p\ne q\), define

\[
c(p,q)=\frac{1}{4\pi\sqrt{(p\cdot q)^2-1}}>0.
\]

The source's logarithmic asymptotic then gives

\[
\lim_{\epsilon\downarrow0}
\left[\Phi_\alpha(\eta_\lambda,\eta_\lambda,g_\epsilon,p,q)
-\Phi_\alpha(\eta,\eta,g_\epsilon,p,q)\right]
=-c(p,q)\log\lambda.
\]

This holds for each half-line. For the chosen even profile and switching function, the equality of outgoing and incoming self-phases also follows directly by \(x,y\mapsto-x,-y\).

Define the finite multiplication operator on these compactly supported states by

\[
D=-\log\lambda\int_{H_1^2}:d\rho(p)d\rho(q):\,(p\cdot q)c(p,q).
\]

Then \(C_\alpha(\eta_\lambda,g_\epsilon)-C_\alpha(\eta,g_\epsilon)\to D\). The limit can be smeared on the selected compact support, separated from the diagonal, using the phase estimates underlying `eq:phi_finite`.

On the one-electron–one-positron state, the normal ordered charge-density product counts the two ordered distinct pairs with charge product \(-1\). Thus

\[
(D f)(p,q)=2(p\cdot q)c(p,q)\log\lambda\,f(p,q),
\qquad (\Psi\mid D\Psi)>0.
\]

Under the symmetrized \(:d\rho(p)d\rho(q):\) integral, bilinearity and the symmetry \(\Phi_\alpha(a,b,p,q)=\Phi_\alpha(b,a,q,p)\) imply

\[
\int:d\rho(p)d\rho(q):\,(p\cdot q)
\Phi_\alpha(\eta_\lambda-\eta,\eta_\lambda+\eta,p,q)=D.
\]

The cross terms cancel after \(p\leftrightarrow q\); no unsymmetrized identity for mixed profiles is assumed.

## Exact cutoff identity

Use the abbreviations \(M_\eta=S_\mathrm{mod}(\eta,g_\epsilon)\), \(A_{\alpha,\eta}=S^\mathrm{as}_\alpha(\eta,g_\epsilon)\). In the chosen neutral sector, the exact formal identity is

\[
M_{\eta_\lambda}=U_\epsilon M_\eta W_\epsilon,
\quad
U_\epsilon=A_{\mathrm{out},\eta_\lambda}A_{\mathrm{out},\eta}^{-1},
\quad
W_\epsilon=A_{\mathrm{in},\eta}^{-1}A_{\mathrm{in},\eta_\lambda}.
\]

The photon displacement part of the outgoing ratio converges to \(\exp(eK)\), with

\[
K=\int d\rho(p)d\mu_0(k)
\left[(\widehat\eta_\lambda(k)-\widehat\eta(k))
\frac{p^\mu}{p\cdot k}a_\mu^*(k)-\mathrm{h.c.}\right].
\]

The incoming right ratio converges to \(\exp(-eK)\). These coefficientwise limits through order two follow from the usual zero-mean profile estimate: \(\widehat\eta_\lambda-\widehat\eta=O(|k|)\) and \(p\cdot k\) is bounded below by a positive multiple of \(|k|\) on the compact massive support. The source proves the needed displacement limits in the proof of its intertwiner theorem; their evaluation does not use the disputed sign of the separate Dirac-propagator phase. The scalar displacement-commutator phase vanishes because the two profile Fourier transforms are real and even.

The Coulomb factors in the two exact ratios are both \(\exp(+i e^2D/2)\). Therefore, through order two on these vectors,

\[
U_\epsilon\longrightarrow
\exp(eK)\exp(+i e^2D/2),
\qquad
W_\epsilon\longrightarrow
\exp(-eK)\exp(+i e^2D/2).
\]

Here \(K\) and \(D\) commute because both use mutually commuting massive charge-density operators and \(D\) contains no photon operators.

Suppose any allowed scheme satisfies the requested coefficient limits. In the \(e^2\) coefficient of the exact cutoff identity, the mixed terms involving \(M_\eta^{[1]}\) vanish after pairing. For example,

\[
|(\Psi\mid U_\epsilon^{[1]}M_\eta^{[1]}\Psi')|
\leq \|G(U_\epsilon^{[1]})^*\Psi\|\,
\|M_\eta^{[1]}\Psi'\|\longrightarrow0,
\]

with \(G\) the bounded fundamental symmetry for the Krein pairing; the first factor remains bounded by displacement convergence. The other mixed term is handled by moving the first-order scattering coefficient to the fixed bra; first-order Krein unitarity makes it minus its adjoint. Products of the two first-order ratios are handled by pairing their strongly convergent vectors. Consequently, no passage of a general varying vector through a limiting form is needed.

More explicitly, the ratio coefficients obey

\[
U^{[1]}=K,\quad W^{[1]}=-K,\quad
U^{[2]}=\tfrac12K^2+\tfrac i2D,\quad
W^{[2]}=\tfrac12K^2+\tfrac i2D.
\]

Thus \(U^{[2]}+W^{[2]}+U^{[1]}W^{[1]}=iD\). The displacement terms cancel between the two ratios, leaving the necessary relation

\[
B_{\eta_\lambda}^{[2]}(\Psi,\Psi')-B_\eta^{[2]}(\Psi,\Psi')
=+i(\Psi\mid D\Psi').
\tag{1}
\]

This relation is independent of the second-order normalization: the same \(S^{[2]}(g_\epsilon)\) occurs in both sides of the exact identity, and the first-order coefficient is fixed by the allowed axioms.

## Normative covariance gives the opposite relation

With the source's Definition 5.9 exactly as printed, the corresponding factors are instead

\[
V_\mathrm{out}(\eta_\lambda,\eta)
=\exp(eK)\exp(-i e^2D/2),
\qquad
V_\mathrm{in}(\eta,\eta_\lambda)
=\exp(-eK)\exp(-i e^2D/2).
\]

The incoming sign is negative here because its profile arguments have been reversed. Since \(B_\eta^{[0]}=1\) and \(B_\eta^{[1]}=0\), the required profile covariance gives

\[
B_{\eta_\lambda}^{[2]}(\Psi,\Psi')-B_\eta^{[2]}(\Psi,\Psi')
=-i(\Psi\mid D\Psi').
\tag{2}
\]

Equations (1) and (2) contradict one another for \(\Psi'=\Psi\), because \((\Psi\mid D\Psi)>0\). Thus no complete scheme can satisfy the literal proposition for this admissible sector input. A scheme with divergent coefficient limits already fails; a scheme with the required limits must fail the printed covariance identity.

## Interpretation

Changing \(\mp i\) to \(\pm i\) in the Coulomb factor of Definition 5.9 repairs this specific contradiction. Whether the resulting all-order statement is true is a different, unresolved research question. The source theorem also contains an apparent incoming \(R\)-inverse typo, but the neutral-sector construction above does not depend on it.

The team checked the argument reversal and finite-cutoff phase signs. A related internal inconsistency is visible in the source’s scalar proof, equation (5.84), lines 1674–1685: its last exponent contains \(\eta-\eta'\), and therefore has the opposite sign to the scalar specialization of Definition 5.9 that the following sentence claims it reproduces. The result remains subject to a separately commissioned review, as required by the research entry.

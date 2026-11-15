# BRST reduction and ghost decay

Date: 2026-11-15. Status: exact algebraic reduction and an elementary decay estimate; the all-order interacting-current bound remains open. This note uses the revised [proposition](../input/109-qed-modified-scattering-adiabatic-limit.md). It does not reuse the repaired phase-sign objection.

## Convention

Write \(Q_B=Q_{\mathrm{BRST}}\), reserving \(Q\) for the massive charge. The explicit oscillator relations in the revised proposition give

\[
[Q_B,a_\mu^*(k)]=-k_\mu c_1^*(k),\qquad
[Q_B,a_\mu(k)]=k_\mu c_1(k),\qquad
[Q_B,A_\mu(x)]=i\partial_\mu c(x).
\]

The last formula has an additional factor \(i\) relative to the formula printed in the [source](../input/arxiv-1906.00940v3/source/ir_problem.tex) at line 1916. The calculation below follows the revised explicit definitions. This changes a convention-dependent overall factor in a ghost-source identity; it does not obstruct BRST descent.

All massive densities and currents commute with \(Q_B\). The half-line currents satisfy

\[
\partial_\mu J_{\rm out}^\mu=Q\eta,\qquad
\partial_\mu J_{\rm in}^\mu=-Q\eta,\qquad
\partial_\mu\underline J^\mu=-Q\eta.
\]

The last identity uses both sector mass conditions. Therefore

\[
K_{\rm out}=J_{\rm out}+\underline J,\qquad
K_{\rm in}=J_{\rm in}-\underline J
\]

are exactly conserved operator-valued currents.

## Exact cutoff identity

Suppress the profile argument, and set

\[
L_g=R(g)S^{\rm as}_{\rm out}(g),\qquad
P_g=S^{\rm as}_{\rm in}(g)R(g)^{-1},\qquad
S_{\rm mod}(g)=L_gS^T(g)P_g.
\]

For a Schwartz vector source \(h_\mu\), define

\[
H_s[h]=\int d^4x\,h_\mu(x)K_s^\mu(x)c(x)
\]

and the microscopic current insertion

\[
\begin{aligned}
M^T[g;h]
={}&\sum_{r\geq0}\frac{(ie)^r}{r!}
\int d^4x\,d^4y_1\cdots d^4y_r\;
h_\mu(x)\prod_{j=1}^r g(y_j)\\
&\qquad\times c(x)\,
T\bigl(J^\mu(x),\mathcal L(y_1),\ldots,\mathcal L(y_r)\bigr).
\end{aligned}
\]

This requires no new renormalization family: \(J^\mu\) is already a prescribed sub-polynomial of \(\mathcal L\), and the ghost is a free spectator. Graded Wick expansion gives

\[
[Q_B,T(\mathcal L(x_1),\ldots,\mathcal L(x_n))]
=i\sum_{j=1}^n \partial_\mu c(x_j)
T(J^\mu(x_j),\mathcal L(x_1),\ldots,\widehat{\mathcal L(x_j)},\ldots,\mathcal L(x_n)).
\]

The Ward identity has zero right-hand side for the remaining neutral \(\mathcal L\) arguments. Integration by parts therefore gives

\[
[Q_B,S^T(g)]=eM^T[g;\partial g].
\]

For each dressing exponential, its BRST commutator commutes with the exponent: it contains only a ghost and commuting massive densities. Its Coulomb factor commutes with \(Q_B\). Combining the two half-line divergences inside \(L_g\) and \(P_g\) yields

\[
[Q_B,L_g]=-eL_gH_{\rm out}[\partial g],\qquad
[Q_B,P_g]=-eH_{\rm in}[\partial g]P_g.
\]

Consequently the complete finite-cutoff identity is

\[
\boxed{
[Q_B,S_{\rm mod}(g)]
=eL_g\left(
M^T[g;\partial g]
-H_{\rm out}[\partial g]S^T(g)
-S^T(g)H_{\rm in}[\partial g]
\right)P_g.
}
\]

This displays the microscopic current minus its incoming and outgoing approximants. In particular, there is no leftover endpoint term proportional to \(Q\eta c\).

Let \(h_\mu=\partial_\mu g\), \(h_{\mu,\epsilon}(x)=h_\mu(\epsilon x)\), and define

\[
\mathcal E_\epsilon
=L_{g_\epsilon}\left(
M^T[g_\epsilon;h_\epsilon]
-H_{\rm out}[h_\epsilon]S^T(g_\epsilon)
-S^T(g_\epsilon)H_{\rm in}[h_\epsilon]
\right)P_{g_\epsilon}.
\]

Then \([Q_B,S_{\rm mod}(g_\epsilon)]=e\epsilon\mathcal E_\epsilon\). Assuming property (1), property (3) follows if, for every fixed pair of test vectors and every \(r\),

\[
(\Psi\mid[e^r]\mathcal E_\epsilon\Psi')=o(\epsilon^{-1}).
\]

The derivative source has no condition at the origin. No movement of an unbounded BRST charge through an operator limit is involved: \(Q_B\Psi\) and \(Q_B\Psi'\) are fixed admissible test vectors.

## Profile reduction

The profile intertwiners commute exactly with \(Q_B\), coefficient by coefficient. To see this, put \(d\sigma=d\rho-d\widehat\varrho\). For the Weyl exponent in the proposition,

\[
k_\mu\int d\sigma(p)\,
v^\mu(\eta',\eta,p,k)
=\bigl(\widetilde\eta'(k)-\widetilde\eta(k)\bigr)\int d\sigma(p)=0.
\]

The commutator of \(Q_B\) with the Weyl exponent consequently vanishes. Both remaining exponents contain only massive density operators. Ghost-number commutation is also exact. Hence

\[
[Q_B,V_s(\eta',\eta)]=[Q_{\rm gh},V_s(\eta',\eta)]=0.
\]

If profile covariance has been proved, BRST compatibility at one profile implies it at every profile. This is a reduction of the required analytic work, not a derivation of covariance from scalar convergence.

## Ghost wave-packet estimate

Every term of \(M^T\) or \(H_s\) contains exactly one \(c\) and no other ghost insertion. Thus the inserted ghost has no internal contraction. Between finite-particle ghost states, Wick expansion reduces it to a finite sum of external massless packets

\[
\chi_f(x)=\int_{H_0}d\mu_0(k)\,f(k)e^{\pm ik\cdot x}.
\]

For a radial-angular Schwartz packet, write \(k=r(1,\omega)\) and \(F(r,\omega)=f(r(1,\omega))\). Let \(v^2=1\), \(v^0>0\). Then

\[
a_v(\omega)=v^0-\mathbf v\cdot\omega\geq\delta_v=(v^0+|\mathbf v|)^{-1}>0.
\]

With \(I(s,\omega)=\int_0^\infty rF(r,\omega)e^{irs}\,dr\), two radial integrations by parts give

\[
|I(s,\omega)|\leq \frac{C_F}{1+s^2},
\]

uniformly in \(\omega\). The boundary term at the second integration is proportional to \(F(0,\omega)/s^2\), so no vanishing condition at zero photon energy is needed. Since \(k\cdot(tv+z)=r(ta_v(\omega)+z^0-\mathbf z\cdot\omega)\), the elementary inequality

\[
1+t^2\leq C\delta_v^{-2}(1+|z|)^2
\left(1+|ta_v(\omega)+z^0-\mathbf z\cdot\omega|^2\right)
\]

proves

\[
\boxed{
|\chi_f(tv+z)|\leq
C_F\delta_v^{-2}\frac{(1+|z|)^2}{1+t^2}.
}
\]

Here \(|z|\) is a Euclidean norm. The estimate is uniform on compact sets of massive velocities. Moreover, \(\delta_{p/m}^{-2}=((p^0+|\mathbf p|)/m)^2\) grows only polynomially, so fixed Schwartz massive wave packets absorb it. The argument also applies to spacetime derivatives of \(\chi_f\), replacing \(F\) by a radial-angular Schwartz packet with polynomial momentum factors.

For every fixed Schwartz profile \(\eta\), bounded continuous vector function \(h\), and fixed \(v\), it follows that

\[
\begin{aligned}
I_{s,\epsilon}(v)
={}&\int_{\mathbb R_s}dt\int d^4z\;
\eta(z)\,h_\mu(\epsilon(tv+z))v^\mu\chi_f(tv+z),\\
\sup_{0<\epsilon<1}|I_{s,\epsilon}(v)|
\leq{}&C_F|v|\delta_v^{-2}\|h\|_\infty
\int d^4z\,|\eta(z)|(1+|z|)^2.
\end{aligned}
\]

Dominated convergence gives the limit obtained by replacing \(h_\mu(\epsilon(tv+z))\) with \(h_\mu(0)\). This applies to both half-lines and, after finite-total-variation integration, to every allowed compactly supported sector measure.

When \(h\) has bounded first derivative, the bound \(|h(\epsilon x)-h(0)|\leq C\min(\epsilon|x|,1)\) improves this to

\[
I_{s,\epsilon}(v)-I_{s,0}(v)
=O_K\bigl(\epsilon(1+|\log\epsilon|)\bigr)
\]

uniformly for \(v\) in a compact set \(K\). The logarithm comes from integrating \(t/(1+t^2)\) up to \(t\sim\epsilon^{-1}\). In particular, if \(\partial g(0)=0\), the isolated actual derivative-switching insertion is \(O_K(\epsilon^2(1+|\log\epsilon|))\). Once switching independence has been proved, checking BRST with an even switching function would suffice, so this improvement is available without changing the target.

For ghost states entangled with massive or photon variables, the same estimate applies conditionally in the other variables; the defining Schwartz seminorms supply the polynomial weights needed to integrate them. Thus the isolated asymptotic and sector ghost insertions have well-defined form limits. Their explicit derivative-switching versions are \(O(\epsilon)\).

## Remaining estimate

The preceding bound does not bound \(\mathcal E_\epsilon\) after multiplication by all microscopic and dressing coefficients. In particular, moving a bounded isolated insertion through cutoff-dependent scattering forms would repeat the continuity gap already identified in the earlier unit. The current insertion \(M^T\) still requires control of its long-distance matrix elements, including overlapping soft subgraphs and on-shell massive self-energy subgraphs.

The ghost spectator observation removes a possible independent source of difficulty: there are no ghost loops, no new numerical time-ordered distributions, and no new ghost renormalization condition. It does not imply that every original numerical distribution has only logarithmic growth in this adiabatic scaling. A proof would need either a current-asymptotic estimate for the complete bracket in the boxed identity or a uniform mixed-switching soft power-counting theorem for its coefficients.

The strongest established conclusion of this route is therefore: exact endpoint cancellation, exact profile-intertwiner BRST invariance, and a uniform timelike decay estimate for the free external ghost. All-order BRST descent remains conditional on the displayed \(o(\epsilon^{-1})\) estimate.

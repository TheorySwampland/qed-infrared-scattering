# Fourth-order profile covariance on the generic two-electron channel

Status: derived restricted result, awaiting independent review. The new uniform radiative estimate closes both one-sided third-order terms left open in [the earlier fourth-order profile note](profile-fourth-order.md). Together with the established fourth-order existence result, this proves the actual degree-four profile covariance identity on generic compact two-electron packets with no external photons or ghosts. Profiles and switching functions are restricted here to compact Fourier support. This is not the full fourth-order proposition on \(\mathcal D_2\), and it does not settle the all-order target.

## Statement

Let \(\Phi\) and \(\Psi\) be smooth compact outgoing and incoming two-electron packets, with finite spin sums and no photons or ghosts. On their product massive support require the separation assumptions of [the fourth-order assembly](fourth-order-assembly.md): both same-side pairs and every incoming–outgoing pair have distinct velocities with fixed positive margins. In particular, every direct or exchange incoming–outgoing momentum transfer is uniformly spacelike and bounded away from zero. Fermionic antisymmetrization is retained.

Fix an allowed compact signed sector input and one scheme satisfying the normalization assumptions of that assembly: A.1–A.10, the second-order vacuum and photon normalizations, and zero on-shell electron mass correction in the revised Dirac convention. Let \(\eta,\eta'\) be real Schwartz profiles with \(\widetilde\eta,\widetilde\eta'\in C_c^\infty\). Let \(g\) be real Schwartz with \(g(0)=1\) and \(\widetilde g\in C_c^\infty\).

Then

\[
\boxed{
B^{[4]}_{\eta'}(\Phi,\Psi)
=\sum_{i+j+l=4}
B^{[j]}_\eta\left(
[e^i]V_{\rm out}(\eta,\eta')\Phi,
[e^l]V_{\rm in}(\eta,\eta')\Psi
\right).
}
\tag{1}
\]

Every form entry in (1) exists on the indicated arguments, and the identity is independent of the switching function within the stated class. The degree-four entries use the assembly theorem. The degree-three entries use only the one-photon radiative channel, whose existence and uniform bounds are established in [the radiative calculation](radiative-tree.md) and [its uniform refinement](radiative-uniform.md). Degree-two and lower entries use the established low-order result. No existence assumption for the full degree-three or degree-four form on all of \(\mathcal D_2\) is made.

## Exact coefficient identity

Write

\[
A_\epsilon=S^T_{\rm mod}(\eta,g_\epsilon),\qquad
A'_\epsilon=S^T_{\rm mod}(\eta',g_\epsilon),\qquad
A'_\epsilon=L_\epsilon A_\epsilon R_\epsilon,
\]

where \(L_\epsilon,R_\epsilon\) are the two exact relative-dressing brackets in the revised proposition. Their limiting intertwiners are

\[
L=V_{\rm out}(\eta',\eta),\qquad
R=V_{\rm in}(\eta,\eta').
\]

Use a superscript \(j\) for the coefficient of \(e^j\). The complete degree-four identity has fifteen terms:

\[
\begin{aligned}
A_\epsilon'^4={}&A_\epsilon^4
+L_\epsilon^1A_\epsilon^3+A_\epsilon^3R_\epsilon^1\\
&+L_\epsilon^2A_\epsilon^2
+L_\epsilon^1A_\epsilon^2R_\epsilon^1
+A_\epsilon^2R_\epsilon^2\\
&+L_\epsilon^3A_\epsilon^1
+L_\epsilon^2A_\epsilon^1R_\epsilon^1
+L_\epsilon^1A_\epsilon^1R_\epsilon^2
+A_\epsilon^1R_\epsilon^3\\
&+L_\epsilon^4+L_\epsilon^3R_\epsilon^1
+L_\epsilon^2R_\epsilon^2
+L_\epsilon^1R_\epsilon^3+R_\epsilon^4.
\end{aligned}
\tag{2}
\]

All relative-dressing coefficients preserve every massive momentum and the massive particle content. The final line is therefore diagonal in the massive momenta and has zero matrix element between \(\Phi\) and \(\Psi\). In the preceding line, a microscopic first-order vertex can change at most one of the two electrons; a spectator remains. A first-order pair-creation or annihilation term has the wrong massive content. The fixed gap between every incoming and outgoing massive momentum excludes all four terms. These support exclusions hold at finite cutoff; contracting photons with the relative dressings cannot remove a massive spectator.

Thus only the first two lines of (2) require limits. In the limiting form identity, the same vanishing is also evident from \(B_\eta^{[1]}=0\) and the diagonal massive support of the products multiplying \(B^{[0]}\).

## Relative photon mode

Put \(f=\eta'-\eta\), and on the charge-two subspace put

\[
d\nu=d\varrho_0+2d\varrho_1,
\qquad
dt=d\rho-d\nu.
\]

The limiting first-order generator is

\[
F:=L^1=-R^1
=\int_{H_m}dt(p)\int_{H_0}d\mu_0(k)
\left[
\widetilde f(k)\frac{p^\mu}{p\cdot k}a_\mu^*(k)
-\overline{\widetilde f(k)\frac{p^\mu}{p\cdot k}}a_\mu(k)
\right].
\tag{3}
\]

On a no-photon two-electron vector, its creation coefficient at massive momenta \(p_a,p_b\) is

\[
f_0^\mu(p_a,p_b;k)
=\widetilde f(k)
\left[
\frac{p_a^\mu}{p_a\cdot k}
+\frac{p_b^\mu}{p_b\cdot k}
-\int d\nu(p)\frac{p^\mu}{p\cdot k}
\right].
\tag{4}
\]

This coefficient depends on the massive momenta. It is not a fixed photon mode independent of the electron packet. Since \(\widetilde f(0)=0\), it is bounded at zero photon energy in radial-angular variables. All massive derivatives are bounded on the chosen compact sets, and the sector integral is controlled by compactness and finite total variation. Its photon support is compact.

Let \(f_{\epsilon,L}\) and \(f_{\epsilon,R}\) denote the corresponding first-order cutoff relative modes, with the signs appropriate to \(L_\epsilon^1\) and \(R_\epsilon^1\). The previous profile estimates give, for each finite massive multi-index \(\alpha\),

\[
\left|\partial_p^\alpha(f_{\epsilon,L}-f_0)\right|
+\left|\partial_p^\alpha(f_{\epsilon,R}+f_0)\right|
\leq C_\alpha\min(1,\epsilon/r),
\qquad r=k^0>0,
\tag{5}
\]

on a common compact photon support. Each mode and its massive derivatives are uniformly bounded. At \(r=O(\epsilon)\), this follows by scaling the zero-integral profile numerator and the half-line denominator together. At \(r\gg\epsilon\), the quotient is smooth and an approximate-identity expansion gives \(O(\epsilon/r)\). These bounds apply to the adjoint creation/annihilation coefficients as well.

Only the limiting first coefficients obey \(R^1=-L^1\). No such equality between \(R_\epsilon^1\) and \(-L_\epsilon^1\) is used at finite cutoff.

## One-sided third-order limit

On the generic hard-transfer support, the degree-three term between a two-electron vector and a two-electron-one-photon vector consists of the microscopic radiative tree and its two linear Dollard terms. The sector commutator with the hard Born term vanishes because that term has no photon operator and preserves total charge. All other degree-three terms retain a massive spectator or are diagonal in the massive momenta. Multiplication by (4) or its cutoff version leaves these support statements unchanged.

The uniform radiative result can be expressed as a finite-order estimate on massive test functions. If \(h(p_1,p_2,p_3,p_4;k)\) has the fixed compact massive support and \(\mathcal T_{\epsilon,\sigma}^\mu[k;h]\) denotes the emitted or absorbed photon coefficient after massive testing, then for some finite \(M\),

\[
\left|\mathcal T_{\epsilon,\sigma}^\mu[k;h]\right|
\leq C\max_{|\alpha|\leq M}
\|\partial_p^\alpha h(\cdot;k)\|_\infty,
\qquad 0<r<r_0.
\tag{6}
\]

The constant is uniform in \(\epsilon,r,\hat k\). This dependence on finitely many massive derivatives follows directly from the coarea chart, Taylor difference, and Cauchy-transform estimates in the uniform radiative proof. Photon radial derivatives are not used. In particular (6) applies to cutoff-dependent, massive-dependent photon modes such as (5).

The same estimate, with another finite constant, holds on the remaining compact photon interval \(r_0\leq r\leq K\). The emitting electron denominator is uniformly separated from zero there for sufficiently small switching injections. The exchanged photon can be routed through the nonemitting electron line, where the massive hard-transfer gap bounds its denominator away from the light cone. The coarea charts stay regular. The microscopic contribution is confined to a compact photon set by total momentum conservation; the relative and linear Dollard factors have compact photon support under the present Fourier-support assumptions.

Consider first the moving bra in \((\Phi\mid L_\epsilon^1 A_\epsilon^3\Psi)\). Replacing \((L_\epsilon^1)^*\Phi\) by \((L^1)^*\Phi\) changes its massive test function by the original packet product times the relative-mode difference in (5). Equations (5)–(6) and the photon-shell measure give the bound

\[
\left|
(\Phi\mid L_\epsilon^1A_\epsilon^3\Psi)
-((L^1)^*\Phi\mid A_\epsilon^3\Psi)
\right|
\leq C\int_0^K r\min(1,\epsilon/r)dr
=O(\epsilon).
\tag{7}
\]

The soft interval alone contributes \(O(\epsilon^2)\); the remaining compact interval gives \(O(\epsilon)\). Keeping the finite massive derivatives in (6) is essential because the relative mode is evaluated on the outgoing electron variables, including their coarea shifts. The same estimate handles the incoming mode in \((\Phi\mid A_\epsilon^3R_\epsilon^1\Psi)\).

For the fixed limiting modes, the radiative form limit exists. At \(r>0\), approximate-identity convergence is switching independent. Estimate (6) supplies the integrable radial majorant \(Cr\) near zero, and the hard compact interval is regular. Hence

\[
\begin{aligned}
\lim_{\epsilon\downarrow0}
(\Phi\mid L_\epsilon^1A_\epsilon^3\Psi)
&=B_\eta^{[3]}((L^1)^*\Phi,\Psi),\\
\lim_{\epsilon\downarrow0}
(\Phi\mid A_\epsilon^3R_\epsilon^1\Psi)
&=B_\eta^{[3]}(\Phi,R^1\Psi).
\end{aligned}
\tag{8}
\]

This proves both one-sided limits without assuming a strong third-order limit or uniform boundedness of the third-order operator on a whole Fock domain.

## Second-order and fourth-order entry

The three degree-two terms in (2) have the limits

\[
\begin{aligned}
\lim(\Phi\mid L_\epsilon^2A_\epsilon^2\Psi)
&=B_\eta^{[2]}((L^2)^*\Phi,\Psi),\\
\lim(\Phi\mid L_\epsilon^1A_\epsilon^2R_\epsilon^1\Psi)
&=B_\eta^{[2]}((L^1)^*\Phi,R^1\Psi),\\
\lim(\Phi\mid A_\epsilon^2R_\epsilon^2\Psi)
&=B_\eta^{[2]}(\Phi,R^2\Psi).
\end{aligned}
\tag{9}
\]

The middle line is the weighted bilinear sandwich theorem already proved in [profile-fourth-order.md](profile-fourth-order.md). For the first line, pair the strong limits of \((L_\epsilon^2)^*\Phi\) and \(A_\epsilon^2\Psi\). For the last line, use the strong second-order adjoint limit and the strong relative-dressing limit. The adjoint limit follows from formal unitarity,

\[
(A_\epsilon^2)^*=-A_\epsilon^2+(A_\epsilon^1)^2,
\]

and \((A_\epsilon^1)^2\Phi\to0\), obtained from the compact first-order weighted estimate as recorded in [profile-sector.md](profile-sector.md). Thus no new convergence claim for second-order operators on arbitrary moving vectors is required.

The lower vectors in (9) can contain zero, one, or two photons, correlated with the massive momenta. All relative-dressing coefficients preserve their original compact massive support and the same-side separation. Their photon support is compact here. These are exactly the hypotheses of the prior estimates. On the present generic channel the non-Born second-order terms are excluded by spectator support, or by the impossibility of a hard spacelike electron transfer through a single on-shell photon with a small switching injection. This support observation is compatible with (9), but the identity uses the complete second-order forms rather than silently replacing them by a Born kernel.

Finally, the fourth-order assembly proves the limits of \((\Phi\mid A_\epsilon^4\Psi)\) and \((\Phi\mid A_\epsilon'^4\Psi)\) for the same scheme and for both profiles. Taking the limit of all fifteen terms in (2), using their explicit support vanishing and (8)–(9), gives

\[
\begin{aligned}
B_{\eta'}^{[4]}(\Phi,\Psi)={}&B_\eta^{[4]}(\Phi,\Psi)\\
&+B_\eta^{[3]}((L^1)^*\Phi,\Psi)
+B_\eta^{[3]}(\Phi,R^1\Psi)\\
&+B_\eta^{[2]}((L^2)^*\Phi,\Psi)
+B_\eta^{[2]}((L^1)^*\Phi,R^1\Psi)
+B_\eta^{[2]}(\Phi,R^2\Psi).
\end{aligned}
\tag{10}
\]

Because \(L^*=V_{\rm out}(\eta,\eta')\), this is exactly (1), with all its vanishing terms accounted for.

## Explicit form of the surviving change

The relation can also be written in terms of the linear generator (3) and the two density phases. Define

\[
\Theta=\frac12\int dt(p)dt(p')\,v(\eta',\eta,p,p'),
\]

\[
C_s=\frac{i}{2}\int {:}d\rho(p)d\rho(p'){:}
\frac{p\cdot p'}{m^2}
\Phi_s(\eta'-\eta,\eta'+\eta,p,p'),
\qquad s={\rm out,in}.
\]

The revised intertwiner signs give

\[
L^2=\frac12F^2+\Theta+C_{\rm out},
\qquad
R^2=\frac12F^2-\Theta+C_{\rm in}.
\tag{11}
\]

In particular, the sign of \(C_{\rm in}\) in the second formula is positive: the lower sign in \(V_{\rm in}\) is accompanied by reversing the ordered profile pair. The phases commute with \(F\), since they are functions of commuting charge densities, but they generally do not commute with a hard scattering coefficient.

Let \(A^2,A^3\) denote the limiting forms on the entries just established. Equations (10)–(11) give the shorthand

\[
\boxed{
B_{\eta'}^{[4]}-B_\eta^{[4]}
=[F,A^3]+\frac12[F,[F,A^2]]
+[\Theta,A^2]+C_{\rm out}A^2+A^2C_{\rm in}
}
\tag{12}
\]

when evaluated on \((\Phi,\Psi)\) in this support class. Every product in (12) has the form interpretation specified in the proposition; it is not a claim that \(A^3\) is a globally defined operator. In particular the term \(-FA^2F\) in the double commutator is the two-sided photon contraction controlled by the earlier weighted estimate. Neither \(F\) nor \(\Theta\) can be moved through \(A^2\): their coefficients are evaluated on different incoming and outgoing massive configurations. The sector contribution in (4) must therefore be retained even though the radiative third-order kernel itself is sector independent on this channel.

## Boundary

The result establishes property (2) at order four on the stated channel, using the already established restricted property (1). It does not extend to forward transfer, coincident cross-channel velocities, arbitrary external photon content, or unrestricted massive momentum tails. Compact Fourier support of both profiles is retained to use the completed lower-order moving-vector estimates directly. General Schwartz profiles may be approachable by uniform photon-tail estimates, but that extension is not claimed here. The all-order scheme and the other clauses of the full proposition remain open.

# Schwartz profile and switching in fourth-order channel covariance

Status: derived extension, awaiting independent review. The degree-four profile covariance result of [profile-fourth-order-channel.md](profile-fourth-order-channel.md) holds for arbitrary real Schwartz profiles and arbitrary real Schwartz switching with \(g(0)=1\). The external states remain compact, generic, nonforward two-electron packets with no photons or ghosts. This note removes Fourier-support restrictions by using that particular channel; it does not assert a global infrared-weighted estimate for the second-order operator.

## Statement and input

Keep the compact massive support, uniform same-side velocity separation, spacelike incoming–outgoing transfer gap, sector input, and single renormalization scheme specified in [the channel covariance statement](profile-fourth-order-channel.md). The scheme has the second-order vacuum and photon normalization and the zero electron mass correction in the revised Dirac convention. Let now \(\eta,\eta'\) be any allowed real Schwartz profiles and \(g\) any real Schwartz function with \(g(0)=1\). No Fourier support restriction is imposed.

Then

\[
\boxed{
B_{\eta'}^{[4]}(\Phi,\Psi)
=\sum_{i+j+l=4}
B_\eta^{[j]}\left(
[e^i]V_{\rm out}(\eta,\eta')\Phi,
[e^l]V_{\rm in}(\eta,\eta')\Psi
\right).
}
\tag{1}
\]

All entries in this identity exist on the indicated vectors, and the identity is independent of the switching function. For the degree-four entries use [the generic fourth-order assembly](fourth-order-assembly.md), together with its now available [Schwartz switching extension for the self-ray group](self-energy-tail.md). For lower entries use the established first- and second-order results, the relative-dressing norm limits stated in the proposition, and the channel radiative estimates. The single scheme is unchanged between the two profiles.

Write \(A_\epsilon=S^T_{\rm mod}(\eta,g_\epsilon)\), and let \(L_\epsilon,R_\epsilon\) be the exact relative-dressing factors, so \(A'_\epsilon=L_\epsilon A_\epsilon R_\epsilon\). Their limits are \(L=V_{\rm out}(\eta',\eta)\), \(R=V_{\rm in}(\eta,\eta')\). Superscripts denote coupling coefficients. The complete fifteen-term expansion and its massive support exclusions are unchanged from equation (2) of the preceding note. This proof supplies the missing tail control for its two \(A^3\) terms and three \(A^2\) terms.

## Localize the actual switching injection

Each complete fixed-state term in that degree-four expansion is a continuous homogeneous quartic polynomial in the switching function. Polarizing it gives a tempered scalar distribution in four independent actual switching momenta. This uses the same finite-cutoff distribution construction and localization framework as the source's Theorem 5.8 and Lemma 6.2. The profiles and external packets are held fixed during polarization.

Choose a real even \(\chi\in C_c^\infty(\mathbb R^4)\), equal to one near zero and with support sufficiently small for the hard-transfer and coarea charts. In a complete quartic term replace every switching transform by

\[
\widetilde g_\epsilon(q)\chi(q).
\]

The difference is \(O(\epsilon^N)\) for every prescribed \(N\). Indeed, \(1-\prod_{j=1}^4\chi(q_j)\) is supported away from joint zero, and Schwartz decay beats the finite powers of \(\epsilon^{-1}\) from any tempered seminorm. The same cutoff is used at every occurrence of a given switched vertex; microscopic and matching Dollard contributions are therefore kept together. No identification of distinct switching injections is made.

After \(q=\epsilon s\), each retained factor is

\[
F_\epsilon(s)=\frac{\widetilde g(s)}{(2\pi)^4}\chi(\epsilon s).
\tag{2}
\]

This is a uniformly Schwartz family. It converges to \(\widetilde g(s)/(2\pi)^4\) in Schwartz topology, and its integral tends to \(g(0)=1\). The cutoff need not define another fixed dilated switching function; all estimates below apply directly to this family. Localization is performed on each whole tested coefficient term, before reducing it to a photon contraction. It is not inferred from a bound on an unintegrated photon kernel.

## Uniform relative-mode tail

Set \(f=\eta'-\eta\), so \(\widetilde f(0)=0\). Suppressing a bounded factor of the compact massive momentum, a relative half-line mode has the form

\[
j_{f,\epsilon}(p,k)
=\int d^4s\,F_\epsilon(s)
\frac{\widetilde f(k-\epsilon s)}
{p\cdot(k-\epsilon s)\pm i0}.
\]

The Peetre and Cauchy-transform estimate in [self-energy-tail.md](self-energy-tail.md) gives

\[
j_{f,\epsilon}(p,k)
=\widetilde f(k)j_{0,\epsilon}(p,k)
+O\left(\frac{\epsilon}{r+\epsilon}(1+r)^{-N}\right),
\qquad
|j_{0,\epsilon}(p,k)|\leq\frac{C}{r+\epsilon},
\tag{3}
\]

where \(r=k^0>0\). The estimates hold uniformly on compact timelike momentum sets, for either boundary prescription, and after any fixed number of massive-momentum derivatives. They apply both to (2) and to the unlocalized switching family. Their constants use finite Schwartz seminorms of the fixed switching and profile.

Since \(\widetilde f\) vanishes at zero and is Schwartz,

\[
|\widetilde f(k)|\leq C_N r(1+r)^{-N}.
\]

Equation (3) consequently proves the stronger regular bound

\[
\boxed{
|\partial_p^\alpha j_{f,\epsilon}(p,k)|
\leq C_{\alpha,N}(1+r)^{-N}.
}
\tag{4}
\]

The factors \(r/(r+\epsilon)\) and \(\epsilon/(r+\epsilon)\) cover both the outer and inner soft regions. For every fixed \(k\neq0\), the modes and all massive derivatives converge uniformly on compact massive sets to the stated on-shell relative mode. Thus there is no need to assume pointwise uniform decay of \(\widetilde f(k-\epsilon s)\) in the region \(s\sim k/\epsilon\); its product with the switching transform is controlled before applying the Cauchy estimate.

Integrating compact signed sector measures preserves (4) and the derivative convergence. On the charge-two subspace, the sector measure is \(\nu=\varrho_0+2\varrho_1\). The full relative creation coefficients are finite combinations of the two electron terms and the \(\nu\) integral. They therefore satisfy the same estimate. Their limits are precisely the massive-dependent modes displayed in equation (4) of the preceding note. They are bounded at zero photon energy, rapidly decreasing at infinity, and remain admissible radial-angular Schwartz wave functions after multiplication by the compact electron packets.

## Born spectator reduction of the sandwich

Consider the complete term

\[
(\Phi\mid L_\epsilon^1 A_\epsilon^2 R_\epsilon^1\Psi).
\tag{5}
\]

After actual-injection localization, the only surviving second-order kernel is the hard Born exchange with a photon spectator. This is an exact support statement for sufficiently small fixed injection neighborhoods, not an assertion that Compton scattering is absent from the second-order operator generally.

The reason is as follows. The modifiers preserve each massive momentum. Second-order self-energy, vacuum, photon-polarization, and one-electron Compton terms leave a massive spectator and are excluded by the gap between every incoming and outgoing electron momentum. Fully uncontracted two-vertex terms can place one microscopic vertex on each electron, but then each electron transfer is carried by an on-shell photon. If \(t\) is such an incoming–outgoing massive transfer, compactness gives \(|t|\leq M\) and the support condition gives \(t^2\leq-\kappa\). For sufficiently small actual injection \(q\),

\[
(t-q)^2\leq-\kappa/2<0.
\tag{6}
\]

It cannot equal the square of either sign of an on-shell photon momentum. This exclusion is uniform over all photon energies; no compact profile support enters it. Terms with an intermediate fermion contraction act on one external electron line and retain the other electron as a spectator. The remaining four-electron contraction is the virtual Feynman photon exchange, which is allowed at spacelike transfer and is exactly the hard Born term.

Let \(u_\epsilon^\mu(P_o,k)\) denote the creation coefficient of \((L_\epsilon^1)^*\Phi\), after factoring out the original outgoing electron packet, and let \(v_\epsilon^\nu(P_i,k)\) denote the analogous coefficient of \(R_\epsilon^1\Psi\). Here \(P_o=(p_3,p_4)\) and \(P_i=(p_1,p_2)\); these symbols are pairs of massive momenta, not total four-momenta. The spectator photon contraction produces the smooth massive factor

\[
\Gamma_\epsilon(P_o,P_i)
=-\int_{H_0}d\mu_0(k)\,
g_{\mu\nu}\overline{u_\epsilon^\mu(P_o,k)}
v_\epsilon^\nu(P_i,k).
\tag{7}
\]

The minus sign is the photon Krein pairing. The factors remain evaluated on their different outgoing and incoming massive configurations; they are not commuted through the Born kernel.

Estimate (4) and its massive derivatives show that every differentiated integrand in (7) is bounded by \(C_N(1+r)^{-N}\). The shell measure supplies \(r\,dr\,d\omega\), which is integrable at zero and, with sufficiently large \(N\), at infinity. Dominated convergence, uniform on compact massive sets, therefore proves

\[
\Gamma_\epsilon\longrightarrow\Gamma_0
\quad\text{in every compact massive }C^M\text{ seminorm}.
\tag{8}
\]

The hard Born propagator is smooth for all small actual injections, because its spacelike transfer stays separated from the light cone. Eliminating its total conservation delta by the opposite-pair sum map gives regular coarea charts. Its pairing with the electron packets times \(\Gamma_\epsilon\) consequently converges to the ordinary Born pairing with \(\Gamma_0\): equation (8) controls the varying test function, and the remaining switching integrals are approximate identities with limiting integral one. This limit is switching independent.

Restoring the rapidly vanishing switching complement of the complete term (5) yields

\[
\lim_{\epsilon\downarrow0}
(\Phi\mid L_\epsilon^1A_\epsilon^2R_\epsilon^1\Psi)
=B_\eta^{[2]}((L^1)^*\Phi,R^1\Psi).
\tag{9}
\]

This replaces the earlier compact-profile weighted-space argument for this channel. It proves no new global second-order operator estimate.

## One-sided second-order term

For the left term, the established strong second-order limit on the fixed vector \(\Psi\) and the relative-dressing norm limit give directly

\[
\lim(\Phi\mid L_\epsilon^2A_\epsilon^2\Psi)
=B_\eta^{[2]}((L^2)^*\Phi,\Psi).
\tag{10}
\]

These norm limits hold for the original Schwartz switching and profiles. They do not require the output of \(A_\epsilon^2\) to retain compact massive support.

For the right term, one can avoid assuming a new strong-adjoint estimate with unrestricted tails. Formal unitarity gives

\[
(\Phi\mid A_\epsilon^2R_\epsilon^2\Psi)
=-(A_\epsilon^2\Phi\mid R_\epsilon^2\Psi)
+(\Phi\mid(A_\epsilon^1)^2R_\epsilon^2\Psi).
\tag{11}
\]

The final correction is \(O(\epsilon^N)\) for every \(N\). To prove this, polarize that entire quartic coefficient and localize its actual injections. Here

\[
A_\epsilon^1=i\bigl[\mathcal L(g_\epsilon)
-\mathcal L_{\rm as}(\eta,g_\epsilon)\bigr];
\]

the sector factors cancel in this coefficient. Any term containing an asymptotic vertex is diagonal in the massive variables on that vertex and leaves a spectator. The same is true of two microscopic vertices connected along a single fermion line. The only remaining possibility places one microscopic vertex on each electron. Their photon fields either contract with each other in the ordinary product \(\mathcal L(g_\epsilon)^2\), giving a Wightman photon, or annihilate the two photons supplied by \(R_\epsilon^2\). Each possibility requires an on-shell photon at each microscopic vertex and is excluded by (6). The zero-photon part of \(R_\epsilon^2\) does not change this classification.

Thus the complete quartic correction has no support near joint zero actual injection. Tempered switching localization proves its rapid decay. The distinction between a Wightman and a Feynman contraction is essential: this argument concerns \((A^1)^2\), not the surviving hard Born term in the time-ordered second-order coefficient.

Both factors in the first term on the right of (11) now have established strong limits. With the fixed limiting vector \(R^2\Psi\), the same support argument shows that the corresponding fixed-vector \((A_\epsilon^1)^2\) form tends to zero. Hence the limiting value is exactly

\[
\lim(\Phi\mid A_\epsilon^2R_\epsilon^2\Psi)
=B_\eta^{[2]}(\Phi,R^2\Psi).
\tag{12}
\]

## One-sided radiative term

For \(L_\epsilon^1A_\epsilon^3\) and \(A_\epsilon^3R_\epsilon^1\), localize the whole degree-four term using the common actual-injection cutoff described above. The radiative third-order coefficient then consists of the microscopic hard-transfer emission or absorption tree and its matched linear Dollard terms. Sector commutators with the Born kernel vanish, and the spectator exclusions are uniform over all photon momenta by the same transfer-gap argument.

On \(0<r<r_0\), the [uniform radiative estimate](radiative-uniform.md) bounds the dressed sum by finitely many massive test-function derivatives, with a constant independent of \(r\) and \(\epsilon\). The relative-mode differences converge to zero in these derivatives for every fixed \(r>0\), and equation (4) supplies a uniform bound. The photon pairing is therefore dominated by \(Cr\,dr\,d\omega\) near zero. This proves convergence with the massive-dependent moving relative mode included; no radial photon derivative or operator-norm bound for \(A_\epsilon^3\) is required.

The microscopic radiative term has compact photon momentum support after localization: its conservation delta identifies the signed photon momentum with a difference of compact external massive momenta plus small actual injections. On the remaining finite interval away from zero, its electron and exchanged-photon denominators are uniformly regular, as in the preceding channel proof.

Only the linear Dollard part can retain an unbounded photon momentum. Its coefficient, together with any fixed number of massive derivatives, satisfies

\[
|j_{\eta,\epsilon}(p,k)|
\leq C_N\frac{(1+r)^{-N}}{r+\epsilon}.
\tag{13}
\]

This is the nonzero-integral version of the same Peetre/Cauchy estimate. For \(r\geq r_0\), pairing it with the relative mode (4) and the shell measure gives a rapidly integrable bound. The hard Born factors and coarea Jacobians remain bounded on their compact massive support. Fixed nonzero photon momenta have the switching-independent approximate-identity limits.

Dominated convergence in all three photon regions, followed by restoration of the whole coefficient's switching tail, proves

\[
\begin{aligned}
\lim(\Phi\mid L_\epsilon^1A_\epsilon^3\Psi)
&=B_\eta^{[3]}((L^1)^*\Phi,\Psi),\\
\lim(\Phi\mid A_\epsilon^3R_\epsilon^1\Psi)
&=B_\eta^{[3]}(\Phi,R^1\Psi).
\end{aligned}
\tag{14}
\]

The fixed lower-order form entries on the right exist by precisely this radiative argument. Their photon wave functions have the full Schwartz tails of the profile difference; no compact photon support is inserted into their definition.

## Assembly of the identity

The four terms containing \(A_\epsilon^1\) and the five terms containing \(A^0=1\) in the full expansion vanish by their unchanged massive spectator or diagonal support. Equations (9), (10), and (12) handle all three second-order terms. Equation (14) handles both third-order terms. The fourth-order entries exist for arbitrary Schwartz switching and profiles by the generic assembly with the self-ray tail extension. Taking the limit of the exact finite-cutoff identity therefore gives (1), with no remaining profile or switching support condition.

The explicit commutator form of the change derived in equation (12) of [profile-fourth-order-channel.md](profile-fourth-order-channel.md) remains valid with arbitrary Schwartz profiles. Its generators retain their full sector terms and their separate incoming/outgoing massive-momentum dependence.

The restrictions left in this result are the external particle channel, compact massive packets, and uniform separation from all same-side and cross-channel coincidences and forward transfer. They are stronger than \(\mathcal D_2\). Nothing here extends degree-four existence or covariance to all external states, or proves an all-order result.

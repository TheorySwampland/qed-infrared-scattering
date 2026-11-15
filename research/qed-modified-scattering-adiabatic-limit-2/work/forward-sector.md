# Fourth order sector conjugation through forward transfer

For fixed smooth compact two-electron packets separated from same-side massive coincidence, the entire fourth-order contribution of sector conjugation has a switching-independent form limit, including forward and exchanged-forward transfer. The conclusion holds for every allowed compact finite-variation sector input and every real Schwartz switching function. It uses the same photon, mass and current normalization as the preceding fourth-order work; no sector-dependent counterterm is introduced.

Write the sector-free cutoff product as

\[
\mathcal A_\epsilon
=S^{\rm as}_{\rm out}(\eta,g_\epsilon)
S^T(g_\epsilon)
S^{\rm as}_{\rm in}(\eta,g_\epsilon),
\qquad
R_\epsilon=e^{e r_\epsilon}.
\]

The result concerns

\[
\Delta^{[4]}_{\nu,\epsilon}
=[e^4]\{R_\epsilon\mathcal A_\epsilon R_\epsilon^{-1}
-\mathcal A_\epsilon\}.
\tag{1}
\]

On the charge-two subspace, the sector measure is the fixed signed measure \(\nu=\varrho_0+2\varrho_1\). The limit of (1) is linear plus quadratic in \(\nu\). In particular, differences between any two sector choices have a limit in this channel even before existence of the sector-free fourth-order coefficient has been established.

This assembly and its component derivations are awaiting independent review. It does not prove the missing sector-free forward dispersive coefficient, extend to arbitrary massive Schwartz packets, or settle the all-order proposition.

## Exact commutator reduction

Let \(\mathcal A_{j,\epsilon}=[e^j]\mathcal A_\epsilon\). The finite-cutoff conjugation identity gives

\[
\Delta^{[4]}_{\nu,\epsilon}
=[r_\epsilon,\mathcal A_{3,\epsilon}]
+\frac12[r_\epsilon,[r_\epsilon,\mathcal A_{2,\epsilon}]]
+\frac16\operatorname{ad}_{r_\epsilon}^{3}\mathcal A_{1,\epsilon}.
\tag{2}
\]

All microscopic and asymptotic current coefficients commute with total charge. The generator \(r_\epsilon\) is linear in photon operators and depends on the massive operators only through that charge. Since \(\mathcal A_1\) is also linear in the photon field, its first commutator with \(r_\epsilon\) has no photon operator; the next commutator vanishes. Thus

\[
\operatorname{ad}_{r_\epsilon}^{2}\mathcal A_{1,\epsilon}=0,
\tag{3}
\]

and the last term in (2) is identically zero. The first term only needs the one-photon coefficient of \(\mathcal A_3\); the second only needs the normal-ordered two-photon coefficient of \(\mathcal A_2\). No unbounded charge is passed through a limiting form in this reduction.

For fixed compact \(\nu\), write

\[
r_\epsilon=\int d\mu_0(k)
\{r_{\epsilon,+}^{\mu}(k)a_\mu^*(k)
+r_{\epsilon,-}^{\mu}(k)a_\mu(k)\}.
\]

The half-ray Cauchy estimate, integrated against the total variation of \(\nu\), gives

\[
|r_{\epsilon,\pm}^{\mu}(k)|
\leq\frac{C_N(1+k^0)^{-N}}{k^0+\epsilon}
\tag{4}
\]

on the localized compact switching class, with the corresponding Schwartz-switching version described below. No smooth density of the sector measure is needed. At each fixed \(k\in H_0^+\setminus\{0\}\), the limiting coefficients are

\[
\begin{aligned}
r_{0,+}^{\mu}(k)
&=-\widetilde\eta(k)\int d\nu(p)\frac{p^\mu}{p\cdot k},\\
r_{0,-}^{\mu}(k)
&=+\widetilde\eta(-k)\int d\nu(p)\frac{p^\mu}{p\cdot k}.
\end{aligned}
\tag{5}
\]

The signs follow from the incoming half-line in the prescribed sector operator. The following convergence estimates keep the original photon metric and commutator signs; taking absolute values is only for majorants.

## Complete third-order one-photon kernel

On the stated compact massive supports, the one-photon coefficient of \(\mathcal A_3\), after massive testing, has the bound

\[
|F^{[3]}_{\epsilon,\pm}(k)|
\leq C\left[1+\log_+\frac1{k^0+\epsilon}\right]^N
\quad(0<k^0<r_0).
\tag{6}
\]

Its graph families are exhausted at this order by:

* the interparticle-exchange group, with all modifier placements, controlled in [forward-radiative-uniform.md](forward-radiative-uniform.md);
* the intrinsic one-electron photon-chord self/vertex group with a spectator, controlled in [marked-self-ray.md](marked-self-ray.md), including its finite reference phase;
* a closed charged-loop polarization group, whose marked estimate is derived next;
* a disconnected normalized vacuum bubble multiplying the first-order modified coefficient.

The fixed joint normalization is used in the second, third and fourth families. A loop with an odd number of photon vertices vanishes by charge conjugation. There is no additional four-fermion-one-photon local counterterm. Fermion exchange gives a finite sum with the prescribed signs.

At each fixed nonzero real \(k\), the first two families also have ordinary switching-independent limits. In the exchange group, the microscopic inelastic shell excludes zero transfer at fixed emitted-photon energy; its elastic radiative projection has the integrable grouped endpoint-current difference. In the same-ray group, the fully microscopic emission has empty support for small switching; the remaining Compton/Weyl terms have regular fixed-energy coarea limits, and the ordered zero-photon self and first-order terms vanish as shown in the marked-self note. These observations use the support and grouping from those proofs, not a limit inferred from the bound (6) alone.

### Marked polarization

The normalized two-current numerical kernel is analytic near zero and has

\[
\Pi_{\mu\nu}(\ell)
=(\ell_\mu\ell_\nu-g_{\mu\nu}\ell^2)\ell^2a(\ell^2),
\qquad \Pi(\ell)=O(|\ell|^4).
\tag{7}
\]

This is the same fixed photon condition as in [forward-polarization.md](forward-polarization.md). For the fully microscopic marked three-vertex term, choose independent vacuum relative, vacuum total, and charged endpoint-total injections \(A,B,T\), so that

\[
\ell=k-\epsilon A,
\qquad q=k-\epsilon B,
\qquad p_{\rm in}=p_{\rm out}+k-\epsilon T.
\tag{8}
\]

The exact massive shell forces \(k^0\leq C\epsilon\) on the compact charged support. Scaling \(k=\epsilon K\), the loop tensor supplies \(\epsilon^4\), the adjacent virtual photon \(\epsilon^{-2}\), and the final massive shell \(\epsilon^{-1}\). Thus the tested output is \(O(\epsilon)\). The total variables \(B,T\) are independent: the photon boundary value and charged delta are separate tensor coordinates after a smooth energy change. There is no extra photon-shell delta in this fully microscopic term.

For a one-Weyl placement, integrate the internal real photon with the total conservation delta. When its orientation is opposite to the marked photon, it has momentum \(q=k-\epsilon B\), leaving exactly one shell condition

\[
\theta(q^0)\delta(q^2),
\qquad q^2=-2\epsilon k\cdot B+\epsilon^2B^2.
\tag{9}
\]

The marked photon is already a parameter on \(H_0\); no second delta in that parameter is introduced. Symmetrizing the two vacuum slots gives

\[
\Pi_{\rm sym}
=\frac12\{\Pi(k-\epsilon A)
+\Pi(k-\epsilon(B-A))\}.
\tag{10}
\]

The ray endpoint depends on \(B\) and its own injection, not on the relative variable \(A\), so this exact slot symmetry survives. On \(k^2=0\), the first Taylor term in (10) is proportional to \(\epsilon(k\cdot B)k_\mu k_\nu a(0)\). The retained second real shell gives

\[
2\epsilon k\cdot B=\epsilon^2B^2.
\]

Consequently, for \(C\epsilon\leq r=k^0\leq r_0\),

\[
\Pi_{\rm sym}=O(\epsilon^2r^2).
\tag{11}
\]

The shell (9) costs \(1/(\epsilon r)\), with a nonzero derivative in a component of \(B\), and the Weyl coefficient costs \(1/r\). Their product is \(O(\epsilon)\). For \(r=O(\epsilon)\), direct independent-injection scaling gives \(\epsilon^4\epsilon^{-2}\epsilon^{-1}=\epsilon\), including the real-shell tip. Same-orientation photons are confined to that inner region. Thus the complete marked polarization family is uniformly \(O(\epsilon)\) in the soft region and tends to zero at each fixed nonzero photon momentum.

At large \(r\), the Taylor bound is \(\epsilon^2\) times a fixed polynomial in \(r\), not necessarily \(\epsilon^2r^2\). The profile in the one-Weyl endpoint absorbs that polynomial. Up to \(r\leq c/\epsilon\), the loop invariants remain in the analytic neighborhood used in (7). Above that scale, Schwartz profile decay supplies arbitrary powers of \(\epsilon\); the loop threshold is a nondegenerate relative-injection coordinate with derivative of size \(\epsilon r\geq c\). Its finite distribution-order losses are polynomial and are absorbed by the same decay. This is the marked version of the tail argument in the polarization note.

The disconnected two-vertex vacuum bubble is analytic at zero injection and, after the vacuum central normalization and scalar covariance, starts at degree at least six. Its scalar switched coefficient is \(O(\epsilon^2)\), after the overall four-dimensional delta. It multiplies the first-order modified coefficient, since scalar vacuum factors commute with the modifiers. It is therefore harmless in (6) and has no fixed nonzero-photon limit.

## First sector commutator

The vacuum photon contraction in \([r_\epsilon,\mathcal A_{3,\epsilon}]\) is a finite signed sum of

\[
\int d\mu_0(k)\,
g_{\mu\nu}\,
r_{\epsilon,\pm}^{\mu}(k)F^{[3],\nu}_{\epsilon,\mp}(k).
\tag{12}
\]

The exact relative signs are fixed by (2) and the oscillator commutator. From (4) and (6), a common soft radial majorant is

\[
C\frac{r}{r+\epsilon}
\left[1+\log_+\frac1{r+\epsilon}\right]^Ndr.
\tag{13}
\]

It is dominated on \((0,r_0)\) by an integrable constant times \(1+|\log r|^N\). Its \(r\leq\epsilon\) portion is \(O(\epsilon(1+|\log\epsilon|)^N)\). For every fixed \(r>0\), both factors in (12) have the switching-independent limits just described. Dominated convergence therefore removes switching in the complete soft integral.

The complementary photon region is also controlled. The microscopic marked exchange has bounded real-photon energy on compact massive packets and small actual injections. The remaining terms contain either an external profile factor or a contracted Weyl photon of comparable energy, giving arbitrary inverse powers of photon energy against the polynomial hard kernels. The distant polarization threshold is treated after the slot symmetry as above. No extra term is left at the real-photon origin or at large photon energy.

Thus the first commutator in (2) has a switching-independent limit. This limit is linear in \(\nu\).

## Second sector commutator

The two-photon part has the exact reference decomposition

\[
\mathcal A_{2,2\gamma}
=E_{2,2\gamma}+[XE_1+E_1Y]_{2\gamma},
\qquad
E_1=S_1-U_1=A_1,
\quad E_{2,2\gamma}=S_{2,2\gamma}-U_{2,2\gamma}.
\tag{14}
\]

The frozen Gaussian dressed coefficient has no two-photon term. Coulomb phases at this order are photon independent and do not enter (14).

Let \(K_X=[r_\epsilon,X]\), \(K_Y=[r_\epsilon,Y]\), and \(K_E=[r_\epsilon,E_1]\). These have no photon operators and commute with \(r_\epsilon\). The original massive operator order is retained in the exact identities

\[
\operatorname{ad}_{r_\epsilon}^{2}(XE_1)=2K_XK_E,
\qquad
\operatorname{ad}_{r_\epsilon}^{2}(E_1Y)=2K_EK_Y.
\tag{15}
\]

On compact massive supports, \(K_X,K_Y=O(1+|\log\epsilon|)\), with each required finite massive seminorm. The photon in \(E_1\) has energy \(O(\epsilon)\) and a bounded wave function; its contraction with one sector coefficient gives

\[
K_E=O(\epsilon^2\epsilon^{-1})=O(\epsilon).
\tag{16}
\]

Hence all terms in (15) vanish as \(O(\epsilon(1+|\log\epsilon|))\). This also handles the possibility that the other Weyl photon is hard: its entire integral is already contained in \(K_X\) or \(K_Y\).

For the massive tree part of \(E_{2,2\gamma}\), first consider \(r,r'=O(\epsilon)\). Its recoil subtraction gives \(E_{2,2\gamma}=O(\epsilon^{-1})\), as established in the radiative notes. Two sector coefficients cost \(\epsilon^{-2}\), and the two real-photon measures supply \(\epsilon^4\). The full inner contribution is therefore

\[
O(\epsilon).
\tag{17}
\]

Outside that core, only Compton orientation survives. Compact massive on-shell kinematics makes the two photon energies comparable. Eliminate the initial massive spatial momentum and use the remaining shell to solve for one photon radius. Its derivative is a timelike energy-velocity difference bounded away from zero. With the effective switched photon momenta retained, the sum of the two Compton orders is \(O(1)\), by the exact identity (14) of [forward-radiative-uniform.md](forward-radiative-uniform.md). The resulting measure is proportional to \(r\,dr\,r'\) times smooth bounded angular factors. The two sector coefficients contribute \(1/(rr')\), leaving

\[
C\,dr.
\tag{18}
\]

Each small common dyadic photon shell of size \(\rho\) contributes \(O(\rho)\). This bound is summable and shows that the entire region below a fixed small \(\delta\) is \(O(\delta)\), uniformly as the cutoff is removed. The frozen full-ray two-photon reference has no nonzero hard real-photon support. Double emission, double absorption and disconnected one-vertex pairs are confined to the inner core and obey (17) or a stronger bound.

For fixed nonzero Compton photon energies, ordinary mass-shell coarea gives the limiting coefficient, with every switching Fourier factor contributing its value at zero spacetime point. Large photon energies are comparable on compact massive tests; the two sector profiles give Schwartz decay. The radial coarea remains nondegenerate, and the remaining rational tree factors have only polynomial growth. Dominated convergence therefore gives a finite, switching-independent double contraction of the massive tree part.

The remaining two-photon vacuum-polarization term has two sector Weyl endpoints. Its slot symmetrization is exactly the two-endpoint mechanism in [forward-polarization.md](forward-polarization.md); the sector weights depend on the two real photon momenta and do not break that symmetry. On an outer shell of size \(\rho\gg\epsilon\), the symmetrized tensor is \(O(\epsilon^2\rho^2)\), the remaining broadened energy shell costs one inverse \(\epsilon\), and the two ray weights and massless coarea yield an \(O(\epsilon\rho)\) shell bound. The inner ball contributes \(O(\epsilon^2)\). Its hard and profile tails are those already controlled by the polarization argument. This double contraction tends to zero.

Thus the second commutator in (2), including its factor \(1/2\), has a switching-independent limit. Its potentially nonzero part is the finite coherent Compton contraction; it is quadratic in \(\nu\). No product of unpaired coincident photon-shell deltas has been assigned a limit.

## Schwartz switching and the resulting form

The compact-switching estimates above preserve independent vertex injections and their polarized permutations, with finite test-seminorm bounds. At fixed nonzero real-photon variables, each switching Fourier factor contributes its integral. The vanishing bounds at the photon origin and the regular complementary limits therefore give the same answer for every normalized diagonal compact Fourier switch. Polarization of this homogeneous fourth-order coefficient, as in [soft-factor.md](soft-factor.md), yields a constant local point value on compact joint tests. Slot symmetrization is applied to the full polarized vacuum coefficient; no symmetry is imposed on an isolated unsymmetrized vacuum assignment.

The coefficient (1) is a fixed scalar tempered distribution in its four actual injections: it is a finite difference of the finite-cutoff modifier products on \(\mathcal D_1\), with the fixed external packets tested. The local-to-Schwartz lemma in [scaling-tail.md](scaling-tail.md) consequently extends its point value to arbitrary Schwartz switching. Equivalently one may first use polarization of the normalized diagonal switching family, as in [soft-factor.md](soft-factor.md), and then apply that lemma. This step is made only after assembling the complete sector contribution; an individual shrinking photon region is not substituted for its fixed distribution.

Denote the two limits proved above by \(L_\nu^{[4]}(\Psi,\Phi)\) and \(Q_\nu^{[4]}(\Psi,\Phi)\), retaining the second commutator's \(1/2\). Then

\[
\boxed{
\lim_{\epsilon\downarrow0}
(\Psi\mid\Delta^{[4]}_{\nu,\epsilon}\Phi)
=L_\nu^{[4]}(\Psi,\Phi)+Q_\nu^{[4]}(\Psi,\Phi),
}
\tag{19}
\]

with \(L_\nu\) linear and \(Q_\nu\) quadratic in the compact signed measure \(\nu\), and independent of the switching shape. The limits are defined by the convergent kernel pairings above; the singular coefficients (5) need not define a limiting generator on Fock space. Formula (19) is an assertion about the actual prescribed sector operator, not about an independently chosen coherent regulator.

The result closes the sector part of the compact two-electron fourth-order assembly through forward transfer. It does not assert convergence of \(\mathcal A_{4,\epsilon}\) itself. The forward off-shell current/self group and the remaining global-domain and higher-order tasks are unaffected by this sector calculation.

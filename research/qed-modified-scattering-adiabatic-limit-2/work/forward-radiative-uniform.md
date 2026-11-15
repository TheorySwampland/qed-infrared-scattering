# Uniform forward radiative exchange

The complete order-three group with one external real photon and one photon contraction joining the two different electron lines has a logarithmic bound through the joint soft and forward region. This includes its microscopic, mixed Weyl, pure Weyl, and Coulomb placements with their prescribed weights. For compact smooth incoming massive packets and compact separated outgoing massive momenta, after testing the massive variables,

\[
\boxed{
|\mathcal B^{[3]}_{\epsilon,\rm ex}(h)|
\leq C\left[1+\log_+\frac1{r+\epsilon}\right],
\qquad h=r(1,\omega),\quad 0<r<r_0.
}
\tag{1}
\]

Constants are uniform in the photon direction and through the forward and exchanged-forward transfer diagonals. The bound first follows for bounded compact Fourier switching tests and then extends to Schwartz switching. It is stronger than the shrinking-photon norm estimate used for the \(1+3\) cut. The derivation awaits independent review.

The group in (1) excludes the intrinsic one-electron radiative self-energy/vertex loop with a spectator. That same-line marked-loop group requires a separate mass-normalized matching argument; the joint \(s=1\) power estimate alone does not give (1). Thus (1) is not yet asserted for the entire order-three coefficient. No smoothness assumption is made on an unextended forward Born amplitude.

## Exact radiative projection of an exchange

Keep outgoing electron momenta \(p,p'\) in a fixed compact separated set. Let \(h\) be the emitted photon, \(k\) the interparticle transfer, and use the independent injections of [forward-radiative.md](forward-radiative.md):

\[
r_1=h-\epsilon Q_0,
\qquad r_2=k-\epsilon Q_1,
\qquad r'_2=-k-\epsilon Q_2.
\]

The incoming momenta are \(P=p+r_1+r_2\) and \(P'=p'+r'_2\). The emitting-line shell and denominators are

\[
C=2p\cdot(r_1+r_2)+(r_1+r_2)^2,
\qquad A_i=2p\cdot r_i+r_i^2.
\]

On \(C=0\),

\[
A_2=-2(p+r_2)\cdot r_1-r_1^2.
\tag{2}
\]

The two microscopic photon orders must be kept together. Applying the Dirac equation at their actual external endpoints gives the leading current at \(p\) in one order and at \(P\) in the other; the remaining numerators contain a component of \(r_1\). The radiative projection keeps the exact elastic transfer and its on-shell endpoint \(p+r_2\):

\[
\begin{aligned}
\mathcal P_{\rm rad}L
={}&\delta(A_2)\,
\overline u(p)\gamma^\nu u(p+r_2)\\
&\times\left\{
\frac{2p^\mu}{2p\cdot r_1+i0}
-\frac{2(p+r_2)^\mu}{2(p+r_2)\cdot r_1-i0}
\right\},
\end{aligned}
\tag{3}
\]

with the incoming packet evaluated on that elastic transition. Orienting the line oppositely gives the equivalent transposed spinor expression. The spectator-line exact shell, virtual photon propagator, and its current remain untouched.

Formula (3) is the negative of the corresponding linear-Dollard external-photon contribution multiplying the **bare** exact one-exchange kernel. The endpoint signs and \(i0\) prescriptions are those established in [radiative-uniform.md](radiative-uniform.md). The incoming density acts at \(p+r_2\); it is not commuted through the transfer. A profile factor \(\widetilde\eta(r_1)\) multiplies the actual projection, and its difference from one will satisfy the same remainder bound.

## Two vanishing boundaries on an outer exchange shell

Put

\[
\lambda=\max(r,\epsilon),\qquad
h=\lambda\alpha n,\qquad
\epsilon=\lambda s,\qquad
n=(1,\omega),\qquad \max(\alpha,s)=1.
\tag{4}
\]

This physical parameter set has two parts: \(s=1,\ 0\leq\alpha\leq1\), and \(\alpha=1,\ 0\leq s\leq1\). It never requires the uncontrolled simultaneous point \(\alpha=s=0\).

For an outer transfer shell write

\[
k=\rho K,\qquad t=\lambda/\rho\leq1,
\qquad U=\alpha n-sQ_0,
\quad V=K-tsQ_1,
\quad W=-K-tsQ_2,
\tag{5}
\]

where \(K\) is in a fixed annulus. Define

\[
B=2p\cdot V+\rho V^2,
\quad a=2p\cdot U,
\quad d=a+\rho tU^2,
\quad b=2(p+\rho V)\cdot U+\rho tU^2.
\]

Using (2), the normalized microscopic emitting line has the form

\[
\mathcal L_{\rho,t}
=\delta(B+tb)
\left\{\frac{N_1}{d+i0}-\frac{N_2}{b-i0}\right\}.
\tag{6}
\]

Its normalized projection is (3), with \(\delta(B)\), the exact elastic spinor current and packet, and the two denominators \(a+i0\) and \(2(p+\rho V)\cdot U-i0\). Smooth factors from the other line are included when comparing the two tested kernels.

The microscopic-minus-projected expression vanishes on two distinct boundaries:

* At \(t=0\), the real-photon injection vanishes while the transfer \(\rho V\) remains exact. The actual endpoints, packet, and shell then equal the transported projection. This is a soft endpoint identity at fixed elastic recoil.
* At \(\rho=0\), all recoil vanishes, but every normalized injection and \(t\) is retained. The two leading Dirac numerators coincide. The identity

\[
\delta(B+ta)
\left\{\frac1{a+i0}-\frac1{a-i0}\right\}
=-2\pi i\,\delta(a)\delta(B)
\tag{7}
\]

then makes (6) equal to the projection. In particular, the pole delta is included; it is not replaced by a principal value.

The uniform distribution-family argument from the preceding forward note applies with the parameters \((\alpha,s)\) in (4). If \(s\) is bounded below, the real pole has an independent switching-energy coordinate. When \(t\) tends to zero, the two exchange shells use independent massive normals in \(K\); their constrained annulus is spacelike, so it does not meet the photon pole. For \(t\) bounded below, the independent switching energies separate both shell deltas and the selected intermediate pole from the photon distribution. If \(s\) is small, then \(\alpha=1\), and \(p\cdot U\) is bounded away from zero on the compact test support: the real pole is absent. The same compact coordinate cover therefore works uniformly through \(s=0\). Dirac numerators and shifted packets are smooth multipliers in this family.

Let \(\mathcal F(\rho,t;\alpha,s)\) denote the full normalized difference, including the spectator shell and photon factor. Its two zeros give

\[
\mathcal F(\rho,t;\alpha,s)
=\rho t\int_0^1du\int_0^1dv\,
\partial_\rho\partial_t\mathcal F(u\rho,vt;\alpha,s)
=O_{\mathcal D'}(\rho t).
\tag{8}
\]

The derivatives are bounded in one fixed finite test seminorm on the compact parameter set. The unnormalized shell has prefactor \(\lambda^{-1}=(\rho t)^{-1}\), as in equation (10) of the preceding note. Thus (8) gives \(O(1)\) per outer transfer shell. Summing \(\lambda\leq\rho\leq\rho_0\) gives at most \(1+|\log\lambda|\).

The profile correction also vanishes on both boundaries: \(\widetilde\eta(\rho tU)-1=O(\rho t)\). Its quotient by \(\rho t\) is a smooth bounded multiplier. It therefore gives the same shell bound without changing either prescribed profile or endpoint order.

## Inner transfer region

For \(|k|\lesssim\lambda\), put \(k=\lambda K\) on a fixed ball including zero.

If \(s\) is bounded below, the independent switching coordinates separate the two massive shells and the selected intermediate denominator from the photon distribution on the whole ball. The normalized microscopic and projected kernels agree at zero recoil. Their difference is \(O_{\mathcal D'}(\lambda)\), which cancels the raw \(\lambda^{-1}\) scaling. This gives an \(O(1)\) inner contribution.

For small \(s\), \(\alpha=1\). The microscopic inelastic shell relation implies that a nonzero real photon cannot be emitted with zero transfer. More explicitly, its first constraint contains \(2p\cdot n>0\), whereas the remaining terms tend to zero if \(|K|+s\to0\). Thus \(|K|\geq c>0\) on the microscopic support. The second shell makes the transfer spacelike there, uniformly for small \(s,\lambda\). The microscopic inner integral is then a regular constrained integral. Grouping the two endpoint currents supplies its recoil factor \(\lambda\).

The elastic projection can still reach \(K=0\). Its denominators are bounded away from zero in this regime, and its grouped endpoint current satisfies

\[
\frac{p^\mu}{p\cdot U}
-\frac{(p+\lambda V)^\mu}{(p+\lambda V)\cdot U}
=O(\lambda|V|),
\qquad V=K-sQ_1.
\tag{9}
\]

After the raw \(\lambda^{-1}\) factor is removed, the remaining numerator is \(O(|V|)\). On \(|K|\gg s\), the two elastic shells reduce the exchange to its transverse plane; the numerator is \(O(|\kappa|)\), making \(d^2\kappa\,|\kappa|/|\kappa|^2\) integrable. On \(|K|\lesssim s\), rescale \(K=sL\). The photon factor, two shell deltas, and four-dimensional measure have marginal combined degree, while \(V=s(L-Q_1)\) supplies an extra \(s\). Independent switching coordinates control this scaled inner distribution. Its contribution is \(O(s)\), hence bounded uniformly as \(s\downarrow0\).

The microscopic and projected inner terms are therefore both bounded after grouping the endpoint current. This proves an \(O(1)\) bound for the inner difference throughout (4). Transfer momenta outside the fixed forward neighborhood satisfy the nonforward estimate from [radiative-uniform.md](radiative-uniform.md), with fixed constants. The exchanged-forward pairing is obtained by relabeling the electron lines with its original Fermi sign.

Consequently the connected microscopic tree plus its external-real-photon linear-Dollard exchange terms obey (1), before the remaining colored placements are added.

## Exact association of the remaining placements

Suppress coupling powers and write the linear modifiers as \(X\) for out and \(Y\) for in, and their quadratic Coulomb exponents as \(C_o,C_i\). They commute with the linear modifiers because all asymptotic density coefficients commute. They do not in general commute with the microscopic scattering kernel. If

\[
G(e)=e^{eX}S(e)e^{eY},
\]

the actual cutoff product gives the exact identities

\[
A_1=S_1+X+Y,
\qquad
A_3=G_3+C_oA_1+A_1C_i.
\tag{10}
\]

This is why the finite-cutoff first-order coefficient must remain in the Coulomb terms. Replacing it by its zero limit before multiplication would not prove a uniform estimate.

Use the frozen commuting-ray reference \(U=T\exp(ieA(gJ_o+gJ_i))\). Its photon-normal-ordered form is

\[
U=:e^{eZ}:e^{e^2T},\qquad Z=U_1=-X-Y.
\tag{11}
\]

Here \(T\) is the complete Wick-contracted zero-photon coefficient of \(U_2\), including its causal phase; it is not only the Magnus phase. Since its density coefficients commute,

\[
U_{2,0\gamma}=T,
\qquad U_{2,2\gamma}=\tfrac12:Z^2:,
\qquad U_{3,1\gamma}=ZT.
\]

For each chosen interparticle exchange color, the reference of the already paired Feynman block is identically zero:

\[
I_U=U_{3,1\gamma}+X_{\rm real}T+TY_{\rm real}
=ZT+(X_{\rm real}+Y_{\rm real})T=0.
\tag{12}
\]

The equality uses the component of \(Z\) carrying the selected real photon. It retains the original operator order and does not move a density through a microscopic recoil kernel.

Put

\[
E_1=S_1-U_1=A_1,
\qquad E_{2,2\gamma}=S_{2,2\gamma}-U_{2,2\gamma}.
\]

After extracting the paired Feynman block, the remaining colored terms are exactly:

* the contractions of a virtual Weyl endpoint with \(E_{2,2\gamma}\), on either side;
* the one-photon contractions in \(\tfrac12X^2E_1+XE_1Y+\tfrac12E_1Y^2\);
* \(C_oE_1+E_1C_i\).

To check the overlap, replace \(S_{2,2\gamma}\) by its reference plus \(E_{2,2\gamma}\), and \(S_1\) by \(U_1+E_1\) in the explicit expansion of \(G_3\). The pure cubic modifier terms and the remaining reference terms sum to \(-I_U=0\), by (11)–(12). This fixes the quadratic Weyl and Coulomb weights, including cases in which the external photon is supplied by a modifier. No commuting abstract forest projection is assumed.

## Two-photon recoil remainder

The virtual Weyl contractions with \(E_{2,2\gamma}\) are bounded uniformly in (4).

When \(r\lesssim\epsilon\), scale both real photon momenta and the two microscopic injections by \(\epsilon\). Compact massive on-shell kinematics confines the contracted real photon to energy \(O(\epsilon)\). The total-shell energy and one selected intermediate electron denominator are independent coordinates in the two switching energies. Their delta/Cauchy product is a smooth distribution family in the recoil \(\epsilon\). At zero recoil the sum of the two photon orders equals the full-ray two-photon reference. The identities are, respectively,

\[
\begin{aligned}
\delta(a-b)\left\{(a+i0)^{-1}-(b-i0)^{-1}\right\}
&=-2\pi i\delta(a)\delta(b),\\
\delta(a+b)\left\{(a+i0)^{-1}+(b+i0)^{-1}\right\}
&=-2\pi i\delta(a)\delta(b).
\end{aligned}
\tag{13}
\]

They cover Compton and two-emission routing and retain the pole deltas. Subtracting that frozen value gains one recoil power against the raw \(\epsilon^{-2}\) scaling. Thus \(E_{2,2\gamma}=O(\epsilon^{-1})\) after the switching and massive test. A virtual Weyl coefficient costs \(\epsilon^{-1}\) and its photon measure supplies \(\epsilon^2\), giving an \(O(1)\) contraction. Disconnected emissions give the same gain from \(S_1S_1-U_1U_1=E_1S_1+U_1E_1\).

When \(\epsilon\ll r\), the full-ray reference with the external photon has empty support. Only the Compton routing can survive, with the contracted photon energy comparable to \(r\). Keep switching momenta inside the effective photon momenta \(\ell_{\rm out},\ell_{\rm in}\). The exact two massive shells give

\[
p_{\rm in}=p_{\rm out}+\ell_{\rm out}-\ell_{\rm in},
\qquad
2p_{\rm out}\cdot(\ell_{\rm out}-\ell_{\rm in})
=-(\ell_{\rm out}-\ell_{\rm in})^2=O(r^2).
\tag{14}
\]

Each eikonal denominator has size \(r\), so their grouped difference is \(O(1)\). The spinor numerator remainder has the same bound. Crucially, no \(O(\epsilon)\) mismatch is discarded before (14); that would create an unjustified \(\epsilon/r^2\) bound. The radial energy coarea for the contracted photon has derivative bounded away from zero. Its measure contributes one power of its energy, cancelling the \(1/|k|\) Weyl coefficient. The contracted result is again \(O(1)\).

## First-order remainder and Coulomb term

For compact scaled switching support, the first-order remainder \(E_1=A_1\) has pointwise bounded wave functions and finitely many bounded massive derivatives on the compact set. Its emitted or absorbed real photon has energy at most \(C\epsilon\). This is the delta-recoil estimate used in [forward-cut-tail.md](forward-cut-tail.md).

If \(E_1\) supplies the external photon, a contraction of the other two Weyl factors, or a Coulomb multiplier, is at most \(O(1+|\log\epsilon|)\). Such a term is supported at \(r\lesssim\epsilon\), where this is bounded by the right side of (1).

If the external photon is supplied by a Weyl factor, its coefficient is \(O((r+\epsilon)^{-1})\). The photon contracted against \(E_1\) has energy \(O(\epsilon)\); its measure, its remaining Weyl coefficient, and the bounded first-order remainder give

\[
\epsilon^2\,\epsilon^{-1}\,O(1)=O(\epsilon).
\]

The result is bounded by \(C\epsilon/(r+\epsilon)\leq C\). The actual massive shifts in \(E_1\) stay inside a fixed compact separated set. These estimates therefore apply to both placements of the Coulomb factor and to every ordering of the quadratic Weyl terms without commuting them through \(E_1\).

This completes the compact-switching proof of (1) for the entire interparticle exchange color. The two-photon and first-order remainder bounds also allow a virtual Weyl endpoint integrated against any fixed compact finite-variation sector measure; that extension does not introduce a Coulomb self-pair. It does not replace the intrinsic one-electron loop matching.

## Schwartz switching

The estimate can be extended at the level of this finite colored coefficient, with fixed compact massive input and output regions. Its finite-cutoff Wick terms map \(\mathcal D_1\) into \(\mathcal D_1\) by the same termwise construction as source Theorem 5.8. Fix a particle component and a compact radial-angular output region. The map from a joint switching test to its output wave function restricted to that region is continuous in every fixed \(C^m\) norm.

Here is the required justification, rather than an inference from a scalar form bound. The output is smooth by the finite-cutoff domain assertion. If switching tests converge in Schwartz space and their restricted wave functions converge in \(C^m\), testing against compact external Fock wave packets identifies the limit with the output of the limiting switching test, using operator-valued distribution continuity. The graph of the map into this Banach \(C^m\) space is therefore closed. The closed-graph theorem supplies a finite switching seminorm bound. The argument applies to each finite Wick contraction group and to their colored sum.

Consequently the complement of a small fixed actual-injection neighborhood contributes \(O(\epsilon^L)\) in the output \(C^0\) norm, for arbitrary \(L\), uniformly for \(0\leq r\leq r_0\). This handles the output tails needed here without assuming compact Fourier support.

On the retained part, decompose the three normalized Fourier switching tests into dyadic annuli \(R_i\), put \(M=\max_iR_i\), and rescale every switch to the common scale \(\tau=\epsilon M\). As in [forward-cut-tail.md](forward-cut-tail.md), each rescaled compact test has

\[
\|f_{i,R_i,M}\|_{C^m}\leq C_{m,L}M^{4+m}R_i^{-L}.
\tag{15}
\]

The compact estimate uses \(\lambda_M=\max(r,\tau)\), so its logarithm is no larger than \(1+\log_+(1/\max(r,\epsilon))\). Its test dependence is in finite seminorms, as in every distribution-family estimate above. Summing the three dyadic indices with \(L>12+3m\) absorbs all narrow-support derivative losses in (15). The localized sum thus satisfies (1), and the superpolynomial actual-injection tail preserves it. No individual dyadic switch is required to have integral one.

The same argument applies to absorption by reversing the signed external photon momentum and retaining the corresponding boundary prescriptions. Crossing is used only to organize the signs; the small-\(s\) Compton and no-emission arguments are repeated with the physical incoming/outgoing photon labels exchanged.

## Use in the fourth-order boundary term

Multiplying (1) by one sector ray coefficient of size \(C/(r+\epsilon)\) gives the integrable radial majorant

\[
C\frac{r}{r+\epsilon}
\left[1+\log_+\frac1{r+\epsilon}\right]dr.
\tag{16}
\]

The region \(r\leq\epsilon\) contributes \(O(\epsilon(1+|\log\epsilon|))\). A profile-difference kernel vanishing at the photon origin requires still less singular control. Thus the exchange-colored part creates no surviving soft boundary layer in these fourth-order products, including forward transfer.

The exact finite-part angular commutator in [forward-radiative.md](forward-radiative.md) is consistent with this result, but (1) is proved using the actual shell displacement and the ordered microscopic/modifier association. The common-scheme one-electron radiative self/vertex group remains a separate requirement for claiming this bound for the complete third-order scattering coefficient.

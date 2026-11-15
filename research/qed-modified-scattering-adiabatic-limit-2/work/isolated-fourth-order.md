# Isolated charged-line contribution at fourth order

The complete isolated fourth-order one-electron coefficient has a finite limit on compact massive packets. Its soft and local photon-chord part is the Gaussian coefficient \(c_2^2/2\), where the actual second-order phase is \(c_2=i/(8\pi)\). The entire coefficient is not generally that scalar: an incoming and an outgoing hard modifier photon can scatter through the ordinary Compton kernel. This gives a finite ordered two-Weyl Compton form.

The massive vacuum-polarization insertion in a self photon tends to zero with the same fixed normalization. On two-electron packets, the product of the two separate isolated one-loop groups is also present. These are form limits before sector conjugation. The derivation awaits independent review.

## Group and result

Let \(\Psi,\Phi\) be compact smooth one-electron packets without photons. Include every order-four photon-chord contraction, every microscopic/incoming/outgoing Weyl placement, and the compatible local counterterm forest. A spectator electron may be tensored with the identity. There is no normal-ordered Coulomb self-pair. Disconnected vacuum coefficients retain their separate vacuum normalization.

Write the coupling-free outgoing and incoming inverse-Weyl generators as \(X_\epsilon,Y_\epsilon\), and the microscopic coefficients as \(S_{j,\epsilon}\). Define the ordered form
\[
\mathcal H_\eta(\Psi,\Phi)
=\lim_{\epsilon\downarrow0}
(\Psi\mid X_\epsilon S_{2,2\gamma,\epsilon}Y_\epsilon\Phi)_{\rm Compton}.
\tag{1}
\]
The subscript selects one incoming real modifier photon and one outgoing real modifier photon, contracted with the actual two-photon microscopic kernel. Definition (1) fixes the sign, Krein contractions, density arguments, and operator order from the original series. No uncut limiting Weyl generator is asserted to exist as a Hilbert-space operator.

The isolated photon-chord coefficient is
\[
\boxed{
B^{[4]}_{\rm iso,ch}(\Psi,\Phi)
=-\frac1{128\pi^2}(\Psi\mid\Phi)
+\mathcal H_\eta(\Psi,\Phi).
}
\tag{2}
\]
The polarization-in-self-photon family adds zero. The fixed mass/current polynomial is allocated between the chord and polarization families with its provenance, leaving the total scheme unchanged. An individual unrenormalized graph or dyadic cell is not independently declared mass zero.

The hard form is allowed by
\[
p+k=p'+k',\qquad p^2=p'^2=m^2,\qquad k^2=k'^2=0,
\tag{3}
\]
with \(p'\ne p\). A photon-free Fock component of a dressed one-electron state need not have a scalar scattering coefficient. Thus (2) is not a claim that the proper self-energy exponentiates.

## Independent final shell and proper defect

For the proper four-vertex microscopic self block, choose three independent relative injections and the total \(B\). After one massive momentum is tested, the remaining shell is
\[
\delta((p+\epsilon B)^2-m^2)
=\epsilon^{-1}\delta(2p\cdot B+\epsilon B^2).
\tag{4}
\]
Its energy derivative stays nonzero on the compact massive support. It costs one switching power, independently of the relative self variables.

Use the full-energy estimates of [self-ray-analytic.md](self-ray-analytic.md) and the actual mixed reconstruction of [self-ray-all-order.md](self-ray-all-order.md). The degree-two defect estimate is a positive-energy projected statement. Complementary ports retain the ordinary full-matrix bound and gain a soft factor from an adjoining propagator, or are killed by the external on-shell projector.

After all lower mass/current forests and matched jets have been included, subtract the new proper defect's joint Taylor polynomial through degree one. The result obeys
\[
\mathcal R_4(\epsilon\mathbf A)
=O_{\mathcal D'}\!\left(\epsilon^2(1+|\log\epsilon|)^N\right).
\tag{5}
\]
This uses every independent injection. On ordered photon scales \(\rho_1\leq\rho_2\) with \(\rho_1\gg\epsilon\), Taylor's integral formula uses the defect's second residual derivative, of scale degree zero. The finite dyadic sums add logarithms. The omitted value and first-derivative tails have degrees two and one. If \(\rho_1=O(\epsilon)\), the fixed inner photon distributions and independent cumulative energy coordinates give the proper degree-two bound directly. The full photon-energy integrations are part of these estimates.

Equation (4) converts (5) into \(O(\epsilon(1+|\log\epsilon|)^N)\). Packet shifts and the exact shell displacement obey the same finite-seminorm estimate.

The constant jet is fixed by mass normalization. Its complete kinetic/current addback, including the symmetric switching derivative and lower mass products, has the form
\[
\mathscr D_g=Z(g)^{1/2}\mathscr D_{\rm ref}Z(g)^{1/2},
\qquad Z=1+e^2z_1g^2+e^4z_2g^4+\cdots.
\tag{6}
\]
The order-four product \(z_1g^2V_{\rm ref}^{[2]}\) is included. Its identification with the actual mass forest is established in [self-jet-induction.md](self-jet-induction.md) and [local-ray-jet.md](local-ray-jet.md). The inverse has \(Z^{-1/2}\) at both ends. On the whole isolated line both endpoints are remote, where \(g=0\) and \(Z(0)=1\). The jets therefore cancel. There is no finite hard endpoint at which a field-renormalization factor survives. Apply this identity before photon contraction, so that its mixed current partners and matrix order are retained.

## Reducible word and mixed reconstruction

For two completed one-loop blocks separated by an empty photon prefix, use the relative injection of each block, the cumulative serial total, and the final total \(B\). This is a triangular change from the original four injections. Shifting a later relative variable by the earlier cumulative total keeps its base electron momentum on shell without identifying it with a serial or final total.

A one-loop nonlocal defect after its joint degree-one jet is removed is \(O(\epsilon^2\log^N\epsilon)\); an ordinary mass-subtracted proper reference block is \(O(\epsilon\log^N\epsilon)\). A product containing one defect, one ordinary block, one serial propagator, and (4) therefore has size
\[
\epsilon^2\,\epsilon\,\epsilon^{-1}\epsilon^{-1}
\times(1+|\log\epsilon|)^N
=O(\epsilon(1+|\log\epsilon|)^N).
\tag{7}
\]
Two defects improve this. Local products are the coefficientwise expansion of (6), including the mass overlap. The proper Gaussian two-loop kernel is retained; it is not replaced by the square of its proper one-loop kernel.

The colored reconstruction sums MM, MA, AA and local mass placements before integrating a softer reference. For a persistent hard mixed component, the marginal softer face is the complete Gaussian prefix, not a single virtual self pair. Subtracting it gains the softer scale ratio; its addback is a bounded complete reference coefficient. This is the explicit mechanism in [self-ray-all-order.md](self-ray-all-order.md), including opposite mixed orientations and soft endpoints before hard mixed endpoints.

The reconstruction is used with regular attachments at the retained harder scale. A surviving hard Compton kernel is kept as such an attachment; it is not replaced by a zero-transfer local self jet.

## Gaussian coefficient and literal quartic expansion

The complete straight-line reference satisfies
\[
D_oU_{\rm ren}D_i=c_\epsilon(e)\,1,\qquad
c_\epsilon(e)=\exp(e^2c_{2,\epsilon}),\qquad
c_{2,\epsilon}\longrightarrow\frac{i}{8\pi}.
\tag{8}
\]
The ordinary Weyl commutator is retained, as calculated for the actual revised conventions in [full-line-self-phase.md](full-line-self-phase.md). Identifying two otherwise distinguishable self colors gives
\[
[e^4]c_\epsilon=\frac12c_{2,\epsilon}^2
\longrightarrow-\frac1{128\pi^2}.
\tag{9}
\]
Equation (9) is used after the microscopic remainder and its actual local/mixed forest have been matched. No numerical Coulomb self-pair is inserted.

Let \(U_j\) be the reference coefficients and \(E_j=S_j-U_j\), with the jets first organized by (6). Subtraction in the literal quartic series gives
\[
\begin{aligned}
A_4-[e^4](e^{eX}Ue^{eY})
={}&E_4+XE_3+E_3Y\\
&+\tfrac12X^2E_2+XE_2Y+\tfrac12E_2Y^2\\
&+\tfrac16X^3E_1+\tfrac12X^2E_1Y
+\tfrac12XE_1Y^2+\tfrac16E_1Y^3 .
\end{aligned}
\tag{10}
\]
Take its photon-vacuum component only after this identity is formed.

* The proper and reducible zero-photon \(E_4\) part vanishes by (5)–(7).
* The one-photon microscopic \(E_3\) has support \(r\leq C\epsilon\). After its complete self/current jet is combined, the bare marked-defect estimate proved within [marked-self-ray.md](marked-self-ray.md) is \(O((1+|\log\epsilon|)^N)\). One Weyl mode costs \(\epsilon^{-1}\), its photon measure supplies \(\epsilon^2\), and the contraction vanishes as \(O(\epsilon\log^N\epsilon)\). This does not identify the full modified third-order coefficient with a bare kernel.
* \(E_{2,0\gamma}=O(\epsilon\log^N\epsilon)\) on the two exact massive shells. Its quadratic Weyl contraction grows at most logarithmically, so it vanishes. This is the bare difference \(S_{2,0\gamma}-U_{2,0\gamma}\), not the nonzero dressed particle phase.
* \(E_1\) has a bounded real-photon wave function supported at \(r\leq C\epsilon\). Its contraction with one Weyl factor gives \(O(\epsilon)\); the other two factors contribute at most a logarithm.
* In \(E_{2,2\gamma}\), two modifiers on the same side require two-photon emission or absorption by a single free electron. Equal-mass kinematics confines both photons to \(O(\epsilon)\). The two-photon recoil estimate \(E_{2,2\gamma}=O(\epsilon^{-1})\), the two Weyl coefficients \(O(\epsilon^{-2})\), and their measures \(O(\epsilon^4)\) give \(O(\epsilon)\).
* With one modifier on each side, the genuine Compton routing survives. This is precisely (1).

All density orderings and shifted massive arguments in these estimates remain those of (10). In particular, the hard real-photon region has only the \(X S_{2,2\gamma}Y\) placement: same-side two-photon absorption/emission is excluded there, and the microscopic one-photon third-order coefficient has no hard support.

## Integrable Compton boundary

Up to the fixed overall vertex convention already specified by (1), the limiting two-order Dirac kernel is
\[
\mathcal C^{\mu\nu}
=\overline u(p')\left[
\gamma^\mu\frac{\slashed p+\slashed k+m}{2p\cdot k}\gamma^\nu
+\gamma^\nu\frac{\slashed p-\slashed k'+m}{-2p\cdot k'}\gamma^\mu
\right]u(p).
\tag{11}
\]
It is contracted with the outgoing and incoming ray modes at their actual massive endpoint momenta, with (3). Definition (1) may be used throughout to avoid changing the scattering-amplitude phase convention.

Compact massive input and output support makes \(r,r'\) comparable near zero. At finite switching, \(r'\leq C(r+\epsilon)\) and its reverse hold. There is no region with one photon much harder than both the other and the switch.

For \(r,r'\gg\epsilon\), retain all injections in the effective photon momenta before using the massive shells. The exact intermediate denominators satisfy
\[
A_1+A_2=-2\ell_1\cdot\ell_2.
\tag{12}
\]
The two leading numerators agree; (12) cancels their inverse-energy terms, and the nonleading numerator is \(O(r)\). Thus the complete Compton amplitude is \(O(1)\). This is the exact finite-switch cancellation used in [forward-radiative-uniform.md](forward-radiative-uniform.md), rather than an estimate after setting the injections to zero.

Use spatial conservation to set \(p'=p+k-k'\). The remaining energy delta is a radial coarea in \(r'\), with derivative bounded below by \(1-|\mathbf v_{p'}|>c\) on the packet support. The two photon measures contribute \(r\,dr\,r'\); the two ray coefficients cost \((rr')^{-1}\). Including the bounded Compton amplitude gives
\[
C\,dr\,d\Omega\,d\Omega'.
\tag{13}
\]
Therefore the photon region below \(\delta\) is \(O(\delta)\), uniformly in \(\epsilon\). Its switching ball was already bounded by \(O(\epsilon)\) in (10). On a fixed nonzero region the electron denominators and coarea are regular and converge to (11). At large photon energies, two Schwartz profile factors absorb the polynomial kernel growth; the compact massive support still controls the coarea.

This proves the existence of (1) with an ordinary integrable soft boundary. Its profile dependence and possible off-diagonal massive support cannot be absorbed into a local mass or kinetic normalization.

The contracted kernel is not identically zero. For \(m=1\), take \(p=(1,0,0,0)\), \(k=(1/2,0,0,1/2)\), \(k'=(1/3,1/3,0,0)\), and \(p'=(7/6,-1/3,0,1/2)\). These satisfy (3). With the usual positive-energy spinors normalized by \(\overline uu=2m\), direct contraction of the bracket in (11) with \(p'_\mu p_\nu\) gives the spin matrix
\[
\frac{\sqrt{39}}{39}
\begin{pmatrix}-7&4\\-4&-7\end{pmatrix}.
\tag{13a}
\]
The ray denominators multiply this by nonzero scalar factors. Profile and packet supports localized around this configuration therefore give a nonzero off-diagonal form. The fixed common vertex phase omitted in (11) does not affect this conclusion.

A time-local auxiliary profile can be used when proving the Gaussian and proper-block estimates. Returning to the actual spacetime profile is done through the exact finite-cutoff Weyl multiplication formula. Its mode difference is bounded at the photon origin, as in [marked-self-ray.md](marked-self-ray.md). In the quartic expansion the surviving hard changes are exactly the cross and quadratic changes of the two ray modes in (1); the soft boundary is controlled by (13). The quadratic scalar reference still has the actual universal limit \(c_2\), hence the same square (9). Thus the auxiliary profile does not discard a finite hard dressing remainder or change the profile in the final formula.

## Polarization inserted in a self photon

Keep independent bubble relative and total injections,
\[
q_1=q,\qquad q_2=q+\epsilon B_\gamma,\qquad
\ell=q+\epsilon A_\gamma,
\]
as well as the electron relative and final total injections. The existing photon normalization gives
\[
\Pi_{\mu\nu}(\ell)
=(\ell_\mu\ell_\nu-g_{\mu\nu}\ell^2)\ell^2a(\ell^2)
=O(|\ell|^4).
\tag{14}
\]
The proper microscopic self shell has degree \(4-4+4-1=3\): measure, two photon propagators, (14), and one electron propagator. Its full-energy residual derivative bounds are
\[
\|\partial_u^jH_\rho\|
\leq C\rho^{3-j}(1+|\log\rho|)^N,\qquad j\leq2.
\tag{15}
\]
On a spatial band the off-cone energy region contributes
\(\rho^3\int_\rho^\delta u^{-1-j}du\). The massive negative-energy/pair region has the proper charged cut gap and contributes \(O(\rho^3)\) in the required boundary-value seminorm. Large energy is integrable.

The hard complement has the same cut gap, with its bubble and overall-self local extension forests retained. Finite polynomial spatial moments suffice for the two residual derivatives; the exponential spatial estimate for a connected fermion chord graph is not imported to this graph, which has a separate closed fermion component.

Extract the complete constant and linear joint jet. Its assigned mass value vanishes, and its symmetric kinetic insertion cancels by the full-line endpoint identity. The outer Taylor remainder is \(O(\epsilon^2\rho\log^N\rho)\); the actual inner proper part and omitted jet tails are \(O_{\mathcal D'}(\epsilon^3\log^N\epsilon)\). After (4), the microscopic branch vanishes. This is a distributional point expansion, not an assertion of unrestricted pointwise smoothness across nearby real thresholds.

For MA, the real photon differs from the other photon only by \(O(\epsilon)\). The massive shell forces its energy to \(O(\epsilon)\), and the branch is \(O(\epsilon^2)\). For AA, retain the two vacuum-vertex assignments. The exact symmetrization in [forward-polarization.md](forward-polarization.md) gives
\[
\Pi_{\rm sym}=O(\rho^4(\epsilon/\rho)^2)
\]
on the two real shells. Their overlap costs only \(\rho/\epsilon\), leaving \(O(\epsilon\rho)\) on an outer shell and \(O(\epsilon^2)\) in the inner ball. The profile-controlled hard tail also vanishes. No Coulomb endpoint attaches to this numerical two-current kernel. Thus the polarization self group contributes zero, including its mixed and pure modifier placements.

## Two isolated particles and switching tail

The product of the two separate isolated one-loop groups is
\[
c_2^2 I=-\frac1{64\pi^2}I.
\tag{16}
\]
There is no \(1/2\) for two different physical lines. Each same-line two-loop group contributes (2), with the other electron a spectator. Their combined isolated contribution is therefore
\[
2c_2^2I+\mathcal H_{\eta,1}+\mathcal H_{\eta,2}
=-\frac1{32\pi^2}I+\mathcal H_{\eta,1}+\mathcal H_{\eta,2}.
\tag{17}
\]
The actual spin permutation and fermionic exchange pairing are imposed on the two-electron packets. Interparticle photon contractions, the forward vertex/self exchange group, and sector conjugation are not counted again here.

The completed colored groups are fixed tempered distributions in their actual injections. Their compact-test limits and positive remainder powers extend to arbitrary Schwartz switching by [scaling-tail.md](scaling-tail.md). Equation (13) supplies the separate uniform small-photon tail for the ordered Compton form. Every use of the tail lemma is after the reference, mass, and endpoint placements have been reconstructed.

The result is existence and decomposition (2), not a pure scalar formula for the complete isolated group. It closes these compact-packet fourth-order contributions while leaving the separate sector and massive-domain arguments to the full assembly.

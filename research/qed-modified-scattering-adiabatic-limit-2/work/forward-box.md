# Forward box reconstruction with the prescribed reference

The constrained two-exchange forest can be reconstructed as an actual modified box/crossed-box group. The reconstruction retains the microscopic Feynman boundary values, so it also controls the dispersive part that a unitarity cut does not determine. The finite reference acts by multiplication on the incoming/outgoing kernel, with the two sets of momentum arguments kept distinct. It is not a composition of two ordinary angular Born operators.

The derivation below is **awaiting independent review**. Its scope is the exchange-only fourth-order group on smooth compact two-electron packets separated from same-side massive coincidence. Each photon contraction joins the two different charged particle lines. The group includes its mixed Weyl, pure Weyl, and Coulomb terms, with the coefficients prescribed by the modifier. Vertex/self corrections to one exchanged photon, vacuum polarization, sector conjugation, and other particle channels are separate groups.

## Colored coefficient and endpoint order

First distinguish the two charged lines, postponing the fermion exchange pairing. Give the two interparticle photon contractions different colors \(1,2\). An endpoint can be microscopic, incoming asymptotic, or outgoing asymptotic. Include every placement, every microscopic order along either charged line, and every quadratic Coulomb placement belonging to those colors.

Let \(M_e\) be the complete one-color coefficient and \(M_{12}\) the coefficient with both labeled colors. Let \(I\) denote the identity transition of the two charged lines. These symbols denote tested kernels, with independent switching tests at all endpoints. The physical coefficients after equal-color identification are

\[
B_2=M_e,\qquad B_4^{\mathrm{ex}}=\frac12 M_{12}.
\tag{1}
\]

The factor \(1/2\) removes the artificial photon labeling. Endpoint assignments within each color retain the factors already fixed in [fourth-order-pair.md](fourth-order-pair.md). In particular, the two endpoint assignments cancel the quadratic exponential's \(1/2!\); no additional sign or factorial is chosen here.

For a one-color reference define the unintegrated Schur operation \(\mathfrak\Gamma_e\). It multiplies a transition kernel \(H(p',p)\) by the complete Gaussian one-color reference kernel at its actual incoming momenta \(p=(p_1,p_2)\) and outgoing momenta \(p'=(p'_1,p'_2)\). The color's own photon and switching variables have not yet been integrated. The hard kernel has only its own switching variables.

The exact Gaussian identity in [virtual-matching.md](virtual-matching.md) cancels the same-side pair terms. After the reference color is integrated, the operation is

\[
(\Gamma_{e,\epsilon}H)(p',p)
=b_{e,\epsilon}(p',p)H(p',p).
\tag{2}
\]

At equal normalized switching tests its limit is

\[
b_\eta(p',p)
=-i\sum_{a\ne c}
d_{\mathrm{adv}}\bigl(j_{o,a}(p'_a),j_{i,c}(p_c)\bigr).
\tag{3}
\]

The sum selects the cross-particle pairs, not same-line self pairs. All charge and photon normalization factors in \(d_{\mathrm{adv}}\) are those in the pinned modifier. Outgoing densities act on \(p'\); incoming densities act on \(p\). Thus (2) is a Schur product, not left multiplication by a diagonal outgoing function alone and not \(H\) composed with an angular integral operator.

The advanced-support estimate gives convergence of \(b_{e,\epsilon}\) with every finite number of momentum derivatives on compact massive sets. It is uniform through \(p'_a=p_a\), including the forward diagonal. A momentum partition is permissible only if its regular complement is retained; the advanced-support proof is applied to the full reference first.

## Exact reconstruction and contact

Define the unintegrated colored forests

\[
\begin{aligned}
F_e&=M_e-\mathfrak\Gamma_e I,\\
F_{12}
&=M_{12}-\mathfrak\Gamma_1M_2
-\mathfrak\Gamma_2M_1
+\mathfrak\Gamma_1\mathfrak\Gamma_2I.
\end{aligned}
\tag{4}
\]

The two reference colors have independent integration variables. Their Schur multipliers commute at a fixed pair \((p',p)\); this does not commute a density through a recoil kernel. Direct substitution gives the identity

\[
M_{12}
=F_{12}+\mathfrak\Gamma_1F_2
+\mathfrak\Gamma_2F_1
+\mathfrak\Gamma_1\mathfrak\Gamma_2I.
\tag{5}
\]

Only now integrate each independent reference color. Once the limits justified below are taken, put \(F_4=\frac12 F_{12}\) after equal-color identification. Equations (1), (4), and (5) give

\[
\boxed{
B_4^{\mathrm{ex}}
=F_4+\Gamma_\eta B_2
-\frac12 b_\eta(p,p)^2 I.
}
\tag{6}
\]

Equivalently the last two terms are \(\Gamma_\eta F_2+\frac12b_\eta(p,p)^2I\). These are the same formula because \(F_2=B_2-b_\eta(p,p)I\).

Equation (6) fixes the explicit Gaussian diagonal contact. Keeping only two singly-soft subtractions would miss it. The diagonal coefficient depends on the specified profile and endpoint order; it is not a freely chosen extension of an off-forward logarithm. The remaining \(F_4\) is defined by the actual causal forest, including any finite diagonal contribution generated by that limit.

## Microscopic projection

The fully microscopic term in \(M_{12}\) is the box/crossed-box sum, before a cut or a loop-energy principal-value replacement. On one electron line, set

\[
A_i=2p\cdot r_i+r_i^2,\qquad
C=2p\cdot(r_1+r_2)+(r_1+r_2)^2.
\]

Its scalar attachment sum contains

\[
\delta(C)\left\{\frac1{A_1+i0}+\frac1{A_2+i0}\right\}.
\tag{7}
\]

The Dirac numerator and all spin labels remain in their original order. When color \(1\) is softer, the exact leading projection is

\[
\delta(A_2)\,
\overline u(p+r_2)\gamma^\nu u(p)
\left\{
\frac{2p^\mu}{2p\cdot r_1+i0}
-\frac{2(p+r_2)^\mu}{2(p+r_2)\cdot r_1-i0}
\right\}.
\tag{8}
\]

This is the transported projection proved in [forward-nested.md](forward-nested.md). In particular the outgoing endpoint is \(p+r_2\), and the larger color's actual switching injection remains in \(r_2\). Freezing either would leave a nonsummable smaller-scale term.

The leading projections of the mixed terms are obtained by the same endpoint identity at their microscopic endpoints; their asymptotic endpoints already have the ray form. Their contractions remain Wightman contractions with the original operator order. Adding the pure Weyl and Coulomb placements gives exactly \(\mathfrak\Gamma_1\) times the complete remaining one-color transition. Thus, as a normalized scale-face identity,

\[
P_1 M_{12}=\mathfrak\Gamma_1 P_1M_2.
\tag{9}
\]

This identity is stronger than an identification of the bare box's singular part. It groups all branches of the projected color and keeps the other color's exact recoil. When the other color is purely asymptotic, its remaining transition is diagonal and the same identity applies. When it is mixed with only one microscopic endpoint, its zero-switching on-shell massive transition by a nonzero real photon has empty support; the corresponding hierarchy-face identity is zero on both sides.

At the common zero-recoil face, applying

\[
\delta(a_1+a_2)
\left\{\frac1{a_1+i0}+\frac1{a_2+i0}\right\}
=-2\pi i\,\delta(a_1)\delta(a_2)
\tag{10}
\]

to each two-endpoint microscopic line gives the two independent Gaussian colors. No product of opposite-prescription electron denominators is introduced on a single constrained line. Equations (9)–(10), with their mixed placements, make the forest (4) vanish on each singly-soft face and on the common recoil face.

## Complete-branch distribution estimate

Here is the extension from the fully microscopic forest to the complete colored group. Use a small fixed common photon-momentum neighborhood, and in the ordered sector write

\[
k_1=trK_1,\qquad k_2=rK_2,\qquad
\epsilon=tr s,\qquad
0\leq r\leq r_0,\quad0\leq t,s\leq1.
\tag{11}
\]

Initially \(K_i\) lie in fixed annuli and all normalized switching injections lie in a fixed compact set. Integrate each outgoing massive momentum against its smooth packet. A line with microscopic endpoints retains its actual final mass-shell delta, as in (7); a line with no microscopic endpoint retains its identity transition.

There are only three line types, according to its number \(m\) of microscopic endpoints:

| \(m\) | Factors on that line | Maximum scale cost |
| --- | --- | --- |
| \(0\) | Two asymptotic endpoint denominators | \((tr)^{-1}r^{-1}\) |
| \(1\) | One final shell delta and one asymptotic denominator | \((tr)^{-1}r^{-1}\) |
| \(2\) | One final shell delta and one selected intermediate propagator | \((tr)^{-1}r^{-1}\) |

In the last row, selecting the harder intermediate propagator produces an extra nonnegative ratio power. The two photon distributions, whether Feynman, symmetric Coulomb, or Wightman, each have degree \(-2\). With the two momentum measures the maximal normalization is therefore marginal, exactly as in the fully microscopic calculation. There are no negative hierarchy-ratio powers hidden by a mixed placement.

The normalized branches are smooth distribution families on the closed parameter cube. The nontrivial boundary checks are as follows.

* If switching survives on a scale class, the independent endpoint injections make that line's final shell function, intermediate denominator when present, and asymptotic denominators independent coordinates. Photon distributions remain fixed factors in their own momenta.
* With zero switching, a line with a single microscopic endpoint and a Wightman photon has no nonzero-null on-shell transfer between equal-mass future particles. Hence this case has empty support on the corresponding scale face.
* If a line has two microscopic endpoints and a Wightman photon, an active intermediate electron pole would make that photon's transfer a difference of two on-shell equal-mass momenta. It cannot be nonzero null. Thus the photon-shell conormal cannot meet an active adjacent massive pole. If both photons are Wightman, the same argument excludes either intermediate pole; the remaining final-shell constraint is a submersion in their radial variables because the final massive momentum is timelike.
* If the virtual photon alone has an active pole, the same equal-mass argument excludes an adjacent active intermediate pole. For a pure asymptotic endpoint, its zero-switching massive normal cannot annihilate a nonzero null photon. The remaining photon-only obstruction and the fully microscopic massive-pole obstruction are precisely the spacelike-transfer and separated-normal cases in [forward-nested.md](forward-nested.md).
* At \(t=0\), a harder mixed one-endpoint transition has empty support as above. The remaining harder one-exchange shell pair is the spacelike transverse pair, while the smaller endpoints have the two distinct particle velocities. The same boundary check therefore survives the hierarchy face.

Deltas permit either sign of their normal coefficient; the positivity restriction is used only for Feynman boundary-value factors. Wightman shells are treated as shell measures, not assigned a Feynman sign. These checks apply to every active subset and exclude conormal cancellation on the compact normalized support. Small exact recoil preserves the separation. They also control a finite number of derivatives in \(r,t,s\), including the derivatives needed below. Smooth spinor and packet factors do not change the argument.

Let \(\widehat F_{12}(r,t,s)\) denote the marginally normalized forest. By (9) it vanishes at \(t=0\), and by (10) it vanishes at \(r=0\), retaining all normalized switching ratios. Two applications of the fundamental theorem of calculus in the space of distributions give

\[
\widehat F_{12}(r,t,s)
=rt\int_0^1du\int_0^1dv\,
\partial_r\partial_t\widehat F_{12}(ur,vt,s)
=O_{\mathcal D'}(rt).
\tag{12}
\]

The bound uses a finite joint test seminorm. The reverse ordering gives the same estimate with the color labels exchanged. Thus

\[
\int_0^1\frac{dt}{t}\int_0^{r_0}\frac{dr}{r}\,rt<\infty.
\tag{13}
\]

The part where at least one color has norm below \(\delta\) is \(O(\delta(1+|\log\delta|))\), uniformly in \(\epsilon\). If a color has norm at most \(O(\epsilon)\), retain its photon distribution on a scaled ball through the origin. Independent endpoint injections supply the massive coordinates. The one-inner-color contribution is \(O(\epsilon(1+|\log\epsilon|))\), and the all-inner contribution is \(O(\epsilon)\). These are estimates for the full colored forest, not only for its cut.

## Complement and reconstruction

A partition where only one photon is soft uses (8) with the exact other exchange. Away from the latter's zero transfer its kernel is regular, and the distinct-ray one-soft estimate applies. An incoming–outgoing equality of physical velocities in this regular-hard region gives repeated denominators with a common prescription, rather than an opposite-prescription pinch; the common-cone version of the denominator argument retains it. Only same-side massive coincidence is excluded. The region in which both transfers are small is covered by (12). The one-color forest \(F_e\) has the corresponding \(O(r)\) shell estimate, including its inner switching layer; it is also the already constructed second-order forward finite part.

For completeness, a compact loop-momentum region avoiding both photon origins has no additional forward singularity. If an intermediate electron and an adjacent photon were simultaneously on shell, their difference would join two equal-mass on-shell momenta by a nonzero null vector, which is impossible. If both intermediate electrons are on shell, their normals are independent: dependence in the direct channel would force the excluded two-electron threshold, and dependence in the crossed channel would force a timelike or zero external difference instead of the nonzero spacelike difference of the separated particles. The photon-only positive relation would force the external transfer to be null with the same orientation; a transfer between equal-mass future external momenta is spacelike or zero. At zero transfer the coinciding photon factors have the same Feynman prescription. Thus no new compact hard pinch appears as the transfer becomes forward.

The physical two-electron cut is retained as a boundary value inside the hard distribution; its interior is not removed. Compact same-side separation keeps the external two-body invariant above threshold. The box has ultraviolet degree \(-2\); its large-loop complement is ultraviolet convergent. Mixed and pure reference complements additionally contain Schwartz profile factors. These facts give the regular complementary limit needed to restore the full color domains.

In (5), integrate the reference colors first. Their bounded smooth limits can multiply the remaining one-color forward distribution, with outgoing and incoming arguments retained. The finite-seminorm one-color bound permits these smoothly varying multipliers. Equations (12)–(13) then prove existence of \(F_4\), and (6) proves existence of the complete exchange group for compact switching tests.

The limit has not replaced
\[
(x+i0)^{-1}=\operatorname{PV}(x^{-1})-i\pi\delta(x)
\]
by its delta part. Both terms remain in \(F_4\), as do the photon-pole contributions. The attachment identity (10) is used only on the leading scale face. It is not an energy-contour replacement of the full box.

## Arbitrary Schwartz switching

The compact-test result has a uniform finite-seminorm form. If \(f_i\) are four independent Fourier tests in one fixed compact ball, then for \(0<\lambda<\lambda_0\),

\[
|B_{4,\lambda}^{\mathrm{ex}}(f_1,f_2,f_3,f_4)|
\leq C\prod_{i=1}^4\|f_i\|_{C^m}.
\tag{14}
\]

The same bound holds for the forest and reconstruction terms separately after the reference colors are integrated. No normalization of the \(f_i\) is assumed. Their compact-test limit is the fixed coefficient multiplied by \(\prod_i\int f_i\), with the Fourier normalization understood.

The finite-cutoff colored Wick group, paired with the fixed compact external packets, is one scalar tempered distribution in the four actual switching momenta. Localize these momenta to a sufficiently small fixed ball before making any soft-region expansion. The complement of that localization is \(O(\epsilon^L)\) for every \(L\), by its finite tempered seminorm and Schwartz decay.

For the localized term, decompose each normalized Fourier test into dyadic annuli of radii \(R_i\geq1\), put \(M=\max_iR_i\), and use the common actual scale \(\lambda=\epsilon M\). The rescaled compact tests obey

\[
\|f_{i,R_i,M,\epsilon}\|_{C^m}
\leq C_{m,L}M^{4+m}R_i^{-L}P_{m,L}(f_i).
\tag{15}
\]

The factor \(M^4\) is the Fourier dilation Jacobian; \(M^m\) also covers arbitrarily narrow rescaled supports. Derivatives of the fixed actual-momentum localization cost only bounded powers of \(\lambda\).

Combining (14)–(15), grouping tuples by their maximum, and choosing \(L>16+4m\) gives the summable majorant

\[
C\sum_{M\in2^{\mathbb N_0}}M^{16+4m-L}.
\tag{16}
\]

For each fixed tuple the compact-test limit applies; the sum of the limiting test integrals reconstructs the product of the four original integrals. Dominated summation therefore proves the same switching-independent exchange-group limit for arbitrary Schwartz switching. This uses the actual scalar colored group for the tail localization; it does not impose compact photon support on a full Schwartz-switched state.

## Dispersive part

For real profile and switching currents, \(d_{\mathrm{adv}}\) is real, so \(b_\eta=-ia_\eta\) with \(a_\eta\) real. There is a further symmetry in the limiting reference. Apart from its fixed normalizations, its pair kernel is

\[
K_\eta(v,u)
=v\cdot u\int_0^\infty dt\int_0^\infty ds
\int dX\,dY\,
\eta(X)\eta(Y)
D_{\mathrm{adv}}(tv+su+X-Y).
\tag{17}
\]

Interchanging \(t,s\) proves \(K_\eta(v,u)=K_\eta(u,v)\). Consequently the cross-particle sum in (3) obeys
\[
b_\eta(p',p)=b_\eta(p,p'),\qquad
\overline{b_\eta}=-b_\eta.
\tag{18}
\]

The complete one-exchange limit satisfies \(B_2^*=-B_2\). This can be read from the second-order finite part or from polarized finite-cutoff unitarity and the vanishing first-order limit. Hence

\[
(\Gamma_\eta B_2)^*=\Gamma_\eta B_2,
\qquad
\left(b_\eta(p,p)^2I\right)^*=b_\eta(p,p)^2I.
\tag{19}
\]

Equation (6) now gives the concrete dispersive result

\[
\boxed{
\operatorname{AH}B_4^{\mathrm{ex}}
=\operatorname{AH}F_4,
\qquad
\operatorname{AH}K=\tfrac12(K-K^*).
}
\tag{20}
\]

The right side is the unique limit of the full causal forest (4), with the integrable estimates (12)–(13), not a deduction from the cut. It may be evaluated by retaining both principal-value and on-shell terms in each original propagator. Its value is fixed by those integrals and the prescribed profile.

If an auxiliary localization breaks the symmetry (18), the reference contribution is instead
\[
\operatorname{AH}(\Gamma B_2)
=\tfrac12\bigl(b(p',p)-b(p,p')\bigr)B_2.
\]
Its antisymmetric smooth multiplier vanishes on the forward diagonal and therefore makes the \(1/|\kappa|^2\) Born kernel locally integrable. Restoring the regular complement restores (18). No symmetry of an arbitrary finite switched kernel is used.

The explicit Gaussian contact in (6) is Hermitian. This does not assert that the microscopic forest has no imaginary diagonal component. Any such component is fixed by its actual distributional limit. The ultraviolet-finite exchange-only group has no primitive local four-fermion normalization freedom.

## Fermion exchange and scope

The exchanged routing is obtained by the actual outgoing permutation, with its spin permutation and Fermi sign. Its forward neighborhood is the exchanged-forward diagonal. On compact same-side-separated support the direct and exchanged forward neighborhoods can be chosen disjoint; the remaining external region is the already controlled nonforward one. The same argument applies after relabeling, and then the two routings are antisymmetrized.

This supplies the exchange-only forward fourth-order limit, including its finite anti-Hermitian part and its modifier-fixed Gaussian contact, for the specified compact packets and arbitrary Schwartz switching. It does not identify the coefficient with \(\frac12T_\chi^2\), and it does not finish the complete fourth-order coefficient. The forward vertex/self, vacuum-polarization, and sector groups must be assembled with the same normalization scheme before that larger conclusion can be drawn.

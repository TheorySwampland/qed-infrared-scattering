# A real photon marked on one self ray

The order-three one-electron photon-chord group admits a logarithmic bound after its microscopic self/vertex terms and all Weyl placements are combined. The external photon must be real and on shell. This result does not establish continuity of the off-shell current vertex at zero transfer and therefore does not close the forward dispersive problem in [forward-vertex-self.md](forward-vertex-self.md).

The argument below uses the one-loop, independently switched self/current jet estimates and compatible mass normalization in [self-jet-induction.md](self-jet-induction.md). Its new ingredients are the exact support split for a real marked photon and the inner-scale distributional identification with the complete Gaussian ray group. The derivation awaits independent review.

## Group and claim

Let the input be a smooth compactly supported one-electron packet, and test the output massive variables on a fixed compact positive-energy set. A spectator electron may be retained with the identity kernel. Let \(h\in H_0^+\), \(r=h^0\), and \(0<r\leq r_0\), where \(r_0\) is fixed and small. First take independent compact Fourier switching tests at the three interaction slots, with a common scale \(\epsilon\). The physical diagonal switching is recovered by polarization.

Write \(X\) and \(Y\) for the outgoing and incoming inverse-Weyl generators, with their actual operator order, and write \(S_j\) for the microscopic coefficient. The one-photon part of the complete cubic expression is

\[
\mathcal A_{3,1\gamma}
=\left[
S_3+XS_2+S_2Y
+\frac12X^2S_1+XS_1Y+\frac12S_1Y^2
+\frac16X^3+\frac12X^2Y+\frac12XY^2+\frac16Y^3
\right]_{1\gamma}.
\tag{1}
\]

Select the color in which the one virtual photon has both charged endpoints on this electron line. Include the corresponding mass and current counterterms. There is no Dollard Coulomb self-pair: its Wick-ordered density square vanishes on this one-electron component. Closed charged-loop vacuum polarization is a different graph family and is not included in the photon-chord assertion here.

For this group, the claimed bound after massive testing is

\[
\left|\mathcal A^{[3]}_{\epsilon,\mathrm{sr}}(h)\right|
\leq C\left[1+\log_+\frac1{r+\epsilon}\right]^N.
\tag{2}
\]

The constants use finitely many seminorms of the compact switching and massive tests. The same estimate holds for finitely many massive derivatives. No inverse power of \(r+\epsilon\) remains. A fixed compact finite-variation sector measure can be included by the real-photon contraction estimate below.

## A support split that uses the real mass shell

In a fully microscopic one-electron emission term, including its loop and local-counterterm terms, conservation has the form

\[
p_{\rm in}=p_{\rm out}+h+\epsilon B,
\qquad B=Q_1+Q_2+Q_3,
\qquad p_{\rm in}^2=p_{\rm out}^2=m^2.
\tag{3}
\]

On the compact massive set, \(p\cdot h\geq c r\). Squaring (3) gives

\[
2p_{\rm out}\cdot h
=-2\epsilon(p_{\rm out}+h)\cdot B-\epsilon^2 B^2.
\]

Thus, for bounded \(B\), the support lies in \(r\leq C_0\epsilon\). This statement does not impose a relation between the independent relative injections. It uses only the exact total conservation delta and the two external massive mass shells. In particular, an all-microscopic loop region with \(\epsilon\ll |k|\ll r\) need not be estimated: the complete microscopic radiative term has empty support when \(r>C_0\epsilon\).

The same support statement holds for the full-ray linear reference source. Its Fourier coefficient contains \(\delta(v\cdot(h-\epsilon Q))\), and future timelike \(v\) again gives \(r\leq C_0\epsilon\). Half-ray Weyl coefficients separately have no such support restriction.

## Choice of comparison profile

For the estimates, use an auxiliary timelike vector \(w\), held fixed in residual-momentum derivatives, and a real even smooth spatial filter \(f(|k_\perp|)\) equal to one near zero and compactly supported. Set \(w=p/m\) only after those derivatives. The comparison field is spatially filtered in the \(w\)-rest frame, so its chronological and Wightman covariances carry the same filter. Its ray switching is \(g_\epsilon(tv)\). This is an auxiliary Gaussian comparator, not a new allowed profile in the proposition.

The actual switched profile and this comparator have one-photon coefficient difference

\[
\delta j_{\epsilon,p}(h)
=j_{\eta,\epsilon,p}(h)-f(|h_\perp|)j_{0,\epsilon,p}(h),
\qquad
|\delta j_{\epsilon,p}(h)|\leq C
\tag{4}
\]

for small \(r\), with finitely many massive derivatives. Indeed, \(\widetilde\eta(h-\epsilon Q)-f(|h_\perp|)=O(r+\epsilon)\), while the half-ray Cauchy-transform estimate costs at most \((r+\epsilon)^{-1}\). At large photon energy, Schwartz decay and the compact spatial comparator give integrable tails. Consequently \(\delta j\) has uniformly bounded one-photon norm and

\[
\left|\int d\mu_0(k)\,j_{0,\epsilon}(k)\delta j_\epsilon(k)\right|
\leq C\int_0^{r_0}\frac{r\,dr}{r+\epsilon}+C\leq C.
\tag{5}
\]

The finite-cutoff Weyl multiplication identity therefore compares the actual and auxiliary modifiers by bounded linear photon coefficients and bounded scalar commutators. At order three its extra terms use only the order-one and order-two recoil estimates described below. In the inner region a contraction of \(\delta j\) with a two-photon recoil remainder costs \(\epsilon^2\epsilon^{-1}=O(\epsilon)\); in the outer Compton region it costs \(O(r)\). A difference supplying the external photon is bounded by (4), and the remaining scalar or zero-photon coefficient is bounded or logarithmic. Thus this profile comparison preserves (2). It neither inserts nor subtracts a Coulomb self-pair.

It is therefore enough to prove (2) with the time-local auxiliary Gaussian field. A generic compact four-momentum filter cannot replace this spatial choice: it need not preserve the chronological/Wightman relation used in the Gaussian cancellation.

## Exact reference subtraction

Let \(U\) be the complete straight-ray chronological exponential, with the same local mass subtraction as its proper reference self block. At fixed cutoff it is a Gaussian source. Its inverse outgoing and incoming Weyl factors satisfy

\[
e^{eX}U(e)e^{eY}=c_\epsilon(e)\,1,
\qquad c_\epsilon(e)\ \text{scalar and even in }e.
\tag{6}
\]

This follows either from the terminating Magnus expansion or by splitting the full ray into its time-ordered positive and negative halves, as in [self-ray-comparator.md](self-ray-comparator.md). The scalar self phase is retained. It need not equal one, and it is not a current insertion. Equation (6) says that its one-photon coefficient vanishes, including the coefficient of order three.

Put \(E_1=S_1-U_1\), \(E_{2,2\gamma}=S_{2,2\gamma}-U_{2,2\gamma}\), and \(E_{2,0\gamma}=S_{2,0\gamma}-U_{2,0\gamma}\). Substitution into (1), followed by (6), is an exact finite-order identity: the remaining terms are the microscopic marked defect \(S_{3,1\gamma}-U_{3,1\gamma}\), the two ordered products of \(E_{2,0\gamma}\) with the external Weyl mode, the contractions of \(E_{2,2\gamma}\) with one virtual Weyl mode, and

\[
\left[\frac12X^2E_1+XE_1Y+\frac12E_1Y^2\right]_{1\gamma}.
\tag{7}
\]

This subtraction keeps the original operator order and every quadratic or cubic Weyl weight. It is not a subtraction of the full numerical self-pair.

## Inner microscopic loop

Suppose \(r\leq C_0\epsilon\), and set \(h=\epsilon H\). Start with the spatial loop region \(|k_\perp|\leq C_1\epsilon\). For its bounded-energy part put \(k=\epsilon K\). At a fixed electron-chain ordering the residual increments are

\[
R_j=\sigma_j K+\delta_j H+Q_j,
\qquad j=1,2,3,
\]

with the loop signs summing to zero. Use the two intermediate positive-energy denominators and the final massive shell as coordinates:

\[
\begin{aligned}
A_1&=2p\cdot R_1+\epsilon R_1^2,\\
A_2&=2p\cdot(R_1+R_2)+\epsilon(R_1+R_2)^2,\\
B&=2p\cdot(R_1+R_2+R_3)
+\epsilon(R_1+R_2+R_3)^2.
\end{aligned}
\tag{8}
\]

The Jacobian in the three switching energies is triangular at zero recoil, with nonzero diagonal \(2p^0\), and remains invertible uniformly on compact \((K,H,Q)\). Keep \(K\) unchanged in this coordinate map. After extracting smooth positive-energy factors, the singular distribution is the fixed tensor product

\[
D_F(K)\otimes(A_1+i0)^{-1}\otimes(A_2+i0)^{-1}\otimes\delta(B).
\tag{9}
\]

An external self placement merely cancels \(K\) in one cumulative increment; it does not change this Jacobian. The positive-energy sheet selector is a smooth multiplier on the chosen compact set. Thus these kernels are smooth distribution families in recoil \(\epsilon\), including \(H=0\). Their difference from the frozen family is \(O_{\mathcal D'}(\epsilon)\), with a finite uniform test seminorm.

The raw scale of this loop graph is

\[
\epsilon^4\epsilon^{-2}\epsilon^{-2}\epsilon^{-1}=\epsilon^{-1},
\tag{10}
\]

from loop measure, photon propagator, two electron propagators, and the final shell delta. Therefore its frozen-value subtraction is \(O(1)\).

The frozen value is identified before commuting photon operators. For Fourier phase \(e^{-i\sum_j a_jt_j}\),

\[
\int_{t_1<\cdots<t_n}\prod_jdt_j\,e^{-i\sum_j a_jt_j}
=2\pi\delta\!\left(\sum_ja_j\right)i^{n-1}
\prod_{j<n}\left(\sum_{\ell\leq j}a_\ell+i0\right)^{-1}.
\tag{11}
\]

With \(P_v=(1+\slashed v)/2\), the identities \(P_v\gamma^\mu P_v=v^\mu P_v\) and \(S_F(p+r)\sim iP_v/(v\cdot r+i0)\) turn each frozen chain word into its ordered-time simplex. Summing the labeled attachments and actual Wick contractions gives the full-line Gaussian source in (6). This is an operator identity, not a vacuum expectation or a plane-wave form-factor replacement. Polarizing the source in independent switches proves the same statement for independent Fourier injections.

The inner spatial band has unbounded photon energy. It must be compared in its entirety to preserve (6). To estimate its tail, subdivide only the proof into energy shells \(u=|k^0|\gg\epsilon\). Away from the massive negative-energy poles, the photon denominator costs \(u^{-2}\), an ordinary electron factor costs \(u^{-1}\), and an exact-minus-ray electron factor is \(O(1)\). The proper current defect and the proper self defect obey, respectively,

\[
\epsilon^3\int_{L\epsilon}^{c}u^{-3}du=O(\epsilon),
\qquad
\epsilon^3\int_{L\epsilon}^{c}u^{-2}du=O(\epsilon^2).
\tag{12}
\]

Their remaining external factors cost \(\epsilon^{-1}\) and \(\epsilon^{-2}\), respectively. Neighborhoods of the negative-energy electron poles are same-prescription boundary-value families; the spatial volume supplies \(O(\epsilon^3)\). Large energy is summable. These terms are also bounded. Mixed and pure Weyl contractions already lie on \(k^0=\pm|\mathbf k|=O(\epsilon)\).

The inner assigned mass-value defect is \(O(\epsilon^2)\), so its serial/current placement has the same bounded estimate. Assigning it by the photon partition is bookkeeping of the fixed total mass counterterm, not a cutoff-dependent change of scheme. This completes the inner microscopic comparison with the complete, cut-compatible Gaussian reference.

## Hard loop and its current partner

For a spatial loop band \(\rho\gg\epsilon\), apply the proper one-loop defect estimates of [self-jet-induction.md](self-jet-induction.md), with every independent switching injection retained:

\[
\|\partial_u^j\Delta H_{2,\rho}\|
\leq C\rho^{2-j}(1+|\log\rho|)^M,\quad j\leq2,
\]

\[
\|\partial_u^j\Delta H_{3,\rho}\|
\leq C\rho^{1-j}(1+|\log\rho|)^M,\quad j\leq1.
\tag{13}
\]

Subtract the self Taylor jet through degree one and its current Taylor jet through degree zero. The self remainder is \(O(\epsilon^2(1+|\log\rho|)^M)\), and the current remainder is \(O(\epsilon(1+|\log\rho|)^M)\). After their serial and shell factors, each band contributes at most a logarithm. The dyadic sum from \(\epsilon\) to a fixed scale gives a fixed logarithmic power.

The jets are added back as a complete bulk group. Mass normalization removes its scalar mass mismatch. Ward, the discrete symmetries, and the cut-compatible adjoint identity organize the kinetic/current jet as

\[
D_Z=Z^{1/2}D_{\rm ref}Z^{1/2},
\qquad
Z=1+e^2 z\,g_\epsilon^2,
\tag{14}
\]

with the symmetric switching derivative included. Equivalently \(D_Z=ZD_{\rm ref}+\tfrac i2\partial_tZ\). Its current insertion is the corresponding \(Z\) multiple of the reference current. At this order no lower kinetic/reference-mass cross term is present; the general relation is recorded in [local-ray-jet.md](local-ray-jet.md).

The inverse has endpoint factors \(G_Z(t,s)=Z(t)^{-1/2}G_{\rm ref}(t,s)Z(s)^{-1/2}\). In this intrinsic process the charged line runs from the remote past to the remote future, where the switching is zero and \(Z=1\). Its complete marked jet therefore gives no radiative scattering coefficient. There is no hard vertex at a half-ray endpoint at which an uncancelled \(Z(1)^{-1/2}\) should be inserted. Recoil errors in using this projected local identity gain one external soft power and satisfy the same logarithmic bound as the remainders.

The ultraviolet complement changes only the allowed local self/current jets plus a smooth remainder and is handled in the same way. The coefficient \(z\) is determined by the fixed scheme; it is not independently retuned after imposing full-matrix mass normalization.

## Lower microscopic remainder

The zero-photon two-vertex remainder needed in (1) has the stronger inner estimate

\[
E_{2,0\gamma}=O_{\mathcal D'}\!\left(\epsilon(1+|\log\epsilon|)^N\right)
\tag{15}
\]

after the two external massive shells are imposed. For its inner loop, the preceding tensor-family argument now has one electron pole and the final delta; the raw scale is zero and recoil gains \(\epsilon\). Its energy tail is the proper self bound in (12), followed by only one shell factor. In a hard band, the Taylor remainder in (13) is \(O(\epsilon^2)\), followed by that same \(\epsilon^{-1}\) factor. The mass jet is fixed to zero. A full covariant local kinetic counterterm has exactly zero matrix element between two free on-shell spinors:

\[
\overline u(p')\left(\frac{\slashed p'+\slashed p}{2}-m\right)u(p)=0.
\tag{16}
\]

An auxiliary spatially filtered comparator need not have a covariant Dirac jet separately. Its projected symmetric ray jet vanishes at zero recoil; for \(p'=p+\epsilon B\) on shell, \(p\cdot(\epsilon B)=-\epsilon^2B^2/2\). Its remaining matrix element is therefore \(O(\epsilon^2)\), which becomes \(O(\epsilon)\) after the shell factor and has the same bound. This keeps the partition-dependent jet within its proved projected scope.

Thus a Weyl coefficient of size \(\epsilon^{-1}\) multiplying (15) contributes only a logarithm in the inner region. The corresponding actual mass-normalized zero-photon coefficient is uniformly bounded: its Gaussian part is bounded after the reference mass subtraction, and (15) vanishes. This also gives the lower-order bound used in the profile comparison.

Equation (15) concerns the bare microscopic-minus-reference difference, not the complete dressed order-two coefficient. The latter retains the finite scalar coefficient \([e^2]c_\epsilon\) from (6): [full-line-self-phase.md](full-line-self-phase.md) derives its actual revised-convention limit \(i/(8\pi)\). No zero limit for that dressed particle phase is assumed here. Terms in which this scalar reference multiplies a hard real-photon Weyl coefficient must first be combined into the full reference group; estimating those placements separately would incorrectly leave a \(1/r\) term.

The two-photon remainder and first-order remainder are exactly the ones estimated in [forward-radiative-uniform.md](forward-radiative-uniform.md); those estimates do not require two different electron lines. In the inner region,

\[
E_{2,2\gamma}=O(\epsilon^{-1}),\qquad E_1=O(1).
\tag{17}
\]

A contracted virtual Weyl mode has size \(\epsilon^{-1}\) and measure \(\epsilon^2\), so its product with \(E_{2,2\gamma}\) is bounded. If \(E_1\) supplies the external photon, the other two Weyl factors give at most their logarithmic quadratic contraction. If a Weyl factor supplies the external photon, the photon contracted with \(E_1\) has energy \(O(\epsilon)\); its measure and remaining Weyl factor give \(O(\epsilon)\), canceling the external \((r+\epsilon)^{-1}\) bound. These estimates retain the ordered products in (7).

## Outer mixed term

For \(r>C_0\epsilon\), the microscopic marked defect vanishes by (3) and the full-ray reference support. Only the mixed terms require estimates.

For the zero-photon self coefficient, keep its exact massive shift \(p'-p=O(\epsilon)\). In \(XS_{2,0\gamma}+S_{2,0\gamma}Y\), add and subtract the incoming Weyl coefficient at the outgoing momentum. The sum \(X(p,h)+Y(p,h)\) is a full-ray mode and has empty outer support. The remaining difference is

\[
Y(p',h)-Y(p,h)=O\!\left(\frac{\epsilon}{r+\epsilon}\right).
\tag{18}
\]

A massive derivative of a ray coefficient costs \(1/r\), not \(1/r^2\), since differentiating \(p\cdot h\) supplies another factor of \(h\). The zero-photon coefficient is uniformly bounded as above, so this ordered pair is bounded. The reference scalar is diagonal and obeys the same full-ray support cancellation exactly.

For a two-photon microscopic term contracted with one Weyl photon \(k\), only Compton routing survives. Compact massive mass shells force \(|k|\asymp r\). Keep the switching injections in the effective momenta \(\ell_1=k-\epsilon Q_1\), \(\ell_2=-h-\epsilon Q_2\). If

\[
A_i=2p\cdot\ell_i+\ell_i^2,
\qquad 2p\cdot(\ell_1+\ell_2)+(\ell_1+\ell_2)^2=0,
\]

then

\[
A_1+A_2=-2\ell_1\cdot\ell_2,
\qquad
\frac1{A_1}+\frac1{A_2}
=\frac{-2\ell_1\cdot\ell_2}{A_1A_2}=O(1).
\tag{19}
\]

For a sufficiently large support constant \(C_0\), the two denominators are bounded below by a multiple of \(r\). The two leading Dirac numerators agree; their difference and the nonleading parts are \(O(r)\). Thus the grouped Compton coefficient is bounded. Its radial mass-shell coarea contributes \(r\), canceling the contracted Weyl coefficient \(r^{-1}\). Dropping the independent injections before (19) would create an unjustified \(\epsilon/r^2\) error.

Finally, the first-order remainders in (7) have a contracted photon of energy \(O(\epsilon)\). Their contribution is bounded by \(C\epsilon/(r+\epsilon)\). All pure-reference cubic terms already vanished by (6). This proves the outer part of (2).

## Sector, switching tail, and scope

A compact finite-variation sector current is another diagonal real-photon ray coefficient. Its commutator with a photonless charge-preserving self kernel vanishes; its commutator with the two-photon kernel is bounded by the same contracted Compton estimate. The frozen Gaussian scalar commutes with the sector Weyl operator. At this order the second nested commutator with the linear photon kernel vanishes after the photon commutator has removed its only photon operator. Thus the fixed-sector extension has the same bound.

For arbitrary Schwartz switching, apply the output-kernel localization and dyadic rescaling from [forward-radiative-uniform.md](forward-radiative-uniform.md), using the finite seminorm bounds above. On a normalized switching annulus of radius \(M\), replace \(\epsilon\) by \(\tau=\epsilon M\); the compact estimate uses \(\max(r,\tau)\), whose small-scale logarithm is no larger than the one in (2). Schwartz decay absorbs the finite derivative losses. The complementary fixed actual-injection region is controlled by continuity of the fixed finite-order kernel. This is an output-wavefunction statement; the scalar point-value extension in [scaling-tail.md](scaling-tail.md) alone would not prove it.

With \(\lambda=\max(r,\epsilon)\) and \(s=\epsilon/\lambda\), (2) is uniform through \(s=0\). The support split, rather than an assumed uniform expansion at fixed \(r\), accounts for that endpoint. In particular, multiplication by a sector ray coefficient of order \((r+\epsilon)^{-1}\) has radial majorant

\[
C\frac{r}{r+\epsilon}\left[1+\log_+\frac1{r+\epsilon}\right]^Ndr,
\]

and the inner boundary layer tends to zero.

The proven scope is the one-loop photon-chord self/vertex group with a real marked photon, compact massive packets, and the fixed common mass/current normalization used above. The off-shell forward current, closed charged-loop polarization, and arbitrary higher-order marked self groups remain separate. In particular, the scalar Gaussian self phase cannot be used to assert that the off-shell zero-transfer charge vertex vanishes.

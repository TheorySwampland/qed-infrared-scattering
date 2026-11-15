# Forward self/current reference with the finite particle phase

The same-particle photon color must retain its finite isolated coefficient \(c_2=i/(8\pi)\). It is not removed by the Wick-ordered Coulomb exponent. For a second color joining the two different electrons, the corresponding reference reconstruction has the form

\[
B_4^{\mathrm{ex}\times\mathrm{self},a}
=F_{qk,a}+\Gamma_{k,a}B_2^{\mathrm{ex}},
\tag{1}
\]

where \(a\) identifies the electron carrying the self photon. The multiplier in (1) has diagonal \(c_2\). Consequently its constant part is exactly \(c_2\) times the already prescribed forward Born finite part; its nonconstant part has an integrable forward kernel. In particular, the reconstruction does not require an absolute zero-charge jet.

This note supplies the reference algebra and the remaining scale organization for the photon-chord vertex/external-self group. The underlying constrained virtual and mixed atlases are those in [forward-vertex-self.md](forward-vertex-self.md). All microscopic orders, all mixed and Weyl placements of both colors, and the associated local mass/current terms are included. Closed charged-loop polarization, sector conjugation, and the two-exchange box group are separate. The argument and its new branch estimates await independent review.

## Colored group and reference

Work first in the direct channel on smooth compact two-electron packets with incoming momenta \(p_1,p_2\) separated from coincidence. The outgoing momenta remain integrated on their actual positive-energy mass shells. Let \(q\) be an interparticle photon and \(k\) a photon whose two charged endpoints lie on particle \(a\). They have distinguishable roles. Let \(M_q=B_2^{\mathrm{ex}}\), \(M_k\), and \(M_{qk,a}\) denote the complete one-exchange, isolated-self, and mixed-color coefficients, respectively. The one-exchange symbol excludes the isolated self groups.

At finite switching, these symbols denote polarized kernels in the independent original switching slots. They include the actual endpoint order. An asymptotic density on an outgoing side is evaluated at the outgoing momentum, and one on an incoming side at the incoming momentum. A reference operation is therefore a Schur multiplication of the transition kernel, rather than an angular operator composed with it.

Write \(\mathfrak\Gamma_q\) for the unintegrated interparticle reference of [forward-box.md](forward-box.md), and \(\mathfrak\Gamma_k\) for the complete same-particle Gaussian reference. In the latter, retain the ordinary Weyl self contractions, its local reference mass subtraction, and the current partner of any local kinetic matching term. Do not insert a Coulomb self-pair. The microscopic and reference mass assignments are compared in one fixed common normalization scheme; their difference is the local mass/kinetic/current defect treated below.

The useful forest is

\[
F_{qk,a}=M_{qk,a}
-\mathfrak\Gamma_kM_q-\mathfrak\Gamma_qM_k
+\mathfrak\Gamma_q\mathfrak\Gamma_k I.
\tag{2}
\]

Every reference color retains its own photon and switching variables until its complete Gaussian contraction is taken. In particular, \(M_k\) in (2) is not replaced by its limit before estimating a scale boundary.

The distinction between the two colors removes the artificial \(1/2!\): there are two assignments of the roles to two formally labeled photon contractions. Thus (2) has physical coefficient one. Selecting \(a=1\) and \(a=2\) and adding the results introduces no further factorial.

## Same-particle Schur multiplier

Let \(v=p_a/m\), \(v'=p'_a/m\). After the reference \(k\)-color is integrated its limit is a smooth multiplier \(c_\eta(v',v)\). It can be defined directly by the finite, locally mass-normalized Gaussian half-ray comparison, with the prescribed endpoint order. For clarity, write its two finite same-half contributions as \(s_o(v')\), \(s_i(v)\). The terminating Gaussian and Baker–Campbell–Hausdorff identities give

\[
c_\eta(v',v)=s_o(v')+s_i(v)-iK_\eta(v',v),
\qquad
K_\eta(v',v)=d_{\mathrm{adv}}(j_o(v'),j_i(v)).
\tag{3}
\]

The same-half contributions in (3) are the matched finite endpoint coefficients. They are not obtained by subtracting an unshifted ray mass from the raw four-dimensional profile phase; that replacement has the centroid defect explained in [self-phase-midpoint.md](self-phase-midpoint.md). The independently switched local matching in [self-energy.md](self-energy.md), with its [tail extension](self-energy-tail.md), is what fixes these endpoint coefficients. A finite kinetic coefficient is included together with its current partner, so it is not a freely adjustable charge counterterm.

For example, at a finite Gaussian cutoff write \(O=A(j_o)\), \(I=A(j_i)\), and \([O,I]=i\Delta_{oi}\). The chronological source contributes

\[
U_G=e^{ie(O+I)}
\exp\!\left[-\frac{ie^2}{2}
(d_{oo}+d_{ii}+2d_{oi})\right].
\]

Multiplication by \(e^{-ieO}\) and \(e^{-ieI}\) leaves the mixed quadratic form \(d_{oi}-\Delta_{oi}/2=d_{\mathrm{adv}}(j_o,j_i)\), as well as the two same-half forms. This proves (3) without converting a Wightman contraction to a Feynman contraction or discarding an ordinary self commutator.

The advanced term is real, symmetric, and smooth, including \(v'=v\). To see the uniform momentum differentiability directly, put \(\rho_\eta=\eta*\check\eta\). Up to the fixed normalizations,

\[
K_\eta(v,u)=v\cdot u\int_{t,s\geq0}dt\,ds
\int dZ\,\rho_\eta(Z)D_{\mathrm{adv}}(tv+su+Z).
\tag{4}
\]

On the past light cone \(W=(-R,R\omega)\), the profile argument is \(Z=W-tv-su\). On compact future-timelike velocity sets,

\[
|Z|_{\mathrm E}\geq c(R+t+s).
\]

The cone measure is a constant times \(R\,dR\,d\omega\). Each velocity derivative introduces only a polynomial in \(t,s\) and a derivative of the Schwartz profile. This proves absolute convergence with every finite number of velocity derivatives. Interchanging \(t,s\) proves \(K_\eta(v,u)=K_\eta(u,v)\). The same support estimate gives smooth convergence with the actual spacetime switches; no assumption that \(g_\epsilon(x)\) is a function of proper time alone is needed here.

The [isolated-line calculation](full-line-self-phase.md) fixes

\[
c_\eta(v,v)=c_2=\frac{i}{8\pi}.
\tag{5}
\]

It follows that, with the fixed endpoint asymmetry \(a=(s_o-s_i)/2\),

\[
c_\eta(v',v)=c_2
+\frac i2\{K_\eta(v',v')+K_\eta(v,v)-2K_\eta(v',v)\}
+a(v')-a(v).
\tag{6}
\]

The symmetric bracket vanishes quadratically on the diagonal; the last difference vanishes linearly. Equality of the two actual half-endpoint conventions would set \(a=0\), but no such equality is needed for the forward estimate. Equation (6) is a description of the fixed reference, not an extra normalization freedom.

Thus \(c_\eta-c_2=O(|p'_a-p_a|)\), with smooth uniform coefficients. Multiplication by the forward Born distribution is well defined. In a transverse forward coordinate \(\kappa\), its singular part is of the form \(1/|\kappa|^2\) with two-dimensional measure, so the nonconstant multiplier is locally integrable:

\[
\Gamma_kB_2^{\mathrm{ex}}
=c_2 B_2^{\mathrm{ex}}
+(c_\eta-c_2)B_2^{\mathrm{ex}}.
\tag{7}
\]

Only the first term uses the existing Born finite part. No new diagonal extension is selected by (7).

## Common frozen group

The leading projection is made on two physical charged lines, not on independent copies of their incoming and outgoing halves. On a line with \(n\) microscopic endpoints, retaining the independent endpoint energies \(a_j\), the ordered-time identity is

\[
\int_{t_1<\cdots<t_n}\prod_jdt_j\,
e^{-i\sum_ja_jt_j}
=2\pi\delta\!\left(\sum_ja_j\right)i^{n-1}
\prod_{j<n}\left(\sum_{\ell\leq j}a_\ell+i0\right)^{-1}.
\tag{8}
\]

Together with \(P_v\gamma^\mu P_v=v^\mu P_v\), (8) turns the frozen Dirac chain into its chronological ray source. A microscopic current endpoint on line \(a\) can occur before, between, or after the two self endpoints. All three orders are needed. Mixed placements keep their original photon-operator order; the other endpoints already have the half-ray form.

Polarizing this identity in all switching functions proves it with independent switching injections. The final massive deltas are kept; they are not used to correlate the two internal self injections. The reference local mass insertion is the leading mass value of the same soft self band, so it is part of this identity. The exact-minus-reference mass value has one additional soft power.

After summing microscopic, mixed, and pure-Weyl placements, the frozen reference is Gaussian. Its logarithm is quadratic in the photon colors. The Coulomb term cancels the same-side pair terms between the two different particles, while the self-color still has its two same-half mass-normalized terms and its ordinary incoming–outgoing commutator. If the two quadratic colors are temporarily multiplied by \(x,y\), the scalar exponential has the form

\[
\exp\{x c(k)+y b(q)\}.
\tag{9}
\]

The coefficient of \(xy\) is \(c(k)b(q)\), with no \(1/2\). This is the common-face value subtracted in (2). It remains valid when the one-particle scalar \(c(k)\) has a nonzero finite limit. The cross-particle exponent \(b(q)\) contains only the prescribed advanced outgoing–incoming pairs.

The uniform meaning of this projection requires some care. An external-self word has an empty-prefix serial denominator. It is not covered by a bare no-pinch statement for nonempty prefixes. On a common photon annulus of radius \(R\), choose \(s_0>0\) so that the fixed compact normalized injection support, multiplied by \(s_0\), lies below the band threshold. For \(0\leq\epsilon/R\leq s_0\), after assigning the mass value to that band, the projected proper self block multiplying the leading serial numerator obeys

\[
\Sigma_R(\epsilon A)-\Sigma_R(0)
=\epsilon A_\alpha\int_0^1
\partial_\alpha\Sigma_R(t\epsilon A)\,dt.
\tag{10}
\]

Its serial total \(B\) is independent of \(A\). Dividing by \(\epsilon(2p\cdot B+i0)\) therefore leaves the fixed distribution \(A_\alpha/(2p\cdot B+i0)\), rather than an inverse switching power. For the microscopic-minus-ray defect, the derivative in (10) is \(O(R)\). Complementary spin-projector and numerator terms already have the extra recoil power. For \(\epsilon/R\geq s_0/2\), use the independent switching energies directly as the massive-pole coordinates, whose Jacobians are bounded below. This overlapping cover includes any actual absorptive threshold and does not declare its symbol an ordinary smooth function there. The same estimate holds for incoming and outgoing external-self placements, using their actual on-shell base momentum.

The proper vertex has two common-prescription electron denominators, uniformly through \(p'=p\), as proved in [forward-vertex-self.md](forward-vertex-self.md). Mixed placements with a real self photon have the corresponding shifted final shell, and no pole adjacent to a nonzero real photon can be on the massive shell. A mixed exchange with a single microscopic endpoint on the spectator line has empty support as \(\epsilon/R\to0\); where it has support, an independent switching energy supplies its massive-shell coordinate. Pure self-Weyl factors are combined into their complete Gaussian self coefficient before taking a seminorm.

These observations give a bounded complete mass-normalized family on comparable annuli, including \(\epsilon/R=0\). Subtracting its frozen value gains \(R\), uniformly in the switching ratio. The complete branch and energy-tail derivation is recorded in [forward-self-common.md](forward-self-common.md). The statement concerns complete band integrals and finite seminorms of the switching/packet tests; it does not assert that an arbitrary multiplier in photon energy preserves the Gaussian or adjoint identities.

## A softer self color

Let \(|k|\asymp\lambda=tr\), \(|q|\asymp r\), and \(\epsilon=tr s\), with \(0\leq t,s\leq1\). Here and below a spatial band is time-local, its full photon-energy range is retained, and energy subpartitions are recombined after an estimate. For the interparticle color, retain the exact transported outgoing momentum in its one-color transition.

On the face \(t=0\), the microscopic soft endpoints on each side of that transition sum to their incoming and outgoing eikonal endpoints. Two microscopic self endpoints, one microscopic plus one modifier endpoint, and two modifier endpoints must be grouped together, including the serial mass term. Their sum is exactly the one-color Gaussian self reference acting on the remaining transition:

\[
P_k M_{qk,a}=\mathfrak\Gamma_k P_kM_q.
\tag{11}
\]

More explicitly, the projected soft gamma matrices on the incoming side act as \(p^\mu/m\), and those on the outgoing side as \(p'^\mu/m\), with the exact hard spinor kernel between them. The chronological words with both endpoints on one side give its same-half quadratic term; the word straddling the hard insertion gives its incoming–outgoing contraction. Adding the one- and zero-microscopic placements is exactly the Gaussian multiplication leading to (3). One may give the two photon colors independent field copies while doing this contraction bookkeeping: their field operators commute, but the outgoing and incoming charged densities are still evaluated on their respective sides of the hard kernel. This proves the face identity with the actual photon order and every independent soft switching injection.

An exchange color with one microscopic and one asymptotic endpoint has an open empty-support neighborhood of this hierarchy face. Its nonzero Wightman momentum has size \(r\), whereas the other photon and all injections contribute only \(O(tr)\). Uniformly on the compact massive set,

\[
\bigl|(p+\sigma q+O(tr))^2-m^2\bigr|
\geq 2c r-C(tr+r^2)\geq c r
\]

for sufficiently small fixed \(t,r\). If its microscopic endpoint is on the spectator, this is direct; if it is on the corrected line, the signed self momentum is included in \(O(tr)\). Thus the branch and its needed parameter derivatives vanish near \(t=0\). The corresponding reference has the same support property.

For an exchange with both endpoints asymptotic, including its explicit Coulomb placement, an even stronger cancellation applies. Keep the actual switched profile modes in this placement, denoted \(\mathfrak\Gamma_q^{AA}\). They act on any remaining transition \(H\) exactly by its outgoing/incoming Schur multiplier. Hence

\[
M_{qk,a}^{AA}=\mathfrak\Gamma_q^{AA}M_k,
\qquad
M_q^{AA}=\mathfrak\Gamma_q^{AA}I.
\]

Their four terms in (2) cancel identically because the two independent reference multipliers commute at the fixed pair \((p',p)\). No density has been moved through the recoil-changing transition. Together with the microscopic exchange case in (11), these cases exhaust the hard exchange placements.

Equation (11) retains the actual outgoing velocity. Replacing it by the incoming velocity would discard an \(O(r)\) coefficient at a marginal smaller-scale boundary. Likewise, an individual mixed self term has a final constraint shifted by \(\pm k\); it is the sum in (11), with the exact shifts, that is projected.

The distribution atlas is uniform in \(t\). In the virtual vertex, impose the actual final mass shell before scaling its second electron denominator. With \(p'=p+r(Q+tsT)\), Feynman combination divided by \(rt\) gives

\[
\begin{aligned}
\mathcal L={}&-2\{p+(1-a)r(Q+tsT)\}\cdot K\\
&+2s\{a p\cdot A+(1-a)p'\cdot B\}\\
&+rt\{a(-K+sA)^2+(1-a)(-K+sB)^2\},
\qquad 0\leq a\leq1 .
\end{aligned}
\]

There is no \(Q/t\) term. The two normalized final shell functions are \(2p\cdot(Q+tsT)+r(Q+tsT)^2\) and the corresponding \(p_2\) expression. At \(ts=0\), separated \(Q\) normals rectify the constraints and exclude the nonzero-null \(Q\) photon pole. At \(s=0\), the future-timelike convex \(K\) normal excludes its nonzero-null photon pole. At positive ratios, the independent \(T,T_2,A,B\) energies give the same bounded coordinate cover. Every \(r,t\) derivative has polynomial coefficients in these normalized coordinates.

For a mixed self color, the normalized final constraint contains \(Q\pm tK+tsT\), again smooth through \(t=0\). At zero switching its two particle normals are separated, and an active massive pole cannot be adjacent to a nonzero real photon. The independent relative self energies provide the serial coordinates at positive switching, with (10) disposing of their apparent singularity as switching vanishes.

The outgoing density arguments retain these same parameter bounds in the massive coarea chart. If \(\mathbf p'=\mathbf p+r\mathbf V\), use the exact divided energy

\[
\frac{E(\mathbf p+r\mathbf V)-E(\mathbf p)}r
=\int_0^1\mathbf v(\mathbf p+ur\mathbf V)\cdot\mathbf V\,du,
\qquad
\mathbf V=\mathbf Q+ts\mathbf T
\ \text{or}\ \mathbf Q\pm t\mathbf K+ts\mathbf T.
\]

The separated two-particle normals therefore give smooth charts at \(r=0\), with \(p'-p=O(r)\), \(\partial_t p'=O(r)\), and \(\partial_r\partial_t p'=O(1)\). Differentiating the endpoint densities introduces no inverse hierarchy scale and does not commute them through a recoil kernel.

After the complete self contractions and their mass values have been grouped, this normalized family has the finite parameter derivatives used for recoil and hierarchy subtraction. The one-loop scalar endpoint kernel is bounded, together with those derivatives: its cosine norm cancels against the actual Weyl norm, and its remaining sine kernel has integrable moments. Thus no uncancelled \(\log s\) is hidden in a claim of a uniform family.

For independent self switches, put

\[
B_{12}(u)=\frac12\int_0^\infty
\{h_1(x+u)h_2(x)+h_2(x+u)h_1(x)\}\,dx.
\]

Then \(B'_{12}(0)=-h_1(0)h_2(0)/2\). On a normalized spatial annulus the sine kernel \(S\) is uniformly Schwartz, and its first moment is zero because the band spectrum vanishes at zero. The complete mass/Weyl phase can therefore be written

\[
-\frac1s\int_0^\infty
\{B_{12}(s\tau)-B_{12}(0)\}S(\tau)\,d\tau
=-s\int_0^\infty\tau^2S(\tau)
\int_0^1(1-u)B''_{12}(us\tau)\,du\,d\tau.
\]

This is \(O(s)\), with the required transported-velocity and scale derivatives bounded by finite switching seminorms. The full self reference has the finite phase after its bands are summed; this annular identity is used only to prove uniformity of a complete contraction sum.

For the external-self defect one can be more explicit on the small-\(s\) part of that cover. Its integrated band symbol has the form

\[
\Delta\Sigma_\lambda(\lambda sA)
=\lambda^2\{F_\lambda(sA)-F_\lambda(0)\},
\]

so its serial division is \(\lambda\) times the fixed \(A/(2p\cdot B+\lambda sB^2+i0)\) family in (10). The band estimate also permits the Euler derivatives \((\lambda\partial_\lambda)^jF_\lambda\), \(j\leq2\), with at most a fixed logarithmic power: differentiating a smooth spatial band retains its annular support, and the recombined energy tails retain their degree. In particular,

\[
\partial_r\partial_t\{rt f(rt)\}
=(1+\lambda\partial_\lambda)^2 f(\lambda),
\qquad \lambda=rt.
\]

This allows logarithms but introduces no inverse \(r\) or \(t\). The noncompact energy complement of the virtual vertex has the analogous current-defect bound. The resulting assertion is a bound on these weighted scale derivatives, not literal \(C^2\) continuity of a logarithmic symbol at \(\lambda=0\).

The forest vanishes on the softer face by (11) and on the common zero-recoil face by (8)–(9). Taking the two differences, or their integral Taylor remainder with the preceding logarithmic derivative bounds, gives

\[
\left|F_{qk,a}^{\lambda,r,\epsilon}(\varphi)\right|
\leq C\lambda\,
\bigl(1+|\log\lambda|+|\log r|\bigr)^N
P(\varphi),\qquad \lambda\leq cr.
\tag{12}
\]

Here \(P\) is a fixed finite seminorm in the compact switching and packet tests. The logarithms allow the already summed regular local coefficients. The gain in (12) is the smaller scale \(tr\), not just the global recoil \(r\). This is also the reason to subtract the full softer Gaussian group before estimating a mixed placement.

## A softer exchange color

The reverse hierarchy is handled after integrating a complete hard self-photon band. A pointwise identity in an unintegrated hard loop momentum is not required and would not justify assigning an arbitrary individual cell a Hermitian local jet.

Let \(|q|\asymp\lambda\leq cr\), \(|k_\perp|\asymp r\), and \(\epsilon=\lambda s\). Use one fixed auxiliary timelike \(w\) in the spatial filter and in both Ward partners; hold it fixed during the residual derivatives. The full energy integral of that band has the positive threshold gap and the defect bounds established in [self-jet-induction.md](self-jet-induction.md):

\[
\|\partial_u^j\Delta\Sigma_r\|
\leq C r^{2-j}L(r)^N,\quad j\leq2,
\qquad
\|\partial_u^j\Delta V_r\|
\leq C r^{1-j}L(r)^N,\quad j\leq1,
\tag{13}
\]

where \(L(r)=1+|\log r|\). The residual vector \(u\) includes every independent self injection, the current injection, and its soft transfer. Subtracting the degree-one self jet and degree-zero current jet gives

\[
(1-T^1)\Delta\Sigma_r=O(\lambda^2L(r)^N),
\qquad
(1-T^0)\Delta V_r=O(\lambda L(r)^N).
\tag{14}
\]

For an external-self placement its actual serial total can be only \(O(\epsilon)\), rather than \(O(\lambda)\). One does not bound such a propagator by \(1/\lambda\). Recenter the proper block at its actual on-shell endpoint \(p_*\), which is the transported \(p'\) on the outgoing side. Its self residuals are then \(\epsilon A\), and its quadratic Taylor remainder is \(O(\epsilon^2L(r)^N)\). Factoring its mass-value difference in the independent relative and total variables as in (10), before dividing by the serial pole, gives \(O(\epsilon L(r)^N)\), hence \(O(\lambda L(r)^N)\). This avoids the spurious \(\lambda^2/\epsilon\) obtained by freezing the outgoing base too early. The auxiliary recentering is a subtraction and addback in the forest; it does not change the fixed physical counterterm.

The polarized jet addback is the local kinetic/current group

\[
D_Z=Z^{1/2}D_{\mathrm{ref}}Z^{1/2},
\qquad
G_Z\left(Z\frac{\delta D_{\mathrm{ref}}}{\delta A_\mu}\right)G_Z
=Z^{-1/2}G_{\mathrm{ref}}
\frac{\delta D_{\mathrm{ref}}}{\delta A_\mu}
G_{\mathrm{ref}}Z^{-1/2}.
\tag{15}
\]

Its symmetric derivative of the switching is included. Equation (15) holds with independent switching factors at the self and current slots; it is applied before contracting the exchange photon. The complete charged line has remote endpoints where the switching vanishes, so the internal kinetic/current jet cancels. The full fixed-scheme mass relation supplies its scalar partner. No isolated dyadic mass coefficient is independently set to zero.

Replacing a sum of jets restricted to \(r>\lambda\) by the complete local coefficients leaves a mass tail \(O(\lambda^2L(\lambda)^N)\) and a kinetic/current tail \(O(\lambda L(\lambda)^N)\). The mass tail is not divided by \(\epsilon\) in isolation. Keep its assigned contact and current partner, so its external-self insertion remains

\[
\frac{F_{<\lambda}(p_*+\epsilon A)-F_{<\lambda}(p_*)}
{\epsilon(2p_*\cdot B+\epsilon B^2+i0)}.
\]

The numerator is first written as \(\epsilon A\) times the integrated first derivative. That derivative tail is \(O(\lambda L(\lambda)^N)\), giving the same positive bound as (14), uniformly in \(\epsilon/\lambda\). This keeps the partition weights out of the Ward differentiation and retains the overlap/contact contribution instead of discarding it. A naked mass tail divided by \(\epsilon\) would leave an unresolved boundary.

A mixed hard self photon would transfer a nonzero real momentum of size \(r\) to the corrected line, while its exchange and injections have size at most \(O(\lambda)\). Its actual massive shell therefore has empty support for sufficiently large \(r/\lambda\). The corresponding full pure-reference group is retained. An exchange modifier placement is generated by the same local identity (15); no new current jet is obtained by replacing its Wightman contraction by a Feynman propagator.

The finite Gaussian hard band must also be retained. Its spectral value at the origin is zero, so its isolated self phase tends to zero for fixed \(r\), but its finite-switching endpoint term is only \(O(\epsilon/r)\). The sum over \(r\) is nonuniform at \(r\sim\epsilon\) and reproduces \(c_2\). Accordingly (15) is applied to the microscopic-minus-reference defect while the reference is kept exact. It is not a proof that the absolute soft current jet is zero.

Combining (13)–(15) gives (12) in the reverse hierarchy, after the hard-band pushforward. The independent serial, jet-tail, and finite-reference details are proved in [forward-self-hard-face.md](forward-self-hard-face.md). This is the required scale-face statement for the actual integral; it is stronger than a Ward identity restricted to exactly \(q=0\), and weaker than an unnecessary pointwise identity in the unintegrated \(k\).

## Inner scale, profile, and reconstruction

If one color has size \(O(\epsilon)\), keep that color on a scaled ball through its photon origin. Independent switching energies supply the massive denominators and deltas; the photon distribution remains a fixed factor in its momentum. The same self mass-value factorization is performed before serial normalization. The softer-self estimate gives \(O(\epsilon)\) per harder exchange band; the softer-exchange estimate gives \(O(\epsilon L(r)^N)\) per harder self band. If both colors are inner, (8)–(10) identify the full Gaussian two-line group and the defect gains \(\epsilon\). The unbounded-energy tail of a spatial band is included by the self/current estimates behind (13).

The profile comparison does not alter the power count. An actual ray mode minus its leading profile-frequency mode is \(O(\epsilon/(|k|+\epsilon))\), while the difference between two normalized profile-frequency modes is bounded at zero photon energy. The former gives the vanishing one-loop comparison already proved in [self-energy-tail.md](self-energy-tail.md); the latter supplies a soft power. In the \(q\ll k\) hierarchy its finite Gaussian reference is kept before the current defect is estimated. Its diagonal remains (5), so the restored smooth profile contribution has a vanishing forward coefficient as in (7). Neither this comparison nor (15) replaces the prescribed Coulomb term by a full c-number self-pair subtraction.

The bound (12), its reverse hierarchy, and the inner estimates have the summable majorant

\[
\int_0^{r_0}\frac{d\lambda}{\lambda}
\int_0^{r_0}\frac{dr}{r}\,
\min(\lambda,r)
\bigl(1+|\log\lambda|+|\log r|\bigr)^N<\infty.
\tag{16}
\]

They therefore construct the limit of the causal forest \(F_{qk,a}\), keeping both the dispersive and cut parts. The fixed hard complement is the already controlled hard-loop current group. A soft self color with a regular nonforward exchange uses the transported one-loop endpoint comparison; the remaining complementary hard regions have the same mass/current normalization as above.

Now integrate each reference color first in the exact algebraic rearrangement of (2):

\[
M_{qk,a}=F_{qk,a}+\mathfrak\Gamma_kM_q
+\mathfrak\Gamma_qM_k
-\mathfrak\Gamma_q\mathfrak\Gamma_k I.
\tag{17}
\]

The isolated one-color limit is \(M_k\to c_2I\), while \(\Gamma_k I=c_2 I\). Thus the last two limits in (17) are equal and cancel. Their common value is the prescribed Gaussian diagonal contact, not an arbitrarily chosen extension. This proves the reconstruction (1), retaining \(c_2B_2^{\mathrm{ex}}\) through (7). Adding the two possible corrected electron lines gives diagonal multiplier \(2c_2\).

All compact-switching estimates use a finite number of seminorms of the independent original tests. The full finite-order colored coefficient, after external packet testing, is a fixed tempered distribution in those switching momenta. The compact point-value and rate therefore extend to arbitrary Schwartz switching by [scaling-tail.md](scaling-tail.md). This use of the fixed kernel comes after its complete branch and reference reconstruction; it is not a tail estimate for a detached formal eikonal term.

Finally, the exchanged electron routing is obtained with the actual outgoing permutation and Fermi sign. Its forward neighborhood is disjoint from the direct one on the chosen compact same-side-separated support. This gives the same result there, followed by antisymmetrization. The statement covers this forward photon-chord vertex/self/dressing group, including its finite dispersive contribution, and leaves the other fourth-order graph families and the all-order proposition to their separate assembly.

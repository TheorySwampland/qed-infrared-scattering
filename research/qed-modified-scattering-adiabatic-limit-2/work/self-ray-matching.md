# Two-loop self-ray defect forest

The two-loop self-ray problem admits a sharper subtraction than mass normalization alone: subtract the full degree-one jet of a harder self-energy **defect**, together with the degree-zero jet of its current-vertex defect. The defect is microscopic QED minus the eikonal reference. Its extra recoil power makes both jet coefficients infrared integrable. Ward, permutation, and adjoint identities organize the added-back jets into a local covariant kinetic insertion, whose ray evolution changes only by endpoint factors.

This note establishes the normalized remainder bound and the local-jet endpoint identity, and gives the finite branch classification needed to assemble them. It records a local two-loop self-ray matching argument on a regular hard core, with the qualifications below. The derivation awaits independent review. It does not establish the full sixth-order scattering coefficient or an all-order self-ray induction.

## Scope and reference

Select one incoming or outgoing massive ray, initially an outgoing electron of momentum \(p=mw\), \(w^2=1\). Its momentum lies in a fixed compact set. A smooth hard spinor kernel is attached at the inner end, and all hard recoil arguments stay in a regular compact neighborhood. The selected contribution has two labeled photon colors with both endpoints on this ray, including all microscopic orders, the matching mixed and Weyl placements, reducible serial terms, and the required local counterterm forests. No self-pair Coulomb term is added to the modifier.

Use one fixed scheme satisfying the axioms and the compatible mass-value, photon, and Ward conditions described in [joint-normalization.md](joint-normalization.md). Jets below are Taylor subtractions and addbacks in a proof. Their finite coefficients are computed from that scheme; they are not new normalization parameters adjusted for a switching function or profile.

Choose a real even reference frequency filter equal to one near zero. The corresponding linear ray model and its mass subtraction are the [exact Gaussian comparator](self-ray-comparator.md). Its full dressed coefficients, including reducible and counterterm terms, converge at every order. In particular its two-loop proper self-energy is not the square of its one-loop proper self-energy. The [ordinary microscopic threshold calculation](two-loop-threshold.md) is consistent with this reference, but is not used as a replacement for the independent-injection argument below.

An arbitrary actual profile can be compared to this convenient reference at the Weyl level. Their profile difference vanishes at zero momentum, so the relative ray mode is bounded at zero photon energy and is square integrable. The Gaussian relative factor therefore has a coefficientwise switching-independent limit. In the non-Gaussian remainders, replacing an eikonal \(1/|k|\) mode by that difference improves the soft degree. This comparison concerns linear Weyl factors; it does not subtract a fictitious profile-dependent Coulomb self phase.

## Hard partition with a fixed parameter

Introduce an auxiliary timelike vector \(w\), held fixed while differentiating the soft external momenta. For hard-jet classification choose real nonnegative dyadic photon bands \(\chi_r(\sqrt{(w\cdot k)^2-k^2})\), supported at spatial momentum of order \(r\) in the \(w\)-rest frame. Their photon covariance is realized by a spatially filtered free field, so chronological ordering and cut identities are preserved. The same band is used in a hard self subgraph, its current-inserted subgraph, and its counterterm subtraction. The current Ward identity is applied to

\[
\Sigma(q;w),\qquad \Gamma^\mu(q+\ell,q;w)
\]

as an identity in \(q,\ell\), **holding \(w\) fixed**. Only after taking the Taylor jet set \(q=mw\). The pointwise electron-line Ward identity then introduces no derivative of the photon partition. Differentiating the composed function \(\Sigma(p;p/m)\) instead would introduce extra partition terms and is not the operation used here.

A hard photon annulus has no simultaneous photon/electron pinch for sufficiently smaller external momenta and injections. At zero external residual momentum a nonzero null photon cannot be orthogonal to the timelike \(p\). Repeated massive factors have the same boundary prescription. The proper-self no-pinch result in [self-ray-recursion.md](self-ray-recursion.md), and its [mixed-ray extension](mixed-ray-pinch.md), give uniform parameter derivatives of these boundary-value products. Consequently the hard one-loop blocks are smooth in **all** softer momentum and insertion variables, not merely in an ordinary translation-invariant off-shell energy.

The spatial band leaves the photon energy unbounded. [The hard-jet construction](self-jet-induction.md) supplies the required energy-tail estimate: on \(r\ll\omega=|k^0|\ll m\), the self defect costs \(r^3/\omega\), the current defect \(r^3/\omega^2\), and each residual derivative costs at most another \(\omega^{-1}\). Their dyadic sums retain the powers in (1)–(2). The negative-energy pole region and large-energy tail contribute \(O(r^3)\). Energy subpartitions can be used for these estimates, but are recombined before classifying a jet by its reality or time-reversal symmetry. A generic even four-momentum cutoff alone would not justify those identities.

Ultraviolet subtractions belong to the fixed scheme and are made before this soft comparison. The hard complement has a threshold gap after the soft photon neighborhoods are removed. Its Taylor jets are finite local mass/kinetic/vertex insertions; its remaining derivatives are controlled by the usual subtracted hard-kernel argument. Neither a cutoff propagator nor a cutoff loop is declared causal by itself. The full Gaussian reference is kept intact before its regular complement is separated.

## Defect jet bound

Let \(u\) collect every softer momentum and every actual endpoint injection entering the hard block. Let \(H_{2,r}(u)\) denote its projected two-fermion self block and \(H_{3,r}^\mu(u)\) its projected current vertex. Define their microscopic-minus-reference defects by \(\Delta H_{2,r}\) and \(\Delta H_{3,r}\).

On a soft photon annulus of scale \(r\), the eikonal self block has degree one and its current vertex has degree zero. The exact-minus-eikonal electron denominator, Dirac numerator, or complementary energy projector supplies one extra power of \(r\). Uniform normalized parameter differentiation therefore gives

\[
\|\partial_u^j\Delta H_{2,r}\|
\leq C_j r^{2-j}(1+|\log r|)^M,
\qquad j\leq2,
\tag{1}
\]

\[
\|\partial_u^j\Delta H_{3,r}\|
\leq C_j r^{1-j}(1+|\log r|)^M,
\qquad j\leq1,
\tag{2}
\]

for \(|u|\leq cr\), in finite test-function seminorms. One can take \(M=0\) for an unsubtracted one-loop annulus; allowing a fixed finite logarithmic power is harmless. Local lower counterterms are kept separately as exact local jets.

These are defect estimates. A corresponding estimate with \(r^2\) for the full microscopic self block would be false. At fixed scale the bounds follow by differentiating the recoil homotopy between the exact massive propagator and its frozen-ray denominator. The proper no-pinch estimate makes this a distributional homotopy through its poles. The positive-energy numerator projector is \(P_w=(1+\slashed w)/2\); a complementary boundary projector already gains a soft power, since

\[
\frac{\slashed p+\slashed\ell+m}{(p+\ell)^2-m^2+i0}(1-P_w)
=\frac{\slashed\ell(1-P_w)}{(p+\ell)^2-m^2+i0}.
\]

Thus the projected leading block has the stated ray form, while the remaining spin matrices belong to the improved remainder. Their ordering is not changed.

Define the jets and remainders

\[
J_{2,r}=T_u^1\Delta H_{2,r},\quad
R_{2,r}=(1-T_u^1)\Delta H_{2,r},
\]

\[
J_{3,r}=T_u^0\Delta H_{3,r},\quad
R_{3,r}=(1-T_u^0)\Delta H_{3,r}.
\tag{3}
\]

For a softer scale \(\lambda=tr\), Taylor's integral remainder gives

\[
R_{2,r}=O(\lambda^2(1+|\log r|)^M),
\qquad
R_{3,r}=O(\lambda(1+|\log r|)^M).
\tag{4}
\]

The same bounds hold after finitely many normalized-variable derivatives. In particular, one derivative in a soft actual injection lowers the indicated power of \(\lambda\) by at most one.

## The local jet and its Ward partner

The hard self block has two switching-weighted charged endpoints. Its degree-one Taylor polynomial produces a local kinetic term with the symmetric endpoint derivative. The derivative-switching term is therefore retained. At the projected base point \(q=mw\), the little group fixing the auxiliary \(w\), together with parity, makes the surviving derivative vector proportional to \(w\). Hermiticity fixes the imaginary half-derivative accompanying the kinetic term. Time reversal of the complete bulk graph and band orbit excludes an additional real derivative-switching potential, as derived in [self-jet-induction.md](self-jet-induction.md). The jet is extracted before selecting a half-ray. Charge conjugation alone would not exclude an auxiliary-vector scalar term \((w\cdot\partial g^2)\bar\psi\psi\); the classification without that auxiliary vector in [joint-normalization.md](joint-normalization.md) has a different scope.

The hard current jet has degree zero. With the same photon cutoff, the Ward identity fixes its coefficient to the kinetic coefficient. The coefficients have the required adjoint reality: the hard photon region has a positive threshold gap at the expansion point, and the fixed unitary scheme supplies the reflection identity. The same statements hold for the reference block and hence for their difference.

Let \(h(t)=g(tw)\) and let \(\Phi(t)\) be the ray photon field. The summed local kinetic/current jet is consequently the insertion generated by

\[
D_Z=Z^{1/2}D Z^{1/2}
=Z D+\frac i2Z',
\qquad D=i\partial_t+e h\Phi,
\qquad Z=1+e^2z h^2,
\tag{5}
\]

with a real finite matching constant \(z\). This equation records the jet's form, not a freedom to retune \(z\) after fixing the strong mass-value scheme. A possible real total-ray-derivative potential would also give only an endpoint phase; the complete bulk time-reversal identity removes it here. A transverse derivative-switching potential is not allowed by the projected jet construction and must not be dismissed merely by a ray Ward identity.

The exact retarded Green kernel satisfies

\[
G_Z(t,s)=Z(t)^{-1/2}G(t,s)Z(s)^{-1/2}.
\tag{6}
\]

Thus an insertion of the whole jet changes a dressed half-ray only by endpoint factors. At its hard endpoint \(h(0)=1\), and at infinity \(h=0\). All such factors are independent of the switching shape.

There is a useful explicit order-four identity. On full-line compact interior tests write

\[
g_0=(i\partial_t)^{-1},\quad F=h^2,\quad
K=\tfrac12\{F,i\partial_t\},\quad V=h\Phi,
\quad G_1=-g_0Vg_0,\quad G_2=g_0Vg_0Vg_0.
\]

Then

\[
\begin{aligned}
&g_0KG_2+G_1KG_1+G_2Kg_0
+g_0FVG_1+G_1FVg_0\\
&\hspace{4em}=\frac12(FG_2+G_2F).
\end{aligned}
\tag{7}
\]

The kinetic insertions, including \(ihh'\), and the Ward-related photon vertex therefore leave only endpoint terms. Equation (7) is applied before photon contraction. Multiplication by the Weyl factors generates the actual mixed and pure branches with their own prescriptions; no Wightman contraction is replaced individually by a Feynman propagator.

The mass-subtracted reference operator contains its local \(e^2\mu h^2\) mass term as well. Conjugating that full operator by \(Z^{1/2}\) produces an order-four local \(h^4\) mass cross term. It is part of the mass-counterterm forest. The overall mass-value normalization removes the remaining constant at that order. Omitting this cross term would invalidate the addback argument. Higher local hard-hard kinetic jets give the corresponding order-four endpoint factor.

More explicitly, after the remainder in (8) has had its zero-injection value removed, any residual mass mismatch at this order has the form \(e^4d_m h^4\): its vertex degree fixes the fourth power, and derivative-switching terms belong to the kinetic jet just classified. At constant switching, its coefficient is the difference of the actual and reference normalized self-energy values after the kinetic insertion, including the \(z\mu\) cross term. Both mass values are zero and the conjugated reference still has zero mass value, so \(d_m=0\). This identifies the mismatch for the complete two-loop mass forest; it is not a statement for an isolated dyadic jet. The general algebra, with an unremoved mismatch kept explicit, is recorded in [local-ray-jet.md](local-ray-jet.md).

## Explicit two-loop forest

Separate the photon scales into comparable sectors and the two ordered sectors \(\rho_i\ll\rho_j\). Let \(\Delta_{12}\) be the complete microscopic-minus-ray proper two-color kernel. In an ordered sector subtract the appropriate hard defects from (3): the nested graph supplies a two-fermion hard block, and the crossed graph supplies its current-vertex block. Schematically, with every injection retained,

\[
\mathcal R_{12}
=(1-P_{m,12})\left[
\Delta_{12}
-\sum_{i\ne j}\vartheta_{i\ll j}
\operatorname{Ins}_i(J_{2,j},J_{3,j})
\right].
\tag{8}
\]

Here \(P_{m,12}\) is the outer zero-injection mass-value projection, and \(\operatorname{Ins}_i\) means insertion in every electron-line position allowed by the original graph. The compact sector weights \(\vartheta\) are kept on the outside of the Taylor operation. Formula (8) includes the overlap term \(+P_{m,12}\operatorname{Ins}(J)\). It is not the subtraction of an inner mass constant followed by omission of the outer counterterm overlap.

No forest with two competing harder one-loop blocks occurs within a fixed proper ordered sector. Their overlap is the comparable-scale region. Reducible words with an empty photon prefix are treated as compositions of the already matched one-loop blocks and their independent serial variables. Local jet products in these words are precisely the higher terms of (6), rather than an extra unaccounted overlap.

## Remainder at every scale

Put \(\lambda=tr\), \(0<t\leq1\), and initially \(\epsilon\leq\lambda\).

For a nested self graph, the outer soft photon measure and propagator contribute \(\lambda^2\); its two adjacent electron propagators contribute \(\lambda^{-2}\). Inserting the self remainder in (4) therefore leaves a proper kernel of order \(\lambda^2\). For a crossed graph, the outside factors contribute \(\lambda\), while the vertex remainder contributes another \(\lambda\). It has the same order.

The outer mass-value difference supplies one power \(\epsilon\) and at most one inverse \(\lambda\). The independent final serial propagator costs \(\epsilon^{-1}\). Consequently the attached remainder on one ordered pair of shells is

\[
O\!\left(tr\,[1+|\log r|+|\log t|]^M\right).
\tag{9}
\]

This is summable against \(dt/t\,dr/r\). The proper-self normalized denominator theorem controls the poles and the derivatives used in the mass-value difference; (9) is not an absolute-value estimate of a Feynman integrand.

On comparable scales, the proper microscopic-minus-eikonal recoil has one extra global soft power. After the same outer mass-value difference and serial attachment its shell contribution is \(O(r)\), agreeing with (9) because \(t\) is bounded below.

If \(\lambda=O(\epsilon)\), use the inner scaling with fixed photon distributions and independent injection coordinates. The proper remainder is \(O(\epsilon^2)\); serial attachment gives \(O(\epsilon)\) per remaining harder shell. Summation gives \(O(\epsilon(1+|\log\epsilon|)^{M+1})\). If both photons are inner, the same argument gives \(O(\epsilon(1+|\log\epsilon|)^M)\). Thus the switching boundary contributes no residual shape-dependent term.

### Jet addback and partition overlap

By (1)–(2), a hard-shell mass coefficient is \(O(r^2\log^M r)\), while its kinetic coefficient and current partner are \(O(r\log^M r)\). Their sums down to zero hard scale converge. Replacing the sector-restricted jet sum by the full local coefficient changes the kinetic/current sum by at most \(O(\lambda\log^M\lambda)\), and its mass sum by \(O(\lambda^2\log^M\lambda)\). These errors give the same positive soft power as (9).

This replacement is why the sector partition does not leave a nonlocal, soft-momentum-dependent kinetic coefficient. One first retains its exact dependence, estimates the missing lower shells, and only then uses the constant summed jet in (5). A photon partition or profile filter is never differentiated through a Ward identity after being silently identified with the external momentum.

## Mixed branch and reducible word

There are finitely many endpoint-placement cases for two colors.

* If the harder color has two microscopic endpoints, its hard self or current block is one of the blocks in (3). The local jets are inserted before contracting the softer photon. Equation (7) therefore supplies all of their softer Feynman, mixed, and Weyl placements. The worst outside soft power is \(\lambda^{-1}\) for a self remainder and degree zero for a current remainder; (4) again gives \(O(\lambda)\). Pure soft-Weyl terms belong to the same operator identity, not to a separate uncanceled logarithm.
* If the harder color has one asymptotic endpoint, its one microscopic endpoint carries a nonzero on-shell photon momentum. After the endpoint it leaves the electron off shell by order \(r\). A softer closed microscopic pair entirely before that endpoint is a reducible one-loop self block multiplying the exact harder radiative kernel. Its already established one-loop matching is applied with its own independent variables. If the soft pair straddles or follows the hard endpoint, at least one formerly soft electron denominator has scale \(r\); the recoil or hard-difference factor then gives the positive bound in (9). On the hard Wightman shell, \(|p\cdot k|\geq c r\), so this counting has no hidden hard electron pole.
* If the harder color has two asymptotic endpoints, its reference factor is independent of the microscopic softer block. The Gaussian reconstruction and the one-loop remainder are tensor products in the color variables. The finite self-reference phase is retained.

For reducible microscopic words, choose independent relative injections for each proper block and independent cumulative totals for its serial propagators, as in [normalization-scheme.md](normalization-scheme.md). The triangular change of variables permits tensoring the one-loop matched kernels and their uniform remainders. This is a kernel composition argument; it does not multiply unspecified weak limits on moving vectors.

The unintegrated Gaussian reference is subtracted before its color variables are integrated. Its nonzero finite self phase is part of the reconstruction. The exactly solved reference, the local endpoint factors, and the positive-degree remainder exhaust this two-color self-ray group. Identical-photon factorials are restored only after the labeled calculation.

### Hard mixed endpoint and the softer reference subtraction

The hard mixed case requires an additional explicit subtraction; recoil in the harder color alone is not enough. In particular, one soft microscopic endpoint before the hard microscopic endpoint, with the other soft endpoint in the modifier, gives two individually marginal cells. Its harder recoil factor is \(r\), not \(\lambda\).

Write \(\Delta_h^{\rm MA}\) for the exact-minus-ray one-color kernel with one microscopic and one asymptotic hard endpoint, and let \(\Delta_{s,h}^{\rm MA}\) include **every** placement of the softer color while keeping that hard placement. The softer placements comprise two microscopic endpoints, one microscopic plus one modifier endpoint, two modifier endpoints, and its local serial mass subtraction. Denote their complete unintegrated one-color Gaussian reference by \(\mathfrak B_s\). It is not replaced by zero.

At the softer normalized face, only microscopic soft endpoints preceding the hard microscopic endpoint can have the maximal soft denominator degree. Their summed prefix reduces to the scalar eikonal factors at the external momentum \(p\). The harder gamma order and its photon operator are left intact. Since the two photon colors do not contract with each other, the projected soft photon operators commute with the harder color; the external density is already evaluated at its fixed ray momentum. Combining the two-, one-, and zero-microscopic soft placements, including their mass term, therefore gives

\[
P_s\Delta_{s,h}^{\rm MA}
=(P_s\mathfrak B_s)\,\Delta_h^{\rm MA}.
\tag{10}
\]

The virtual prefix, mixed prefix, and pure Weyl term have the same coefficients and prescriptions as the one-loop half-ray comparator. They must be summed before (10) is used. The case with a soft microscopic endpoint after the hard one has already lost a soft denominator and is a remainder. The microscopic recoil inside the soft prefix has an extra \(\lambda\), also a remainder. Thus (10) includes the soft-MA and soft-AA placements missing from a discussion of closed microscopic pairs alone.

Define the mixed forest remainder by the exact subtraction

\[
\mathfrak F_{s,h}^{\rm MA}
=\Delta_{s,h}^{\rm MA}-\mathfrak B_s\Delta_h^{\rm MA}.
\tag{11}
\]

The one-loop mass subtraction is performed inside \(\mathfrak B_s\) before normalizing its serial denominator. Its compact normalized distribution family is bounded; a mass-value difference cancels the apparent inverse switching power, as in the one-loop serial proof. The hard one-color defect has the normalized gain \(r\). Equation (10) makes (11) vanish at the softer ratio face. Hadamard division in that smooth normalized family supplies the additional factor \(t=\lambda/r\). Consequently

\[
\mathfrak F_{s,h}^{\rm MA}=O(tr)
\]

up to the finite logarithmic powers already allowed in (9). This is the gain that was unavailable from harder recoil alone.

The addback in (11) is controlled by integrating the independent softer reference variables first, with an upper soft cutoff of order \(r\). Its renormalized phase is uniformly bounded for \(0<\epsilon/r\leq1\). For a scaled reference spectrum \(A_r(\omega)=A(\omega/r)\), the identity is exactly

\[
E_{\epsilon,r}=E_{\epsilon/r,1},
\qquad E_{\epsilon,r}=M_{\epsilon,r,\rm ren}-\tfrac12C_{\epsilon,r}.
\tag{12}
\]

The one-loop endpoint lemma gives a bounded family and a fixed limit as \(\epsilon/r\to0\). Smooth profile filters on the cutoff band have the same uniform bounds after rescaling, since their required seminorms are bounded. Multiplying this bounded reference by the harder defect's factor \(r\) gives a summable hard-shell addback. The boundary \(r=O(\epsilon)\) vanishes by that factor; no uniform limit in the ratio \(\epsilon/r\) is falsely asserted there. The finite self phase is therefore retained with its correct coefficient.

For a hard-AA placement there is no harder microscopic recoil defect. Its pure reference factors tensor with the complete softer reference or its one-loop remainder. This is the corresponding zero-defect case of (10)–(12). Together with the proper hard-MM jet forest and the independent serial compositions, these formulas complete the endpoint-placement classification used above.

## Switching tail and hard complement

The compact normalized-injection estimates extend to Schwartz switching by the actual-injection localization of [self-energy-tail.md](self-energy-tail.md). On a dyadic normalized-injection annulus \(|Q|\asymp R\), write \(Q=RU\). The new adiabatic scale is \(\epsilon R\), while \(U\) has compact support. The actual-injection cutoff ensures this new scale remains in the fixed small neighborhood where the estimates apply. Measures, derivatives, and the finite number of coordinate maps lose only powers of \(R\); Schwartz seminorms absorb them. The positive inner remainder becomes \(O(\epsilon R\log^M(\epsilon R))\), which is summable with the same finite-seminorm argument. The exact Gaussian and endpoint pieces already admit every real Schwartz switching function.

When both photons belong to the hard complement, the proper block is smooth in the small injections after its ordinary ultraviolet subtractions. Its constant term is fixed by mass normalization. Its full linear jet is local and obeys the same permutation, adjoint, and Ward restrictions; it contributes an endpoint factor. The quadratic remainder vanishes after the serial attachment. A massive vacuum-polarization insertion in the self photon has additional soft powers after \(\Pi(0)=0\), so it belongs to this regular-jet or improved-remainder analysis rather than to a new Gaussian cumulant.

## Local matching conclusion

For the stated regular hard core and compact massive ray support, the complete two-color self-ray group has a switching-independent local adiabatic limit after its fixed mass and Ward normalizations. The reference part is the exact Gaussian two-loop coefficient; hard matching supplies finite endpoint constants; all other terms have the positive scale bound (9) or a regular hard limit. The argument retains the independent internal switching injections. It is stronger than checking the ordinary one-variable two-loop self-energy.

The conclusion is restricted to this two-loop same-ray group and its listed branch/counterterm closure. It does not yet give an arbitrary-loop forest of hard jets, uniform bounds for singular hard kernels, or the remaining sixth-order graph groups. An all-order extension must repeat the defect-jet induction with every nested charged subgraph and prove that its local addbacks remain covariant endpoint factors at each step.

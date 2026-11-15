# BRST remainder on a mixed ray forest

Date: 2026-11-15. Status: a restricted all-order power theorem on one common smooth hard core. The completed ordinary mass/current forest may contain both self-ray and interparticle photons, and the marked current may occur inside a self block or inside a coupled terminal. After the external ghost packet is tested, its insertion grows at most as a finite power of \(|\log\epsilon|\). The actual derivative-switching remainder therefore vanishes.

The argument combines [the mixed attachment geometry](mixed-ray-forest.md), [the full-energy self analytic induction](self-ray-analytic.md), and [the marked-current block estimate](marked-current-chord.md). It retains the interparticle photon momenta as shared integration variables. It proves no whole-QED scattering statement and awaits independent review.

## Completed group and insertion

Use the common-hard-core class of the mixed forest: finitely many oriented external massive rays, a compact selected momentum set with distinct velocities on each side, and one common hard kernel smooth with bounded derivatives in the tested recoil neighborhood. Different microscopic and modifier placements retain their different recoil arguments. A singular hard scattering kernel or a pushforward that removes the independent endpoint injections is outside the class.

Include a finite graph of paired photon colors with their actual microscopic, mixed, Weyl, and Coulomb placements. Self-MM components use the fixed complete-family full-matrix mass normalization and its current counterterms. Keep all original endpoint injections independent, including the sums retained at local counterterm vertices. Empty-prefix serial totals are independent of proper relative injections. There are no closed charged loops or additional internal charged interaction components outside these rays and the specified regular hard kernel.

Add exactly one uncontracted ghost half-edge. It can attach to a microscopic current vertex, to an asymptotic current, or to a specified smooth current insertion in the common hard kernel. The latter case has no extra ray denominator and is easier. All other ghost operators are spectators; their Wick contractions reduce the marked insertion to finite sums of radial-angular ghost packets localized to the selected compact soft support. No zero-energy vanishing of those packets is assumed. A complementary hard-ghost region belongs to this theorem only if its resulting marked hard kernel satisfies the same regularity hypothesis.

For a Schwartz vector source \(h_\mu\), let \(\mathcal E_{\epsilon,G}[h]\) denote the coefficient of this completed marked group with source \(h_\mu(\epsilon x)J^\mu(x)c(x)\), including its microscopic/asymptotic placements. Initially all joint normalized switching tests have compact support. No normalization of \(h_\mu(0)\) is imposed.

The target is

\[
\boxed{
|\mathcal E_{\epsilon,G}[h]|
\leq C_G(1+|\log\epsilon|)^{P_G}.
}
\tag{1}
\]

A complete mass/current counterterm group is necessary. A separately chosen microscopic graph need not satisfy (1), because an unnormalized proper self insertion can introduce a power divergence.

## Joint denominator with the ghost retained

Integrate virtual self-photon energies exactly on each ray, as in the mixed forest. Interparticle momenta remain shared variables in their common frame. On each ray, pair cuts stay separated by the mass gap; every potentially soft one-electron denominator is a natural prefix with its original common causal prescription.

Write the ghost momentum as \(k=r n\), \(n=(1,\omega)\). In the rest frame of its microscopic ray, varying \(r\) changes every later one-electron prefix by the same signed null injection. Its derivative has the form

\[
\partial_rD_{a,j}
=\varsigma_a\bigl(n_a^0-\mathbf v_{E,j}\cdot\mathbf n_a\bigr),
\qquad j\text{ after the marked endpoint},
\tag{2}
\]

where \(\varsigma_a\) is one fixed nonzero orientation sign and \(n_a\) is the transformed future null direction. On the compact momentum set,

\[
n_a^0-\mathbf v_{E,j}\cdot\mathbf n_a
\geq n_a^0(1-|\mathbf v_{E,j}|)\geq c>0.
\tag{3}
\]

The shared interparticle momenta are held fixed in this derivative. Thus radial stationarity in a positive conormal relation forces every electron coefficient after the marked endpoint to vanish. The two ghost energy signs only reverse the common sign in (2); they do not permit a cancellation within that ray.

For an asymptotic ghost endpoint, its individual half-ray denominator has a nonzero radial derivative of fixed sign. The same argument removes its single coefficient. Equivalently, in four-momentum shell language the event of an unpaired tested null half-edge would have to be proportional to its null momentum, although it lies on a timelike ray; hence the event is zero.

An open integrated self photon removes the coefficients on its own open interval by the monotone radial derivative in the mixed forest. Actual MA Wightman edges remove their asymptotic and later microscopic coefficients as there. After those removals, delete the self endpoints and aggregate repeated prefixes. The remaining relation is the interparticle event relation excluded by the earliest-future/latest-past argument.

This proof concerns the joint distribution in self spatial momenta, shared interparticle momenta, the ghost radial-angular variables, and the injections. A self block is not first replaced by a pointwise function of a shared interparticle momentum. In particular, neither an equality such as \(k_1+k_2=0\) nor a current/interparticle cancellation is treated as an empty prefix.

At a scale-ratio boundary, each normalized prefix retains its highest active class. If that class contains the ghost, (2) removes its later coefficients. If it contains a self or MA edge, use the corresponding radial removal. The remaining classwise interparticle relation is unchanged. The lowest class where switching survives is controlled by its independent cumulative source energies.

For a ghost origin, retain the smooth-to-boundary measure \(r\,dr\,d\omega\) and its directional test values. Before a product can meet that origin, the independent lowest-scale source energies remove the potentially singular electron coefficients. Inner interparticle propagators remain fixed distributions in their own variables, and inner self photons have their locally integrable shell measures. The compact normalized product criterion therefore holds uniformly at every inner origin and hierarchy face. Exact recoil and the actual Feynman signs are retained, with the small-soft-radius stability used in the mixed forest.

## Geometry when the ghost is harder

A harder microscopic ghost endpoint carries momentum only once on its ray. It therefore creates a persistent suffix toward the hard core, just like a harder interparticle microscopic endpoint. Every harder self interval overlapping it is absorbed by transitive closure. Bounded harder components left outside the suffix are ordinary one-ray self blocks and contain no harder marked current.

Several such suffixes may already be coupled by harder interparticle colors. Keep them, and the marked suffix if present, as one joint terminal distribution. Its softer port derivatives are derivatives of the joint normalized family. No factorization over rays, no separate value at a shared loop momentum, and no on-shell replacement of that terminal is made.

A harder asymptotic ghost endpoint creates no microscopic suffix. Its individual denominator is retained as a hard factor. If the ghost is softer than a bounded harder self component, it is one of that component's current ports. The ordinary all-port self estimate applies; comparable marked components are covered by the marked-current analysis. These alternatives exhaust its position in the laminar component tree.

This placement rule is crucial for mass normalization. A bounded zero-port component outside all hard suffixes has only the softer residual momenta entering its on-shell base. A component whose momentum already includes a harder ghost is not incorrectly assigned such an on-shell mass zero; it belongs to the retained suffix instead.

## Global scale count

Fix a soft subset of the photon/ghost scales. Let \(m_{\rm MM},m_{\rm MA},m_{\rm AA}\) count its paired colors, and let

\[
u_M,u_A\in\{0,1\},\qquad u=u_M+u_A\in\{0,1\},
\]

record whether the marked half-edge belongs to this subset and is microscopic or asymptotic. Let \(h_t\) count all its microscopic soft endpoints inside persistent suffixes, including the ghost when appropriate. Let \(v_q\) count bounded harder self components with \(q\) softer current ports; paired and unpaired ports are counted together.

The quotient has

\[
n_e=2m_{\rm MM}+m_{\rm MA}+u_M-h_t
+\sum_q(1-q)v_q
\tag{4}
\]

electron factors before its anchors, including the final factor into each anchor. Its individual asymptotic factors number

\[
n_{\rm as}=m_{\rm MA}+2m_{\rm AA}+u_A.
\tag{5}
\]

Each paired photon contributes two scale powers from its measure and covariance. The uncontracted ghost shell measure also contributes two. Thus

\[
\begin{aligned}
d_{\rm bare}
&=2(m_{\rm MM}+m_{\rm MA}+m_{\rm AA})+2u-n_e-n_{\rm as}\\
&=u+h_t-v_0+\sum_{q\geq2}(q-1)v_q.
\end{aligned}
\tag{6}
\]

Every bounded zero-port component contributes its full-matrix mass-value power, with its fixed addback and lower-shell overlap retained. After restoration of the genuinely empty-prefix serial factors,

\[
\boxed{
d_{\rm mass}
\geq u+h_t+\sum_{q\geq2}(q-1)v_q\geq u.
}
\tag{7}
\]

A genuinely empty prefix is controlled by switching alone. Its proper mass-value difference supplies \(\epsilon\), and its independent serial factor costs \(\epsilon^{-1}\). The mixed-forest proof performs this cancellation before assigning a soft degree; it does not replace \(\epsilon^{-1}\) by \(\lambda^{-1}\) when \(\epsilon\ll\lambda\). A zero of a nonempty shared momentum sum is instead handled by the joint denominator theorem and is never declared an empty prefix.

Equation (7) gives nonnegative degree for a soft subset that excludes the ghost, and at least one extra degree for every subset containing it. Thus the forest may be bounded without the positive defect gains needed for finite scattering/reference matching. Only the ordinary completed mass/current family is used.

## Ghost weight in a cell

Let \(r\) be the dyadic scale of an annular ghost cell. For ordinary paired momenta below \(\epsilon\), use the fixed inner balls of the mixed forest. The ghost's natural weight is

\[
w_\epsilon(r)=\frac{r^2}{\max(r,\epsilon)}.
\tag{8}
\]

For \(r\geq\epsilon\), equation (7) supplies exactly the factor \(r\): as the ordered soft subset first acquires the ghost, its degree increases by at least one. All subsequent relative-scale factors retain that power. Stripping it leaves a nonnegative degree on every paired-color face.

For \(r<\epsilon\), the ghost measure still supplies \(r^2\), while every denominator affected only at that endpoint is normalized at the switching scale or a larger active scale. It costs at most \(\epsilon^{-1}\). The inner source-coordinate bound therefore gives \(r^2/\epsilon\), not an unjustified inverse ghost energy. One can equivalently combine this region into a single inner ghost cell of weight \(O(\epsilon)\).

The resulting finite-seminorm cell estimate is

\[
\boxed{
|\mathcal E_{\epsilon,G,\mathrm{cell}}|
\leq C_G w_\epsilon(r)\,
\mathcal L_{\mathrm{cell}}^{M_G},
}
\tag{9}
\]

where the finite logarithmic weight includes the internal scale ratios and ordinary self mass-forest logarithms. The constant controls the joint correlated test after the full mass/current group has been assembled. All shared interparticle variables are still included in that distributional pairing.

At fixed graph order there are finitely many paired scale labels. Their bins above \(\epsilon\) add at most a finite power of \(1+|\log\epsilon|\). The ghost bins satisfy

\[
\sum_{r\geq\epsilon}r\leq C,
\qquad
\sum_{r<\epsilon}\frac{r^2}{\epsilon}\leq C\epsilon.
\tag{10}
\]

If finer inner ghost bins are used, their additional logarithms are also geometrically summable. Equations (9)–(10) prove (1), including the boundary layer \(r\sim\epsilon\). The result is a pairing estimate for Feynman boundary values, not an absolute-integrand estimate.

## Sector-source Weyl edges

For this power theorem, ordinary sector-source insertions can also be included. Their photon endpoints are asymptotic; they add actual MA or AA Wightman edges with compactly supported signed velocity measures. They add no microscopic self-MM numerical block and no new Coulomb principal-value edge. The explicit Coulomb factors remain the physical distinct-particle density pairs.

On a nonzero null photon momentum, an individual asymptotic denominator cannot vanish for any timelike sector velocity. Hence its event coefficient is zero regardless of coincidence with a physical or another sector velocity. The mixed Wightman stationarity equation then forces any microscopic partner event to vanish as well. At inner origins, independent endpoint injections supply the same control as before. The denominator constants are uniform on the compact sector support, including atoms at coincident velocities.

The MA/AA counting in (4)–(7) is unchanged. No finite-phase cancellation among different sector colors is needed for a logarithmic upper bound. Integrating the sector variables multiplies the constants by finite total-variation norms. Charge factors from \(\widehat\varrho=\varrho_0+Q\varrho_1\) are bounded on each fixed finite-particle charge sector used in a matrix element.

The two sector mass conditions have a separate algebraic role. They imply

\[
\partial\cdot(J_{\rm out}+\underline J)=0,
\qquad
\partial\cdot(J_{\rm in}-\underline J)=0,
\]

and therefore cancel the endpoint terms in the [exact finite-cutoff BRST identity](brst.md). Without that cancellation there could be a source term without an explicit \(\epsilon\), and (1) alone would not force it to vanish. Signedness of the sector measures causes no change to this argument.

## Actual BRST remainder

Use \(h_\mu=\partial_\mu g\). Since

\[
\partial_\mu g_\epsilon(x)
=\epsilon h_\mu(\epsilon x),
\]

the completed group contributes

\[
\boxed{
|\mathfrak D_{\epsilon,G}|
\leq C_G\epsilon(1+|\log\epsilon|)^{P_G}
\longrightarrow0.
}
\tag{11}
\]

The Fourier test at the marked vertex is \(-iQ_\mu\widetilde g(Q)\); it needs no value-one normalization. The estimate was proved for arbitrary compact joint injection tests, so it applies to the actual correlated source and ordinary switching factors. Local current counterterms retain sums of their original injections and belong to the same estimate.

A fixed perturbative order contains finitely many such completed groups. Their sum still satisfies a bound of the form (11). There is no passage of an unbounded BRST charge through a varying vector: the exact commutator is tested between fixed external vectors and estimated as a scalar distribution.

## Fixed local distribution and switching tail

The scale cells alone do not define the object to which a switching-tail theorem can be applied. Reassemble the fixed completed group with its actual mass/current counterterms, all color branches in its definition, the fixed self/interparticle partitions, and the common smooth hard test. Choose one fixed cutoff \(\chi(q)\) in the actual injection variables, equal to one near zero and supported in the regular hard-core chart.

Before dilation, the original renormalized current products and the independent-variable modifier factors define the group's local injection distribution. The preceding product construction retains the independent variables needed for that definition; the hard test and selected packet supports supply the stated proper pushforward. Multiplying the reassembled distribution by \(\chi\) makes its injection support compact, hence makes it tempered. The cutoff is independent of \(\epsilon\), the switching shape, and every dyadic sector.

For each fixed compact normalized injection test, \(\chi(\epsilon Q)=1\) for sufficiently small \(\epsilon\), so (11) gives a zero local point value of this fixed BRST distribution with rate \(\epsilon\log^P\epsilon\). The quantitative [scaling-tail transfer](scaling-tail.md) then gives the same vanishing on Schwartz switching tests for this fixed local group. This step is performed only after reconstruction, never on an \(\epsilon\)-dependent inner cell or forest remainder by itself.

Thus arbitrary Schwartz switching can be admitted within the identified local regular-hard group. This does not prove that the complementary part of an arbitrary full QED hard coefficient belongs to this chart or to a finite collection of such regular charts.

## Scope of the result

The new conclusion is all-order BRST-remainder vanishing for a mixed self/interparticle attachment forest on one common regular hard core, with a marked microscopic, asymptotic, or smooth hard current, both ghost momentum signs, independently retained injections, and compact sector measures. A marked current inside a self component or a coupled terminal does not introduce a new inverse switching power.

The remaining whole-problem tasks include closed charged loops, genuinely singular hard scattering kernels and constrained on-shell pushforwards, global massive-momentum/velocity-separation estimates, and identification of every term of the full QED coefficient with a controlled completed group. Existence of the full scattering forms and their profile covariance are separate from this BRST power theorem. No assertion of the complete three-clause proposition follows solely from (11).

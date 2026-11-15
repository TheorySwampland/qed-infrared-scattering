# Colored self-ray reconstruction

The mixed/Weyl placement problem has an all-order solution at the level of the one-ray mass/defect forest. An unclosed mixed photon creates a persistent terminal component. Every other harder component is a bounded, purely microscopic two-fermion block. A quotient count identifies exactly the marginal soft configurations; their complete kinetic/current/mass jet is removed by the polarized local \(Z\) identity before any softer photon is contracted. The remaining marginal prefix is the complete Gaussian self reference, including its mass subtraction and finite phase.

This proves the colored algebra and propagation of the compact multiscale bounds. The pure microscopic estimates, including full energy integration and the fixed ultraviolet extension, are supplied separately by [self-ray-analytic.md](self-ray-analytic.md) for the chord class used here. Together these arguments give the local all-order result in that class; closing mixed placements alone would not have supplied the analytic input. The improved block bounds are positive-energy projected, with complementary ports handled through their adjoining propagators. The derivation awaits independent review and is not an extension to unrestricted QED.

## Selected group and input

Fix one oriented physical electron ray, a compact set of its massive base momenta, and a common smooth hard attachment. Every photon color has one of three placements:

* MM: two microscopic endpoints on the ray, contracted by the actual Feynman function.
* MA: one microscopic endpoint and one asymptotic endpoint, contracted by the actual Wightman function with its prescribed energy orientation.
* AA: two asymptotic endpoints, supplied by the Weyl expansion.

Sum all electron-line orders, both allowed mixed orientations, all placement coefficients, and all lower mass/current counterterm forests belonging to the selected labeled color family. There is no Coulomb self-pair. This is a single-ray chord family; it contains no charged loop, no interparticle edge, and no photon attached to a singular hard kernel. A whole physical one-electron scattering coefficient can contain two oriented rays and additional cross terms; it is not identified with this one-ray family.

Keep independent actual switching injections at all original microscopic and asymptotic endpoints. A contracted local vertex retains its original labels and its polarized switching product. Proper relative injections and serial total injections are independent, as in [normalization-scheme.md](normalization-scheme.md). A singular restriction identifying those variables is outside the result.

Use the common time-local spatial photon partition of [self-jet-induction.md](self-jet-induction.md), with its auxiliary \(w\) fixed during Ward derivatives. The same band occurs in the microscopic covariance, every mixed/Weyl placement, the reference, and its mass subtraction. Energy subpartitions used for estimates are reassembled before the cut, adjoint, or Gaussian identity is used.

The analytic induction uses the following inputs, in finite compact-test seminorms and with finitely many normalized parameter derivatives:

1. The proper and mixed denominator families are uniformly bounded through every adjacent-scale boundary and the inner photon ball, after empty-prefix serial factors are amputated. The self part is proved in [self-ray-recursion.md](self-ray-recursion.md); the mixed shell extension needed here is also derived below.
2. A completed ordinary proper block has degree at least one on every soft face. A positive-energy projected proper defect, after its lower joint self/current jets have been removed, has degree at least two. Its hard two-fermion and one-current estimates are respectively \(R^{2-j}\) and \(R^{1-j}\). Complementary ports use their ordinary full-matrix bounds and gain the missing power from adjoining soft propagators or external projectors. These are the analytic lower-forest estimates of [self-mass-forest.md](self-mass-forest.md).
3. The complete polarized microscopic hard-jet orbit has the local form proved in [self-jet-induction.md](self-jet-induction.md), including \(M=ZV_{\mathrm{ref}}\), with the fixed complete-family mass assignment. A mass value is not set to zero separately in every chord or dyadic cell.

Input 2 is a substantive analytic statement, proved for the stated chord family in [self-ray-analytic.md](self-ray-analytic.md). The argument below shows that adding arbitrary MA/AA placements preserves it and the attached positive-degree estimate; it does not replace it by a scalar power count. The bounds hold after the full photon-energy integration appropriate to the spatial partition. A compact four-momentum estimate alone would not supply this input.

## The reference is a full colored coefficient

Let \(\mathfrak B_{S,\epsilon}\) be the complete unintegrated Gaussian reference for a finite set \(S\) of photon colors. It includes the MM, MA, AA, and local reference-mass placements. Polarize the scalar switches before extracting a coefficient. Equivalently, use independent Gaussian covariance colors, introduce formal color-counting variables, and extract each required color once. The absence of cross-color Wick contractions then gives

\[
\mathfrak B_{S,\epsilon}
=\mathop{\bigotimes}_{e\in S}\mathfrak B_{e,\epsilon},
\qquad \mathfrak B_{\varnothing,\epsilon}=1.
\tag{1}
\]

The tensor notation includes the independent endpoint variables and the sum over the time-ordered placements of the local mass vertices. It is an identity of complete labeled coefficients. It is not a factorization of an individual proper self-energy graph. The proper Gaussian self-energy has nonzero higher-order coefficients.

For diagonal switching, after its color variables are integrated, the reference generating function is

\[
\mathcal B_\epsilon(e)
=W_\epsilon^{-1}U_{\epsilon,\mathrm{ren}}
=\exp(-\kappa e^2E_\epsilon),\qquad
E_\epsilon=M_{\epsilon,\mathrm{ren}}-\frac12 C_\epsilon.
\tag{2}
\]

Here \(\kappa=-1\) for the timelike QED covariance, with the conventions of [self-ray-comparator.md](self-ray-comparator.md). Its limit is a finite scalar phase, not zero. Proper mass normalization does not imply that the dressed one-ray or one-particle coefficient vanishes.

For face subtractions, retain the unintegrated representation (1). Integrate it only in a completed addback. An individual AA term, or an individual MM term after deleting its mass vertex, need not have a bounded adiabatic limit.

## Canonical hard component

Fix a scale boundary: colors in \(H\) are harder than those in \(S\). Put the microscopic endpoints in their actual electron-line order. A hard MM photon covers the cuts between its two endpoints. A hard MA photon covers every cut from its microscopic endpoint to the hard end of the line: it has no second microscopic endpoint at which to close.

The connected components of this union of covered cuts have the following exhaustive form:

* Bounded components contain only hard MM colors. Each has two fermion ports and any number of softer photon ports.
* If there is a hard MA color, there is exactly one component reaching the hard end. It is the persistent terminal component.
* Hard AA colors cover no microscopic cut.

The left boundary \(b\) of the persistent component is obtained by transitive overlap closure. It need not be the first hard MA endpoint. For example,

\[
B^+\;S^+\;A\;B^-\;S^-
\tag{3}
\]

has hard MM color \(B\), hard MA color \(A\), and soft MM color \(S\). The persistent component begins at \(B^+\); both endpoints of \(S\) lie inside it. Longer chains of overlapping hard MM intervals merely move this boundary further left. They create no new type.

At every cut inside the persistent component, some hard color is active: an open MM color or a previously encountered MA color. Its denominator is therefore normalized by the largest currently active hard scale. A numerical cancellation among the hard momenta does not remove this scale label. The uniform distribution-family estimate, rather than a pointwise lower bound on the denominator, justifies the count.

As the threshold is lowered, bounded components are disjoint or merge into parents; a persistent component can absorb bounded ones. The resulting high-component family is laminar. Its contractions can consequently be performed from children to parents without imposing commuting Taylor operations on overlapping components.

## Mixed denominator and derivative bound

The actual shell assignments do not introduce a new positive-conormal obstruction. Write \(v=sp\), with the common causal prescription retained for the chosen incoming or outgoing orientation. First consider a nonzero outer face, where injections from lower scales have vanished in the normalized hard denominators.

For a virtual self edge \(e\), stationarity in its momentum has the form

\[
\alpha_e k_e
+v\sum_{j\in I_e}\beta_j=0,\qquad \alpha_e,\beta_j\geq0,
\tag{4}
\]

where \(I_e\) is the interval of cuts on which the edge is open. On a nonzero photon shell, a nonzero multiple of \(k_e\) is null whereas a nonzero multiple of \(v\) is timelike. Off the photon shell \(\alpha_e=0\). Thus every \(\beta_j\) in that interval vanishes in a putative relation.

For an MA color, its asymptotic individual ray denominator is nonzero on the nonzero Wightman shell, since \(p\cdot k_e\ne0\). The asymptotic event is therefore zero. Stationarity at its microscopic endpoint is

\[
\alpha_e k_e+v\tau_e=0,\qquad
\tau_e=\sum_{j\geq i_e}\beta_j\geq0,
\tag{5}
\]

where now the shell multiplier \(\alpha_e\) may have either sign. Timelikeness again gives \(\tau_e=0\), so all nonnegative electron coefficients after this endpoint vanish. This argument allows opposite mixed energy orientations and accidental cancellations of several hard photon momenta.

Equations (4)–(5) remove all coefficients on the covered cuts. Empty-prefix serial factors are the remaining separate factors, treated in their independent total injections. At a hierarchy boundary, project each cut onto its largest active class and aggregate duplicate nonnegative coefficients, as in the proper-self theorem. The same argument applies in each class. In the interior, where a normalized injection can cancel \(p\cdot k_e\), use its independent endpoint coordinate instead of asserting that the asymptotic denominator is pointwise nonzero. Inner photon origins likewise use the fixed photon distributions and the independent lowest-class injection coordinates.

Consequently the terminal kernel is a smooth distribution-valued family in its softer external arguments. One derivative costs at most the inverse of the smallest retained hard active scale \(R\). This derivative estimate is needed below; saying that a terminal component is merely “hard” would not justify moving its boundary to the common ray anchor.

## Exact mixed quotient count

Let \(m_{\mathrm{MM}},m_{\mathrm{MA}},m_{\mathrm{AA}}\) be the numbers of soft colors of the three types. Let \(h_t\) count their microscopic endpoints inside the persistent hard component, and let \(v_h\) count bounded hard components with \(h\) soft microscopic ports. Contract those bounded components and the persistent terminal component.

The number of soft-scale electron denominators before the terminal component is

\[
n_e=2m_{\mathrm{MM}}+m_{\mathrm{MA}}
-h_t+\sum_h(1-h)v_h.
\tag{6}
\]

The asymptotic factors supply

\[
n_{\mathrm{as}}=m_{\mathrm{MA}}+2m_{\mathrm{AA}}
\tag{7}
\]

individual ray denominators. Every virtual or shell photon contributes two powers from its measure and photon distribution. Thus the attached soft degree is

\[
\begin{aligned}
d_{\mathrm{bare}}
&=2(m_{\mathrm{MM}}+m_{\mathrm{MA}}+m_{\mathrm{AA}})
-n_e-n_{\mathrm{as}}\\
&=h_t-v_0+\sum_{h\geq2}(h-1)v_h.
\end{aligned}
\tag{8}
\]

Complete ordinary mass-value subtractions give one power for every \(h=0\) bounded block, including the lower-shell addback described in the mass-forest note. Therefore

\[
\boxed{
d_{\mathrm{mass}}
\geq h_t+\sum_{h\geq2}(h-1)v_h\geq0.
}
\tag{9}
\]

Equation (9) identifies the only marginal configurations: \(h_t=0\), and all bounded harder components have zero or one soft photon port. A soft microscopic endpoint inside the persistent component already gives a positive ratio power. A bounded harder component with at least two soft ports does the same.

Empty-prefix serial cuts before the terminal component are first split into independent proper blocks. Applying their mass-value differences before restoring those serial factors gives precisely the effective count in (8)–(9). Counting an unnormalized self block together with its raw inverse switching factor would invalidate (9).

## Local \(Z\) transport across interleaving

For the marginal configurations, include the full polarized jet orbit of every bounded hard defect. With independent hard switches, its scalar local series can be written

\[
Z_H(t)=1+\sum_I z_I\prod_{i\in I}g_i(t).
\]

The reference part of a bounded component is retained in the Gaussian source itself. It is not another finite matching coefficient: its ordinary kinetic jets can have logarithmic hard-scale sums. Distinct Gaussian covariance colors commute, so the complete chronological reference source factorizes into its hard- and soft-color sources before a terminal defect is inserted. Equivalently, its reference word sum supplies the missing interleavings exactly. The \(Z_H\) used here records the microscopic-minus-reference local jets. Replacing every ordinary hard reference graph by a finite defect coefficient would be incorrect.

With the soft photon source \(J_S\) and its reference mass density, the actual local identity is

\[
\mathscr D_H
=Z_H^{1/2}
\bigl(i\partial_t+J_S+V_{\mathrm{ref},S}\bigr)
Z_H^{1/2}.
\tag{10}
\]

It supplies the half-derivative of \(Z_H\), the current vertex \(Z_HJ_S\), and every mass cross product \(Z_HV_{\mathrm{ref},S}\). This is the complete microscopic jet result; it is not assumed for an isolated chord ordering. Polarizing (10) and then extracting labels preserves all independent switching slots.

Before any soft contraction,

\[
G_H(t,s)
=Z_H(t)^{-1/2}G_{\mathrm{ref}}(t,s)Z_H(s)^{-1/2}.
\tag{11}
\]

At an interior soft current insertion, its \(Z_H\) cancels the two adjacent factors in (11). This cancellation holds regardless of which later soft vertex is joined to it. In particular, a soft MM chord may span any number of completed hard components; its Wick contraction is performed only after the local cancellation. The current-inserted hard words are essential for this statement.

With several local coefficients, use their coefficientwise summed \(Z_H\) and its formal square root. Products of lower coefficients are then the ordinary products in (10)–(11). One must not assign an independent square root to each graph and omit their overlap products. This also retains the lower mass cross terms.

The remaining factors occur at the external end and at \(b\). They stay on their original side of the hard Dirac kernel. The projected \(Z_H\) is scalar on the ray spin space; complementary projectors have already been assigned to the improved remainder. No harder gamma order is changed.

The surviving endpoint factor at \(b\) must initially remain \(Z_H(b)^{-1/2}\). To identify the normalized soft face, Taylor-expand the terminal kernel in the softer Fourier arguments using the derivative bound after (5). A displacement of the soft half-ray origin from the common hard anchor to \(b\) then costs \(O(\lambda/R)\). At the face, the endpoint factor becomes its fixed endpoint value \(Z_H(g_i(0))^{-1/2}\). This is not an assertion that \(b\) is a pointwise bounded time variable.

Without this estimate an attachment concentrated at \(b\asymp\epsilon^{-1}\) could retain \(Z_H(g_i(\epsilon b))^{-1/2}\) and switching-shape dependence. The regular terminal-kernel hypothesis and its normalized derivative estimate exclude that scenario in the present class.

## The leading projection and its subtraction

Let \(\mathfrak G_{S,H,\epsilon}\) be a complete colored group after its lower proper mass/defect forests have been performed, but before softer color variables are integrated. Its harder part includes every local endpoint factor just obtained. At a soft face with scale ratio \(\lambda/R\to0\), the possibilities are exhaustive:

1. A soft endpoint lies in the persistent component, or a bounded component has at least two soft ports. Equation (9) gives a positive power, so this part has zero leading projection.
2. A bounded hard defect is replaced by its self/current Taylor remainder. It has an extra soft power relative to its ordinary counterpart by input 2, and again has zero projection.
3. The remaining bounded jets are the complete orbit (10). After (11), all surviving soft microscopic vertices lie in a scalar eikonal prefix.

In the third case, retain the harder gamma matrices and photon operators in their original order. Summing the soft prefix's MM, MA, AA, and reference-mass placements is precisely the Gaussian coefficient (1). Since distinct colors do not contract with each other, no harder operator is moved through a contraction. Thus

\[
\boxed{
P_S\mathfrak G_{S,H,\epsilon}
=(P_S\mathfrak B_{S,\epsilon})\,
P_S\mathfrak H^{\mathrm{ren}}_{H,\epsilon}.
}
\tag{12}
\]

Here \(P_S\) is the normalized face restriction. The hard factor \(\mathfrak H^{\mathrm{ren}}_H\) includes the transported endpoint factor and all lower hard forests. Replacing it by the undecorated terminal word would make (12) false. Equation (12) is also not an equality of unprojected finite-cutoff kernels at an arbitrary time \(b\).

When there is no persistent component, the pure microscopic mass/defect forest supplies the same statement: contract its closed hard components with their joint jets, retain the endpoint factors, and apply the Gaussian source identity to the remaining soft ray. Hard AA colors are independent reference factors. Their separate logarithmic terms are retained until the complete reference sum is formed.

For a terminal hard defect, the exact subtraction is consequently

\[
\mathfrak F_{S,H,\epsilon}
=\mathfrak G_{S,H,\epsilon}
-\mathfrak B_{S,\epsilon}
\,\mathfrak H^{\mathrm{ren}}_{H,\epsilon}.
\tag{13}
\]

Both terms keep their independent color variables. Equation (12) makes (13) vanish on the soft face. Hadamard division on the uniformly normalized family supplies \(\lambda/R\). A comparable terminal defect has attached degree one, hence size \(R\); their product is \(\lambda\). In contrast, a hard recoil factor \(R\) without (13) would leave a marginal softer integral.

## Nested color forest

There are two compatible recursions.

First perform the laminar proper-component forest, from its children to its parent. Ordinary mass values, joint defect jets, current partners, endpoint factors, and their overlap tails all keep their provenance labels. This is the recurrence in the two companion self-forest notes. The bounded-versus-persistent classification above shows that a new mixed terminal component introduces no unlisted bulk jet.

Next perform the soft-prefix reference subtraction (13) at every surviving adjacent-scale boundary. A color set removed at one such step is a complete Gaussian reference set. At a subsequent nested step, either more colors are removed from the same prefix or the remaining hard kernel is treated by its own lower-order recurrence. Disjoint reference sets tensor, and nested removals agree because (1) and the coefficientwise endpoint identity (11) are associative.

An equivalent bookkeeping formula can be used after the local-jet forest has been put in this common endpoint convention. Denote the resulting complete colored family by \(\widehat{\mathfrak M}_E\), with \(\widehat{\mathfrak M}_\varnothing=H\). Stripping colors means taking the corresponding lower family with its inherited mass/current allocation and endpoint factors, not deleting endpoints from one word. Define

\[
\mathfrak F_E
=\sum_{A\subseteq E}(-1)^{|A|}
\mathfrak B_A\,
\widehat{\mathfrak M}_{E\setminus A}.
\tag{14}
\]

The inverse identity is exact:

\[
\widehat{\mathfrak M}_E
=\sum_{A\subseteq E}
\mathfrak B_A\,\mathfrak F_{E\setminus A}.
\tag{15}
\]

On a proper soft face \(S\), (12) applied to every summand in (14) pairs the terms differing by removal of one color in \(S\). Their leading projections cancel. This is the inclusion–exclusion subtraction of the actual complete reference, not the substitution of a negative Feynman propagator for a linear modifier. The same cancellation can be implemented recursively by (13) without introducing a global formula.

Equations (14)–(15) are identities of the forest representation. Local counterterms are represented by their exact addbacks, with their original color labels; an ultraviolet local constant may instead remain a hard root decoration. There is no soft face to be assigned to a local constant that has already lost its integration variables. Sector weights are held outside the Taylor maps, and all reference label orders are reassembled before using (1).

## Propagation of the analytic bound

The induction for the complete attached remainder has only the following cases.

| Location of a distinguished defect | Required operation | Smallest-face gain |
| --- | --- | --- |
| In the soft quotient | Exact-minus-ray recoil, numerator, profile, or hard-attachment difference | One explicit soft power |
| In a bounded hard block with zero soft ports | Joint Taylor subtraction through degree one, with its mass overlap | One power beyond ordinary mass zero |
| In a bounded hard block with one soft port | Degree-zero current subtraction | One power beyond the marginal current |
| In a bounded hard block with at least two soft ports | The quotient count (9) | At least one ratio power |
| In the persistent hard component | Complete reference subtraction (13) | \((\lambda/R)\times R=\lambda\) |
| All harder colors are AA | Tensor the remaining defect; retain the reference terms | The lower remainder's soft power |

The comparable-scale starting bound in the persistent case is concrete. With \(N\) colors, \(a\) asymptotic endpoints, and \(m\) microscopic endpoints, \(a+m=2N\). Its full terminal attachment has \(m\) electron denominators and \(a\) individual asymptotic denominators. The photon factors give \(2N\), so its ordinary degree is zero. A telescoping exact-minus-ray propagator or numerator, a complementary energy projector, or the first variation of the smooth hard attachment gives one additional power. For an all-MM proper block, the corresponding degrees are one and two before the independent serial attachment, exactly as in the mass-forest note.

These counts are used only on the normalized distribution families. In particular, opposite MA orientations do not justify pointwise absolute-value bounds on cumulative electron denominators. The full-energy version of the comparable pure microscopic estimates remains part of input 2. Mixed photons themselves lie on their shell and do not add an unbounded energy integration.

Assume the lower-order pure microscopic bounds and their derivative version. Every bounded component in the table has fewer internal colors than its parent. Every persistent subtraction has a lower-color hard factor and a complete reference factor. The local \(Z\) addback has integrable coefficient tails \(O(\lambda^2\log^P\lambda)\) for mass and \(O(\lambda\log^P\lambda)\) for kinetic/current terms. Thus the table propagates the required estimate to the new mixed order. There is no additional multicolor mixed form to assume.

More explicitly, on ordered photon scales

\[
\epsilon\leq\rho_1\leq\cdots\leq\rho_N\leq\delta,
\qquad t_j=\rho_j/\rho_{j+1},
\]

the proper defects have the degree-two bound supplied by input 2. After a mass-value difference and its independent serial attachment, or directly for a persistent terminal defect, the completed reference-subtracted remainder has

\[
\|\mathfrak F_{E,\boldsymbol\rho,\epsilon}\|
\leq C\,\rho_1
\left(1+|\log\rho_N|+\sum_j|\log t_j|\right)^P.
\tag{16}
\]

The proof is either the table at every face, or successive Hadamard division after (14): the global recoil power is \(\rho_N\), and every adjacent ratio zero supplies \(t_j\), giving \(\rho_N\prod_jt_j=\rho_1\). Finite logarithmic weights from already summed subforests are retained. Division is performed on their underlying normalized forest families, not by differentiating a logarithmic bound as if it were a smooth function.

The sum of (16) over all dyadic scales converges. The subregion \(\rho_1\lesssim\epsilon\) is put in the fixed inner ball; its proper factor has degree two, while an independent serial attachment costs one switching power. It contributes

\[
O\!\left(\epsilon(1+|\log\epsilon|)^Q\right).
\tag{17}
\]

The terminal case has the same bound from its degree-one inner defect. Consequently the switching boundary contributes no new shape-dependent remainder. At fixed positive scales, the ordinary normalized kernel limit is available; (16) supplies the summable tail for taking the compact-switch limit.

This verifies propagation of the analytic hypothesis under the new colored recursion. It leaves the pure microscopic proof of that hypothesis, including its full-energy and fixed-extension details, at precisely the status established in the companion notes.

## Reference addback at a moving hard scale

A reference in (13) is integrated only after the complete MM/MA/AA/mass sum has been assembled. With upper soft cutoff of order \(R\), the scaled reference spectrum gives

\[
E_{\epsilon,R}=E_{\epsilon/R,1}.
\tag{18}
\]

More generally the right side has the rescaled smooth profile \(A(R\,\cdot)\) and a fixed cutoff; its required seminorms are uniform on the compact velocity support. The endpoint estimate gives

\[
\sup_{0<\epsilon/R\leq1}|E_{\epsilon,R}|<\infty.
\tag{19}
\]

Every fixed-order complete reference coefficient is a finite polynomial in these quadratic phases and is therefore bounded. This includes the local mass placements; an arbitrary proper Gaussian graph is not separately bounded by (19).

For several reference colors below the same hard scale, first sum their label/time orders to the coefficient of the Gaussian exponential with the common upper cutoff. A single ordered scale sector cannot be bounded by replacing its integral with the finite complete phase. Alternatively, reassemble all sector weights in (15), where \(\mathfrak B_A\) is a true independent tensor factor, and integrate it there. These are two implementations of the same exact addback.

Multiplying a bounded reference by the harder defect's factor \(R\), or by a lower remainder already satisfying (16), gives a summable addback. The part \(R=O(\epsilon)\) vanishes through that explicit factor. Only on the complementary region \(\epsilon/R\to0\) is the limiting phase substituted. There is no uniform assertion that \(E_{\epsilon/R,1}\) already equals its endpoint limit when \(\epsilon/R\) is of order one.

The lower products in \(M=ZV_{\mathrm{ref}}\), the endpoint factors, and the finite Gaussian phase are all retained in (15). They must not be removed by an incorrect inference from the proper self-energy mass value.

## Scope of the resulting theorem

The proven new statement is an all-\(N\) reconstruction and bound-propagation theorem for the actual colored single-ray chord family: given the completed pure microscopic analytic estimates and polarized local jets specified above, every MM/MA/AA word belongs to the recurrence, every marginal mixed face has the exact reference projection (12), and its subtraction has the positive smallest-scale bound (16). Arbitrary nesting, crossed chords, opposite mixed orientations, several completed hard blocks crossed by one soft chord, and transitive overlap with a persistent component are included. No first unhandled three-color or higher-color placement remains.

In a soft-cutoff version where the normalized pure microscopic estimates and their full-energy bounds have been supplied, this yields the compact-switch adiabatic limit of the selected complete family, with its finite reference phase and local endpoint factors. For a fixed complete scalar tempered coefficient, the compact-injection conclusion extends to Schwartz switching by [scaling-tail.md](scaling-tail.md). A scale-dependent isolated piece does not qualify for that extension before it is reassembled.

The analytic input is now available from the separate full-energy induction, rather than inferred from the one-loop or two-color examples. Thus the common scope gives a local all-order self-ray limit for the complete one-ray chord family with a regular hard attachment. Singular hard embeddings, closed charged loops, a joint theorem for several physical rays, and the full external-state domain remain outside the result. In particular, this one-oriented-ray result does not identify a whole isolated charged-particle coefficient with a scalar phase: hard real-photon Compton processes between its dressing factors are separate hard contributions.

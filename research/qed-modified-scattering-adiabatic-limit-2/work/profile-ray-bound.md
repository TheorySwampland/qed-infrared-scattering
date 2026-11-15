# Infrared photon norm bound for a regular ray group

Status: new all-order restricted result, awaiting independent review. A regular-hard-core attachment group with any finite number of non-self virtual photons admits a uniform form bound in photon \(L^2\) norms and finitely many massive derivatives, provided its active real-photon signs satisfy the component condition below. No photon derivative enters the bound. This includes arbitrary pure-emission and pure-absorption groups, with arbitrary virtual cycles and repeated edges. It also includes specified sector Wightman closures.

The proof strengthens the distribution estimate in [brst-ray-power.md](brst-ray-power.md): the external real momenta are held as parameters while the virtual variables are integrated. This distinction is necessary. A bound whose test seminorm differentiates photons would not establish continuity in the topology of [profile-boundary.md](profile-boundary.md).

The result excludes microscopic self-ray groups, singular hard kernels, unrestricted selected massive momenta, and mixed real-photon signs on one component unless a further partial-pushforward estimate is proved. It supplies an actual continuity estimate for the admitted groups, not the full profile-covariance clause of the QED proposition.

## Class and conclusion

Use the fixed-anchor hard-core setup of [all-order-ray-forest.md](all-order-ray-forest.md). The selected massive momenta are compact parameters, with uniform same-side velocity separation. A common regular momentum-delta pushforward leaves these selected ray anchors available. The hard spinor kernel and its recoil dependence are smooth with bounded derivatives. Massive test packets enter through finite smooth seminorms in these charts. Their dependence on photon momentum will be kept as a parameter until after the kernel estimate is proved.

Take:

* A finite set \(E_v\) of labeled physical photon colors, each joining two distinct selected physical rays. Include the complete microscopic, mixed, Weyl, and Coulomb branch group and every microscopic ordering on each ray. The number of colors is arbitrary; repeated edges and cycles are allowed.
* A finite set \(J\) of active uncontracted real-photon half-edges. Each has an assigned ray, a future null momentum \(k_j=r_j(1,\omega_j)\), and a sign \(\sigma_j=+1\) for creation or \(-1\) for annihilation. Its signed momentum in the ray chain is \(K_j=\sigma_jk_j\). Include both its microscopic attachment and its matching linear modifier attachment with their actual prescriptions.
* Optionally, a finite set \(E_s\) of sector closures, defined below by the exact sector photon shift. Put \(N=|E_v|+|E_s|\) and \(h=|J|\).

Use common smooth soft cutoffs of radius \(R>0\), equal to one near the origin, in every branch of each color. Active real photons have a common compact soft-energy upper bound \(R\). The radius can depend on the fixed graph and compact massive set. Endpoint switching injections are independent, \(q_{a,i}=\epsilon Q_{a,i}\), with fixed compact normalized \(Q\) support. Profiles are the allowed Schwartz profiles. No estimate uniform in perturbative order is asserted.

The additional condition is:

> On each connected component of the physical color graph restricted to rays with the same incoming/outgoing orientation, all remaining active real half-edges have the same energy sign \(\sigma_j\). Components with no active real half-edge impose no sign condition.

The graph used in this condition contains every edge of \(E_v\) whose endpoints have the same ray orientation, even if a particular branch assigns one endpoint to a modifier. Thus all branches and all color subsets inherit the condition. Pure emission or pure absorption automatically satisfies it. Creation and annihilation may coexist on different components, including different incoming/outgoing components. Sector closures and spectator photons are not active real half-edges in this condition.

Let \(\mathcal B_{G,\epsilon}\) denote the resulting fixed colored group form. For any \(0\leq\delta<1\), there are finite massive derivative order \(M\), photon weight order \(P\), and a constant independent of \(\epsilon\) such that

\[
\boxed{
|\mathcal B_{G,\epsilon}(u,v)|
\leq C_G X_{\delta,M,P}(u)X_{\delta,M,P}(v).
}
\tag{1}
\]

Here \(X\) has the form used in [profile-boundary.md](profile-boundary.md): a finite sum over massive derivatives, a supremum over the fixed compact massive support, and the photon norm

\[
\left\|\prod_a r_a^{-\delta}(1+r_a)^P
\partial_p^\alpha u(p;k)\right\|_{L^2(d\mu_0^{\otimes n})}.
\tag{2}
\]

One may take \(P\geq1\) to control unrestricted spectator photon energies. The active photon support is already bounded by \(R\). No radial or angular photon derivative appears in (1) or (2). At fixed perturbative order, finite sums of admitted groups satisfy the same type of estimate after increasing \(M,P,C_G\).

## Partial pushforward with real momenta fixed

The existing many-ray lemma treats products of boundary values by testing all the momentum variables on which their singularities depend. To obtain (1), strengthen the argument to a partial pushforward: integrate the virtual photon momenta and normalized switching variables, while keeping all active real momenta fixed as parameters.

At a zero-switching, zero-recoil normalized face, a possible vertical wavefront cancellation gives endpoint events

\[
x_{a,i}=\tau_{a,i}v_a,
\qquad v_a=s_ap_a,
\qquad \tau_{a,i}=\sum_{l\geq i}\beta_{a,l}\geq0.
\]

Only covectors in the integrated virtual and switching variables are required to cancel. In particular, there is no stationarity equation in the real photon momentum. This is why the tested-half-edge argument from the BRST note alone is insufficient here.

The virtual-edge argument otherwise remains unchanged. A Wightman edge with an asymptotic endpoint cannot meet a nonzero event: its individual asymptotic denominator is nonsingular on a nonzero null momentum, so that event is zero; its edge stationarity equation then forces the other timelike event to be zero. Coulomb edges likewise have zero endpoint events. For a microscopic Feynman edge,

\[
\alpha_e k_e+x_{a,i}-x_{b,l}=0,
\qquad \alpha_e\geq0.
\tag{3}
\]

An edge incident on a nonzero event must have \(\alpha_e>0\), nonzero null \(k_e\), and a nonzero event at its other endpoint. It cannot connect a future event to a past event or to the origin. Distinct same-side rays cannot share a nonzero event.

The difference of the two active cumulative conditions bordering an event cluster gives

\[
v_a\cdot\left(
\sum_{\text{virtual endpoints in the cluster}}\kappa_e
+\sum_{\text{real endpoints in the cluster}}\sigma_jk_j
\right)=0.
\tag{4}
\]

The virtual momenta \(\kappa_e\) are directed away from that event. No separate pointwise lower bound for a cumulative denominator has been assumed.

Choose a same-side physical component with a nonzero event. If its real signs are \(+1\), choose the earliest event in that component; if they are \(-1\), choose the latest. If it has no real endpoint, either choice works. Equation (3) makes every incident virtual momentum future null in the first case and past null in the second. The fixed real momenta at that event have the same orientation. Their scalar products with the timelike \(v_a\) are all nonzero with the same sign, contradicting (4). This works for incoming as well as outgoing ray components; the common sign of \(v_a^0\) changes every term together.

A prefix containing only fixed real momenta cannot introduce an omitted vertical pole: all its nonzero real momenta have the same sign on that ray, so their sum has a nonzero contraction with \(p_a\). Repeated prefixes at a scale boundary are first aggregated with positive coefficients, exactly as in the many-ray proof.

There is therefore no vertical wavefront cancellation. Compactness gives a uniform separation and a partial-pushforward distribution bound in the integrated variables, with the normalized real momenta and directions as parameters. Its finite massive and scale-parameter derivatives obey the same type of bound.

At a nested boundary, apply this argument to each surviving scale class. Deleting harder colors or truncating a chain cannot destroy sign coherence. At a positive switching ratio, the independent endpoint \(Q\) blocks remove massive conormal coefficients as before. Inner virtual photons retain their fixed Feynman/shell/PV distributions through the origin; their independent injection variables supply the same product criterion. Inner real photons are parameters \(k=\epsilon r(1,\omega)\), including \(r=0\), and their independent injection block controls the corresponding massive factors. Finally, exact recoil is a small uniform smooth perturbation at sufficiently small largest soft scale.

This proves the needed normalized family bound without using photon derivatives. It also explains the sign restriction: with both signs on one component, (4) may cancel, and the existing full-distribution estimate does not imply this partial-pushforward estimate.

## Real soft projection

Apply the ordered Dirac soft-prefix projection from [all-order-ray-forest.md](all-order-ray-forest.md) to a subset of both paired colors and real half-edges. A paired color contributes two microscopic endpoints and a real half-edge contributes one. The permutation identity for the soft prefixes leaves independent scalar eikonal factors. Words with a softer endpoint behind a harder one have already lost at least one explicit inverse soft power and belong to the remainder.

For a real half-edge on ray \(a\), the leading microscopic and linear-modifier factors have opposite coefficients and the same prescription:

\[
-s_aq_a\frac{p_a^\mu}
{p_a\cdot(K_j-q_{a,j})+s_ai0},
\qquad
+s_aq_a\frac{p_a^\mu}
{p_a\cdot(K_j-q_{a,j})+s_ai0}.
\tag{5}
\]

The exact modifier profile is retained away from the face. Its difference from one is first order there. Thus the leading real-half-edge reference is zero, including at finite normalized switching ratio and including the delta part of the pole. The harder Dirac suffix and its actual recoil remain intact. This is the arbitrary-prefix version of the cancellation used in [radiative-uniform.md](radiative-uniform.md).

Equivalently, in the normal-ordered photon generating function of the Gaussian reference, all uncontracted photon factors cancel. Only the independent paired-color phase references remain. Pairing two photon endpoints internally belongs to a paired color, not to a nonzero reference for two uncontracted half-edges.

Consequently, if \(S\) is a softer set containing at least one active real half-edge,

\[
P_S\mathfrak M_{E,J}=0.
\tag{6}
\]

If \(S\) contains only physical paired colors, its projection is the product of their unintegrated Gaussian references times the group with those colors removed, as in the existing forest theorem. These identities hold at intersections of scale faces, since they are restrictions of the same smooth normalized family. They include arbitrary relative hierarchies of virtual and real photon momenta.

## Sector closure

The sector extension can be defined without adding a conjectural Gaussian phase. Work in a fixed charge block, and require the regular hard core to preserve total charge. Write the specified sector factor as \(R_\epsilon=\exp(e r_\epsilon)\). Its linear photon generator has coefficients depending only on \(Q\), so conjugation shifts photon creators and annihilators by their commutators with \(r_\epsilon\); all higher commutators with a single photon operator vanish. The charge densities and the hard charge-preserving core are unchanged.

Thus a coefficient of sector conjugation is obtained by closing some previously uncontracted photon half-edges against the sector current. Each such closure is an on-shell Wightman color with one physical microscopic/modifier endpoint and one individual asymptotic sector endpoint. Pure sector–sector contractions cancel in the conjugation. The full Gaussian reference is central and charge preserving, so its sector conjugation is unchanged; a color with a sector closure has zero leading reference. This also follows by multiplying the cancellation (5) by its common sector endpoint.

The new colors have two endpoint denominators and the same shell scaling as an internal photon. Their virtual variables are integrated in the partial pushforward. The Wightman event argument above permits their sector velocities to coincide with physical velocities or with one another. Their normalized switching injections remain independent. Integration over compact sector measures is then allowed by the uniform bounds and finite total variation. No new Coulomb edge or microscopic self-ray propagator is introduced.

This establishes the optional \(E_s\) class stated above. Every branch and closure placement required by the exact photon shift must be included. An isolated sector diagram is not assigned the cancellation of the completed group.

## Forest with paired and unpaired color

For each \(e\in E_v\), retain the unintegrated reference \(\mathfrak B_e\) of the existing theorem: zero for a same-side physical pair, and the advanced cross-side kernel otherwise. Its integrated value \(b_{e,\epsilon}\) has a bounded smooth limit on the compact selected massive set. Sector closures and active real half-edges have zero leading references.

Define

\[
\mathfrak F_{E,J}
=\sum_{A\subseteq E_v}(-1)^{|A|}
\mathfrak B_A\mathfrak M_{E\setminus A,J},
\qquad
\mathfrak B_A=\prod_{e\in A}\mathfrak B_e.
\tag{7}
\]

At a nonempty soft face containing a real half-edge or a sector closure, every projected term vanishes by its zero reference. At a face containing only physical paired colors, the usual binomial sum cancels the common projected reference. Therefore \(\mathfrak F_{E,J}\) vanishes on every nonempty soft-subset face. Möbius inversion remains exact:

\[
\mathfrak M_{E,J}
=\sum_{A\subseteq E_v}
\mathfrak B_A\mathfrak F_{E\setminus A,J}.
\tag{8}
\]

The reference variables are integrated only in (8), after the unintegrated subtraction. They supply bounded smooth factors \(\prod b_{e,\epsilon}\), not an unsupported assertion that the raw advanced kernel is zero.

For the scale estimate, give each internal color a scale \(\rho_e\), replacing its inner region by scale \(\epsilon\). Put

\[
\sigma_j=\max(r_j,\epsilon)
\]

for each active real half-edge. Include both kinds in one ordering sector. A cumulative massive denominator uses the largest endpoint scale in its prefix, so assigning its inverse scale to its own endpoint can only overestimate the singularity. Internal photon measure and propagator contribute two positive powers against their two endpoints. A real endpoint leaves one inverse factor \(\sigma_j^{-1}\), before its external shell measure is integrated.

The partial-pushforward lemma gives a smooth normalized family on the closed scale-ratio cube. Equation (7) makes it vanish on every adjacent ratio face and on the overall scale face. Repeated Hadamard division consequently gives a factor equal to the smallest scale among all remaining colors and half-edges. After testing an internal normalized cell, the remainder is bounded by

\[
C\min(\{\rho_e\},\{\sigma_j\})
\prod_{j=1}^h\sigma_j^{-1}
\prod_{e=1}^N\frac{d\rho_e}{\rho_e},
\tag{9}
\]

with an inner-cell atom at \(\rho_e=\epsilon\). The constant is a finite massive-test seminorm and uses no photon derivative.

One point about (9) is essential. Scale differentiation is performed in the space of distributions acting on massive test functions, with the real photon variables treated as kernel parameters. It differentiates the graph, profile, and massive recoil pullback; the latter consumes massive derivatives only. Only after that operator-valued estimate is proved does one insert a massive test function of the form \(\overline{u(P_o;k_o)}v(P_i;k_i)\) at its actual photon arguments. Differentiating the photon wave functions along the scale change would prove a different, insufficient estimate.

## Pointwise real-momentum bound

Assume \(h\geq1\), and put

\[
a=\min_j\sigma_j,\qquad L(a)=1+\log(R/a).
\]

Integrating the internal scales in (9) gives

\[
\int\min(a,\rho_1,\ldots,\rho_N)
\prod_e d\nu_\epsilon(\rho_e)
\leq C_N aL(a)^N,
\tag{10}
\]

where \(d\nu_\epsilon\) is \(d\rho/\rho\) on \((\epsilon,R)\) plus a bounded atom at \(\epsilon\). For example, a layer-cake integral reduces the left side to a sum bounded by \(\int_0^a(1+\log(R/t))^Ndt\). This is at most \(C_NaL(a)^N\).

Applying (8) and the smooth bounded integrated references proves the real kernel estimate

\[
\boxed{
|\mathcal K_{G,\epsilon}(k_1,\ldots,k_h)[H]|
\leq C_G q_M(H)\,
aL(a)^N\prod_{j=1}^h\sigma_j^{-1}.
}
\tag{11}
\]

Here \(q_M(H)\) denotes the required finite massive-test seminorm. A scalar kernel notation is used only after such massive testing; no regularity across an untested hard momentum delta is asserted. For \(h=1,N=0\), (11) reduces to the previously obtained uniform \(O(1)\) radiative bound. With virtual colors it allows the expected finite logarithmic soft factors. With several real half-edges it controls every relative hierarchy, not merely their common radial scale.

For \(h=0\), the original forest theorem, with the zero-reference sector closures included as above, gives the corresponding uniform scalar massive-test bound. The empty group is just the regular hard core.

## Photon Hilbert-space estimate

The right side of (11), as a function of the active real momenta, is uniformly square integrable even without an infrared weight. Angular and normalization constants are absorbed below. Under the map \(\sigma=\max(r,\epsilon)\),

\[
\frac{r\,dr}{\sigma^2}
\longmapsto
\mathbf1_{\epsilon<\sigma<R}\frac{d\sigma}{\sigma}
+\frac12\delta_\epsilon.
\tag{12}
\]

The atom accounts for the complete region \(r<\epsilon\). Writing \(\ell=\log(R/\epsilon)\), the squared norm of the majorant in (11) is bounded by

\[
\begin{aligned}
C\bigg[&h\int_\epsilon^R
aL(a)^{2N}\log(R/a)^{h-1}\,da\\
&+\epsilon^2L(\epsilon)^{2N}
\left\{(\ell+\tfrac12)^h-\ell^h\right\}\bigg]
\leq C_{G,h}R^2.
\end{aligned}
\tag{13}
\]

For the dual weight \(w_\delta=\prod_jr_j^\delta\), \(\delta\geq0\), it follows that

\[
\|w_\delta\mathcal K_{G,\epsilon}[H]\|_{L^2(d\mu_0^{\otimes h})}
\leq C_Gq_M(H)R^{1+h\delta}.
\tag{14}
\]

The weight orientation is deliberate: (14) pairs with test functions weighted by \(\prod r_j^{-\delta}\), as in (2). Smooth radial-angular test functions have finite such norms for \(\delta<1\).

There is also a uniform quantitative boundary estimate. For \(E_\tau=\{\min_j r_j<\tau\}\), \(0<\tau<R\),

\[
\boxed{
\|\mathbf1_{E_\tau}w_\delta\mathcal K_{G,\epsilon}[H]\|_2
\leq C_Gq_M(H)R^{h\delta}
\tau\left(1+\log(R/\tau)\right)^{N+(h-1)/2}.
}
\tag{15}
\]

This is uniform in all \(0<\epsilon<R\), including \(\epsilon>\tau\). If \(\epsilon\leq\tau\), truncate the minimum-scale integral in (13). If \(\epsilon>\tau\), a union bound over the \(h\) inner cells replaces one inner mass \(1/2\) by \(\tau^2/(2\epsilon^2)\); multiplication by the \(a^2=\epsilon^2\) factor cancels that denominator. The remaining logarithms are bounded by their values at \(\tau\). For \(\delta>0\), one can sharpen (15) to \(C R^{\delta(h-1)}\tau^{1+\delta}L(\tau)^Nq_M(H)\), but the displayed estimate already excludes boundary concentration.

Away from the real photon origins, the internal forest and partial-pushforward bounds give the ordinary switching-independent limit, uniformly on compact real-momentum sets after massive testing. Equation (15) then upgrades that local convergence to strong photon \(L^2\) convergence for each fixed massive test, with the indicated dual weights. No distribution supported only at a real photon tip can survive these estimates.

## Form bound without photon derivative

In the form pairing, split the active real variables into outgoing and incoming sets. After the massive recoil pullback, the test seminorm in (11) is bounded by a finite sum of products

\[
U(k_o)V(k_i),\qquad
U(k_o)=\max_{|\alpha|\leq M}\sup_{P_o}
|\partial_{P_o}^\alpha u(P_o;k_o)|,
\]

and the analogous \(V\). Cauchy–Schwarz over all active photon variables and (14) bound the form by the product of inverse-weighted \(L^2\) norms of \(U,V\).

The massive supremum inside these photon norms is controlled by finitely many additional massive derivatives. Apply Sobolev embedding on the fixed compact massive chart for each fixed photon momentum, then integrate the squared estimate over photons. Increasing the derivative order by more than half the massive chart dimension gives

\[
\|w_\delta^{-1}U\|_{L^2(k_o)}
\leq C\sum_{|\alpha|\leq M'}
\|w_\delta^{-1}\partial_{P_o}^\alpha u\|_{L^2(P_o,k_o)}
\leq C'X_{\delta,M',P}(u).
\tag{16}
\]

No derivative of a photon variable is introduced by this embedding. The same holds for \(v\), proving (1).

Spectator photon deltas are treated as identities, not as active half-edge kernels in (13). Keep their shared momenta as parameters, apply the active bound, and then use Cauchy–Schwarz in those common variables. The polynomial weight in (2) can be chosen so that its product with \(r^{-\delta}\) is bounded below on the entire spectator shell. Finite spin and photon-permutation sums change only the constant. At \(\delta=0\), a spectator restriction \(r<\tau\) need not be small in operator norm, but it has no singular zero-energy trace; for each fixed \(L^2\) vector it vanishes strongly. With inverse weights on both test factors it gains \(\tau^{2\delta}\).

## Consequence and limit of the result

Relative profile modes converge in the norms (2), with error \(O(\epsilon^{1-\delta})\) for \(0<\delta<1\), as proved in [profile-boundary.md](profile-boundary.md). Finite products of their creators and annihilators are continuous on the required finite photon sectors; smooth massive phase coefficients have their established compact derivative limits. Combining this with (1) gives the actual moving-vector estimate

\[
\begin{aligned}
|\mathcal B_{G,\epsilon}(u_\epsilon,v_\epsilon)
-\mathcal B_{G,\epsilon}(u,v)|
\leq C_G\bigl[
X(u_\epsilon-u)X(v_\epsilon)
+X(u)X(v_\epsilon-v)\bigr]\longrightarrow0.
\end{aligned}
\tag{17}
\]

Thus the zero-energy trace mechanism is excluded by a finite-cutoff power bound in this all-order graph subclass. Whenever every term of a specified colored profile identity lies in the admitted class, (17) justifies passing to that identity's limit. Pointwise convergence on fixed vectors is not used as a substitute for (1).

The sign restriction is material for the proof. With an absorbed and an emitted photon on the same component, a cumulative denominator may contain \(p\cdot(k-k')\) and can vanish at nonzero photon momenta. The existing theorem after testing photon variables does not bound this as an operator on photon \(L^2\). The full dressed group may still possess an appropriate singular-integral bound, but the vertical non-pinch argument above does not prove it. The coherent-sign class is not automatically closed under every incoming and outgoing profile insertion, so (17) is not a proof of general profile covariance even for all regular-hard-core graphs.

Further missing scope is unchanged: microscopic self-ray and renormalization overlaps, singular or nonregular hard pushforwards, noncompact massive tails, and an all-order quantitative extension from compact normalized switching tests to arbitrary Schwartz switching. Hard photon complements outside the local soft cutoffs also need their corresponding regular-kernel bounds. These limitations do not affect the stated all-order estimate for the completed admitted group.

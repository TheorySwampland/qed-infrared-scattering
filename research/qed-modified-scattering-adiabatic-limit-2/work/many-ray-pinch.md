# No pinch for many distinct asymptotic rays

For any fixed finite soft-photon graph joining distinct outgoing massive rays, the leading cumulative electron denominators and photon Feynman denominators satisfy a positive-cone no-pinch condition away from the individual photon origins. The result holds for every attachment ordering and every subset of active propagators. It remains uniform at every nested soft-scale boundary after the denominators are normalized by their natural scales.

The proof derives a ray-event geometry directly from a putative positive covector relation. An earliest positive-time event would have to send nonzero future null momenta to later events, but its adjacent active electron denominators require zero net photon energy in the ray rest frame. This contradiction eliminates the relation.

Independent switching injections and sufficiently small exact recoil are also included below. This is an arbitrary-finite-graph denominator lemma, not an all-order scattering theorem. It does not supply a forest subtraction, a positive infrared degree, renormalization of hard subgraphs, or a self-energy estimate. The derivation awaits independent review.

The outgoing proof also extends to incoming and outgoing rays together, with the actual Feynman prescriptions retained. Only equal velocities on the same side are excluded; an incoming and an outgoing momentum may coincide. That extension is derived after the event proof.

Actual mixed Wightman and pure dressing branches are covered by an endpoint restriction: a Wightman edge has at least one asymptotic endpoint, and a Coulomb principal-value edge has two. The independent switching variables also permit an inner-region construction through the photon origins when their photon distributions are kept fixed.

## Graph and denominator

Let $a$ label finitely many outgoing electron rays with future timelike momenta $p_a\in H_m$. Assume $p_a\ne p_b$ for $a\ne b$. For uniform statements these momenta range over a compact subset separated from every equality $p_a=p_b$.

Each soft-photon edge $e$ has two endpoints on distinct rays. Self-ray edges are excluded. Give it an arbitrary orientation and write $\sigma_{ae}=+1$ at its initial endpoint and $-1$ at its final endpoint. Its independent momentum is $k_e\in\mathbb R^4$.

On ray $a$, order the endpoints $i=1,\ldots,n_a$ from the external end toward the common hard origin. Let $e(a,i)$ be the edge at endpoint $i$, and define the cumulative momenta

\[
R_{a,j}=\sum_{i\leq j}\sigma_{a,e(a,i)}k_{e(a,i)},
\qquad j=1,\ldots,n_a.
\]

The leading massive defining functions and photon defining functions are

\[
L_{a,j}=2p_a\cdot R_{a,j},
\qquad F_e=k_e^2.
\tag{1}
\]

Every photon factor is $(F_e+i0)^{-1}$. Every massive factor has the same Feynman sign, with compatible cumulative regulators inherited from its ordered ray. Multiplicities and higher powers of factors with this same prescription are allowed; they only add nonnegative coefficients in the condition below. Omitting a denominator is also allowed.

The momentum region in the unscaled theorem satisfies $k_e\ne0$ for every edge. Cumulative momenta may vanish; they are not removed from the domain.

## Positive-cone theorem

There is no relation

\[
\sum_e\alpha_e\,dF_e
+\sum_{a,j}\beta_{a,j}\,dL_{a,j}=0,
\tag{2}
\]

with nonnegative coefficients, not all zero, satisfying the activity conditions

\[
\alpha_eF_e=0,
\qquad\beta_{a,j}L_{a,j}=0.
\tag{3}
\]

Here the differentials are taken with respect to all independent photon momenta. Setting coefficients to zero covers every absent or nonsingular factor, so the theorem is a statement about every active subset.

### Event from the covector equation

Define nonnegative ray parameters

\[
\tau_{a,i}=\sum_{j\geq i}\beta_{a,j},
\qquad \tau_{a,n_a+1}=0,
\]

and endpoint events

\[
x_{a,i}=\tau_{a,i}p_a.
\tag{4}
\]

They lie on the future half-rays through the same origin, and
$\tau_{a,1}\geq\cdots\geq\tau_{a,n_a}\geq0$.

For an edge oriented from $(a,i)$ to $(b,l)$, its component of (2), after dividing by two, is

\[
\alpha_e k_e+x_{a,i}-x_{b,l}=0.
\tag{5}
\]

This is a consequence of the cumulative derivative: the endpoint momentum appears in every prefix $j\geq i$, whose coefficients sum to $\tau_{a,i}$.

If $\alpha_e=0$, (5) says that the endpoint events coincide. Distinct future timelike rays of the same mass meet only at their common origin, so both events are zero. If $\alpha_e>0$, activity implies $k_e^2=0$, and (5) says that their separation is a nonzero null vector because $k_e\ne0$. A positive event cannot be connected to the origin in this way: its displacement from the origin is timelike. Consequently every edge incident on a positive event has $\alpha_e>0$ and a positive event at its other endpoint.

### Energy balance at a ray event

Consider a maximal consecutive cluster $i=u,\ldots,v$ on one ray with the same positive value $\tau_{a,i}=\tau>0$. Such a cluster represents one event $x=\tau p_a$ with possibly several photon endpoints.

At its inner boundary,

\[
\beta_{a,v}=\tau_{a,v}-\tau_{a,v+1}>0,
\]

so $L_{a,v}=0$ by (3). At its outer boundary, either $u=1$ and $R_{a,0}=0$, or
$\beta_{a,u-1}=\tau_{a,u-1}-\tau_{a,u}>0$, so $L_{a,u-1}=0$. Subtracting these two constraints gives

\[
p_a\cdot\sum_{i=u}^{v}
\sigma_{a,e(a,i)}k_{e(a,i)}=0.
\tag{6}
\]

This is the needed energy balance. It was derived from the active cumulative denominators; no separate microscopic momentum-conservation assumption at a stationary event has been inserted.

### Earliest event contradiction

If any $\beta$ is positive, at least one event in (4) is positive. Choose an event with the smallest positive coordinate time among this finite set. Every edge incident on it has a positive event at the other endpoint. That other event cannot have the same time: by (5) their separation is nonzero null, so equal time would force zero separation, and distinct rays do not coincide away from the origin. Minimality therefore makes the other endpoint strictly later.

For each incident edge, (5) now says that its momentum directed away from the selected event,
$\sigma_{ae}k_e$, is nonzero future null. Since $p_a$ is future timelike,

\[
p_a\cdot\sigma_{ae}k_e>0
\]

for every endpoint in the cluster. Their sum contradicts (6). Hence every $\beta$ vanishes. Equation (5) then becomes $\alpha_e k_e=0$, which forces every $\alpha_e=0$ because $k_e\ne0$. This proves the theorem.

The proof allows arbitrarily many distinct velocities, arbitrary photon cycles, and repeated photon edges between the same two rays. It does not require global linear independence of all velocity vectors. Pairwise distinctness is used only to exclude nonzero intersections of two rays.

## Incoming and outgoing prescription

Let $s_a=+1$ for an outgoing ray and $s_a=-1$ for an incoming ray, and put

\[
v_a=s_ap_a.
\]

Orient the endpoint photon momentum as momentum flowing away from that external endpoint after its switching injection is accounted for. The adjacent internal electron momentum is $p_a+s_aR_{a,j}$. Its actual Feynman denominator is

\[
(p_a+s_aR_{a,j})^2-m^2+i0
=2v_a\cdot R_{a,j}+R_{a,j}^2+i0.
\tag{9}
\]

The prescription remains $+i0$ on both sides because the sign $s_a$ is kept in $v_a$, not pulled out of the denominator. In particular, the incoming linear denominator $-2p_a\cdot R+i0$ agrees with the past-half-ray prescription. Replacing it by $-2p_a\cdot R-i0$ would be a different problem.

Repeat the covector construction with $p_a$ replaced by $v_a$. Its events are $x_{a,i}=\tau_{a,i}v_a$, on the future or past half-ray according to $s_a$. Require distinct physical velocities only among rays with the same sign $s_a$.

Two such half-rays meet only at the origin. This remains true if an incoming and an outgoing ray have the same physical momentum: their nonzero events lie in opposite timelike cones. Moreover, a nonzero null edge cannot join a strictly future timelike event to a strictly past timelike event, since their difference is timelike. Nor can it join either type to the origin.

Any non-origin event subgraph therefore splits into future and past parts. If the future part is nonempty, choose its earliest event and use the preceding proof. If only the past part is nonempty, choose its latest event, closest to the origin in coordinate time. Every incident null momentum directed away from that event is past-directed, while $v_a$ is past timelike. Hence every $v_a\cdot\sigma_{ae}k_e$ is positive. The same difference of the two adjacent active prefix conditions requires their sum to vanish, a contradiction.

Thus the no-pinch theorem holds with $L_{a,j}=2v_a\cdot R_{a,j}$ for arbitrary incoming/outgoing assignments and same-side distinct velocities. The uniformity, scale-class, and recoil arguments below apply with this substitution. In the independent-switching argument each ray's time-component derivatives have a fixed sign, positive or negative according to $s_a$; since the $Q$ blocks are independent between rays, neither sign can be canceled by another ray. This is enough to force the corresponding nonnegative coefficients to vanish.

At the denominator level this same-side separation is the separation specified by $\mathcal D_2$. No stronger exclusion of cross-channel equal incoming and outgoing momenta is required by the present lemma.

## Actual mixed branch

Distinguish microscopic endpoints, which participate in an ordered cumulative chain, from asymptotic endpoints, which have only their individual ray denominator $2v_a\cdot\ell_e+i0$. An asymptotic endpoint's event is $x=\beta v_a$ for that individual denominator; it is not part of a cumulative chain.

The actual modified-series branches have these structural properties:

* A virtual Feynman photon has two microscopic endpoints. Its conormal coefficient in a product-wavefront relation has the same nonnegative sign as before.
* A mixed or pure Weyl Wightman photon has at least one asymptotic endpoint. On a nonzero massless shell its conormal coefficient may have either real sign; no positivity of that photon coefficient is assumed.
* A quadratic Coulomb-phase edge has two asymptotic endpoints. The Fourier principal-value photon factor likewise permits either conormal sign.

At zero switching, an individual asymptotic ray denominator cannot vanish on a nonzero null photon momentum. Thus a Wightman edge's asymptotic endpoint has coefficient $\beta=0$ and event zero. Its stationarity equation has the form $\alpha k=x_{\rm other}-0$ with $\alpha\in\mathbb R$. The other endpoint is either already zero or lies on a timelike half-ray. Since $k$ is nonzero null, the equation forces that other event to be zero and $\alpha=0$.

For a Coulomb edge, if the photon factor is singular then both individual ray factors are nonsingular, so both endpoint coefficients vanish and its photon coefficient must vanish. If the photon factor is nonsingular, its coefficient is zero and the two endpoint events coincide. The two distinct half-rays meet only at the origin, so again both endpoint coefficients vanish.

Consequently every non-origin event is incident only on virtual Feynman edges. The active microscopic prefix conditions at that event give exactly the energy balance derived above. The earliest-future/latest-past contradiction therefore excludes every mixed-branch wavefront cancellation as well.

This reasoning uses actual endpoint placement. It does not prove a statement in which arbitrary photon Feynman factors between two microscopic cumulative chains are replaced by shell delta functions with arbitrary orientations. The nonnegative virtual coefficients are essential when both endpoints can belong to cumulative chains.

The nested-scale proof below applies to these mixed graphs class by class: asymptotic denominators remain individual factors in their edge's scale class, while the microscopic prefixes truncate as before. At positive switching ratio, independent endpoint injection blocks control the massive factors with their fixed ray-dependent sign. Thus the same compact uniformity and small-recoil stability hold for the actual mixed branch.

## Uniformity on compact support

Restrict each nonzero photon momentum to a compact annulus and the velocities to the compact separated set. Normalize a possible coefficient vector by

\[
\sum_e\alpha_e+\sum_{a,j}\beta_{a,j}=1.
\]

The support, velocity set, nonnegative coefficient simplex, and activity constraints form a compact set. The norm of the left side of (2) has no zero on that set, so it has a positive lower bound. This is the uniform version of the no-pinch condition.

The condition gives a finite compact-test distribution seminorm bound for the product of boundary values and its finite parameter derivatives. One direct construction uses the positive Schwinger-parameter representation of each $(f+i0)^{-1}$. After localizing near the active poles, the phase gradient is bounded below by a constant times the sum of positive Schwinger parameters. Integration by parts defines the product and controls its derivatives. Factors outside their pole neighborhoods are smooth. Higher denominator powers only add polynomial parameter weights and do not change the cone condition. For shell and principal-value factors, allow their oscillatory parameters to have both signs and normalize using their absolute values. The mixed-branch argument proves the required nonvanishing on this larger cone.

Thus dependence among cumulative differentials is harmless when their common prescription prevents a positive dependence. Full linear independence of the defining functions is unnecessary.

## Arbitrary nested scale boundary

Fix an ordering sector of the photon scales,

\[
0<\rho_1\leq\rho_2\leq\cdots\leq\rho_N,
\qquad k_e=\rho_eK_e,
\]

with each $K_e$ in a fixed annulus. Let $t_j=\rho_j/\rho_{j+1}\in(0,1]$. For each ray prefix, let $m(a,j)$ be the largest edge index in that prefix. Normalize its massive defining function by $\rho_{m(a,j)}$:

\[
\widehat L_{a,j}
=2p_a\cdot\sum_{i\leq j}
\sigma_{a,e(a,i)}
\frac{\rho_{e(a,i)}}{\rho_{m(a,j)}}K_{e(a,i)}.
\tag{7}
\]

Every ratio in (7) is a product of adjacent $t$ variables, so the defining functions extend polynomially to the closed cube $0\leq t_j\leq1$. The normalized photon functions are $K_e^2$.

At a boundary point, partition the ordered edges into scale classes separated by zero adjacent ratios. Ratios within one class remain positive and finite. Each normalized prefix in (7) retains only the highest scale class present in that prefix.

On a fixed ray, the prefixes whose highest class is a specified class are precisely the class-only prefixes before the first endpoint in a harder class. Softer endpoints between two endpoints of the chosen class merely repeat its leading prefix. Later prefixes can be omitted by assigning their coefficient zero. Repeated prefix coefficients add with positive weights.

Within a class choose positive constants $c_e$ representing its surviving scale ratios and change variables to $K_e'=c_eK_e$. A surviving prefix is a positive multiple of the ordinary class-only function

\[
2p_a\cdot\sum_{\text{class endpoints in the prefix}}
\sigma_{ae}K_e',
\]

and its photon function is also changed by a positive multiplier. A positive covector relation is invariant under these positive rescalings and the invertible change of variables.

At the boundary, different scale classes involve disjoint photon variables, so any positive relation decomposes into a relation for each class. Aggregate its repeated-prefix coefficients and assign coefficient zero to its omitted later prefixes. The unscaled theorem applied to the class-only graph rules out every block. Therefore there is no positive relation at any nested boundary stratum.

Applying the compactness argument to the closed ratio cube now gives one positive lower bound on each fixed ordering sector. This includes boundaries where several cumulative momenta vanish or where several prefixes become the same leading function. It establishes a uniform distribution family at all nested scales; it does not establish integrability of the marginal scale measures.

## Independent switching injection

Attach an independent $Q_{a,i}\in\mathbb R^4$ to each photon endpoint and set $q_{a,i}=\epsilon Q_{a,i}$. Replace each cumulative momentum by

\[
R_{a,j}(q)
=\sum_{i\leq j}
\left(\sigma_{a,e(a,i)}k_{e(a,i)}+q_{a,i}\right).
\]

Take compact $Q$ support and first consider the outer region
$\epsilon\leq\rho_1$. Put $\epsilon=s\rho_1$, $0\leq s\leq1$. The normalized linear functions are

\[
\widehat L_{a,j}(q)
=2p_a\cdot\left[
\sum_{i\leq j}\sigma_{a,e(a,i)}
\frac{\rho_{e(a,i)}}{\rho_{m(a,j)}}K_{e(a,i)}
+\frac{\epsilon}{\rho_{m(a,j)}}\sum_{i\leq j}Q_{a,i}
\right].
\tag{8}
\]

All coefficients again extend polynomially in the adjacent scale ratios and $s$.

If all ratios and $s$ are positive, a nonzero massive coefficient in a positive covector relation gives a positive time-component derivative in an independent endpoint $Q$ block. The photon functions have no $Q$ component. All massive coefficients are therefore forced to vanish, followed by all photon coefficients.

At a nested boundary with $s>0$, the injection coefficient in (8) survives only for prefixes whose highest edge lies in the lowest scale class. The same independent-$Q$ argument removes all massive coefficients in that class. Every higher class has zero injection coefficient and is excluded by the classwise event argument above. For $s=0$, all classes are handled by the event argument. This proves the uniform condition on the full compact cube of adjacent ratios and switching ratio.

This step depends on genuinely independent endpoint injections. Imposing delta constraints between them before testing the external massive wave packets changes the cotangent problem and is not covered by the theorem.

## Exact recoil perturbation

The normalized exact electron denominator is

\[
\widehat D_{a,j}
=2p_a\cdot W_{a,j}
+\rho_{m(a,j)}W_{a,j}^2,
\]

where $W_{a,j}=R_{a,j}(q)/\rho_{m(a,j)}$. On the compact normalized supports, $W$ and its required derivatives are bounded. Since $\rho_{m(a,j)}\leq\rho_N$, this is a uniformly small smooth perturbation of (8) when the largest soft scale $\rho_N$ is sufficiently small.

The positive lower bound just proved is stable under that perturbation. Thus the exact cumulative massive denominators have the same uniform compact-test boundary-value property throughout all outer nested sectors. Smooth $O(\epsilon)$ changes of the velocity parameters caused by a massive wave-packet momentum-delta pushforward are covered by the same stability argument.

The choice of sufficiently small largest scale can depend on the finite graph, compact velocity set, and compact switching support. No bound uniform in the number of vertices is asserted or needed for this fixed-order lemma.

## Inner photon region

The function $K_e^2$ is not a submersion at $K_e=0$, so the preceding annular argument cannot be applied there by treating its differential as a regular photon conormal. Instead assign every photon with $|k_e|\lesssim\epsilon$ to a common lowest scale,

\[
k_e=\epsilon K_e,
\]

where $K_e$ ranges over a fixed compact ball. Keep its photon Feynman, shell, or principal-value distribution as a fixed distribution in $K_e$. The product of these fixed photon factors is a tensor product because the photon variables are independent. All higher-scale photons remain in normalized annuli.

Consider a possible wavefront cancellation with the massive boundary values. At a lowest-class photon origin, allow its fixed photon distribution an arbitrary nonzero cotangent vector in its own $K_e$ block; this overestimates its wavefront set and is sufficient for the argument. Photon wavefront covectors have no endpoint-$Q$ component.

The switching ratio for a lowest-class prefix is now one. Its independent $Q$ time derivatives have a fixed nonzero sign on each ray, so a vanishing covector sum forces every active lowest-class massive coefficient to vanish. At a hierarchy boundary, higher-class normalized functions have no derivatives in the lower photon blocks and no surviving injection term. The remaining lowest photon covectors consequently cannot cancel anything and must vanish. Higher annular classes are excluded by the event theorem, including its actual mixed-branch version.

At interior ratios, the higher-prefix injection coefficients are positive as well, so the independent-$Q$ argument already forces their massive coefficients to vanish. At partial boundaries use the same classwise decomposition. Compactness of the normalized supports, coefficient directions, and parameter cube gives uniform separation throughout these cases. Small exact recoil preserves it.

The distribution product criterion with the fixed photon tensor therefore gives a uniformly bounded smooth parameter family through all lowest-class photon origins. This statement supplies normalized denominator bounds in the inner region. It does not assert that the inner region vanishes: that requires a positive power from the full microscopic/modifier numerator subtraction.

The assumption that the independent endpoint injections remain available is essential here. Without them, massive denominators can meet a photon origin with no auxiliary transverse variable, and this argument gives no replacement.

## Scope and next step

The theorem removes a specific obstacle to extending the two-soft argument: cumulative denominators on arbitrarily many asymptotic rays with distinct same-side velocities do not introduce a positive-cone pinch away from the individual photon origins, even at normalized nested-scale boundaries. It supplies uniform distribution seminorm bounds for numerator and denominator expansions in those sectors.

It does not produce the numerator gains needed to sum the scale sectors. An all-order argument still has to prove that the actual microscopic and modifier expansion implements a forest subtraction yielding a positive power in every independent nested scale. Arbitrary chains of Dirac recoil, hard momentum shifts, renormalized subgraphs, and the full mixed-branch operator matching remain to be controlled.

The present theorem does not cover self-ray edges, coincident same-side velocities, arbitrary shell assignments unrelated to the actual branch structure, constrained switching injections, or noncompact switching tails. Photon origins are covered only by the separate independent-injection inner construction, not by treating the origin as a regular point of $k_e^2$.

No counterexample to the revised proposition follows. The result is an arbitrary-finite-graph analytic tool for the distinct-ray part of a possible all-order proof.

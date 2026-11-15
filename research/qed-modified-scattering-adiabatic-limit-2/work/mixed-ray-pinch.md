# No pinch after empty-prefix amputation

The distinct-ray theorem in [many-ray-pinch.md](many-ray-pinch.md) and the proper-self theorem in [self-ray-recursion.md](self-ray-recursion.md) combine into one denominator result. An arbitrary finite graph may contain both self-ray and inter-ray Feynman photons. After deleting every electron denominator whose cumulative photon momentum is identically empty, its leading denominator product has no positive-cone pinch away from the individual photon origins. The estimate is uniform at all nested soft-scale boundaries when each prefix is normalized by the largest scale among its currently active edges.

This is an analytic amputation statement, not permission to discard a term from the modified scattering series. Empty-prefix serial propagators must be restored together with their mass-normalized proper blocks. The result does not improve infrared power counting. It is a research derivation awaiting independent review.

## Ray word and empty prefix

Use oriented ray momenta $v_a=s_ap_a$, where $s_a=+1$ for an outgoing ray and $-1$ for an incoming ray. Physical momenta have mass $m>0$. They range over a compact set with distinct velocities on each side. Equal incoming and outgoing physical momenta are allowed.

Order the microscopic photon endpoints on each ray from the external end toward the hard end. An inter-ray photon has one endpoint on each of two different rays, with signs $+1,-1$ for an arbitrarily chosen momentum orientation. Orient a self-ray photon's momentum with sign $+1$ at its first endpoint and $-1$ at its second endpoint.

For the cut after endpoint $j$ on ray $a$, let

\[
\chi_{ae}(j)
=\sum_{i\leq j:\,e(a,i)=e}\sigma_{a,i}.
\]

For an inter-ray edge, $\chi$ is zero before its endpoint and then its fixed sign. For a self-ray edge, $\chi$ is one while that edge is open and zero before it opens and after it closes. Define

\[
A_a(j)=\{e:\chi_{ae}(j)\ne0\},
\qquad
R_{a,j}=\sum_e\chi_{ae}(j)k_e.
\tag{1}
\]

Thus $A_a(j)$ consists of all preceding inter-ray endpoints and the currently open self-ray edges. Completed self-ray pairs cancel exactly from the photon momentum sum.

A prefix is **empty** if $A_a(j)=\varnothing$. Its leading electron function is identically zero; with switching present its momentum is controlled only by switching injections. Delete such electron factors for the denominator theorem. All other prefixes may be retained, repeated with their original common prescription, or omitted.

The unscaled defining functions are

\[
F_e=k_e^2,
\qquad
L_{a,j}=2v_a\cdot R_{a,j},
\tag{2}
\]

with Feynman $+i0$ on both photon and massive factors. The incoming sign is retained in $v_a$; it is not extracted from the denominator. Assume $k_e\ne0$ for every edge.

## Combined positive-cone theorem

There is no nonzero family of nonnegative coefficients satisfying

\[
\sum_e\alpha_e\,dF_e
+\sum_{a,j:\,A_a(j)\ne\varnothing}\beta_{a,j}\,dL_{a,j}=0,
\]

\[
\alpha_eF_e=0,
\qquad\beta_{a,j}L_{a,j}=0.
\tag{3}
\]

Extend $\beta_{a,j}$ by zero at every omitted or empty prefix. Define the event parameters as before,

\[
\tau_{a,i}=\sum_{j\geq i}\beta_{a,j}.
\]

For a self-ray edge whose first and second endpoints are $u<v$ on ray $a$, its momentum component of (3) is

\[
\alpha_e k_e
+v_a\sum_{u\leq j<v}\beta_{a,j}=0.
\tag{4}
\]

If $\alpha_e>0$, activity makes $k_e$ nonzero null. Equation (4) would make it proportional to a timelike vector or force it to vanish, both impossible. Hence $\alpha_e=0$, and (4) forces

\[
\sum_{u\leq j<v}\beta_{a,j}=0.
\]

All summands are nonnegative, so every coefficient at a prefix crossed by that open self-ray edge vanishes. Equivalently, its two endpoint events coincide and there is no positive electron interval between them.

Perform this argument for every self-ray photon. Any remaining nonzero $\beta$ occurs at a cut with no open self-ray edge. Its completed self-ray momenta cancel from $R_{a,j}$, so its defining function contains only the preceding inter-ray edges. Delete all self-ray endpoints from the ray words and project the remaining cuts to the inter-ray-only words. Repeated cuts aggregate nonnegative coefficients; omitted cuts receive coefficient zero.

Every projected cut carrying a nonzero coefficient is nonempty. Indeed, if it had no preceding inter-ray endpoint, the original cut would have had neither an open self-ray edge nor a preceding inter-ray endpoint and would have been an excluded empty prefix.

The remaining relation is now precisely the inter-ray relation excluded by the event theorem of [many-ray-pinch.md](many-ray-pinch.md). That theorem applies to all incoming/outgoing assignments under the stated same-side separation. All remaining massive and photon coefficients therefore vanish, proving (3).

The activity conditions on the massive denominators were unnecessary for removing the self-ray coefficients, but they remain necessary in the inter-ray event step.

## Classification of the obstruction

If empty prefixes are retained at zero switching, their functions and differentials both vanish identically. Any positive coefficient on such a factor gives a trivial relation of the form (3). Conversely, the preceding proof shows that every positive relation is supported entirely on those empty prefixes.

Thus the leading positive-cone obstruction in this ray skeleton is located exactly at empty-prefix serial propagators. There is no additional proper-skeleton pinch arising from interspersing self-ray and inter-ray photons.

This does not identify the finite serial contribution. At nonzero switching, an empty-prefix propagator has the nontrivial denominator

\[
2\epsilon v_a\cdot\sum_{i\leq j}Q_{a,i}
+\epsilon^2\left(\sum_{i\leq j}Q_{a,i}\right)^2+i0,
\]

and carries its separate inverse switching scale. Mass-value normalization and the switched proper-block estimates are required before restoring it.

## Nested scale with a closing self edge

Order the photon scales $\rho_1\leq\cdots\leq\rho_N$ and write $k_e=\rho_eK_e$, with $K_e$ in fixed annuli. For each nonempty prefix choose

\[
m(a,j)=\max A_a(j),
\qquad
\widehat L_{a,j}
=2v_a\cdot\sum_e\chi_{ae}(j)
\frac{\rho_e}{\rho_{m(a,j)}}K_e.
\tag{5}
\]

The maximum is taken over the **currently active** edges, not all previous endpoints. It can decrease when a harder self-ray photon closes. Every ratio in (5) is nevertheless a product of adjacent scale ratios, since $m(a,j)$ is fixed by the graph prefix and is the largest index in its current active set.

At a boundary of the closed ratio cube, partition the edges into scale classes whose mutual ratios remain finite and positive. A prefix in (5) retains precisely its active edges in the highest currently active class. Denote that class by $\ell(a,j)$.

For one class $\ell$, delete all endpoints belonging to other classes. Let

\[
n_{a,\ell}(j)
=\#\{i\leq j:e(a,i)\in\ell\}
\]

be the projected cut in the class-only word. Prefix coefficients satisfy the exact identity

\[
\chi^{\ell}_{ae}\bigl(n_{a,\ell}(j)\bigr)
=\chi_{ae}(j),\qquad e\in\ell.
\tag{6}
\]

In particular, a cut assigned to class $\ell$ maps to a nonempty prefix of the class-only graph, because $A_a(j)\cap\ell\ne\varnothing$. Both endpoints of a self-ray edge belong to the same class, so their opening and closing order is preserved under this deletion.

The selected projected cuts need not form one interval. They can disappear while a harder self edge is open and reappear after it closes. This causes only omitted or repeated class-only prefixes, both allowed in the combined unscaled theorem.

For the quantitative relation, choose positive within-class constants $c_e$ and put $K'_e=c_eK_e$. If $c_{a,j}$ is the largest $c_e$ among that prefix's active class-$\ell$ edges, the limiting normalized function is the positive multiple

\[
c_{a,j}^{-1}\,
2v_a\cdot\sum_{e\in\ell}
\chi^{\ell}_{ae}\bigl(n_{a,\ell}(j)\bigr)K'_e.
\]

Aggregate its coefficients by

\[
\beta'_{a,n}
=\sum_{j:\,\ell(a,j)=\ell,\ n_{a,\ell}(j)=n}
\frac{\beta_{a,j}}{c_{a,j}}\geq0.
\tag{7}
\]

Photon weights change by the positive factor $c_e^{-2}$. The full gradient relation decomposes into relations for the different classes. Each is a mixed self/inter-ray graph with only nonempty prefixes and is forbidden by (3). This proves the condition on every hierarchy face, including all downward changes of the active maximum.

Compact normalized momentum support, compact separated velocities, the closed ratio cube, and the normalized nonnegative coefficient simplex now give a uniform positive lower bound on the gradient combination. Hence the properly amputated skeleton is a uniformly bounded distribution family, including finite parameter derivatives, in the same sense as the preceding denominator lemmas.

## Switching, exact recoil, and inner region

Add independent endpoint injections $q_{a,i}=\epsilon Q_{a,i}$. The cumulative momentum is

\[
R_{a,j}(q)
=\sum_e\chi_{ae}(j)k_e
+\epsilon\sum_{i\leq j}Q_{a,i}.
\]

Completed self-ray photon momenta cancel, but their switching injections do not. This is why the full prefix sum of $Q$ remains in the formula.

For compact $Q$ support and outer scales $\epsilon\leq\rho_1$, the injection coefficient in a prefix normalized by (5) is $\epsilon/\rho_{m(a,j)}$. At an interior parameter point the independent $Q$ time derivatives have a fixed nonzero sign on each ray and exclude every massive coefficient in a wavefront cancellation. At a hierarchy face they first exclude the lowest class where switching survives; the remaining classes have zero injection coefficient and are excluded by the combined classwise theorem. The fact that the current maximum can decrease does not change this argument, because every normalized prefix belongs to its current active class.

The exact electron denominator is

\[
\widehat D_{a,j}
=2v_a\cdot W_{a,j}
+\rho_{m(a,j)}W_{a,j}^2,
\qquad
W_{a,j}=R_{a,j}(q)/\rho_{m(a,j)}.
\]

On the stated compact normalized supports this is a uniformly small smooth perturbation of the linear family when the largest photon scale is small. The positive-cone separation and its finite seminorm bounds persist.

For photons with $|k_e|\lesssim\epsilon$, assign the common lowest scale $\epsilon$ and retain their Feynman propagators as a fixed tensor product in $K_e=k_e/\epsilon$, including $K_e=0$. Lowest-class massive coefficients are removed by their independent injection covectors before any fixed photon-origin wavefront covector can cancel them. Higher annular classes satisfy the combined theorem. The compact product criterion therefore transfers to the inner region, exactly as in the fixed-photon construction of [many-ray-pinch.md](many-ray-pinch.md).

All these statements concern the family with the originally empty-prefix serial factors amputated. Restoring those factors is a separate mass-forest step.

## Power counting remains separate

Consider a ray word consisting of a softer inter-ray endpoint $e$, followed by the two endpoints of a harder self-ray photon $f$. Its active sets are

\[
\{e\},\quad\{e,f\},\quad\{e\}.
\]

When $\rho_e\ll\rho_f$, the first and third denominators are both controlled by $\rho_e$. The hierarchy limit has repeated same-prescription soft denominators and is regular as a normalized distribution family. It still contains an extra inverse soft scale compared with an isolated inter-ray exchange. The mass-value zero of the completed harder self block is needed to cancel that extra power.

Thus a closing harder self edge does not create a new positive-cone pinch, but it can worsen the scale degree. The explicit nested one-loop mass subtraction in [self-ray-recursion.md](self-ray-recursion.md) addresses one such configuration. Its all-order forest organization and finite microscopic/comparator matching are not consequences of this denominator theorem.

## Result

The combined proper-skeleton theorem covers arbitrary finite mixtures of self-ray and inter-ray Feynman photons, all incoming/outgoing orientations with same-side distinct velocities, every active propagator subset, every nested scale boundary, compact independent switching support, small exact recoil, and inner photon origins after fixed-photon scaling.

It isolates empty-prefix serial factors as the leading positive-cone obstruction and leaves their treatment to mass normalization and proper-block recursion. No all-order modified-scattering limit, no arbitrary noncompact switching estimate, and no finite self-sector matching theorem is asserted here.

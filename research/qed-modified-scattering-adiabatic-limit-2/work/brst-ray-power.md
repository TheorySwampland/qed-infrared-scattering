# BRST power bound for a distinct-ray graph

Date: 2026-11-15. Status: a proved restricted graph estimate, using the [many-ray no-pinch lemma](many-ray-pinch.md). For any fixed finite graph in the class below, its one-ghost current insertion grows at most as a finite power of \(|\log\epsilon|\). The corresponding actual derivative-switching term vanishes. The argument does not require the positive infrared powers needed for convergence of the scattering coefficient itself.

This is not the full BRST clause: self-ray subgraphs, singular hard kernels, and uncontrolled noncompact switching tails remain outside the estimate. The derivation awaits independent review.

## Graph class

Fix finitely many incoming and outgoing massive rays. Write \(v_a=s_ap_a\), where \(p_a\in H_m\), \(s_a=\pm1\), and let the physical momenta range over a compact set separated from same-side velocity coincidences. Cross-channel equality of an incoming and an outgoing physical momentum is allowed.

Attach a fixed finite graph with \(N\) internal soft-photon edges and one marked external ghost half-edge to a hard kernel. The following conditions define the class.

* Every virtual Feynman photon joins distinct microscopic rays; microscopic self-ray edges are excluded. Coulomb edges join the distinct physical density rays allowed by the test domain. Wightman edges may have an asymptotic sector endpoint whose velocity coincides with another endpoint velocity, as justified below.
* The hard kernel, after the chosen external momentum-delta pushforward, is a smooth compact test factor with uniformly bounded derivatives. Selected ray momenta remain fixed parameters of the ray denominators. There is no additional singular hard subgraph in this factor.
* Microscopic ray endpoints have their ordered cumulative massive denominators, one simple denominator per endpoint. Asymptotic endpoints have their individual ray denominators. We use the unexpanded exact microscopic denominators, so no extra squared denominator is introduced by a recoil Taylor expansion.
* Virtual Feynman photons have two microscopic endpoints. Wightman photons have at least one asymptotic endpoint. Coulomb principal-value edges have two asymptotic endpoints. These are the actual branch placements covered by the many-ray lemma.
* Every endpoint retains its independent switching injection \(q_{a,i}=\epsilon Q_{a,i}\). The normalized switching tests have fixed compact Fourier support. In particular, an actual band-limited Schwartz switching function is permitted; no replacement of its derivative by a normalized switching function is made.
* The ghost has a radial-angular smooth packet, compactly supported in momentum for this local statement, with unrestricted directional value at zero energy. It is integrated over its full three-dimensional positive or negative mass shell. A bound at each fixed ghost momentum is not asserted.

The largest virtual soft scale and the soft part of the ghost support are chosen sufficiently small for the exact-recoil stability of the many-ray lemma. Constants may depend on the graph, compact support, external packets, and switching tests, but not on \(\epsilon\).

Ordinary uncontracted external photon half-edges can also be added: each gives the same positive scale power as the ghost. For clarity, the proof counts only the single marked half-edge. A marked insertion belonging to the smooth hard kernel rather than a ray has no additional ray denominator and is easier.

## Extension by a tested null half-edge

The many-ray lemma can be extended to this graph after the ghost packet is tested. At a nonzero ghost momentum \(k\), represent its mass-shell integration either by three shell coordinates or by a shell distribution in four momentum variables. The ghost endpoint on ray \(a\), at position \(i\) in its cumulative chain, has the same event as an ordinary endpoint,

\[
x_{a,i}=\tau_{a,i}v_a,\qquad
\tau_{a,i}=\sum_{j\geq i}\beta_{a,j}\geq0.
\]

There is no second endpoint. The stationarity equation in the ghost momentum block is consequently

\[
x_{a,i}=\alpha k
\]

up to an irrelevant orientation sign. Here \(\alpha\) may have either sign, because the shell conormal is not restricted to positive multiples. Equivalently, stationarity in the three shell variables says that the event covector is normal to the null shell.

For \(k\neq0\), a timelike ray event can be proportional to a null vector only if

\[
x_{a,i}=0,\qquad\tau_{a,i}=0,\qquad\alpha=0.
\]

Thus the ghost endpoint cannot participate in a non-origin event. On a microscopic chain, nonnegativity also forces every \(\beta_{a,j}\) with \(j\geq i\) to vanish. Any remaining non-origin event is incident only on the same virtual Feynman edges as in the original lemma. Its earliest-future or latest-past energy-balance contradiction is unchanged.

This proof applies to both ghost energy orientations and to an asymptotic marked endpoint. It explains why integrating the external packet matters: a fixed incoming null momentum could supply an inhomogeneous energy balance, whereas its shell integration contributes an additional stationarity equation that excludes the would-be event.

At a nested-scale boundary, include the ghost scale among the ordered scales. In the class containing the ghost, the preceding half-edge argument removes its endpoint event. Classes not containing it are the original class-only graphs, with later prefixes omitted when a harder endpoint has already occurred. Repeated prefixes have positive coefficients as before. Thus the normalized product remains uniformly bounded at all outer hierarchy boundaries.

When \(|k|\lesssim\epsilon\), set

\[
k=\epsilon r(1,\omega)
\]

with \(r\) in a fixed compact interval containing zero. The marked endpoint's independent \(Q\) block removes its massive conormal contributions by the same argument as in the inner-region part of the many-ray lemma. In radial-angular coordinates the external measure is \(r\,dr\,d\omega\); the packet \(f(\epsilon r,\omega)\) is a uniformly bounded smooth parameter family down to \(r=0\). No Cartesian smoothness at the cone vertex is required. Alternatively, its four-momentum shell distribution can be retained as an independent fixed-distribution factor, with arbitrary conormal directions allowed at the origin; the independent switching block prevents cancellation there.

The compactness and exact-recoil stability arguments of the many-ray lemma therefore give uniform distribution seminorm bounds for the normalized product with the ghost half-edge included.

The proof also permits coinciding velocities at actual Wightman edges. On a nonzero null shell, the individual denominator at an asymptotic endpoint cannot vanish for any timelike velocity, so its event is zero. The edge stationarity equation then forces the other event to be zero, whether or not the endpoint velocities agree. Thus those edges never connect two positive events, and the event proof needs same-side velocity separation only for the microscopic virtual edges and the physical Coulomb pairs. Independent endpoint injections give the same uniform extension in the inner region. This includes a sector measure with atoms at physical ray velocities.

## Denominator count

Choose a smooth dyadic decomposition of each virtual photon momentum. An outer cell has \(|k_e|\asymp\rho_e\), \(\rho_e\geq\epsilon\); all momenta below a constant multiple of \(\epsilon\) are put into one inner cell. Define its scale by

\[
\sigma_e=\max(\rho_e,\epsilon),
\]

where \(\sigma_e=\epsilon\) for the inner cell. For the ghost use the analogous scale \(\sigma_c\): its outer cell has \(k=\sigma_c r(1,\omega)\) with \(r\) in a fixed annulus, and its inner cell has \(\sigma_c=\epsilon\).

For a microscopic endpoint \(i\) on a ray, let \(d_{a,i}\) be the largest scale appearing in its prefix, including \(\epsilon\). Thus

\[
d_{a,i}=\max\left(\epsilon,\{\sigma_{e(a,j)}:j\leq i\}\right),
\]

with the marked ghost scale included when its endpoint is in the prefix. For an asymptotic individual denominator, use the scale of its own endpoint, including \(\epsilon\).

Normalize the exact massive denominator by this prefix scale:

\[
2v_a\cdot R_{a,i}+R_{a,i}^2+i0
=d_{a,i}\left(2v_a\cdot W_{a,i}
+d_{a,i}W_{a,i}^2+i0\right).
\]

The many-ray extension controls the expression in parentheses as a distribution on the fixed normalized tests. The extracted scale factor is exactly \(d_{a,i}^{-1}\). In particular,

\[
d_{a,i}\geq\text{the scale of endpoint }(a,i).
\]

Assign each extracted factor to its own endpoint. An internal photon has two endpoints and the ghost has one. Therefore

\[
\prod_{a,i}d_{a,i}^{-1}
\leq
\left(\prod_{e=1}^{N}\sigma_e^{-2}\right)\sigma_c^{-1}.
\tag{1}
\]

This estimate counts every cumulative denominator, including the segment adjacent to the hard kernel. It does not replace a cumulative propagator by an absolute pointwise bound, which would fail on its pole. Pole control is supplied first by the normalized distribution seminorm; inequality (1) only bounds its extracted positive scale factors.

Omitted or nonsingular massive factors improve the count, after a graph-dependent constant is included. Extra propagator powers without compensating numerators are not covered. This is why the statement uses the direct graph with simple massive propagators and the exact recoil denominator, rather than an arbitrary term of a differentiated-denominator expansion.

## Cell estimate

Each internal photon contributes a factor \(\sigma_e^2\) from its momentum measure and propagator:

\[
d^4k_e\,(k_e^2+i0)^{-1}
\quad\text{scales as}\quad\sigma_e^2,
\]

and the same degree holds for \(d^4k_e\,\theta(\pm k_e^0)\delta(k_e^2)\) and for \(d^4k_e\,\operatorname{PV}(1/k_e^2)\). The inner cells use these homogeneous distributions on fixed compact balls, with the independent switching variables retained.

The ghost measure contributes \(\sigma_c^2\). Smooth Dirac numerators, profile factors, the hard kernel, and the rescaled external packets have uniformly bounded normalized seminorms. Their derivatives do not create inverse scales: after \(k_e=\sigma_e K_e\), derivatives in \(K_e\) produce nonnegative scale factors, and all ratios in a normalized prefix are bounded by one. The same observation applies to radial derivatives of \(f(\sigma_c r,\omega)\).

Multiplying the measure factors with (1) and applying the uniform normalized distribution bound gives

\[
\boxed{
|\mathcal E_{\epsilon,\mathrm{cell}}|
\leq C\left(\prod_e\sigma_e^2\right)\sigma_c^2
\left(\prod_e\sigma_e^{-2}\right)\sigma_c^{-1}
=C\sigma_c.
}
\tag{2}
\]

The estimate holds after testing the switching injections and all external packets. It includes cells with several photon momenta below \(\epsilon\), cells with \(r\sim\epsilon\), and arbitrary relative hierarchies of the remaining soft scales. Only finitely many scale-ordering sectors occur for a fixed graph, so their constants can be absorbed in \(C\).

The positive ghost power is the form-theoretic gain: one uncontracted eikonal denominator costs at most one inverse energy, while a single external mass-shell integral supplies two powers. There is no squared soft-emission probability here.

## Dyadic sum

Let \(L=O(1+|\log\epsilon|)\) be the number of outer dyadic bins up to the fixed soft cutoff. Each internal photon has at most \(L+1\) choices, including its inner cell. On the other hand,

\[
\sum_{\text{ghost cells}}\sigma_c
\leq C_\mathrm{soft},
\]

because the outer scales form a geometric sequence and the inner scale contributes only \(\epsilon\). Summing (2) therefore proves

\[
\boxed{
|\mathcal E_\epsilon|
\leq C(1+|\log\epsilon|)^N.
}
\tag{3}
\]

Every additional uncontracted massless half-edge supplies another factor \(\sigma\) and another convergent geometric sum. It does not increase the logarithmic exponent coming from the \(N\) paired photon integrations.

The part of a compact ghost packet bounded away from zero can also be treated directly. Choose the virtual soft support small compared with that fixed ghost-energy lower bound. Every prefix containing the ghost then has a gapped adjacent massive denominator, since \(|p\cdot k|\geq c|k|\) on the compact massive set. These factors are smooth and can be absorbed into the hard test; the remaining prefixes are covered by the original no-pinch lemma. The soft-ghost argument above handles the complementary neighborhood of zero, with an overlap between the two cutoffs. Thus (3) applies to the complete compact ghost packet.

## Actual derivative switching

For a real band-limited Schwartz switching function \(g\), put

\[
h_\mu=\partial_\mu g,\qquad
h_{\mu,\epsilon}(x)=h_\mu(\epsilon x).
\]

The Fourier transform satisfies

\[
\widetilde h_\mu(Q)=-iQ_\mu\widetilde g(Q),
\]

so \(h\) has the same compact Fourier support. Its finite normalized test seminorms enter only the constant in (3). No condition on \(h_\mu(0)\) is needed. The actual derivative is

\[
\partial_\mu g_\epsilon(x)=\epsilon h_{\mu,\epsilon}(x).
\]

Consequently the contribution of this graph to the exact BRST commutator obeys

\[
\boxed{
|\mathfrak D_{\epsilon,\mathrm{graph}}|
\leq C\epsilon(1+|\log\epsilon|)^N
\longrightarrow0.
}
\tag{4}
\]

There are finitely many graphs at a fixed perturbative coefficient. Thus (4) proves BRST-remainder vanishing at every order within this restricted distinct-ray class, without first establishing convergence of those scattering graphs.

## Sector endpoint

The estimate applies to the derivative-current bracket in the [exact BRST identity](brst.md). The sector mass conditions give

\[
\partial\cdot(J_{\rm out}+\underline J)=0,\qquad
\partial\cdot(J_{\rm in}-\underline J)=0.
\]

They remove endpoint terms proportional to \(Q\eta c\) before the estimate is used. Without that algebraic cancellation, a term without the explicit \(\epsilon\) factor would remain, and the logarithmic graph bound would not prove its vanishing.

Compact finite-total-variation sector measures can be integrated after the uniform compact-ray estimate. A sector endpoint introduced by \(R\) belongs to a Wightman contraction or is an external half-edge. It does not introduce a new Coulomb principal-value factor: the explicit Coulomb phases contain only the physical massive density. The preceding Wightman and half-edge arguments allow sector velocities to coincide with each other or with physical velocities. Thus every compact sector support is permitted within this graph class; integration multiplies the bound by finite total-variation factors. The physical same-side velocity separation is still required for microscopic virtual edges and Coulomb pairs.

## Remaining scope

The result removes the marked-ghost estimate from the list of unknowns for an arbitrary finite distinct-ray soft graph on a fixed smooth hard kernel. In that class, all cumulative denominators and all soft hierarchies are counted, including the region where ghost energy is comparable with the switching scale. The bound does not rely on a formal assertion that QED divergences are logarithmic; equation (3) derives that growth from the explicit endpoint count and the normalized no-pinch distribution bound.

To obtain the full proposition, the following parts still require an argument: microscopic self-ray and mass-renormalization subgraphs; non-smooth hard kernels and their on-shell pushforwards; and extension from compact normalized switching support to arbitrary Schwartz switching with controlled tail constants. The full operator expansion must also be shown to decompose into the graph class used here plus separately controlled terms.

No full all-order BRST conclusion is claimed outside that scope. Within it, the hard residue and zero-energy contact mechanisms discussed in [the contact note](brst-contact.md) are excluded by the stronger finite-cutoff vanishing estimate (4).

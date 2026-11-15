# Marked current inside a proper photon-chord block

Date: 2026-11-15. Status: a restricted all-order BRST estimate for the complete one-electron photon-chord family. The current may lie inside nested or crossed photon chords, and its null momentum may be much larger than the switching scale. The proper marked block grows at most logarithmically in that scale; after its serial propagator and the external ghost packet are included, the explicit derivative-switching factor makes its BRST contribution vanish.

The proof uses the full-energy all-port analytic induction and fixed ordinary mass forest established in [self-ray-analytic.md](self-ray-analytic.md). It requires no finite current/reference matching and no vanishing reference phase. It excludes closed charged loops, additional charged lines joined by photons, and singular hard embeddings. The derivation awaits independent review.

## Class and target

Fix a compact positive electron mass-shell set. Choose a proper oriented electron-line word with finitely many internal virtual photon chords and exactly one distinguished external current vertex \(J^\mu\). Every internal electron cut of the proper block is crossed by an internal photon; current vertices outside the first or last covered cut are treated by serial composition instead. The last external serial propagator is amputated from the proper block.

Keep all vertex switching injections independent and remove only the overall translation constraint. Denote the relative normalized injections by \(A\), with a smooth compact test. The ghost momentum at the distinguished vertex is

\[
k=r(1,\omega),\qquad r\geq0,
\]

with either sign \(\varsigma=\pm1\) in the vertex phase. On the natural electron line, the momentum before the vertex has base \(p\), while the momentum after it has base \(p+\varsigma k\). The same compact low-energy neighborhood is used for both signs. Write the proper current kernel as

\[
\Gamma_G^\mu(p;k;\epsilon A).
\]

Its numerical current kernel is the one-removed-photon kernel; the external ghost is a free spectator. In particular, no ghost loop or new ghost renormalization constant occurs.

The target proved below is a finite-seminorm bound

\[
\boxed{
\Gamma_G^\mu(p;k;\epsilon A)
=O_{\mathcal D'}\bigl((1+|\log\epsilon|)^P\bigr)
\quad\text{uniformly for }C_0\epsilon\leq r\leq r_0,
}
\tag{1}
\]

for some finite graph-dependent \(P\). This is a bound for the complete fixed-family counterterm group, not an assignment of a mass zero to an isolated diagram or shell. The marked momentum is kept as an external parameter; it is never absorbed by a translation of a normalized test through \(k/\epsilon\).

## Full energy integration with a marked vertex

Use the time-local spatial photon partition of [the analytic induction](self-ray-analytic.md), with its auxiliary timelike vector held fixed under residual-momentum operations. Integrate every photon energy and split the vertex-time domain into chronological orders.

The charged cut count from that note is unchanged by replacing one photon field with a current insertion: a one-electron intermediate cut is a natural prefix of the electron word, while every other cut contains at least three charged particles. For sufficiently small current momentum and spatial soft support, a pair cut retains its mass gap. Its denominator is a smooth factor and cannot worsen a soft scale count.

Every potentially soft denominator therefore belongs to a natural prefix. In the rest-frame notation of the analytic note it has the form

\[
\mathcal D_j
=m+\varsigma r\,\mathbf1_{j\text{ after current}}
+\epsilon a_j
-E(\mathbf P_j)
-\sum_{e\in O_j}|\boldsymbol\ell_e|+i0,
\tag{2}
\]

where \(O_j\) is its open-photon set, \(a_j\) is a linear combination of independent source energies, and \(\mathbf P_j\) includes the current spatial momentum only after the current. All finite spinor residues and vertex factors are bounded smooth multipliers on the compact set.

For an open photon, differentiation of the intermediate-state energy with respect to its radial momentum gives

\[
\frac{\partial}{\partial|\boldsymbol\ell_e|}
\left(E(\mathbf P_j)+\sum_{f\in O_j}|\boldsymbol\ell_f|\right)
=1+\sigma_{je}\widehat\ell_e\cdot\mathbf v_j
\geq1-|\mathbf v_j|\geq c>0.
\tag{3}
\]

The routing sign \(\sigma_{je}\) is immaterial. The electron speed is uniformly below one on the compact soft support. Thus all active one-electron denominators have the same radial conormal sign on the open interval of a given self photon. A positive conormal cancellation involving a nonzero open photon forces every massive coefficient on that interval to vanish. This is the full-energy counterpart of self-ray stationarity, and remains true on both sides of the marked vertex.

For a prefix with no nonzero open photons, the two sides differ:

* Before the current, its residual energy is controlled by switching. At the lowest scale the independent cumulative source energies rectify the Cauchy factors exactly as in the analytic note.
* After the current, its zero-photon residual is

\[
m+\varsigma r-E(\varsigma\mathbf k)
=\varsigma r+O(r^2),
\]

so it is gapped by \(cr\) for \(r\geq C_0\epsilon\), on compact normalized source support.

Include \(r\) among the scale parameters. A before-current prefix is normalized by the largest currently open photon scale or \(\epsilon\); an after-current prefix is normalized by the largest open scale, \(r\), or \(\epsilon\). At a ratio boundary, a retained nonzero photon eliminates its open-interval coefficients by (3). Remaining lowest before-current origins are controlled by independent source energies; remaining after-current origins are gapped. This gives uniform normalized distribution families across all relative photon/current hierarchies. Exact recoil was already retained in (2)–(3).

Chronological orders with pair cuts have a subset of the natural-prefix soft denominators and additional gapped factors. They satisfy the same worst-case scale bound. The exact time-sector representation contains no unestimated photon-energy tail.

## Comparable block with a larger marked momentum

An inductive hard component can contain the distinguished current and \(a\) additional, softer current ports. Let its internal photons have comparable scale \(R\), and let the other residual variables \(u\) obey \(|u|\leq\eta R\). The marked momentum \(r\) is not required to be smaller than \(R\).

If \(r\ll R\), the usual all-port estimate applies. If \(r\gg R\), after-current denominators are gapped at scale \(r\), which is better than charging them one inverse \(R\). In the transition \(r\asymp R\), equation (3) gives the uniform distribution bound through the possible above-threshold poles. The spatial photon measures supply \(R^{2L}\), and there are \(2L+a\) internal electron denominators. Therefore

\[
\boxed{
\|\partial_u^j H^{\mathrm{mark},a}_{L,R}(k;u)\|
\leq C_j R^{-a-j},
\qquad 0<r\leq r_0.
}
\tag{4}
\]

Finite logarithms from completed lower components may multiply the right side. The marked momentum is held fixed under \(\partial_u\). This is an ordinary full-matrix estimate, so it does not require a positive-energy projected defect argument.

Hard roots above a fixed soft cutoff use the jointly analytic all-port germ from the analytic note, including its ultraviolet extension and fixed-scheme insertion forest. Taking \(r_0\) within that germ controls the complementary high-momentum region. Thus neither a photon-energy cutoff nor an unproved above-shell estimate for a generic numerical kernel is inserted in (4).

## Face above the current scale

At a soft hierarchy face whose scale \(\lambda\) is larger than a fixed multiple of \(r\), the current is an ordinary external soft port. Contract harder covered intervals, keeping their fixed mass/current addbacks. With one external current, the ordinary quotient count in the analytic note gives

\[
d_{\mathrm{mass}}
\geq\sum_{a+b\geq2}(a+b-1)v_{a,b}\geq0.
\tag{5}
\]

Every zero-port hard self component has residual variables of size \(O(\lambda)\), including the marked momentum if it affects that component. Its completed full-matrix mass zero supplies the required power. Comparable \(\lambda\asymp r\) sectors are covered by (4).

## Face below the current scale

Now let \(\epsilon\lesssim\lambda\ll r\). In the natural electron word, take the entire harder component containing the marked current as a barrier. If no harder component contains it, the bare marked vertex is the barrier. The before-region is strictly to the external side of this whole interval.

Classify the softer photons before contracting the other hard components:

* \(m_0\): both endpoints lie in the before-region;
* \(m_1\): exactly one endpoint lies there;
* \(m_2\): neither endpoint lies there.

An endpoint inside an ordinary hard component before the barrier still counts as a before-endpoint. An endpoint inside the barrier does not. There are therefore \(2m_0+m_1\) before-endpoints.

Let \(v_a\) count ordinary harder components before the barrier containing \(a\) of these softer endpoints. Contracting them removes \(\sum_a a v_a\) endpoint vertices and inserts \(\sum_a v_a\) component vertices. The resulting number of vertices before the barrier is

\[
V_< =2m_0+m_1+\sum_{a\geq0}(1-a)v_a.
\tag{6}
\]

With the external fermion port amputated, these vertices give at most \(V_<\) electron cuts up to and including the cut entering the barrier. There is no subtraction of one in this count. Some factors can be controlled by a harder open photon and cost less, so

\[
n_<\leq V_<.
\tag{7}
\]

Every remaining quotient denominator after the marked vertex has the scale floor \(r\), so it contributes no inverse \(\lambda\). A harder component containing the current is kept as one coefficient and controlled by (4) and the lower component induction. Ordinary components after the current retain their off-shell gap; their zero-port groups can be bounded with their fixed mass addbacks by [the off-shell estimate](off-shell-ray-bound.md). They are not assigned an artificial \(\lambda\)-mass zero at a residual momentum of size \(r\).

Before the barrier, a zero-port hard component contains no marked current and has only softer residual momenta of size \(O(\lambda)\). Its completed mass-value zero supplies one \(\lambda\). Each softer photon contributes two powers from its measure and covariance. Hence

\[
\begin{aligned}
d_\lambda
&\geq2(m_0+m_1+m_2)-n_<+v_0\\
&\geq m_1+2m_2+\sum_{a\geq1}(a-1)v_a
\geq0.
\end{aligned}
\tag{8}
\]

This is the new barrier count. It avoids using the on-shell mass zero where the actual residual is \(r\), and avoids counting post-current gapped factors as inverse softer scales. Defining \(m_0,m_1\) using only unabsorbed endpoints would double-count their removal and would give an incorrect formula.

With \(a\) additional unscaled soft current ports, the same count can lose at most \(a\) powers, one for each additional before-side vertex. It gives degree at least \(-a\), which is precisely the ordinary coefficient degree in (4). This is the port-number closure needed for hard components that contain the marked vertex.

## Completed marked-component induction

Use the same laminar harder-component tree and the same fixed counterterm provenance as the all-port analytic induction. There is at most one branch of that tree containing the marked current. Its children contain fewer internal photon chords.

For unmarked children use the already established ordinary mass/current bounds. For a marked child use (4) together with the barrier count (8), with its additional soft ports retained. A zero-port unmarked component before the barrier is decomposed into its mass-value difference plus its exact fixed addback; the omitted lower-shell tail has size \(O(\lambda\log^M\lambda)\) and supplies the same power. A component after the barrier is retained with its residual gap rather than expanded about a false on-shell point. The marked branch itself uses the ordinary current normalization and has degree zero; no new vanishing current value is imposed.

These operations preserve the exact completed group. They use only the ordinary full-matrix mass forest and the existing local current family. They do not require the microscopic-minus-ray current defect, a finite local matching coefficient, or cancellation of the Gaussian reference phase.

At every fixed order the comparable input is (4), every face above \(r\) has degree (5), and every face below \(r\) has degree (8). Thus every nonempty relative-scale face of the proper one-current block has nonnegative degree. Its global degree is zero.

The normalized distribution bounds from (2)–(3) make those power statements valid through the propagator poles. They are not estimates of the absolute value of a Feynman integrand. This closes the marked ordinary induction at each finite chord order and for every auxiliary port number needed by its component tree.

## Scale sum and the switching region

Partition each internal photon spatial momentum into dyadic annuli down to \(\epsilon\), and put lower momenta into fixed \(\epsilon\)-scale balls. Insert \(r\) as an additional ordering parameter. Nonnegative face degrees imply that every proper marked cell is bounded by a finite logarithmic weight, with no inverse power of \(r\), \(\epsilon\), or a scale ratio. All logarithms are bounded by a finite power of \(1+|\log\epsilon|\) on the fixed soft region. There are finitely many scale variables and at most \(O((1+|\log\epsilon|)^L)\) assignments at fixed chord number \(L\). Their sum proves (1).

For photons below \(\epsilon\), use the exact chronological energy coordinates. The independent cumulative source energies rectify the remaining before-current Cauchy factors. Post-current factors either retain their \(r\)-gap or, if \(r=O(\epsilon)\), are rectified by the same independent energies after a bounded shift. Their massless spatial measures are \(\tfrac12 R\,dR\,d\omega\), including the origin. The fixed normalized inner product is therefore bounded; it does not generate a hidden inverse power at \(\epsilon/r=0\).

When the ghost itself has \(r=O(\epsilon)\), augment the switching injection at its current vertex by \(\varsigma k/\epsilon\), which is bounded in this region only. Keep the total injection independent of the relative ones. The ordinary \(h=1\) degree-zero bound, its independent-energy inner construction, and the all-port mass forest then give the same finite-logarithm bound for the proper kernel. Alternatively, the previously established \(s=1\) Blanchard–Seneor bound gives a weaker \(\epsilon^{-\kappa}\) estimate and still suffices after the ghost measure is included. Neither argument translates a test by an unbounded \(k/\epsilon\).

## Serial attachment and the ghost packet

Let \(B\) be the total switching injection of the proper marked block, independent of its relative injections. Its hard-side serial propagator is

\[
S_F(p+\varsigma k+\epsilon B).
\]

For \(r\geq C_0\epsilon\), compact \(B\) support gives

\[
|(p+\varsigma k+\epsilon B)^2-m^2|\geq cr,
\]

so the serial factor costs \(r^{-1}\), with uniformly bounded normalized \(B\)-derivatives. The proper kernel and the serial factor are paired in their independent variables against the correlated smooth switching and hard test.

An external ghost shell cell contributes \(r^2\). Equation (1) therefore gives

\[
|\mathcal E_{\epsilon,\mathrm{ghost\ cell}}|
\leq Cr(1+|\log\epsilon|)^P.
\tag{9}
\]

The ghost-scale sum is geometric. It includes every allowed directional value of the packet at zero energy; no condition \(f(0,\omega)=0\) is used.

For \(r\lesssim\epsilon\), the serial factor is \(\epsilon^{-1}\) times a bounded Cauchy family in \(B\), after a bounded ghost-dependent shift. The ghost measure is \(\epsilon^2\). The proper current bound is logarithmic, so this inner part is \(O(\epsilon(1+|\log\epsilon|)^P)\). Even the weaker \(\epsilon^{-\kappa}\) proper estimate would give \(O(\epsilon^{1-\kappa})\).

Combining both regions yields the tested insertion estimate

\[
\boxed{
|\mathcal E_\epsilon|
\leq C(1+|\log\epsilon|)^P.
}
\tag{10}
\]

The actual current in the finite-cutoff BRST identity is smeared with

\[
\partial_\mu g_\epsilon
=\epsilon(\partial_\mu g)(\epsilon\cdot).
\]

The marked Fourier test can be \(\widetilde{\partial_\mu g}(Q)=-iQ_\mu\widetilde g(Q)\); its value at zero need not be normalized. Its compact test seminorms only change the constant. Hence

\[
\boxed{
|\mathfrak D_{\epsilon,G}|
\leq C\epsilon(1+|\log\epsilon|)^P
\longrightarrow0.
}
\tag{11}
\]

The exact sector cancellation from [brst.md](brst.md) remains necessary to ensure that the full commutator is in this derivative-source form. No endpoint term without \(\epsilon\) is discarded.

## Serial one-line extension and scope

A non-proper one-line chord word can be split at its empty prefixes. The unique marked proper block is treated above; an isolated marked vertex is its tree-level case. Before it, completed unmarked proper blocks have the ordinary switched \(\epsilon\log^M\epsilon\) bound, with an independent serial pole costing \(\epsilon^{-1}\). After it, blocks at \(p+\varsigma k\) use the \(r\log^M r\) bound and a serial pole costing \(r^{-1}\) in the outer ghost region. The inner region uses the independent-injection construction. The triangular relative/total changes from [brst-self-chain.md](brst-self-chain.md) retain all correlations in the smooth test.

Consequently a finite serial composition changes only the logarithmic exponent in (10)–(11), within the same regular-hard and independent-injection scope. If only the weaker primary estimate is used for a preceding general self block, it instead contributes \(\epsilon^{-\kappa}\); finitely many such losses can still be chosen with sum below one, as recorded in the earlier note.

This closes the marked-current gap for the complete single-electron photon-chord family, including a current inside a proper nested or crossed block and either null-momentum sign. It does not cover photons joining different charged lines, closed charged loops, arbitrary singular hard kernels, or loss of the independent injection coordinates in a hard on-shell pushforward. It proves a BRST power estimate, not finite scattering/profile matching. Extension from compact normalized switching support to arbitrary Schwartz switching must use an identified fixed tempered completed group and the separate tail argument; an individual scale cell is not enough for that transfer.

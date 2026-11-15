# Many interparticle exchanges through the forward soft boundary

For every fixed finite number of interparticle photon colors, the complete **local forward soft group** has a constrained forest with a positive power of its smallest photon scale. Final electron mass shells, independent switching injections, all microscopic orders, and mixed/Weyl/Coulomb placements are retained. Its exact Gaussian addbacks act by Schur multiplication on transported incoming/outgoing momenta.

This closes an arbitrary-order local constrained soft problem on compact separated two-electron packets. It does not yet prove the complete exchange-only coefficient over unrestricted internal momenta. The remaining step is a uniform distributional insertion/transport theorem for arbitrary nonsoft multi-exchange cores, including physical cuts and energy/ultraviolet complements. An explicit three-exchange internal-cut calculation narrows that gap. The new results await independent review.

## Group and localization

Fix incoming electron momenta in a compact subset of \(H_m^2\) separated from \(p_1=p_2\), and test both outgoing positive-energy shells against compact smooth packets. Incoming–outgoing equality is allowed. Temporarily fix the fermionic pairing and label the two physical lines.

Let \(E\) be a set of \(N\) labeled photon colors, each joining the two different physical particles. An endpoint can be microscopic, incoming asymptotic, or outgoing asymptotic. Include every charged-line order and every ordinary Weyl or prescribed Coulomb placement. There are no same-particle colors, closed charged loops, or sector endpoints in this selected group.

Write \(M_E\) for the complete labeled coefficient, with all \(2N\) original switching slots independent, and \(M_\varnothing=I\). After identifying otherwise identical photon labels, the physical coefficient is \(M_E/N!\). Endpoint-placement factorials remain those of the actual series.

On a local ordering sector put
\[
0<\rho_1\leq\cdots\leq\rho_N=R,\qquad
k_i=\rho_iK_i,\qquad
t_j=\rho_j/\rho_{j+1},\qquad
\epsilon=s\rho_1,
\tag{1}
\]
where the \(K_i\) lie in compact nonzero annuli and \(0\leq s,t_j\leq1\). All photon four-momenta lie in a sufficiently small common neighborhood. Its size may depend on \(N\) and the compact massive and switching supports. No estimate uniform in \(N\) is asserted.

A common smooth multiplier in each photon variable, including a local four-momentum cutoff, is applied to every branch **after the exact unintegrated colored identities have been formed**. Reference addbacks use the identical multiplier; complements remain explicit. This preserves distributional identities algebraically. It does not identify an energy-cut Feynman function with chronological ordering of the correspondingly filtered Wightman field, or assign that cell a Hermitian hard jet. Those stronger statements are not used in this pure-interparticle theorem.

## Final constraint and the necessary anchor

For one microscopic line put
\[
T=\sum_i r_i,\qquad p'=p+T,\qquad C=(p+T)^2-m^2,
\]
where each endpoint transfer \(r_i\) retains its own switching injection. On the final mass shell,
\[
(p+R_P)^2-m^2
=-2p'\cdot(T-R_P)+(T-R_P)^2.
\tag{2}
\]
This represents one propagator from either endpoint with its original \(+i0\). It does not multiply opposite prescriptions.

Normalizing every gap by its largest incoming-prefix scale fails when that prefix contains all harder photons: its leading function becomes the final total, producing the false family \(\delta(C)/(C+i0)\). Equation (2) retains the lost softer outgoing complement.

Choose a largest **microscopic** endpoint on each line as anchor. Use incoming prefixes before it, outgoing suffixes after it, and assign the final delta to its scale. The natural gap scale is
\[
\rho_{\rm gap}
=\min\{\max_{i\in P}\rho_i,\ \max_{i\in P^c}\rho_i\}.
\tag{3}
\]
An anchor resolves ties. Its outgoing momentum is the actual transported \(p'\).

[forward-many-constraint.md](forward-many-constraint.md) proves the arbitrary-\(N\) denominator theorem for this construction. The final delta conormals have signed coefficients. At the common zero-recoil face their photon components can be written
\[
\beta_i k_i+A_i p_1-B_i p_2=0,\qquad\beta_i\geq0,
\tag{4}
\]
where \(A_i,B_i\) are signed final-delta baselines plus nonnegative suffix sums of internal propagator coefficients. Active prefix conditions and the actual final deltas give zero net photon energy on every constant-\(A\) and constant-\(B\) event block. A nonzero null edge obeys
\[
A_i/B_i=e^\chi\ \text{or}\ e^{-\chi},
\qquad p_1\cdot p_2=m^2\cosh\chi,\quad\chi>0.
\]
On a block with largest absolute event parameter, all incident photon energies have the same nonzero sign. This contradicts its energy balance. Every coefficient in a putative covector cancellation is therefore zero.

At a nested face, the anchored cuts become full class-only lines with final deltas, external incoming/outgoing half-chains, or both. A line's final delta belongs to its highest microscopic class, which need not be the globally highest photon class in a mixed placement. The same event proof covers this mixture.

Actual Wightman edges have an asymptotic endpoint whose timelike denominator cannot vanish on a nonzero null shell. Its event coefficient is zero; stationarity kills its other event and photon coefficient. Coulomb edges have two asymptotic endpoints. Thus nonzero events have only Feynman photons with the required positive coefficient. This does not permit arbitrary signed shell replacements between two microscopic chains.

Where switching survives, incoming-prefix, outgoing-suffix, and final-total energy rows are independent triangular combinations of the original injections. Elsewhere the event lemma applies. Compactness and small exact recoil give finite parameter-derivative bounds on the closed ratio cube.

## Every placement is marginal or improved

A line with \(m>0\) microscopic endpoints has \(m-1\) internal propagators, one final massive delta, and \(N-m\) asymptotic denominators. A line with \(m=0\) has its identity transition and \(N\) ray denominators; no \(\delta(0)\) is inserted.

Assign each pre-anchor gap to its left microscopic endpoint, each post-anchor gap to its right endpoint, and the final delta to the anchor. This bijects the \(m\) massive factors with the \(m\) microscopic endpoints. Every factor scale is at least its assigned endpoint scale. The full line therefore costs at most \(\prod_i\rho_i^{-1}\). Both lines cost at most \(\prod_i\rho_i^{-2}\), exactly balanced by the photon measures and their Feynman, Wightman, or principal-value factors.

Consequently every branch has marginal or improved degree in each color, with no hidden negative hierarchy-ratio powers. A leading soft microscopic endpoint can only lie before or after the retained harder microscopic core. An internal insertion loses a possible inverse soft scale. Coincident harder factors have a common prescription and remain repeated-pole distributions; pointwise nonvanishing of each electron denominator is unnecessary.

[forward-many-branch.md](forward-many-branch.md) supplies the count and an important qualification: two harder mixed colors can form a genuine Compton transition. A multi-color hard mixed core cannot be discarded by applying the one-real-photon empty-support argument separately to its colors.

## Exact projection of a soft subset

Let a nonempty subset \(S\subset E\) be softer than \(H=E\setminus S\). Its leading microscopic endpoints occur on the external incoming/outgoing sides of the retained harder transition. Their order sum follows from
\[
\int_{t_1<\cdots<t_n}\prod_jdt_j\,e^{-i\sum_ja_jt_j}
=2\pi\delta\!\left(\sum_ja_j\right)i^{n-1}
\prod_{j<n}\left(\sum_{\ell\leq j}a_\ell+i0\right)^{-1},
\tag{5}
\]
together with \(P_v\gamma^\mu P_v=v^\mu P_v\). The hard spinor kernel stays between the two sides. Mixed/asymptotic endpoints already have these currents and keep their photon order.

If a physical line has no hard microscopic vertex, inserting the identity at the hard origin and splitting its full chronological line into two halves leaves (5) unchanged. Hard asymptotic densities are evaluated on their proper outgoing/incoming slots. Their transport is retained rather than commuting them through a recoil-changing kernel.

Let \(\mathfrak\Gamma_i\) be the complete unintegrated interparticle Gaussian reference for color \(i\), including its Wick-ordered Coulomb placement. Its two external momentum sets are distinct arguments. Independent colors give commuting Schur multipliers at a fixed pair \((p',p)\). The complete face identity is
\[
P_S M_E=\mathfrak\Gamma_S P_S M_H,
\qquad \mathfrak\Gamma_S=\prod_{i\in S}\mathfrak\Gamma_i.
\tag{6}
\]
It includes all MM, MA, AA, and Coulomb placements of the projected subset. Independent field copies may be used for color bookkeeping; charged densities are not commuted through the hard transition.

Within the local all-soft neighborhood, internal attachments are lower degree by the constrained denominator theorem: their repeated harder factors and soft-shift derivatives have bounded joint distribution seminorms. Missing external soft poles give nonnegative extra ratio powers. The corresponding assertion at arbitrary nonsoft hard cores is deliberately left to the global hypothesis below.

The off-face extension in (6) retains the actual harder switching terms \(\epsilon Q_H\). Setting them to zero only in the subtraction would spoil the common recoil identity. At that common face, apply (5) to the two complete physical lines, with their final deltas. The Gaussian logarithm is the sum of its one-color quadratic terms, so
\[
P_{\rm rec}M_E=\mathfrak\Gamma_E I.
\tag{7}
\]
This holds with independent switching slots, including every subfamily \(M_H\). It is not a plane-wave form-factor replacement.

## Boolean forest and its smallest-scale gain

Define the explicit labeled kernel
\[
F_E=\sum_{J\subseteq E}(-1)^{|J|}
\mathfrak\Gamma_J M_{E\setminus J}.
\tag{8}
\]
This is a sum of transported kernels, not an assertion that abstract momentum projection operators commute.

At a nonempty soft-subset face, (6) makes the sum over \(J\cap S\) equal \((1-1)^{|S|}=0\). Equation (7) gives the common recoil zero. Purely asymptotic placements cancel even before taking a face because their exact switched action is already a Schur multiplier on the remaining transition.

After the marginal normalization, the required finite derivatives of the complete constrained families, numerator factors, and profile factors are bounded on the closed ratio cube. Each \(t_j=0\) is a soft-subset face. Thus the normalized forest vanishes on \(R=0\) and on every \(t_j=0\). Repeated integral Taylor remainder gives
\[
\left|\widehat F_E(R,\mathbf t,s)(\varphi)\right|
\leq C_N R\prod_{j=1}^{N-1}t_j\,P_{L_N}(\varphi)
=C_N\rho_1P_{L_N}(\varphi).
\tag{9}
\]
The finite derivative order may depend on \(N\). Already summed regular coefficients can contribute a fixed logarithmic power without affecting summability:
\[
\int_{0<\rho_1\leq\cdots\leq\rho_N<R_0}
\prod_i\frac{d\rho_i}{\rho_i}\,
\rho_1\left(1+\sum_i|\log\rho_i|\right)^{P_N}<\infty.
\tag{10}
\]
At fixed \(\rho_1\), the larger integrations add only logarithms, integrable against \(d\rho_1\). A gain merely in the largest scale would not suffice.

For photons of size \(O(\epsilon)\), use a common lowest class \(k_i=\epsilon K_i\) on a compact ball through zero. Keep their photon distributions as a fixed tensor product. Independent endpoint injections supply the massive prefix/suffix/total coordinates; photon covectors have no component in those injection variables. Higher classes use the event lemma. This extends the normalized family through the photon origins without pretending \(K_i^2\) is a submersion there.

The same Gaussian identity leaves an \(O(\epsilon)\) recoil difference on this inner family. Summing the larger classes gives \(O(\epsilon(1+|\log\epsilon|)^{Q_N})\), so no switching-shape term remains at that boundary. The fixed localized coefficient and its finite compact-test seminorms permit the arbitrary-Schwartz switching extension of [scaling-tail.md](scaling-tail.md). Compact massive supports are still part of the local theorem.

## Gaussian addback and diagonal contact

Boolean inversion is an exact finite-cutoff identity:
\[
M_E=\sum_{J\subseteq E}
\mathfrak\Gamma_JF_{E\setminus J},
\qquad F_\varnothing=I.
\tag{11}
\]
Reference colors are integrated first when reconstructing addbacks.

For a smooth common local cutoff \(\chi=1\) near the photon origin, the one-color reference \(\Gamma_\chi\) also has a smooth switching-independent limit. Write it as the full advanced reference minus its \((1-\chi)\) complement. The latter is away from the photon origin; its distinct-particle ray denominators have the ordinary separated-normal bound, and its ultraviolet part has Schwartz profile decay. Thus both terms and their finite massive derivatives converge. Equation (11), induction on the number of colors, and the integrable local forests prove the limit of the whole localized \(M_E\), not only of its forest. The localized multiplier and contacts depend on \(\chi\); that dependence is not removed until the corresponding hard complements are restored.

After restoring its regular complement, the full interparticle reference is Schur multiplication by
\[
b_\eta(p',p)
=-i\sum_{a\ne b}
d_{\rm adv}\bigl(j_o(p'_a),j_i(p_b)\bigr).
\tag{12}
\]
The profile/advanced-support estimate makes this smooth through the forward diagonal. Write that multiplication as \(\Gamma\). With \(B_N=M_E/N!\) and \(F_N=F_E/N!\) after equal-color identification, where the subscript \(N\) here counts colors and hence coupling order \(e^{2N}\), the algebra is
\[
B_N=\sum_{j=0}^N\frac1{j!}\Gamma^jF_{N-j},
\tag{13}
\]
or
\[
B_N=F_N+\sum_{j=1}^N
\frac{(-1)^{j+1}}{j!}\Gamma^jB_{N-j}.
\tag{14}
\]
For a global reconstruction the lower coefficients and hard complements must already have been constructed. In a localized calculation, the reference carries the same localization until its complement is restored.

Here \(\Gamma^j\) multiplies a transition kernel by \(b_\eta(p',p)^j\); it is not composition of angular Born operators. On the identity it gives \(b_\eta(p,p)^jI\). For \(N=2\), (14) recovers the established box formula
\[
B_2=F_2+\Gamma B_1-\tfrac12 b_\eta(p,p)^2I.
\]
All higher diagonal contacts are likewise fixed by the Gaussian series, rather than freely chosen finite extensions.

## The first internal hard-cut test

For a hard two-exchange core with total momentum \(P\), \(P^2>4m^2\), retain the full causal two-electron factors
\[
D_1(\ell)=\ell^2-m^2+i0,\qquad
D_2(\ell)=(P-\ell)^2-m^2+i0.
\]
A soft internal insertion creates common-prescription pairs such as
\[
\frac1{D_1(\ell)D_1(\ell+h)}
\frac1{D_2(\ell)D_2(\ell-h)}.
\tag{15}
\]
Feynman combination converts each pair to a squared denominator. The two massive normals are independent on their physical cut. In the center-of-mass frame the energy/radial coarea determinant is
\[
4\sqrt{P^2}\sqrt{P^2/4-m^2},
\]
bounded below on compact separated packets. Hence the complete causal product is smooth as a distribution in \(h\).

An internal/internal soft exchange then gains two powers, and an internal/external one gains one. [forward-many-branch.md](forward-many-branch.md) records the explicit \(N=3\) calculation and the branch qualifications. In contrast, a detached cut piece \(\delta(D_1(\ell))/(D_1(\ell+h)+i0)\) can display a spurious inverse soft power. It cannot replace the full causal product in this argument.

## Exact global gap

For arbitrary nonsoft exchange colors \(H\), one still needs a uniform finite-seminorm insertion/transport statement for their complete hard transition \(K_H\):

* Exterior insertions must have the transported endpoint projection in (6), with all remaining switching injections retained.
* Every internal insertion must be a smooth distributional deformation of repeated hard causal factors, losing its external inverse soft scale. This must hold jointly for any fixed finite inserted soft subset.
* The bound and admissible insertion radius must remain uniform through the hard core's physical cuts and compatible with the unbounded photon-energy and ultraviolet integrations.

The selected exchange graphs have negative four-fermion ultraviolet degree and no primitive charged self or vertex subgraph. This excludes a new local four-fermion parameter but does not by itself prove these distributional estimates. Higher hard cores can have intermediate-state cuts beyond (15).

Hard mixed cores must remain in this statement. Two opposite real modifier photons already support a nonforward Compton transition on one line while the other supplies asymptotic endpoints. Its insertion estimate is not proved by declaring each mixed color empty. The complete hard core, its density arguments, and its photon order are the objects to transport.

Once this hard statement is supplied, (6)–(14) give an induction for the complete exchange-only coefficient at every finite order: local soft forests are summable, the Gaussian addbacks multiply the lower forward distributions smoothly, and the hard complements are controlled by that statement. The local theorem does not assume that bridge.

## Scope

The completed result is the arbitrary-finite-color local forward soft forest for two electron lines with interparticle colors only. It includes signed final shells, exact outgoing-complement normalization, actual endpoint placements, independent injections, the smallest-scale gain, and the Gaussian addback algebra.

No new leading pinch has been found in this class. The apparent nested delta–pole collision has an exact transported repair, and the first internal two-electron-cut test gives no extra marginal endpoint. The open extension is the arbitrary-hard-core transport estimate above. Same-particle colors, charged loops, sector terms, other particle channels, and the full all-order proposition remain outside the result.

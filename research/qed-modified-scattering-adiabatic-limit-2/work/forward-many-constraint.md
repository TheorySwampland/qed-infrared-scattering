# Constrained many-exchange denominator theorem

For any fixed number of photon exchanges between two distinct physical massive lines, the leading microscopic denominators have no positive covector cancellation after both final mass-shell deltas are included. The final delta coefficients are allowed either sign. A direct proof uses energy balance on constant-time blocks of each complete charged line.

At nested scales, an incoming-prefix normalization alone is incorrect: a prefix can become the same defining function as the final delta. The exact repair is to use the incoming momentum before a largest microscopic endpoint and the actual outgoing momentum after it. With this repair, every scale class consists of complete lines, half-chains, or both. The same event argument excludes the resulting relations.

This is a denominator result with compact normalized photon and switching supports. It supplies finite distribution seminorms and parameter derivatives, not the forest identities or positive numerator powers needed for an all-order scattering limit. The derivation is new and awaits independent review. No finalized earlier note is modified.

## Microscopic constrained kernel

Take \(p_1,p_2\in H_m\), with \(p_1\ne p_2\). Orient every photon momentum \(k_i\) from the second line into the first. Let \(\pi\) and \(\sigma\) be arbitrary orders of the \(N\) photon endpoints on the two microscopic charged lines. Define

\[
S_j=\sum_{a\leq j}k_{\pi(a)},\qquad
T_l=\sum_{b\leq l}k_{\sigma(b)},\qquad
S=\sum_{i=1}^N k_i.
\]

The global zero-recoil defining functions are

\[
L_{1j}=2p_1\cdot S_j,\quad j<N,
\qquad
L_{2l}=-2p_2\cdot T_l,\quad l<N,
\]

\[
C_1=2p_1\cdot S,
\qquad C_2=-2p_2\cdot S,
\qquad F_i=k_i^2.
\tag{1}
\]

The kernel contains \((L_{aj}+i0)^{-1}\), \((F_i+i0)^{-1}\), and \(\delta(C_1)\delta(C_2)\). Each \(k_i\) is nonzero. Cumulative momenta and individual defining functions may vanish. Both final constraints in (1) are retained; no switching injections have been correlated using them.

The relevant cancellation condition would be

\[
\sum_i\beta_i\,dF_i
+\sum_{j<N}\alpha_j\,dL_{1j}
+\sum_{l<N}\zeta_l\,dL_{2l}
+u\,dC_1+v\,dC_2=0,
\tag{2}
\]

where \(\beta_i,\alpha_j,\zeta_l\geq0\), while \(u,v\in\mathbb R\). A nonzero propagator coefficient requires its defining function to vanish. The final delta constraints hold on the support regardless of whether \(u\) or \(v\) is zero. This includes every active subset and same-prescription multiplicity.

## Complete-line proof

Set

\[
A_i=u+\sum_{j\geq\pi^{-1}(i)}^{N-1}\alpha_j,
\qquad
B_i=v+\sum_{l\geq\sigma^{-1}(i)}^{N-1}\zeta_l.
\tag{3}
\]

The component of (2) in the independent variable \(k_i\), divided by two, is

\[
\beta_i k_i+A_i p_1-B_i p_2=0.
\tag{4}
\]

Unlike the half-ray proof, \(A_i,B_i\) need not be nonnegative. The signed final-delta coefficients are exactly their common baseline shifts.

The values \(A_{\pi(j)}\) are nonincreasing with \(j\). Consider a maximal block on which they equal a fixed value \(A\). At an interior boundary of the block, the corresponding \(\alpha_j\) is strictly positive, so the adjacent prefix energy is zero. At the first endpoint use the empty prefix; at the last endpoint use the final constraint \(C_1=0\). Subtracting the two boundary energies gives

\[
\sum_{i:A_i=A}p_1\cdot k_i=0.
\tag{5}
\]

The same argument on the second line gives

\[
\sum_{i:B_i=B}p_2\cdot k_i=0.
\tag{6}
\]

Thus every constant-time block on either complete line has zero net photon energy in that line's rest frame. In particular, the final block is controlled by the actual final delta, rather than by an invented last propagator.

Write \(p_1\cdot p_2=m^2\cosh\chi\), with \(\chi>0\). If \(\beta_i=0\), (4) and the independence of the two timelike vectors force \(A_i=B_i=0\). If \(\beta_i>0\), then \(k_i\) is nonzero null and (4) implies

\[
\frac{A_i}{B_i}=e^{\chi}\quad\text{or}\quad e^{-\chi}.
\tag{7}
\]

In particular \(A_i,B_i\) are nonzero and have the same sign.

Suppose some \(A_i\) or \(B_i\) is nonzero, and select a value of maximal absolute magnitude. If it is an \(A\)-block, every incident \(B_i\) has strictly smaller absolute magnitude, hence \(A_i/B_i=e^\chi\). Equation (4) gives

\[
p_1\cdot k_i
=-\frac{m^2 B_i\sinh\chi}{\beta_i}.
\]

All terms in that block have the same nonzero sign, contradicting (5). If the selected value is a \(B\)-block, then \(A_i/B_i=e^{-\chi}\), and

\[
p_2\cdot k_i
=\frac{m^2 B_i e^{-\chi}\sinh\chi}{\beta_i},
\]

contradicting (6). Therefore \(A_i=B_i=0\) for every photon. Equation (4) then gives \(\beta_i=0\), and the successive differences in (3) give \(\alpha_j=\zeta_l=u=v=0\).

This proves that (2) has no nontrivial solution. It applies to arbitrary endpoint permutations and arbitrary \(N\), including \(N=1\). It is not an argument that unsigned propagator normals must be linearly independent.

## Compact uniformity and common recoil

Keep the two momenta in a compact set separated from coincidence, each photon in a compact nonzero annulus, and normalize the coefficient vector by

\[
\sum_i\beta_i+\sum_j\alpha_j+\sum_l\zeta_l+|u|+|v|=1.
\]

The active-support set is compact and the left side of (2) never vanishes there. Its norm has a positive lower bound. The product-wavefront criterion, or integration by parts in positive propagator parameters and signed delta parameters, consequently gives uniform compact-test distribution bounds and every fixed finite number of parameter derivatives.

With a common scale \(k_i=rK_i\), independent original vertex injections \(r s Q_{a,i}\), and \(0\leq s\leq1\), the exact normalized massive functions are the leading functions plus smooth \(O(r)\) recoil terms. At \(s>0\), the endpoint injection energies rectify all internal prefixes and the final total on each line by a triangular change of variables. At \(s=0\), the theorem above supplies the missing cone separation. Compactness gives one bound across the overlap, and sufficiently small \(r\) preserves it.

After the two outgoing massive momenta are tested, the common-scale count is marginal:

\[
d^{4N}k:\ r^{4N},\qquad
\text{photons}:\ r^{-2N},\qquad
\text{electron prefixes and final deltas}:\ r^{-2N}.
\tag{8}
\]

Subtracting a genuinely identical common-face value would therefore gain a recoil power by Taylor's formula. Establishing that identity for the full modified coefficient is a separate algebraic task.

## Why a naive nested prefix rule fails

Suppose an internal gap lies after every photon in the largest scale class. Normalizing its incoming prefix by that largest scale makes the leading prefix equal the leading final total. The limiting factors then appear as

\[
\frac{\delta(C_a)}{C_a+i0}.
\tag{9}
\]

Their normal vectors admit an immediate cancellation: a positive propagator coefficient is canceled by a negative delta coefficient. This is a real failure of that normalized-family construction, even though the original finite-ratio kernel was well defined. It cannot be repaired by declaring the final deltas harmless.

The lost information is the outgoing-side soft denominator. Let \(R\) be an incoming prefix and \(T\) the total transfer on that line, and let \(p'=p+T\) be its actual outgoing momentum. On the final shell,

\[
\begin{aligned}
&(p+R)^2-m^2
-\bigl((p+T)^2-m^2\bigr)\\
&\qquad=-2p'\cdot(T-R)+(T-R)^2.
\end{aligned}
\tag{10}
\]

Thus the exact delta-supported denominator can be represented from either endpoint, with the same \(+i0\) prescription. The choice must be made before taking a hierarchy face. The outgoing momentum in (10) is not frozen to \(p\).

## Largest-endpoint anchor

For each microscopic line choose one endpoint of largest photon scale as an anchor. Represent every gap before it by its incoming prefix, every gap after it by minus its outgoing suffix as in (10), and assign the final mass-shell delta to the anchor scale.

Equivalently, if \(r(P)\) and \(r(P^c)\) are the largest photon scales on the two sides of a gap, normalize that gap by

\[
\min\{r(P),r(P^c)\}.
\tag{11}
\]

An anchor resolves ties without changing the conclusion. Every coefficient in a normalized prefix or suffix is now a product of adjacent scale ratios with nonnegative powers. The normalized functions extend smoothly to the closed ratio cube. In particular, (9) is replaced by a genuine softer outgoing suffix.

There is also a useful degree count. Assign a pre-anchor gap to its left endpoint, a post-anchor gap to its right endpoint, and the final delta to the anchor. This is a bijection between the \(N\) massive factors on a line and its \(N\) photon endpoints. The scale of each factor is at least the scale of its assigned endpoint. Hence its total inverse-scale cost is bounded by the product of the endpoint inverse scales. On the two lines, together with photon factors and momentum measures, this gives marginal or improved degree in every color. It introduces no negative hierarchy-ratio power.

## Scale-class event lemma

At a nested boundary, partition the photons into comparable scale classes separated by zero ratios. For a given class and a given physical line, the anchored construction has one of the following forms.

* If the class is that line's highest microscopic class, it retains the full class-only chain and its final delta. Complementary representations can be converted back to prefixes by a shift of the signed final-delta coefficient.
* If the line has higher microscopic endpoints, the class retains prefixes before the first such endpoint and suffixes after the last. These are incoming and outgoing half-chains based at the collapsed harder transition. Class endpoints inside that harder block carry event parameter zero.
* If there is no microscopic endpoint of the class on that line, there is no microscopic event or final delta for it.

Repeated defining functions simply add nonnegative propagator coefficients. In every nonzero constant-event block, the active boundaries give the energy balance (5) or (6). A full chain uses its final delta at its last boundary; a half-chain uses its empty outer prefix or suffix and its active inner boundary. This is the only property needed in the maximal-absolute-event proof.

Therefore the proof following (7) also covers a class in which one physical line is complete and the other is represented by half-chains. Its event parameters may have either sign, and their origins need not come from the same type of boundary condition. Every photon still joins the two distinct physical axes \(\mathbb Rp_1\) and \(\mathbb Rp_2\).

At the global zero-recoil corner, different classes have disjoint normalized photon variables. A putative relation splits into these class relations, each of which is impossible. Positive within-class scale ratios can be absorbed into an invertible change of photon variables and positive normal multipliers. Compactness on each fixed ordering sector then gives the uniform closed-cube cone bound.

For the fully microscopic exchange graph, both final deltas belong to the globally highest class. In a mixed branch this need not be true: a higher photon may have only asymptotic endpoints on one physical line. Its final delta belongs to its highest **microscopic** class. The complete/half-chain lemma was stated to allow exactly that case.

## Endpoint branch qualification

The class argument extends to actual mixed endpoints at the level of the stated denominator structure, without changing the sign of a photon boundary value.

A Wightman photon has at least one asymptotic endpoint. On its nonzero null shell, that endpoint's individual timelike ray denominator cannot vanish, so its event coefficient is zero. Its photon covector coefficient may have either sign, but stationarity then equates a null vector to the other endpoint's timelike event. Both must vanish. The same argument handles a Coulomb photon with two asymptotic endpoints: on its null singular support both ray factors are nonsingular; away from that support its photon coefficient is zero and the two distinct physical events must coincide at the origin.

Consequently nonzero events have only virtual Feynman edges, whose coefficients retain the nonnegative sign required by the proof. A line with no microscopic endpoint retains an identity transition; it must not be assigned a spurious factor \(\delta(0)\) or a final-shell event.

This qualification concerns the actual microscopic/asymptotic endpoint types. It does not allow arbitrary replacements of virtual Feynman factors by signed shell deltas between two microscopic chains. Nor does it prove that the full modifier expansion has already been reconstructed by the class projection.

## Switching and exact recoil at a nested boundary

Every original microscopic or asymptotic endpoint retains its independent switching injection. For a class with nonzero switching ratio, the retained incoming-prefix and outgoing-suffix energy rows are independent: pre-anchor rows and post-anchor rows occupy disjoint endpoint blocks, while the final total supplies the anchor row when it is present. They are elementary row operations of the original triangular prefix-plus-total map.

Photon covectors have no switching component. Thus these independent energy rows eliminate the massive coefficients in every class where switching survives. At a ratio boundary, higher classes have zero switching ratio and are handled by the event lemma. This yields the same uniform bound with switching retained, rather than after imposing an extra relation between its injections.

The exact outgoing momentum is \(p'=p+T\), where \(T\) contains all actual photon transfers and injections on that line. With the largest scale \(R\) small, \(p'-p=O(R)\) on the normalized compact set. After the anchored normalization, (10) differs from its linear outgoing suffix by a term of size at most \(O(R)\); its required ratio derivatives are bounded because only nonnegative ratio powers occur. The same is true of incoming prefixes and final constraints. The cone bound is therefore stable under sufficiently small exact recoil.

This retains the transported outgoing momentum at every positive scale. Freezing it too early would change the softer face by an \(O(R)\) coefficient without a smaller-scale gain.

## Scope

The theorem establishes an arbitrary-finite-number constrained denominator family for interparticle exchanges, including signed final mass-shell conormals and properly anchored nested boundaries. It applies on compact separated massive supports, compact nonzero normalized photon annuli, and compact independent switching tests. The endpoint qualification states how its event argument fits actual mixed branches.

It does not establish an arbitrary-order forest subtraction, a summable smaller-scale numerator gain, ultraviolet normalization, self-particle photon edges, or a noncompact photon-energy tail estimate. Photon origins require the independent-injection fixed-distribution construction rather than the nonzero-cone argument above. An all-order scattering conclusion still needs those separate ingredients and the actual colored microscopic/modifier reconstruction.

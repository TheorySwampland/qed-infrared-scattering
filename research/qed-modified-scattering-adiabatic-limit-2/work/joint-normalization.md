# Joint normalization by relative extension

The Ward identity does not require changing a previously prescribed electron mass constant. After field-equation reduction, its only charged primitive correction is a constant electron–current vertex. That correction is permitted by the Blanchard–Seneor estimate. The pure-photon central condition can also be strengthened within the photon part of the infrared induction. These are constructive compatibility statements, rather than an inference from the separate existence of two schemes.

A useful ordering closes the remaining unitarity issue: choose a unitary extension before the new mass subtraction. The subtraction coefficients have the required adjoint reality because lower cut terms vanish in the zero-injection limit below the one-electron threshold, and Hölder continuity extends that reality to the mass shell. This avoids asserting that an arbitrary product of mass-normalized distributions preserves the source norm. The resulting joint-induction lemma is a new synthesis of the cited constructions and awaits review; it is not a theorem quoted verbatim from either paper.

## Source and target

The analytical input is [Blanchard–Seneor, 1975](https://www.numdam.org/article/AIHPA_1975__23_2_147_0.pdf), Sections II.2 and II.4. Its reduced-kernel convention, full spinor mass condition, and independent switching variables are recorded in [normalization-scheme.md](normalization-scheme.md). The pinned [weak-adiabatic source](../input/arxiv-1801.10147v2/source/weak_adiabatic.tex), labels `thm:product_F`, `thm:split`, `norm:one`, and `eq:proof_ward`, supplies the massive-gap argument, zero-momentum subtraction, and field-equation/Ward framework. [Dütsch–Fredenhagen, Appendix B](https://arxiv.org/abs/hep-th/9807078v2), especially (B.18)–(B.25), supplies the relative local anomaly construction.

Write \(s\) for the number of external photon fields removed from interaction vertices. In the charged sector exactly one \(\bar\psi\) and one \(\psi\) field are removed. For a two-endpoint reduced kernel the charged target is

\[
t_{p,s}(\epsilon Q)=O_{\mathcal D'}(\epsilon^{1-s-\kappa}),\qquad s\geq1,
\tag{1}
\]

uniformly on the compact base-momentum sets specified by the source. For \(s=0\), the target includes the source's full matrix mass condition and its stronger off-shell remainder estimate

\[
|\langle t_{p,0},\phi\rangle|
\leq C_\theta |p^2-m^2|^\theta\left|\int\phi\right|
+C P_{1-\kappa,M}(\phi).
\tag{2}
\]

Here \(P_{\delta,M}\) is the weighted test seminorm in equation (1) of the companion note. The exponents may be chosen sufficiently close to one at each fixed perturbative order. This is not an on-shell derivative normalization.

For pure-photon connected kernels use the integer index

\[
D_*(s)=\max\{5-s,\;3-s/2\},\qquad s\in2\mathbb N_0.
\tag{3}
\]

The proposed bound is \(O_{\mathcal D'}(\epsilon^{D_*(s)-\kappa})\), with the corresponding Blanchard–Seneor weighted norm. Odd \(s\) vanishes by charge conjugation. In particular, the vacuum, two-photon and four-photon indices are \(5,3,1\), respectively. These are the stronger pure-photon conditions required by the scattering source. No full central normalization is imposed on the charged sector.

The distinction between connected and full kernels matters. The original photon index \(3-s/2\) need not survive arbitrary disconnected products with many external photons. The induction below uses it on connected photon components. The low-\(s\) central conditions and the charged bounds do survive restoration of disconnected components, as explained below.

## Photon induction closes independently

A Wick term in a pure-photon cut with a massive cross contraction vanishes near joint zero momentum by the spectral gap. This part is unaffected by a change to charged finite normalizations. If all cross contractions are massless, both factors are again pure-photon kernels. Thus the photon infrared induction does not require a zero-momentum normalization of charged kernels.

Suppose two connected photon blocks with \(s'\) and \(s''\) external photons are joined by \(r\geq1\) cut photons. Then

\[
s'+s''=s+2r,
\]

and the phase-space factor contributes \(2r-4\) to the simultaneous infrared degree. The two inequalities

\[
\begin{aligned}
D_*(s')+D_*(s'')+2r-4
&\geq6-s\geq5-s,\\
D_*(s')+D_*(s'')+2r-4
&\geq2-s/2+r\geq3-s/2
\end{aligned}
\tag{4}
\]

show closure for the combined index (3). At fixed order, the small losses in the two lower factors are chosen with sum below the permitted loss in the new factor. This is precisely the index inequality used in the source's photon tensor-product argument, with its original index replaced by (3).

For \(s=0,2,4\), the needed subtraction degree is

\[
D_*(s)-1=4-s=\omega_s,
\tag{5}
\]

which is exactly the permitted ultraviolet local degree. The source's cutting/subtraction procedure can therefore remove the Taylor polynomial through degree \(\omega_s\). This is also the degree allowed by `thm:split` in the pinned weak-adiabatic source. For even \(s\geq6\), there is no new local ambiguity and the original photon estimate is retained. The photon induction hence has a concrete strengthening; one need not start from the fully central charged scheme.

For a disconnected product with \(c\) components and total \(s\leq4\), every component has the low-\(s\) central degree. Removing only one overall momentum delta leaves \(c-1\) component deltas. Its degree is at least

\[
\sum_{a=1}^c(5-s_a)-4(c-1)=4+c-s\geq5-s.
\tag{6}
\]

This proves the required low-\(s\) full-kernel condition. A disconnected pure-photon component attached to the bookkeeping of a charged kernel with \(s_a\geq2\) contributes at least \(3-s_a/2-4\). Relative to the charged target's change by \(-s_a\), the excess is \(s_a/2-1\geq0\). A vacuum component instead contributes at least \(5-4=1\). Consequently restoration of disconnected components preserves the charged target (1)–(2), with a sufficiently small combined exponent loss.

## Counterterm classification

After dropping unit arguments and using the field equation for basic-field arguments, the primitive sub-polynomials are

\[
\mathcal L,\qquad J^\mu,\qquad
F=\gamma^\mu A_\mu\psi,\qquad
\bar F=\bar\psi\gamma^\mu A_\mu.
\]

Their engineering deficits \(4-\dim B\) are \(0,1,3/2,3/2\), respectively. Charge selection requires equal numbers \(r\) of \(F\) and \(\bar F\). With \(h\) further \(J\) arguments, the numerical product has local degree

\[
\omega=4-h-3r.
\tag{7}
\]

Thus the only charged primitive ambiguity is the two-fermion self slot \(r=1,h=0\), of degree one, and the vertex slot \(r=1,h=1\), of degree zero. More charged endpoints have negative local degree. The pure-photon local slots are the vacuum, two-current and four-current products; odd-current products vanish by charge conjugation.

The full-matrix self subtraction uses a Lorentz-covariant polynomial \(a+b\slashed p\) at zero switching injection. It fixes the two invariant coefficients at the electron mass shell. A scalar mass change is a homogeneous solution of the Ward identity, since on the total diagonal

\[
[-\delta(y-x_F)+\delta(y-x_{\bar F})]\Delta=0.
\tag{8}
\]

The kinetic coefficient has a nonzero Ward variation and is paired with the constant current vertex. Its finite value is allowed by (1), since a degree-zero polynomial is bounded in the class of degree \(-\kappa\) at \(s=1\).

## Relative Ward extension

Consider the Ward identity with one distinguished current and with primitive arguments containing \(h\) other currents and \(r\) charged endpoint pairs. Its anomaly is local and has degree at most

\[
4-h-3r.
\tag{9}
\]

The integrated/global Ward identity says that the polynomial anomaly vanishes when the distinguished current momentum is zero. This is the factorization input in Dütsch–Fredenhagen (B.18)–(B.23).

If \(r\geq2\), the degree is negative and there is no anomaly. If \(r=1\), only \(h=0\) can survive: for \(h=1\), the polynomial has degree zero and its zero-current-momentum value already forces it to vanish. The surviving anomaly has degree one and is corrected by a degree-zero counterterm in

\[
T(J,F,\bar F,\mathcal L,\ldots,\mathcal L).
\tag{10}
\]

Lorentz covariance and parity make this correction proportional to \(\gamma^\mu\Delta\). It preserves (1). The correction changes neither the no-current self slot nor a pure-photon slot. The right-hand side of a Ward identity with \(n\) total arguments uses a product with \(n-1\) arguments, so this is triangular in the Epstein–Glaser induction: a mass choice at one step determines a compatible vertex correction at the subsequent current-inserted step.

If \(r=0\), charge conjugation and degree counting leave only total current counts \(s=2,4\). Their anomaly is a polynomial of degree at most \(5-s\). The central condition gives the divergence infrared index \(6-s\). A polynomial of degree at most \(5-s\) cannot have that index unless it vanishes. Hence no pure-photon counterterm is needed for the Ward repair. This is the same local-polynomial-versus-infrared-index argument used in `eq:proof_ward`, applied only to the pure-photon sector.

If the initial extension already obeys unitarity and discrete symmetries, the unique charged correction can be chosen to obey them as well. The Ward map on the surviving slot is injective: \(c\gamma^\mu\mapsto c\slashed q\). Its coefficient inherits the relevant reality and discrete symmetry conditions from the anomaly. Equivalently, one averages this local correction under the linear involutions at the fixed induction step. Such averaging remains entirely within (10).

This proves a relative Ward statement: given the analytical bounds and the other compatible axioms at the new step, A.10 can be restored without losing those bounds or changing the prescribed mass constants. It is stronger than a constant-coupling Ward identity; the argument retains every independent switching injection.

## Field-equation reconstruction

Basic-field arguments are fixed from lower products, rather than assigned an additional independent finite normalization. In Fourier space the field-equation formula is a free propagator times a lower kernel. The injection \(Q\) at the deleted basic-field vertex is kept as an independent variable, and is merged into the injection of the vertex differentiated by the formula. This is an invertible linear change of the complete list of injections. The two factors are therefore paired as a tensor product on joint tests; no undefined product of singular distributions in one variable is used.

For a basic massive \(\psi\) or \(\bar\psi\), deleting its slot lowers the number of removed photons by one. The remaining charged endpoint migrates to the differentiated vertex; it can either coincide with the other endpoint or remain distinct. The lower charged kernel has \(s-1\) removed photons, so its degree is \(1-(s-1)-\kappa=2-s-\kappa\). Its free near-shell propagator costs one power, giving \([1-(s-1)-\kappa]-1=1-s-\kappa\), exactly (1). When \(s=1\) and the lower endpoints remain distinct, the lower kernel has zero removed photons and this uses the mass-normalized self bound (2). If they coincide and the lower photon count is zero, the resulting one-vector numerical slot vanishes by charge conjugation.

For a basic \(A\) argument, both charged removals occurred at that vertex. The remaining kernel is pure photon with \(s+1\) external photons, and the massless propagator costs two powers. For low \(s\), its degree is

\[
(4-s)-2=2-s,
\tag{11}
\]

which exceeds the target \(1-s\). For odd \(s\geq5\), use the high-photon branch of (3):

\[
3-(s+1)/2-2=(1-s)/2\geq1-s.
\tag{12}
\]

A unit argument contributes a four-dimensional momentum delta and leaves a pure-photon kernel with \(s-1\) external photons. For low \(s\) its degree is again \(2-s\); for odd \(s\geq3\), the high-photon branch gives

\[
3-(s-1)/2-4=-(s+1)/2\geq1-s.
\tag{13}
\]

The remaining parity cases vanish. These reconstruction estimates preserve the proposed infrared classes. They also show why imposing A.9 does not consume a new primitive self mass constant.

## Local kinetic jet with switching

There is a useful additional consequence for matching hard subgraphs. A translation-invariant degree-one self counterterm with all endpoint and internal injections retained has the initial form

\[
P=a\mathbf1+\sum_j c_j\slashed k_j,
\qquad \sum_jk_j=0.
\tag{14}
\]

Permutation symmetry makes the coefficients at the neutral \(\mathcal L\) slots equal. Charge conjugation exchanges the two charged endpoints and sends the transposed gamma matrix to its negative. Parity removes pseudoscalar and axial alternatives. Consequently

\[
P=a\mathbf1+\frac b2(\slashed k_F-\slashed k_{\bar F})
\quad\pmod{\sum_jk_j=0}.
\tag{15}
\]

With all momenta incoming, the second term is the average physical electron momentum. There is no independent total-injection derivative term. In position space, for a real local switching monomial \(h\), this is the Hermitian kinetic density

\[
\frac{i b h}{2}\bar\psi\overleftrightarrow{\slashed\partial}\psi
=b h\bar\psi i\slashed\partial\psi
+\frac{ib}{2}(\partial_\mu h)J^\mu
\tag{16}
\]

after integration by parts. Thus the derivative-switching coefficient is tied to the kinetic coefficient. Ward then ties that coefficient to the current vertex. At the one-loop local self order \(h=g^2\); the corresponding interaction vertex carries \(g^3\). Overall factors in numerical \(T\)-coefficients must follow the pinned convention.

Charge conjugation is essential here. Ward and Hermiticity alone allow an independent real coefficient of \((\partial_\mu h)J^\mu\); it is C-odd for a neutral real switching function and is forbidden by A.8. The full matrix condition (2) fixes both invariant coefficients at zero injection: no nonzero local difference \(a+b\slashed p\) preserves it on the entire mass shell. The residual \(b(\slashed p-m)\) freedom belongs only to projected mass normalization. This classification is useful for matching the local hard-subgraph jet, rather than asserting a new free parameter within the stronger scheme. It does not compute the nonlocal finite threshold remainder.

## Unitarity before mass subtraction

An initially tempting ordering is to normalize the mass first and average with the anti-time-ordered adjoint afterwards. That requires a uniform near-shell estimate for the entire lower ordered-partition sum. It is unnecessary. Choose a unitary extension at the new order first, and normalize its mass using counterterms with the required adjoint reality.

Here is the reason this ordering works. With lower products already fixed, every extension of a charged primitive self kernel differs from the Blanchard–Seneor extension by a local polynomial of degree at most one. Hence it has the same unnormalized multivariate remainder estimate and the same existence and Hölder regularity of its zero-injection limit \(\Sigma(p)\). At a vertex, a difference is a constant and is already allowed by (1). No assumption that the arbitrary self extension is mass zero is made at this stage.

For the unitarity relation, write its lower-product part as the finite sum over ordered partitions. Expand each term by Wick contraction, and decompose the numerical factors into connected components. Fix \(p^0>0\), \(0<p^2<m^2\).

If the two external charged endpoints belong to different factors, an ordered cut between them carries net charge one and momentum \(p+O(q)\). Its positive-energy spectrum has invariant mass at least \(m\). The term therefore vanishes in a neighborhood of \(q=0\), for this fixed strictly subthreshold \(p\).

If both endpoints belong to one factor, a massive cross contraction between the remaining factors is likewise excluded near zero injection. The remaining connected cut graph has one charged factor and \(c-1\) pure-photon factors. Let \(E\) be its number of cross photons, and \(r_a\) the number of photons removed at factor \(a\), with \(a=0\) the charged factor. Then

\[
\sum_{a=0}^{c-1}r_a=2E.
\tag{17}
\]

If \(c\geq2\), connectedness gives \(r_0\geq1\). Therefore the charged factor uses (1), not an unproved positive-power estimate for an unnormalized self kernel. The pure factors satisfy \(D_*(r_a)\geq5-r_a\). The massless phase-space convolution has degree \(2E-4(c-1)\). The combined lower bound is consequently

\[
\begin{aligned}
(1-r_0)+\sum_{a=1}^{c-1}(5-r_a)
+2E-4(c-1)
&=c>0.
\end{aligned}
\tag{18}
\]

Small fixed-order exponent losses can be absorbed below this positive margin. This estimate is an application of the massless product estimate term by term in the Wick expansion: its affine degree families are \(1-r\) for the charged factor with at least one cross photon and \(5-r\) for each pure factor. The proof of the pinned source's theorem labelled thm:product_F applies to these massless contraction terms with \(p\) held as an external parameter. It never calls on the missing \(r_0=0\) estimate, because that case is disconnected. Positive-energy cut support confines all cross-photon momenta to \(O(|q|)\), including photons crossing more than one ordered cut. The incidence constraints have rank \(4(c-1)\); all cumulative injections are retained as independent variables before the constrained integrations.

A disconnected vacuum component has degree at least \(5\) and contributes a component delta of degree \(-4\), so it also gives a positive margin. Products containing such a component vanish in the zero-injection limit even if their charged component has a nonzero constant limit. Thus every lower-product contribution in the self unitarity relation has zero limit below threshold.

It follows that \(\Sigma(p)\) has the adjoint reality required for a local self counterterm. Numerical \(T\)-coefficients can carry an order-dependent factor of \(i\); the precise statement is invariance under the fixed-order local unitarity involution, not that every unrescaled numerical coefficient is real. In the usual physical self-energy convention its two scalar invariant coefficients are real below threshold. Their Hölder extension to \(p^2=m^2\), supplied by the source's mass argument, has the same reality.

The two on-shell values can therefore be subtracted by an allowed Hermitian local action counterterm. The resulting full-matrix-zero condition and weighted remainder are exactly (2). This new local subtraction preserves unitarity at the fixed induction step. It preserves covariance and discrete symmetries by using the invariant scalar and kinetic polynomials, and the later Ward repair adjusts only the permitted vertex slot.

The pure-photon central extension can also be chosen unitary before this subtraction. Its infrared class is closed under the lower-product operation in the restricted pure-photon family, by the massive-gap argument and the pinned product theorem; the standard averaging argument from the pinned source consequently applies in that sector without fixing charged zero-momentum constants. The field-equation slots are reconstructed from the unitary lower products and the free propagators, as in N.FE. Thus no new mass condition is hidden in the initial choice of a unitary extension.

## Joint-induction lemma

Use the primary Blanchard–Seneor cut and splitting estimates in their weighted-seminorm form. At every fixed order assume the lower interaction sub-polynomial products obey A.1–A.10, the connected pure-photon bound (3), and the charged bounds (1)–(2). Then the extension step can be performed in this order:

* Extend connected pure-photon products with (3) and the subtractions allowed by (5). Choose their extension unitary and covariant.
* Extend charged primitive products compatibly with the ordinary causal, covariance, scaling, permutation, discrete-symmetry and unitarity requirements. The difference from the analytical extension is a degree-one self polynomial or a constant vertex polynomial, so the unnormalized charged estimates persist.
* Use the below-threshold cut argument (17)–(18) and Hölder continuity to subtract the two on-shell invariant self coefficients within the unitary local class. This gives (2).
* Define the basic-field and unit slots by the field equation and initial-value rule. The independent-variable estimates (11)–(13) and the massive reconstruction argument preserve the infrared bounds.
* Repair the Ward identity using only the degree-zero charged vertex (10). The relative Ward lemma preserves the mass condition, pure-photon central normalization and the already imposed symmetries and unitarity.
* Restore disconnected components and use Wick expansion. The degree checks (6) and the charged component estimates preserve the required full-kernel bounds.

The first-order products are the normal-ordered free ones, so the induction starts. At each fixed order there are finitely many contraction patterns, allowing all small exponent losses to be chosen consistently. This constructs one compatible family on the interaction sub-polynomial algebra with A.1–A.10, the desired pure-photon/vacuum central conditions, and the full-matrix multivariate mass condition. The construction uses no full central charged normalization.

This conclusion depends on the standard distributional cut/product and covariant causal-extension results explicitly cited above; equation (18) is the additional compatibility calculation needed for the on-shell mass choice. It is a new joint-induction argument, not a claim that the source's full central scheme already has this mass normalization. The extension to the larger polynomial algebra in the proposition is the ordinary compatible extension after the interaction sub-polynomial values are fixed. It adds no new infrared constraint used here, and does not change these fixed numerical values.

The lemma addresses the common scheme needed by the analytic estimates. It does not identify finite switched self terms with the Dollard/Weyl factors, prove a threshold matching theorem, or imply a modified scattering limit from weak Green-function convergence.

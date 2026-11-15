# Neutral two-point kernel near a fixed null momentum

For the first massless neutral threshold, consisting of two local Euler–Heisenberg \(F^4\) vertices joined by three photon lines, the nonlocal two-point kernel obeys
\[
K_{\mu\nu}^{\rm nonlocal}(p;\epsilon Q)
=O_{\mathcal D'}\!\left(\epsilon^4(1+|\log\epsilon|)\right).
\tag{1}
\]
This is componentwise, for positive null \(p\) in a compact set away from the origin and independently tested compact \(Q_i\). Physical transverse external polarizations are not assumed. The three-photon phase-space integral controls the soft longitudinal-fraction boundaries as well as the interior collinear region. The independent final null-shell delta costs one power, so this particular nonlocal contribution vanishes as a scattering form.

The local degree-four two-point jet has a weaker pointwise bound. After its relative injections are integrated against identical switching factors, however, the two external null shells improve it to \(O(\epsilon^2)\), again componentwise. Its scattering form is then \(O(\epsilon)\). This local-jet statement is not an independently tested estimate before relative-injection integration.

These are new constructive lemmas awaiting review. The general all-order collinear extension still requires the sector estimate specified below. A joint isotropic distributional index alone is not used to infer a null-shell trace.

## Collinear coordinate and finite switching

Use \(k^\pm=(k^0\pm k^3)/\sqrt2\), so \(k^2=2k^+k^--|k_\perp|^2\), and choose \(p=(p^+,0,0_\perp)\), \(p^+>0\). Set
\[
\lambda=\sqrt\epsilon,\qquad
B_\lambda=\operatorname{diag}(\lambda^{-1},\lambda,1,1),
\qquad k=\lambda B_\lambda\widehat k.
\tag{2}
\]
Thus \(k^+=O(1)\), \(k^-=O(\epsilon)\), \(k_\perp=O(\sqrt\epsilon)\). The boost preserves the positive light cone and has determinant one.

At every neutral current port retain the exact argument
\[
\ell=\sigma k-\epsilon Q
=\lambda B_\lambda
\left[\sigma\widehat k-(\lambda^2Q^+,Q^-,\lambda Q_\perp)\right].
\tag{3}
\]
The normalized shift and all its \(Q\) derivatives are bounded on every fixed compact \(Q\) set. The \(Q\) variables are never changed or rescaled as test variables. This avoids the divergent seminorms obtained by applying an arbitrary isotropic distribution estimate after a large boost.

The vertices used first are actual Lorentz-covariant local polynomials. Smooth coefficient functions of scalar invariants can be added on a bounded normalized region. A spatially filtered, noncovariant hard block cannot silently be substituted for such a vertex.

## Component weight of a field-strength vertex

For a covariant homogeneous local vertex \(V_{\mu_1\ldots\mu_h}\) of momentum degree \(h\), define the weights of lower photon indices by
\[
w(+)=2,\qquad w(-)=0,\qquad w(\perp)=1.
\tag{4}
\]
Homogeneity and covariance give
\[
V_{\mu_1\ldots\mu_h}(\lambda B_\lambda\widehat\ell)
=\lambda^{\sum_iw(\mu_i)}
V_{\mu_1\ldots\mu_h}(\widehat\ell).
\tag{5}
\]
Each lower \(+\), \(-\), or transverse index receives respectively \(\lambda^2\), \(1\), or \(\lambda\) from the degree-\(h\) dilation and inverse boost. Degree \(h+d\) gives an additional \(\lambda^d\).

Every nonzero internal \(g^{\alpha\beta}\) pairs weights satisfying \(w(\alpha)+w(\beta)=2\). This supplies \(\lambda^2\), canceling the \(\lambda^{-2}\) of its massless propagator or positive-frequency cut propagator. No physical-polarization replacement is made. Equation (3) retains the difference between actual photon and current-port momenta.

Two degree-four vertices joined by three photon lines have two independent loops. Their measures supply \(\lambda^8\), giving
\[
K_{\mu\nu}=\lambda^{8+w(\mu)+w(\nu)}\widehat K_{\mu\nu}.
\tag{6}
\]
The worst component is \(--\), with weight \(\epsilon^4\). The other sufficient bounds are \(\epsilon^{9/2}\) for \(-\perp\), \(\epsilon^5\) for \(+-\) and \(\perp\perp\), \(\epsilon^{11/2}\) for \(+\perp\), and \(\epsilon^6\) for \(++\). The particular switching parametrization can improve these bounds.

This counting alone only controls a bounded normalized integration region. The next calculation verifies endpoint uniformity for the first bridge.

## Three-photon cut and its fraction boundary

Let \(P=p+\epsilon A\) be the total bridge momentum, where \(A\) is a linear combination of independent injections. Its cut integrates a polynomial numerator against
\[
d\Phi_3(P)
=(2\pi)^4\delta^4(P-k_1-k_2-k_3)
\prod_{a=1}^3
\frac{d^4k_a}{(2\pi)^3}\theta(k_a^0)\delta(k_a^2).
\tag{7}
\]
Under (2), this measure scales as \(\lambda^2\). The normalized total is
\[
\widehat P=(p^++\lambda^2A^+,A^-,\lambda A_\perp).
\tag{8}
\]
It stays compact. On the cut, positivity bounds every normalized photon energy by \(\widehat P^0\). The complete normalized phase space, including zero longitudinal fractions, therefore lies in a fixed compact region.

A local \(F^4\) numerator has no inverse longitudinal fraction. For future timelike \(P\),
\[
\Phi_3(P)=\frac{P^2}{256\pi^3}.
\tag{9}
\]
Indeed, two-body factorization gives
\[
\Phi_3(P)
=\int_0^{P^2}\frac{ds}{2\pi}
\frac{1-s/P^2}{8\pi}\frac1{8\pi}.
\]
Both endpoints are integrable. Polynomial tensor moments are finite sums of tensors of the form
\[
c_j(P^2)^{j+1}
\operatorname{sym}\!\left(g^{\otimes j}P^{\otimes(N-2j)}\right),
\qquad 0\leq j\leq\lfloor N/2\rfloor,
\tag{10}
\]
with the index placements appropriate to the specified moment. The coefficients are finite rest-frame phase-space integrals. Lorentz covariance and degree \(N+2\) fix this form; no inverse \(P^2\) occurs.

Polynomial source-injection factors simply multiply these moments. The full phase volume, (5) and (7) give
\[
D_{\mu\nu}^{(3{\rm ph})}(p;\epsilon Q)
=O_{\mathcal D'}\!\left(\epsilon^{4+[w(\mu)+w(\nu)]/2}\right).
\tag{11}
\]
Thus a photon with longitudinal fraction approaching zero generates no extra inverse-\(\epsilon\) loss. In original coordinates this boundary passes from a collinear photon to an isotropically soft photon. This is an actual endpoint argument for this bridge, not an assumption about all soft-collinear overlaps.

## Nonlocal Feynman term and final shell

The two local vertices have one separation variable. Their three parallel propagators give a tensor convolution with polynomial numerator; its only nonlocal threshold is the three-photon cut. Numerator factors canceling a line contribute local or analytic terms in this bridge model.

Subtracted reconstruction therefore gives polynomial tensor coefficients times
\[
\log(-P^2-i0),
\tag{12}
\]
plus local polynomial terms allocated to analytic matching. The coefficients are fixed by the tensor cut moments. Relative switching injections introduce no second independent threshold variable in this local two-vertex model.

Since \(P^2=\epsilon(2p\cdot A+\epsilon A^2)\), the logarithm is
\[
\log\epsilon+\log(-2p\cdot A-\epsilon A^2-i0).
\tag{13}
\]
On the specified compact supports, \(A^0\mapsto2p\cdot A+\epsilon A^2\) has derivative bounded away from zero. The logarithmic boundary value is a uniformly bounded distribution after this coordinate change. The polynomial coefficients and their finite \(Q\) derivatives have the powers in (11). This proves (1), with one threshold logarithm, while keeping the original \(Q\) tests fixed.

The final total injection \(B\) is independent of the relative injections of the full block. Eliminating one external photon momentum leaves
\[
\delta((p+\epsilon B)^2)
=\epsilon^{-1}\delta(2p\cdot B+\epsilon B^2).
\tag{14}
\]
The reduced numerical kernel does not depend on this omitted total variable. Its product with (14) is a tensor product in independent variables, tested with a smooth external packet. Thus the nonlocal bridge is \(O(\epsilon^3(1+|\log\epsilon|))\) as a compact-packet form. The corner where the base photon itself is soft is separate.

Analytic matching terms are not covered by (1). In particular, a degree-four two-point polynomial can be \(O(\epsilon)\) before relative-injection integration.

## Local degree-four jet on two null shells

Let \(P_{4,\mu\nu}\) be a parity-even Lorentz-covariant homogeneous degree-four local two-current polynomial, with no extra fixed vector. Its port momenta are \(\pm p+O(\epsilon Q)\), its residual source momenta are \(\epsilon Q\), and \(p^2=0\). At zero injection its rank-two tensor contains \(p^2\), so it vanishes.

At first order in \(\epsilon\), the only potentially nonzero structure is
\[
\epsilon\,p_\mu p_\nu\sum_{i=1}^n c_i(p\cdot Q_i).
\tag{15}
\]
Four momentum powers and two free indices leave one scalar contraction. With just one \(Q_i\), every other structure contains \(p^2\). An epsilon tensor has repeated \(p\)'s or a factor \(p^2\). This argument does not impose a transverse external polarization.

Integrate the relative injections against identical Fourier switching factors \(F(Q_i)\), keeping \(B=\sum_iQ_i\). Permuting integration variables gives
\[
\int\prod_i dQ_i\,
\delta\!\left(B-\sum_iQ_i\right)Q_j\prod_iF(Q_i)
=\frac{B}{n}F^{*n}(B),
\tag{16}
\]
with consistent Fourier measures understood. Positivity or evenness of \(F\) is unnecessary. The constants \(c_i\) can distinguish current and source slots; their conditional first moments are still equal.

On the two actual external shells, \(p'=p+\epsilon B\) and \(p^2=p'^2=0\), hence
\[
p\cdot B=-\frac{\epsilon}{2}B^2.
\tag{17}
\]
Equations (15)–(17) make the first-order polynomial term \(O(\epsilon^2)\); the remaining terms already have that order. The final-shell cost in (14) leaves an \(O(\epsilon)\) form.

All dependence on the local block's individual switching injections must here be in the polynomial and identical switching factors. External packets and other factors may depend on \(B\). A singular or label-dependent attachment involving the separate \(Q_i\)'s invalidates (16). Thus this is not an independent-test \(O(\epsilon^2)\) estimate before relative integration.

An analytic covariant remainder beginning at even degree six has worst-component \(O(\epsilon^2)\) directly from the boost weights, on bounded normalized arguments. Finite smooth remainder seminorms suffice. An arbitrary distributional remainder with isotropic index six does not automatically share this property.

## General degree and remaining induction criterion

For a photon effective graph with local covariant vertices of valence \(h_v\), momentum degree \(d_v\), \(L\) independent loops and two external indices, the exact component count is
\[
\lambda^{\,4L+\sum_v(d_v-h_v)+w(\mu)+w(\nu)}.
\tag{18}
\]
For Ward-complete neutral derivative vertices, \(d_v\geq h_v\) at even valence at least four; a normalized quadratic insertion has \(d_v\geq4\). The worst-component superficial degree is therefore at least \(\epsilon^{2L+n_2}\), where \(n_2\) counts quadratic insertions.

A nonlocal massless two-point threshold made only of nonlinear even-valence vertices first requires two vertices and a three-photon bridge, hence two loops. One-vertex tadpoles belong to analytic matching and do not contradict that threshold count.

Equation (18) is a candidate induction degree, not yet a uniform distributional estimate. The needed general statement is:

* After analytic jets and their fixed forests are allocated covariantly, resolve parameter or momentum sectors while retaining every independent \(Q_i\).
* After extracting (18), each normalized collinear sector must have a bounded propagator/constrained-integration distribution in a common finite \(Q\)-test seminorm, allowing logarithms.
* At a zero longitudinal fraction, match ordinary soft scaling with the full port arguments \(\ell_i=\sigma_i k_i-\epsilon Q_i\). Keep Ward soft-port factors before contraction. Include source-only subgraphs, which become opposite-direction collinear configurations after (2).
* Preserve these estimates under causal reconstruction and the independent final-shell product, rather than proving only a cut or a zero-switching coefficient.

The first bridge satisfies these requirements through explicit finite tensor moments and the single logarithm (12). General graphs can contain extra internal propagators, overlapping cuts and singular lower neutral kernels. Their normalized distributions need a sector estimate beyond the isotropic neutral induction and superficial count (18).

The completed reusable output is the componentwise first-bridge bound, its fraction-boundary and final-shell control, and the separate local degree-four trace cancellation. These are concrete base cases for the remaining collinear induction without assuming physical photon polarizations.

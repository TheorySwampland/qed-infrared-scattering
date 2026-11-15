# Soft convergence and the missing forest estimate

The scalar convergence clause remains unresolved. The separate [profile-sign obstruction](obstruction.md) concerns the literal proposition's covariance clause; this constructive work remains relevant to a sign-corrected formulation. The useful reduction is to establish positive infrared degree for every soft region of the **already modified** Epstein–Glaser coefficient, including nested regions and regions where switching momenta and photon momenta are comparable. Abelian exponentiation supplies part of the cancellation algebra. It does not supply the required uniform estimates.

This note records elementary derivations and a proposed sufficient estimate. The derivations are not a proof of the conjecture. The distinction matters because the proposition fixes one renormalization scheme before choosing the profile, switching function, order, or test vectors.

## Source anchor

All source line numbers below refer to the pinned local [Duch source](../input/arxiv-1906.00940v3/source/ir_problem.tex).

* Lines 1090–1114 define the asymptotic ray currents and their Fourier denominators.
* Lines 1421–1439 define the Dollard factors and explain the terminating Magnus expansion. Their quadratic phase differs from the naive time-ordered exponential by normal ordering of the massive charge densities, which removes the self-energy term.
* Lines 1491–1493 define the exact finite-cutoff modified product.
* Lines 1529–1532 define its symmetric momentum-space coefficient distributions.
* Lines 1816–1824 discuss infrared factorization and explicitly distinguish the source's adiabatic regulator from photon-mass and photon-energy regulators used in the classical factorization arguments.
* Lines 1871–1906 give the proposed vacuum, mass, and vertex normalization conditions and their relation to Ward identities. They do not state an all-order theorem for the modified scattering forms.
* Lines 1963–1995 localize the adiabatic problem to an arbitrarily small neighborhood of zero switching momentum.

The [weak adiabatic-limit paper](../input/arxiv-1801.10147v2/source/weak_adiabatic.tex), especially its main theorem beginning at line 1821 and central normalization discussion beginning at line 1940, provides distributional infrared estimates for vacuum correlation functions. The required new input is control after restricting external massive legs to their mass shells and subtracting the specified asymptotic currents.

## Exact eikonal identity

Let $z_1,\ldots,z_s$ have positive real parts. Then

\[
\sum_{\sigma\in S_s}
\prod_{j=1}^{s}
\frac{1}{z_{\sigma(1)}+\cdots+z_{\sigma(j)}}
=\prod_{i=1}^{s}\frac{1}{z_i}.
\]

For a direct proof, group permutations by their final element $i$. The final denominator is always $Z=\sum_i z_i$, and induction gives

\[
\frac1Z\sum_i\prod_{j\ne i}\frac1{z_j}
=\frac1Z\frac{\sum_i z_i}{\prod_i z_i}
=\prod_i\frac1{z_i}.
\]

Taking $z_i=\delta-i v\cdot r_i$, with $r_i$ a photon momentum plus its switching-momentum injection, shows that the leading denominators on a fixed oriented massive ray factorize after summing attachment orders. The prescription on a denominator involving $j$ momenta is the compatible $j\delta$ prescription before the boundary limit. This identity must not be applied to arbitrary independently assigned $i0$ prescriptions or to a mixture of incoming and outgoing rays as though they were one oriented ray.

A version that does not use translation invariance makes the switching dependence particularly transparent. For integrable scalar functions $f_1,\ldots,f_s$ on the positive half-line,

\[
\sum_{\sigma\in S_s}
\int_{0<t_{\sigma(1)}<\cdots<t_{\sigma(s)}}
\prod_{i=1}^{s}f_i(t_i)\,dt_1\cdots dt_s
=\prod_{i=1}^{s}\int_0^\infty f_i(t)\,dt.
\]

The ordered simplices partition the positive orthant up to a set of measure zero. Arbitrary ray-dependent switching factors may be included in the $f_i$. Thus an adiabatic switching function does not by itself destroy the elementary attachment-order identity.

For a free photon field coupled linearly to a fixed commuting current, nested commutators beyond the first vanish. Consequently its ordered exponential is exactly an exponential of a linear term and a quadratic term. This is the algebraic reason that no independent cubic or higher connected photon cumulant has to be added to an Abelian eikonal modifier. It is also the structure already present in the source's Dollard factor. The normal-ordering prescription for the quadratic massive-density term remains essential; the displayed identities alone do not establish its matching to microscopic self-energy insertions.

The unresolved step is to justify replacing microscopic massive propagator chains by these ray denominators uniformly in **each** singular region and to show that all resulting remainders are integrable after the full graph sum and allowed local renormalization.

## Why one simultaneous soft estimate is insufficient

After angular and other regular integrations, two logarithmically soft variables have the model measure $dr_1\,dr_2/(r_1r_2)$. Consider the remainder

\[
F(r_1,r_2)=r_1+r_2,\qquad 0<r_1,r_2<1.
\]

It gains one power under simultaneous scaling: $F(\lambda r_1,\lambda r_2)=\lambda F(r_1,r_2)$. Nevertheless,

\[
\int_\epsilon^1\int_\epsilon^1
\frac{r_1+r_2}{r_1r_2}\,dr_1dr_2
=2(1-\epsilon)\log(1/\epsilon),
\]

which diverges. The surviving divergences come from one soft variable at fixed nonzero value of the other. This is a counterexample to a proof strategy, not a counterexample to QED or to the conjecture.

For independent soft variables a complete finite-difference subtraction fixes this model problem. If $H\in C^s([0,1]^s)$, set

\[
\Delta H(r)=\prod_{i=1}^{s}(1-P_i)H(r),
\qquad
(P_iH)(r)=H(r_1,\ldots,0,\ldots,r_s).
\]

The fundamental theorem of calculus gives

\[
\Delta H(r)=
\int_0^{r_1}\cdots\int_0^{r_s}
(\partial_1\cdots\partial_sH)(u)\,du_1\cdots du_s,
\]

and hence

\[
|\Delta H(r)|\leq
\|\partial_1\cdots\partial_sH\|_\infty\prod_i r_i.
\]

This is integrable against the logarithmic measure. The point of an infrared forest operation would be to reproduce the corresponding subtraction for every compatible singular subgraph, with the combinatorics supplied by the actual Dollard product. In QED the projectors are graph-dependent, on-shell denominators are distributions, and overlapping subgraphs need not have commuting subtraction operations. The elementary formula cannot simply be asserted for them.

## A sufficient estimate in ordered scale coordinates

On a sector $0<r_1\leq\cdots\leq r_s\leq1$, put

\[
t_i=r_i/r_{i+1}\quad(i<s),\qquad t_s=r_s.
\]

The logarithmic measure transforms exactly as

\[
\prod_{i=1}^{s}\frac{dr_i}{r_i}
=\prod_{i=1}^{s}\frac{dt_i}{t_i}.
\]

Suppose that, after the permitted sums and subtractions and after testing the remaining distributional variables, a sector contribution has an integrand $F_\epsilon(t,u)$ satisfying

\[
|F_\epsilon(t,u)|
\leq C(u)\prod_{i=1}^{s}
t_i^{\delta_i}(1+|\log t_i|)^{N_i},
\qquad \delta_i>0,
\]

where $C$ is integrable in the remaining variables $u$, the bound is uniform in $\epsilon$, and $F_\epsilon\to F_0$ almost everywhere. Then dominated convergence gives a finite limit because

\[
\int_0^1 t^{\delta-1}|\log t|^Ndt
=\frac{N!}{\delta^{N+1}}.
\]

If $F_0$ is independent of the switching shape and the same estimate controls the regulator-dependent remainder, the limit is cutoff independent. Uniformity must include the boundary region in which some photon momentum is comparable with the switching scale. A bound valid only at fixed nonzero photon momenta does not meet this hypothesis.

This criterion is sufficient, not necessary: oscillatory or distributional cancellations may establish the limit without an absolute majorant. A realistic implementation may replace the absolute value by a finite distribution seminorm after testing the nonscaling variables. Such a replacement needs its own continuity proof.

## Restricted one soft remainder bound

A local estimate can be proved away from the propagator poles, including the scale where switching and photon momenta are comparable. Let $r=|k|_{\mathrm E}$, let $p_i$ vary in a compact subset of the massive shell, and write $q_i=\epsilon s_i$ with bounded $s_i$. For two massive propagators define

\[
L_i=2p_i\cdot(\sigma_i k+q_i),\qquad
R_i=(\sigma_i k+q_i)^2,\qquad \sigma_i\in\{+1,-1\}.
\]

Restrict the integration support to

\[
|k^2|\geq c r^2,\qquad |L_i|\geq c(r+\epsilon)
\]

for some fixed $c>0$. Since $R_i=O((r+\epsilon)^2)$, sufficiently small $r+\epsilon$ gives $|L_i+R_i|\geq c(r+\epsilon)/2$. The exact identity

\[
\frac1{L_i+R_i}-\frac1{L_i}
=-\frac{R_i}{L_i(L_i+R_i)}
\]

is therefore uniformly $O(1)$. Telescoping the product of two propagators gives

\[
\frac1{(L_1+R_1)(L_2+R_2)}-\frac1{L_1L_2}
=O((r+\epsilon)^{-1}).
\]

The photon propagator contributes at most $Cr^{-2}$ on this support. After the four-dimensional radial measure, the absolute bound is

\[
C\frac{r}{r+\epsilon}\,dr\leq C\,dr.
\]

A numerator difference vanishing to first order in $(k,q)$ satisfies the same estimate when divided by the unexpanded pair of massive denominators. This proves uniform local integrability of this restricted remainder, including $r\sim\epsilon$.

The restriction excludes the photon light cone and the shifted massive poles. It is consequently not an estimate for the complete Minkowski loop integral or its Coulomb/potential region. Unbounded scaled switching variables also require the Schwartz-tail argument before applying this local result. The calculation identifies where the easy eikonal improvement is available and where the unresolved distributional analysis is concentrated.

## Distributional target for the exact coefficient

For fixed $n,\eta,\Psi,\Psi'$, define the scalar switching-momentum distribution

\[
t_n(q_1,\ldots,q_n)
=(\Psi\mid S_{\mathrm{mod}}^{[n]}(\eta;q_1,\ldots,q_n)\Psi').
\]

A sufficient local conclusion is

\[
t_n(\epsilon q)\longrightarrow B_n
\]

in the distributional sense, with the constant distribution $B_n$ and sufficient control of the Schwartz tails. The source's localization lemma handles the part away from zero switching momentum. Pairing the local limit with the product of the Fourier transforms of $g$ then gives $B_n g(0)^n=B_n$. This proves the scalar convergence and cutoff-independence clauses for that coefficient. A positive distributional remainder $O^{\mathrm{dist}}(|q|^\delta)$, for some $\delta>0$, is a convenient stronger target.

The original proposition only demands the relevant tensor-power switching tests; full distributional point-value convergence is a proof strategy, not an additional premise of the problem. Nor does this target by itself prove profile covariance or BRST descent.

## Next calculation

The first concrete target beyond the source's second-order theorem should retain a nonzero hard scattering kernel, for example a compactly supported Møller or Compton wave-packet configuration, and analyze the $e^4$ virtual soft correction together with every corresponding Dollard-product term. The calculation must retain the small switching momenta through the cancellation. It should first establish a one-soft-variable estimate uniform when that variable is of order $\epsilon$, including the Coulomb or potential region and the source's self-energy normalization.

At the next stage, the $e^6$ coefficient contains two soft exchanges multiplying an $e^2$ hard kernel. It is the first natural test of whether the modifier implements subtraction in both singly soft regions as well as the jointly soft region. These orders identify useful subclasses; they do not exhaust the contributions at those orders or claim that lower-order three-vertex terms are automatically harmless.

The algebraic identity, the two-variable example, and the sufficient integrability criterion are proved above. Their realization by the full renormalized QED graph sum is the principal missing result.

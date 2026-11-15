# Proper self-ray cluster and the missing recursion

Two new pieces are available for self-ray subgraphs. First, an amputated proper cluster on one massive ray has a uniform no-pinch denominator estimate, including nested soft scales; the known same-ray pinch belongs to serial propagators that separate completed clusters. Second, a mass-zero one-loop insertion cancels one repeated soft pole in a nested two-loop graph and gives a local \(O(\epsilon\log^2\epsilon)\) bound before the final serial propagator.

The exact Gaussian comparator now converges at every formal order, and the ordinary microscopic two-loop threshold coefficient agrees with its proper-self-energy prediction. These facts do not yet identify the independently switched microscopic four-vertex kernel with the comparator. That multivariable matching is the remaining recursion problem. All new derivations here await independent review.

## Comparator and microscopic threshold

The [exact self-ray comparator](self-ray-comparator.md) includes every mass-counterterm placement, mixed contraction, and Weyl contraction. Its dressed coefficient satisfies a factorial recursion and has a switching-independent limit at every order. This follows from a Gaussian identity at finite switching, not an assumption that a microscopic proper self-energy exponentiates.

The distinction between a full propagator and its proper self-energy matters already at two loops. Put \(C=1/(4\pi^2)\). For the QED covariance sign, the Gaussian full propagator has the leading \(e^4\log^2\) coefficient \(+C^2/2\), whereas its proper self-energy has \(-C^2/2\). The reducible iteration of the one-loop self-energy accounts for their difference.

The [two-loop threshold extraction](two-loop-threshold.md), with its [symbolic check](check-two-loop-threshold.py), obtains the latter coefficient directly from the exact microscopic result of Hönemann, Tempest, and Weinzierl. In Feynman gauge and an infrared-finite field normalization,

\[
\frac{\Sigma_+^{(2)}}\omega
=-e^4C^2\left(\frac12L^2+\frac f4L\right)
+\text{analytic linear contribution}
+O(\omega\log^N\omega),
\]

where \(L=\log(-(p^2/m^2-1)-i0)\), \(\omega=\sqrt{p^2}-m\), and \(f\) is the specified finite one-loop field constant. The linked derivation fixes the normalization and logarithm scale. This is necessary evidence for microscopic matching; it is not its switched multivariable version.

## The reduced switched kernel

A four-vertex proper self-energy contribution has a numerical distribution with three relative coordinates. After choosing the hard-adjacent vertex as origin, its Fourier transform is sampled schematically as

\[
t_4(p+\epsilon A_1,\epsilon A_2,\epsilon A_3).
\tag{1}
\]

The total switching injection \(B=Q_1+Q_2+Q_3+Q_4\) determines the serial propagator connecting it to the hard process. It is independent of the three relative variables \(A_i\): one can replace the last endpoint injection by \(B\), with unit Jacobian. Thus the attached block has the structure

\[
t_4(p+\epsilon A_1,\epsilon A_2,\epsilon A_3)
\frac{\slashed p+\epsilon\slashed B+m}
{(p+\epsilon B)^2-m^2+i0}.
\tag{2}
\]

The ordinary translation-invariant two-loop self-energy sets the two internal injections in (1) to zero. Agreement of that one-variable function with a Bloch–Nordsieck expression does not determine the dependence on all three \(A_i\). In particular, an additional homogeneous degree-one function of an internal injection could vanish on that one-variable slice while leaving a finite switching-dependent term after division by the serial denominator. This observation is a limitation of that inference, not an asserted QED counterterm or counterexample.

The [one-loop self-ray proof](self-energy.md) avoids this issue because its numerical two-vertex block has only one relative momentum. At two loops, retaining the independent internal injections is an essential additional requirement.

## Proper cluster denominator theorem

Consider one oriented massive line carrying momentum \(v\), where \(v\) is timelike; it can be future or past directed according to the ray convention. Order its microscopic photon endpoints from the external end toward the hard end. Each virtual photon has two endpoints on this line. Orient its loop momentum \(k_e\) to enter with plus sign at its first endpoint and minus sign at its second endpoint.

For a cut after endpoint \(j\), let \(O_j\) be the set of photons with exactly one endpoint before the cut. These are the open photons. Their cumulative momentum is exactly

\[
R_j=\sum_{e\in O_j}k_e.
\tag{3}
\]

Completed photon pairs cancel from this sum. A prefix with \(O_j=\varnothing\) supplies a serial propagator whose momentum is controlled solely by switching injections. Split the line at every such prefix and amputate the final serial propagator of each resulting block. A proper block then has \(O_j\ne\varnothing\) for every remaining electron denominator.

At zero switching and zero recoil, its defining functions are

\[
F_e=k_e^2,
\qquad L_j=2v\cdot\sum_{e\in O_j}k_e.
\tag{4}
\]

Assume \(k_e\ne0\). There is no nontrivial positive-cone relation

\[
\sum_e\alpha_e\,dF_e+\sum_j\beta_j\,dL_j=0,
\qquad \alpha_e,\beta_j\geq0,
\qquad \alpha_eF_e=0.
\tag{5}
\]

Indeed, its \(k_e\) component is

\[
\alpha_e k_e+v\sum_{j:e\in O_j}\beta_j=0.
\tag{6}
\]

If the sum in (6) were positive, \(\alpha_e\) would be positive and the nonzero null vector \(k_e\) would be proportional to the timelike vector \(v\), which is impossible. Therefore that sum and \(\alpha_e\) vanish for every edge. Every remaining prefix contains at least one open edge, so every \(\beta_j\) vanishes too. The activity conditions \(\beta_jL_j=0\) are not even needed for this stronger argument.

This proves a no-pinch theorem for the amputated proper one-ray skeleton. Repeated prefix denominators have the same Feynman prescription and merely add nonnegative coefficients. Spinor numerators are smooth multipliers and do not affect this denominator statement.

### Nested scale and switching

Let \(k_e=\rho_eK_e\), with \(K_e\) in fixed annuli and the scales ordered. Normalize each electron denominator by the largest scale among its **open** edges:

\[
\rho_{m(j)}=\max_{e\in O_j}\rho_e,
\qquad
\widehat L_j=2v\cdot
\sum_{e\in O_j}\frac{\rho_e}{\rho_{m(j)}}K_e.
\tag{7}
\]

The word “open” is necessary. A harder photon that has already closed contributes no loop momentum to that prefix and must not set its scale.

Every ratio in (7) is a product of adjacent scale ratios. At a nested boundary some ratios vanish, but each prefix retains at least one coefficient equal to one. The covector equation becomes

\[
\alpha_eK_e+v\sum_j\beta_j
\mathbf1_{e\in O_j}\frac{\rho_e}{\rho_{m(j)}}=0.
\]

Every coefficient in the sum is nonnegative, and each prefix appears positively in at least one edge equation. The proof of (6) therefore works directly on the entire closed ratio cube. Compactness of the normalized supports, the compact timelike momentum set, and the normalized coefficient simplex gives a uniform positive-cone separation.

Independent endpoint injections add

\[
\frac{2\epsilon}{\rho_{m(j)}}v\cdot
\sum_{i\leq j}Q_i
\]

to (7). They do not change its \(K_e\) differentials, so the preceding outer-annulus proof still applies. On compact normalized injection support, the exact recoil term \(\rho_{m(j)}W_j^2\) is a uniformly small smooth perturbation when the largest soft scale is small. The no-pinch separation persists.

If an inner photon has \(k_e=O(\epsilon)\), retain its photon propagator as a fixed distribution in \(K_e=k_e/\epsilon\), including its origin. Independent cumulative endpoint injections have the same fixed timelike sign in the massive factors. Their cotangent components force the corresponding massive coefficients to vanish before a photon-origin covector can cancel them. Higher annular classes are handled by (7). This is the same fixed-photon construction as in [the many-ray lemma](many-ray-pinch.md), now with the open-prefix scales.

The usual positive-Schwinger-parameter argument consequently gives finite compact-test distribution seminorm bounds for the proper skeleton and its finite parameter derivatives. This is an analytic denominator result. It does not by itself improve a divergent scale degree.

## Where the same-ray pinch went

For one photon with endpoints \(k+q_1\) and \(-k+q_2\), the attached line has one nonempty prefix and a final empty prefix. Summing the two endpoint orders puts the final serial propagator into the familiar product

\[
\frac1{(x+ta+i0)(-x+tb+i0)}.
\]

Its \(1/t\) term in [virtual matching](virtual-matching.md) is therefore compatible with the proper-cluster theorem: the empty-prefix serial denominator has not been amputated in that product. The theorem does not assert a uniform bound for a completed cluster together with its serial propagator.

For two photons, the three endpoint patterns, up to relabeling and orientation, are:

| Pattern | Nonempty open sets | Treatment |
| --- | --- | --- |
| Disjoint pairs | \(\{1\},\varnothing,\{2\}\) | Two proper one-loop blocks separated by a serial propagator |
| Nested pairs | \(\{1\},\{1,2\},\{1\}\) | Proper nested self-energy |
| Crossed pairs | \(\{1\},\{1,2\},\{2\}\) | Proper crossed self-energy |

The nested pattern also explains why denominator regularity alone is insufficient. If photon 1 is much softer than photon 2, it has two repeated soft denominators surrounding the harder closed inner self-energy. The zero on-shell value of that inner block is needed to remove one power.

## Explicit inner mass subtraction

Choose the stronger finite value normalization in which both scalar invariant coefficients of the one-loop self-energy vanish at \(r^2=m^2\). This is not normalization of the divergent on-shell derivative. In a neighborhood of the positive mass shell it gives

\[
\Sigma_1(r)=(r^2-m^2)\,L_1(r),
\tag{8}
\]

where \(L_1\) is a matrix combination of smooth functions and \(\log(-(r^2-m^2)-i0)\). This follows directly from the revised one-loop formula after subtracting the two finite invariant values.

In a switched nested insertion, write

\[
r_i=p-k+\epsilon A_i,
\qquad s_i=r_i^2-m^2,
\qquad i=1,2,3.
\]

The inner numerical block is evaluated at \(r_2\), while its two adjacent electron propagators carry \(r_1,r_3\). The independent endpoint injections make the \(A_i\) independent triangular coordinates. Up to smooth spinor numerators, the exact denominator identity is

\[
\frac{s_2L_1(r_2)}{(s_1+i0)(s_3+i0)}
=\frac{L_1(r_2)}{s_3+i0}
+\frac{(s_2-s_1)L_1(r_2)}{(s_1+i0)(s_3+i0)},
\tag{9}
\]

\[
s_2-s_1
=2\epsilon(p-k+\epsilon A_1)\cdot(A_2-A_1)
+\epsilon^2(A_2-A_1)^2.
\]

All boundary values in (9) have the compatible causal prescription. In particular, the logarithm's derivative has the same boundary orientation as the electron propagators. The identity can be obtained at compatible positive regulators and then passed to the distributional boundary value.

On \(k=\rho K\), \(\epsilon=t\rho\), \(0\leq t\leq1\), each \(s_i\) has size \(\rho\) in the distributional scaling, and the second numerator has a factor \(t\rho\). The normalized defining functions have parallel same-sign timelike normals. Together with the photon factor this is a no-pinch family, uniformly at \(t=0\), by the preceding theorem. Thus both terms in (9) have at most

\[
\rho^{-1}(1+|\log\rho|)
\tag{10}
\]

in a fixed normalized distribution seminorm. The unnormalized constant inner self-energy would instead leave \(\rho^{-2}\). Equation (9) is the concrete mass-counterterm forest gain at this nested corner.

For \(k=O(\epsilon)\), keep the photon distribution fixed after \(k=\epsilon K\). The independent \(A_i\) energy coordinates rectify the massive factors and logarithm, including at \(K=0\). The corresponding bound is \(\epsilon^{-1}(1+|\log\epsilon|)\). Compact external momentum and injection supports make all statements uniform.

### Outer subtraction bound

Include the outer photon propagator and four-dimensional loop measure. A dyadic shell of the proper nested block now has size

\[
O\bigl(\rho(1+|\log\rho|)\bigr).
\]

Subtract its value at zero actual injections, the local outer mass-value subtraction. On shells \(\rho\geq\epsilon\), an external injection derivative costs one inverse soft scale, while the actual injection difference supplies \(\epsilon\). The smooth normalized distribution family therefore gives

\[
O\bigl(\epsilon(1+|\log\rho|)\bigr)
\]

per shell. Their sum is \(O(\epsilon(1+|\log\epsilon|)^2)\). The inner region contributes \(O(\epsilon(1+|\log\epsilon|))\), both for the injected block and its subtracted zero-injection value. The latter has scaling degree three, up to logarithms, and hence its extension through the photon origin is locally controlled.

This proves a local switched bound for the nested block with its two mass-value subtractions:

\[
N_{\epsilon,\rm ren}
=O_{\mathcal D'}\bigl(\epsilon(1+|\log\epsilon|)^2\bigr).
\tag{11}
\]

Adding its independent final serial propagator gives at most \(O((1+|\log\epsilon|)^2)\). This bound supports derivative-switching arguments and hard-factor freezing. It does not identify the finite two-loop Weyl cancellation. Its scope is the stated local nested kernel with the full matrix one-loop value normalization, not an unsummed claim for every two-loop diagram.

## Primary bound for disjoint cluster

Blanchard and Seneor's [1975 construction](https://www.numdam.org/item/AIHPA_1975__23_2_147_0/) gives a multivariable electron-block estimate after finite mass-shell value normalization. The reduced kernel with base momentum \(p\in H_m\) obeys a distributional scaling bound of order \(\epsilon^{1-\kappa}\), with \(\kappa>0\) arbitrarily small. Their estimate is for the full spinor matrix, not only a positive-spinor matrix element; their Section 4.5 subtracts the two scalar invariant values separately. The source transcription and scheme qualifications are recorded in [normalization-scheme.md](normalization-scheme.md).

For one block, its reduced variables \(A\) and the total injection \(B\) in (2) are independent. Tensoring that estimate with the scaled serial propagator gives

\[
O_{\mathcal D'}(\epsilon^{1-\kappa})
\otimes O_{\mathcal D'}(\epsilon^{-1})
=O_{\mathcal D'}(\epsilon^{-\kappa}).
\tag{12}
\]

The tensor statement is essential: a singular restriction tying \(B\) to a relative variable would not follow from this estimate.

For finitely many disjoint proper blocks along the same external line, use their cumulative totals \(B_1,\ldots,B_s\) as the serial variables. The base momentum of block \(j\) is shifted by \(\epsilon B_{j-1}\). Absorb this into its first relative variable by the triangular change

\[
A'_{j,1}=A_{j,1}+B_{j-1},
\qquad A'_{j,l}=A_{j,l}\quad(l>1).
\tag{13}
\]

The base point of every block can then be kept at the same on-shell \(p\). The block distributions depend on separate \(A'_j\) coordinates, and the serial propagators depend on separate cumulative \(B_j\) coordinates. The transformation has unit Jacobian and moves the correlations into the smooth test function. Finite spinor matrix contractions do not alter the tensor bound. Thus the chain grows at most as

\[
O_{\mathcal D'}(\epsilon^{-\sum_j\kappa_j}).
\tag{14}
\]

For any fixed finite number of such blocks the sum can be chosen below one. An explicit derivative-switching factor \(\epsilon\) then forces this particular chain contribution to vanish. This is not a proof for an arbitrary marked-current graph or for nested test functions; those require the corresponding insertion estimate and forest organization.

## Exact microscopic target still missing

At the frozen eikonal level, all endpoint injections are retained and the attachment identity is exact:

\[
\sum_{\pi\in S_{2N}}\prod_{j=1}^{2N}
\frac1{z_{\pi(1)}+\cdots+z_{\pi(j)}}
=\prod_{i=1}^{2N}\frac1{z_i},
\qquad \operatorname{Im}z_i>0.
\tag{15}
\]

For a self photon its two endpoint arguments contain \(k+\epsilon Q\) and \(-k+\epsilon Q'\). The compatible cumulative prescriptions follow from (15). Wick contraction of the resulting independent ray factors gives the exact Gaussian recurrence in the comparator note. The actual Dirac chain also has recoil denominators, ordered gamma matrices, and renormalized proper subgraphs; these are not removed by (15).

A sufficient two-loop matching target is to compare the full mass-normalized multivariable proper kernel (1) with the proper Gaussian kernel and all insertions of the one-loop analytic matching constant. After subtracting the remaining allowed linear analytic term, the difference should gain a power beyond degree one at joint small injections, uniformly in its relevant nested soft regions. Such a gain would survive the independent serial factor in (2) and vanish in the adiabatic limit. The one-variable threshold calculation tests only a slice of this assertion.

The primary \(O(\epsilon^{1-\kappa})\) bound and the explicit logarithmic growth bound (11) do not imply that finite matching statement. A degree-one nonanalytic dependence on an internal insertion can satisfy both coarse bounds while producing a finite shape-dependent serial quotient. The complete causal cut, kinetic and vertex counterterm placements, and microscopic recoil therefore have to be matched, rather than inferred from mass normalization or Gaussian exponentiation.

The current advance is an exact all-order comparator, a microscopic two-loop threshold check, a proper-self denominator theorem, and explicit mass-forest growth control. A complete two-loop switched self-ray matching theorem, and hence the all-order scattering conclusion, remains open.

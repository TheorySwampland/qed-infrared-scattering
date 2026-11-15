# All-order forest for a regular external-ray group

For a fixed finite set of photon colors attached between distinct massive rays, the complete microscopic, mixed, Weyl, and Coulomb attachment group has a switching-independent local adiabatic limit when its hard kernel is smooth and its selected ray momenta remain in a compact separated set. The proof works for an arbitrary finite number of colors. It uses an exact leading soft-subset projection of the ordered Dirac chains, a subtraction of the unintegrated Gaussian reference, and a uniform distribution-family estimate at every nested scale.

The reference on two rays on the same side is zero. For an incoming–outgoing pair it is a finite advanced phase. That phase is retained as an unintegrated kernel during the forest subtraction and is integrated only in the reconstruction step. Its finite integral is not taken to imply that its normalized momentum kernel vanishes.

This is a restricted attachment-group result, **awaiting independent review**. It excludes photons whose two endpoints lie on one ray, singular hard kernels, noncompact selected massive momenta, and unrestricted switching-momentum tails. It does not prove the full all-order QED proposition, or construct its required renormalization scheme. The graph has a prescribed regular hard core and only soft external-line attachments outside it.

## Group and assumption

Let \(E\) be a finite set of labeled photon colors, \(|E|=N\). Each color has exactly two endpoints on two distinct selected massive rays. Repeated edges between the same two rays and cycles involving several rays are allowed. Assign each ray an orientation \(s_a=+1\) for outgoing and \(s_a=-1\) for incoming, an on-shell momentum \(p_a\), and its charge-density eigenvalue. On each side the velocities are distinct, uniformly on a fixed compact set. Coincidence between an incoming and an outgoing momentum is allowed by the denominator estimate.

For definiteness the Dirac formulas below are written for electron rays; incoming chains use the corresponding column identity, and charge conjugation gives the positron endpoint factor. Every microscopic cumulative electron propagator retains its actual Feynman prescription

\[
\frac{i(\slashed p_a+s_a\slashed R+m)}
{2s_ap_a\cdot R+R^2+i0}.
\tag{1}
\]

It is convenient to put \(v_a=s_ap_a\) in the denominator. The sign \(s_a\) is not pulled through the boundary value. Cumulative regulators are compatible sums of positive endpoint regulators before taking their boundary limits.

Every endpoint has an independent switching injection \(q_{a,i}=\epsilon Q_{a,i}\). Initially the Fourier switching tests have compact support in these \(Q\) variables. Each profile is the specified real Schwartz profile with \(\widetilde\eta(0)=1\). Use an even smooth momentum cutoff for each photon color, equal to one near zero and supported in a sufficiently small fixed neighborhood. The same color cutoff is used in its Feynman, Wightman, and Coulomb branches. It partitions the calculation; it does not redefine the photon propagator or the Dollard modifier.

The hard spinor kernel \(H\), including the tested momentum-conservation Jacobian, is assumed smooth with bounded derivatives on the relevant compact recoil neighborhood. Selected ray momenta are kept as external parameters. An actual hard-process application must provide a common regular parametrization with these selected momenta retained. For example, two selected rays in a generic four-electron Born process leave two unselected massive variables whose sum or difference map can absorb the total delta. An arbitrary constrained collection of all external momenta is not silently substituted for these assumptions.

For each subset \(A\subseteq E\), let \(\mathfrak M_A\) denote the complete colored attachment kernel with precisely those colors present. It includes:

* All orders of the microscopic attachments on every selected Dirac chain.
* Every corresponding placement of an endpoint in a linear incoming or outgoing modifier.
* The pure Weyl contractions and the quadratic Coulomb terms of those colors.

An endpoint in a modifier does not recoil the hard massive line. A microscopic endpoint does. Thus different branch assignments have the actual different arguments of \(H\); they are not replaced by a common hard value at finite momentum. The empty kernel is the hard core \(\mathfrak M_\varnothing=H_0\), with its own switching variables if present. Colors are bookkeeping devices for Wick contractions. Merging the colors afterward restores the finite identical-photon combinatorial weights.

Sector conjugation is not included in this theorem. Its additional asymptotic endpoints require an explicit extension of the same bookkeeping, even though the finite reference phase itself is central at fixed external charge.

## Ordered Dirac soft projection

Consider an outgoing electron ray with \(n\) microscopic endpoints. Its chain, ordered from the external spinor toward the hard core, is

\[
\sum_{\pi\in S_n}\bar u(p)
\prod_{j=1}^{n}
\frac{\gamma^{\mu_{\pi_j}}(\slashed p+\slashed R_{\pi,j}+m)}
{2p\cdot R_{\pi,j}+R_{\pi,j}^2+i\sum_{l\leq j}\delta_{\pi_l}},
\qquad
R_{\pi,j}=\sum_{l\leq j}r_{\pi_l}.
\tag{2}
\]

The products in (2) have the displayed gamma order. Let a subset \(S\) of \(m\) endpoints be uniformly softer than its complement: \(r_i=\lambda u_i\) for \(i\in S\). A word with \(l\) soft endpoints before its first harder endpoint has only \(l\) denominators with an explicit factor \(\lambda\). After multiplying by the maximal normalization \(\lambda^m\), it has an extra factor \(\lambda^{m-l}\). Later soft insertions repeat or perturb harder cumulative poles; they do not generate new explicit inverse powers of \(\lambda\).

That counting is distributional. A harder cumulative denominator can vanish. Its uniform smooth-family bound, including repetitions with the compatible prescription, is supplied by [the many-ray no-pinch lemma](many-ray-pinch.md). No pointwise lower bound on a harder denominator is asserted.

Only words with every endpoint of \(S\) nearest the external spinor contribute at maximal degree. In such a word the soft numerator reduces successively by

\[
\bar u(p)\gamma^\mu(\slashed p+m)=2p^\mu\bar u(p).
\]

The harder suffix keeps its exact numerator and gamma order. The sum over the soft-prefix permutations is

\[
\sum_{\pi\in S_m}\prod_{j=1}^{m}
\frac1{z_{\pi_1}+\cdots+z_{\pi_j}}
=\prod_{i=1}^{m}\frac1{z_i},
\tag{3}
\]

first for positive compatible regulators, then for the corresponding boundary values. It follows that

\[
\lambda^m C_n
=\left(\prod_{i\in S}\frac{2p^{\mu_i}}{2p\cdot u_i+i0}\right)
C_{n-m}(p;\{r_j:j\notin S\})
+O_{\mathcal D'}(\lambda).
\tag{4}
\]

The error is in a finite compact-test seminorm, uniformly in the harder normalized variables, including their cumulative poles. Soft switching is retained by allowing \(u_i=\sigma_iK_i+sQ_i\). Harder switching injections of order \(\lambda\) and smooth hard recoil contribute to the remainder. Formula (4) does not translate the external momentum through a ray denominator; it freezes only the momenta of the projected subset.

For incoming rays the column identity

\[
(\slashed p+m)\gamma^\mu u(p)=2p^\mu u(p)
\]

gives the same argument with the reverse matrix order and denominator \(-2p\cdot r+i0\). Including the vertex and propagator factors, the microscopic endpoint is

\[
-s_a e q_a\frac{p_a^\mu}{p_a\cdot r+s_ai0},
\]

opposite to the linear modifier coefficient with the same prescription. The profile factor is retained in the exact modifier; its difference from one is first order at a soft boundary.

Applying (4) on every ray proves the leading projection for a subset of photon colors: its microscopic endpoints reduce to independent scalar ray factors, while all other chains and their hard recoil remain intact.

## Unintegrated Gaussian reference

Let \(\mathfrak B_e\) be the exact one-color Gaussian reference kernel, with the same endpoint switching variables, profile, photon cutoff, charge factors, and branch prescriptions as the colored group. It is defined before integrating its color variables. Its definition includes the microscopic Feynman contraction, both mixed Wightman placements, the pure Weyl term, and the quadratic Coulomb term. A linear modifier is not identified with a negative Feynman propagator.

For distinct rays the normal ordering in the Coulomb phase leaves their pair weight unchanged. The two ordered endpoint labels cancel the quadratic exponential's \(1/2!\). The Gaussian algebra therefore gives

\[
\mathfrak B_e=0\quad\text{for endpoints on the same side},
\]

while for an outgoing–incoming pair it gives the Fourier kernel of

\[
-i\int d^4x\,d^4y\;
g_a(x)g_b(y)j_a^\mu(x)g_{\mu\nu}D_{\rm adv}(x-y)j_b^\nu(y).
\tag{5}
\]

These identities refer to the symmetrized color kernels, with endpoint interchange and photon-momentum reflection treated consistently. The common even color cutoff preserves this identification. Same-side cancellation is the distribution identity among the symmetrized Feynman, Wightman, and symmetric Coulomb kernels at the same switched currents.

For a cross-side color the raw kernel (5) is not set to zero. Write

\[
b_{e,\epsilon}(p)=\int\mathfrak B_e
\]

for its value only after all variables of that independent color, including its switching tests, are integrated. The uncut advanced expression has a switching-independent limit, uniformly with every finite number of selected-momentum derivatives on compact velocity sets: advanced support requires the profile separation of a future and a past ray to grow with the sum of their proper times. Schwartz decay makes that integral convergent. The color cutoff changes it only by a regular complement away from the photon origin. That complement has its own smooth switching limit by the one-color denominator estimate and profile decay. Hence the cutoff reference value \(b_{e,\epsilon}\) also converges smoothly.

This argument does not treat a momentum-truncated propagator as an advanced propagator. The advanced-support argument is used for the full reference, followed by subtraction of its regular complement.

Different colors are independent free fields for Wick bookkeeping. The reference for a set \(A\) is therefore the product

\[
\mathfrak B_A=\prod_{e\in A}\mathfrak B_e,
\qquad \mathfrak B_\varnothing=1.
\tag{6}
\]

At fixed selected momenta these factors are scalar on spin space. They commute with the harder chains without discarding any Dirac matrix ordering.

## Actual soft-subset identity

Let \(S\subseteq E\) be a nonempty softer set separated by a scale boundary from its complement. Apply (4) to all microscopic endpoints of \(S\), leaving its modifier endpoints unchanged. Sum the actual branch placements of those colors. Their one-color factors are exactly \(\mathfrak B_e\), including the Wightman and Coulomb contributions. Since the projected factors are scalar and the colors are independent, the leading kernel is

\[
P_S\mathfrak M_E
=(P_S\mathfrak B_S)\,
(P_S\mathfrak M_{E\setminus S}).
\tag{7}
\]

Here \(P_S\) means restriction of the *normalized distribution family* to that scale face. It retains every finite normalized switching ratio. On the right, the remaining hard recoil excludes \(S\), as required by the actual modifier placement; its other recoil arguments are not changed.

Equation (7) is not a statement about a single Feynman graph. It uses all attachment orders on every ray and the complete branch group for each projected color. For example, terms with a soft microscopic endpoint behind a harder microscopic endpoint have already lost an explicit soft denominator and cannot contribute to (7).

For the face where all colors soften together, (7) holds with \(\mathfrak M_\varnothing=H_0\). It also applies successively at intersections of scale faces. The leading projections commute there because they are restrictions of one smooth normalized parameter family and their surviving soft factors are scalar. Finite recoil and gamma commutators are in the positive-order remainder, not silently commuted away.

## Forest and exact reconstruction

Define the colored remainder by Möbius subtraction,

\[
\mathfrak F_E
=\sum_{A\subseteq E}(-1)^{|A|}
\mathfrak B_A\,\mathfrak M_{E\setminus A}.
\tag{8}
\]

The hard recoil in \(\mathfrak M_{E\setminus A}\) is that of its remaining microscopic endpoints. Formula (8) therefore includes the genuine mixed finite differences of the hard kernel. It does not replace \(H(\zeta_1+\cdots+\zeta_N)\) everywhere by \(H(0)\).

All \(\mathfrak B_A\) in (8) are still unintegrated kernels on their own color variables. At a nonempty soft face \(S\), apply (7) and split \(A=(A\cap S)\cup(A\setminus S)\). Every summand contains the same projected factor \(P_S\mathfrak B_S\), and its remaining dependence is independent of \(A\cap S\). Thus

\[
P_S\mathfrak F_E
\propto\sum_{A_S\subseteq S}(-1)^{|A_S|}=0.
\tag{9}
\]

The cancellation includes the cross-side raw advanced kernel. It does not use the invalid implication that a finite integrated reference has zero normalized momentum kernel.

Möbius inversion gives the exact reconstruction

\[
\mathfrak M_E
=\sum_{A\subseteq E}\mathfrak B_A\,
\mathfrak F_{E\setminus A}.
\tag{10}
\]

To check it, insert (8); the coefficient of
\(\mathfrak B_C\mathfrak M_{E\setminus C}\) is
\(\sum_{A\subseteq C}(-1)^{|C\setminus A|}\), equal to zero unless \(C=\varnothing\). This is an identity for labeled colors, with no missing factorial.

Only in (10) are the variables of \(\mathfrak B_A\) integrated first. They are independent of the variables of \(\mathfrak F_{E\setminus A}\), and produce the bounded smooth factors \(\prod_{e\in A}b_{e,\epsilon}(p)\). This order of reasoning is essential.

## Gain in every ordered scale

In an ordering sector put

\[
0<\rho_1\leq\cdots\leq\rho_N=r,
\qquad t_j=\rho_j/\rho_{j+1},
\qquad\epsilon=s\rho_1,\quad0\leq s\leq1.
\]

For each color, its four-momentum measure contributes four scale powers, its photon Feynman/PV/shell distribution contributes minus two, and its two endpoint denominators contribute at worst minus two. A microscopic prefix denominator uses the largest scale present in that prefix. Assigning one inverse scale to each of its endpoints therefore overestimates the singularity; the discrepancy is a product of nonnegative powers of the adjacent ratios. This verifies that the marginal normalization leaves no negative ratio powers.

The [many-ray denominator lemma](many-ray-pinch.md) now supplies a smooth compact-test distribution family for every actual branch, uniformly down to every \(t_j=0\), \(r=0\), and switching-ratio boundary. It includes the permitted Wightman branches, whose on-shell edges have an asymptotic endpoint, and the pure Coulomb branches. The numerator and profile factors are smooth multipliers. The sum (8) is consequently such a family as well.

By (9) its restriction to each coordinate face \(t_j=0\) and to \(r=0\) vanishes. Repeated Hadamard division in the space of distributions gives

\[
\widehat{\mathfrak F}_E
=r\prod_{j=1}^{N-1}t_j\;\mathfrak G_E
=\rho_1\mathfrak G_E,
\tag{11}
\]

where \(\mathfrak G_E\) is bounded in a finite compact-test seminorm. For example, division by one coordinate is the identity
\(F(t)-F(0)=t\int_0^1\partial_tF(ut)du\); subsequent divisions preserve vanishing on the other faces. The required finite parameter derivatives are controlled by the same denominator lemma.

The normalized logarithmic scale measure is

\[
\prod_e\frac{d\rho_e}{\rho_e}
=\frac{dr}{r}\prod_{j=1}^{N-1}\frac{dt_j}{t_j}.
\]

Equation (11) is integrable against this measure. The contribution from the union where at least one color has scale below \(\delta\) is bounded by

\[
C_N\delta\left(1+\left|\log(\delta/r_0)\right|^{N-1}\right),
\tag{12}
\]

which tends to zero uniformly in the adiabatic parameter. This controls singly-soft and arbitrarily nested regions, not only uniform soft scaling.

## Inner color and switching limit

If a nonempty set of colors has \(|k_e|\lesssim\epsilon\), give them a common lowest scale \(\epsilon\) and keep their normalized momenta in compact balls. The photon distributions are retained as fixed tensor factors through their origins. Independent endpoint switching variables control the associated massive denominators, as in the inner part of the many-ray lemma.

The same soft-subset projection and forest cancellation apply with the normalized switching variables retained. If all colors are inner, the global normalization gives \(O(\epsilon)\). If some colors remain outside, the face separating the inner block from the next scale gives the corresponding positive ratio, and the global-scale gain is retained. A sufficient rough bound for the whole inner contribution is

\[
O\!\left(\epsilon(1+|\log\epsilon|)^N\right),
\tag{13}
\]

which vanishes. No pointwise restriction of a Feynman distribution through the critical point \(k=0\) is used.

Away from the soft union, ordinary parameter convergence removes \(\epsilon Q\), and each normalized switching test contributes its integral, fixed by \(g(0)=1\). The uniform bounds (12)–(13) therefore prove a switching-independent local limit for \(\mathfrak F_E\). The exact reconstruction (10), together with the bounded smooth limits of the independent reference colors, proves the same conclusion for \(\mathfrak M_E\).

Thus the complete regular external-ray attachment group has a local limit for every fixed finite number of non-self photon colors. The number of vertices may enter every constant, derivative order, and allowed soft radius. The result is coefficientwise and requires no bound uniform in perturbative order.

## Remaining QED problem

The proof addresses a real all-order family of attachment groups rather than a scalar toy numerator: its subset projection is derived from the exact ordered Dirac chain, and its cancellation uses the full prescribed branch algebra. It still leaves substantial parts of the proposition outside its hypotheses:

* A same-ray photon invalidates the distinct-ray denominator geometry and requires mass-normalized self-group subtraction, including multi-loop overlap.
* A singular hard kernel cannot be multiplied into this argument as though it were smooth. Forward scattering, thresholds, and internal on-shell massive propagation require their own pushforward estimates.
* Compact endpoint switching support and compact selected momenta are used in the uniform family theorem; unrestricted tails need quantitative polynomial bounds.
* A hard momentum-delta parametrization that moves every selected ray momentum must be compared with the fixed-anchor formulation. The common smooth hard-kernel hypothesis cannot be replaced by an unproved frozen-momentum assertion.
* Sector insertions, external real-photon/ghost content, profile covariance, and the BRST-current defect require their corresponding completed groups and estimates.

Consequently this is not a proof of a scheme satisfying all three clauses on \(\mathcal D_2\). Its contribution is the actual soft-subset factorization and Gaussian forest mechanism for arbitrary finite non-self attachments on a regular hard core, with a positive gain at every nested scale.

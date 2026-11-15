# Ward momentum gain for a neutral current block

A smooth, Ward-complete neutral hard block supplies one soft momentum power for every photon port. The statement is componentwise and therefore does not require physical transverse external polarizations. The momentum at a current port is its full Fourier argument, including its switching injection. Total momentum conservation must be handled differently according to whether a residual neutral source vertex is available.

The results below are algebraic and local analytic lemmas awaiting independent review. They do not prove smoothness of every renormalized hard block or a Ward-compatible allocation of every UV forest counterterm.

## Exact port identity

Consider a connected numerical kernel with \(h\) current arguments \(J^{\mu_i}(x_i)\), no open charged fields, and further arguments drawn from neutral interaction vertices. Axiom A.10 of the [revised proposition](../input/109-qed-modified-scattering-adiabatic-limit.md) has zero right-hand side for these arguments. Thus, before any switching limit,

\[
\ell_i^{\mu_i}H_{\mu_1\ldots\mu_h}(\ell_1,\ldots,\ell_h;q)=0
\quad\text{for each }i,
\tag{1}
\]

on the total-momentum-conservation hyperplane. Here \(\ell_i\) is the Fourier momentum entering the numerical current argument, and \(q\) denotes the residual neutral-source injections. Charge conjugation gives zero for odd \(h\): each current changes sign, while \(\mathcal L=J\cdot A\) is neutral under charge conjugation.

For a switched photon line with momentum \(k_i\), the port argument has the form

\[
\ell_i=\sigma_i k_i-\epsilon Q_i
\tag{2}
\]

with its routing sign \(\sigma_i\). Equation (1) is a statement about \(\ell_i\), not a claim of transversality in \(k_i\) at finite cutoff. On compact normalized switching support it implies gains in \(r_i=\max(|k_i|,\epsilon)\). Schwartz switching tails introduce only the explicit polynomial factors in \(Q_i\) in this algebraic step.

## Independent port homotopy

Suppose at least one residual source momentum is present. Use that momentum to eliminate the conservation delta. All \(h\) current-port momenta are then independent coordinates. Assume the reduced kernel is smooth on a polydisc containing the required partial soft faces.

For one port, write its vector component as \(F_\mu(k,z)\), with \(k^\mu F_\mu(k,z)=0\). Smoothness and the identity for every small direction \(k\) imply \(F_\mu(0,z)=0\). More precisely, define

\[
G_{\nu\mu}(k,z)=\int_0^1 t\left(
\partial_\nu F_\mu(tk,z)-\partial_\mu F_\nu(tk,z)
\right)dt.
\tag{3}
\]

Differentiating the Ward identity shows

\[
k^\nu G_{\nu\mu}(k,z)=F_\mu(k,z),
\qquad G_{\nu\mu}=-G_{\mu\nu}.
\]

Indeed, the contracted integrand is the derivative of \(tF_\mu(tk,z)\). Formula (3) preserves the Ward identities in every other independent port, since their momentum contractions commute with its derivatives and integration. Iterating gives the exact representation

\[
H_{\mu_1\ldots\mu_h}
=\left(\prod_{i=1}^h\ell_i^{\nu_i}\right)
C_{\nu_1\mu_1\ldots\nu_h\mu_h},
\tag{4}
\]

with \(C\) smooth and antisymmetric within each index pair. Any finite derivative seminorm of \(C\) is controlled by finitely more seminorms of \(H\). Analyticity is unnecessary for this lemma; sufficient finite smoothness gives the corresponding finite estimates.

The neutral source is not silently set to zero while performing these divisions. Its eliminated injection changes with the independently varied \(\ell_i\), and (1) remains valid on that coordinate chart.

## Conserved pure-current block

If every vertex is a current port, there is no residual source injection to absorb conservation. The reduced kernel has \(\sum_i\ell_i=0\), so it has only \(h-1\) independent photon momenta. In the actual connected QED case this is the single charged loop with no internal photon edge. It is Lorentz covariant and smooth near joint zero after its allowed UV extension.

Choose a port with largest assigned soft scale, label it \(h\), and eliminate

\[
\ell_h=-\sum_{i<h}\ell_i.
\]

For every independent port, (1) and smoothness imply vanishing when that port is zero. Repeated Hadamard division in these independent vector variables yields

\[
H=\sum_{\nu_1,\ldots,\nu_{h-1}}
\left(\prod_{i<h}\ell_i^{\nu_i}\right)C_\nu(\ell_1,\ldots,\ell_{h-1}).
\tag{5}
\]

For even \(h\), the Taylor tensor of degree \(h-1\) is forbidden by Lorentz tensor parity: it would be a constant invariant tensor with \(2h-1\) vector indices, an odd number. Equivalently, the pure charged loop is even under reversal of all momenta. Thus the canonical coefficients obtained in (5) satisfy \(C_\nu(0)=0\), and one further Hadamard division gives

\[
C_\nu=\sum_{j<h,\alpha}\ell_j^\alpha D_{\nu j\alpha},
\tag{6}
\]

with \(D\) smooth. If \(\ell_i=r_iL_i\), \(r_h=r_{\max}\), and all \(L_i\) are bounded, equations (5)–(6) factor the kernel as

\[
H=\left(\prod_{i=1}^h r_i\right)\widetilde H,
\tag{7}
\]

where \(\widetilde H\) is smooth and bounded in the normalized momenta and ordered scale ratios, including their zero boundaries. The extra factor is \(\ell_j=r_h(r_j/r_h)L_j\); all ratios \(r_j/r_h\) are bounded smooth products of adjacent scale ratios. Finite normalized derivatives obey the same bounds.

For actual momentum norms, choose the dependent port with largest \(|\ell_i|\); the argument also gives \(|H|\leq C\prod_i|\ell_i|\). The normalized form (7), rather than an exact independent all-port tensor factorization on the conservation surface, is what the soft-sector power count requires.

Every proper soft subset can alternatively be treated by choosing the dependent port outside that subset. Its soft port variables are independent, and their individual factors follow directly from the homotopy. Thus the estimate is not restricted to a simultaneous common scaling.

The lowest charged loop supplies a concrete base case: for \(h\geq6\) it is superficially convergent, while for \(h=4\) only a constant UV ambiguity is possible and the Ward identity removes it. A massive Feynman-parameter denominator stays away from zero in a sufficiently small neighborhood of joint external zero, giving the required finite smoothness there. No massless internal line occurs in this case.

## Hard partition and UV condition

A spatial hard-photon cutoff can break Lorentz covariance. This does not invalidate the independent-port argument: an internal photon requires at least two non-port interaction vertices, so that case has a residual source momentum and uses (3)–(4), not tensor parity. For the pure-current case no internal photon cutoff is present.

More generally, graphwise simultaneous reversal is preserved by an even internal photon cutoff. The Dirac identity \(S_F(-p)=\gamma_5S_F(p)\gamma_5\) and the parity of the number of photon/current fermion vertices give \(H(-\ell,-q)=(-1)^hH(\ell,q)\). Local mass, kinetic, and current counterterms with the corresponding symmetry preserve this relation. This observation does not replace the Ward-completeness requirement.

The required UV hypothesis is precise: the selected hard block, including its assigned local forest terms, must satisfy (1) with independent injections. A common multiplier on independent internal photon variables preserves an already established unintegrated Ward identity when the same multiplier is used in every Ward-related graph. An arbitrary per-diagram soft/hard partition, or an arbitrary allocation of local counterterms after contraction, need not have that property. Constructing a Ward-compatible allocation and proving uniform hard-block smoothness are analytic steps outside this algebraic lemma.

## Two-port distinction

The general Ward argument supplies degree two for a two-port hard block. It does not by itself supply degree four. For the complete Lorentz-covariant photon two-point function, transversality gives

\[
\Pi_{\mu\nu}(p)=(p^2g_{\mu\nu}-p_\mu p_\nu)\pi(p^2).
\]

The imposed normalization \(\pi(0)=0\), when the corresponding jet exists, removes the degree-two \(F^2\) term. With smoothness and reversal symmetry the next joint Taylor degree is at least four. For independent source variables, the Lorentz-covariant degree-two polynomial transverse in both ports is proportional to

\[
(\ell_1\cdot\ell_2)g_{\mu\nu}
-\ell_{2\mu}\ell_{1\nu},
\]

apart from the parity-odd epsilon tensor excluded by the stated discrete symmetries. The same assembled normalization removes that coefficient.

An individually spatially filtered hard block can instead retain a nonzero, even frame-dependent, gauge-invariant \(F^2\) jet. Its cancellation can involve the complementary soft part. One must retain and subtract/add those jets explicitly, or absorb them as kinetic insertions and normalize the assembled two-point coefficient. Assigning degree four to every filtered two-port block would be an unsupported extra normalization.

The componentwise gains (4) and (7), together with this two-port qualification, are the reusable output. They prove neither a null-shell trace for an arbitrary composite neutral graph nor a complete pure-photon scattering limit without the remaining distributional and UV forest estimates.

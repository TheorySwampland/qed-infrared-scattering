# Schwartz switching for the forward one plus three cut

The \(1+3\) cut estimate in [forward-radiative.md](forward-radiative.md) extends to arbitrary real Schwartz switching functions. For fixed smooth compact two-electron packets \(\Psi,\Phi\) separated from same-side massive coincidence, and the joint normalization scheme used in that note,

\[
\boxed{
\bigl|(A_{1,\epsilon}\Psi\mid A_{3,\epsilon}\Phi)\bigr|
\leq C\epsilon^{1-\kappa}(1+|\log\epsilon|)^N+O(\epsilon^L)
\longrightarrow0,
\qquad 0<\kappa<1.
}
\tag{1}
\]

Here \(A_{j,\epsilon}=[e^j]S_{\rm mod}(\eta,g_\epsilon)\), \(N\) is finite, and the tail exponent \(L\) can be chosen arbitrarily. The same conclusion holds for the \(3+1\) cut. The proof localizes the **actual scalar cut** in all four switching momenta, and then sums dyadic switching components with their own photon supports. It does not assert that the complete Schwartz-switched first-order state has photon support \(h^0\leq C\epsilon\).

This removes the compact-Fourier-switching restriction from the Hermitian-part conclusion of the preceding note. The packet and perturbative-order restrictions remain. The derivation awaits independent review and does not prove the full fourth-order scattering coefficient or the all-order proposition.

## Independent switching test and the fixed scalar distribution

The finite-cutoff input is stronger than a collection of scalar matrix-element distributions. [Duch's pinned source](../input/arxiv-1906.00940v3/source/ir_problem.tex), Theorem 5.8(C), at the label `eq:S_mod_sym_dist`, states that the polarized coefficients are symmetric operator-valued Schwartz distributions

\[
A_n(\eta;\cdot)\in\mathcal S'(\mathbb R^{4n},L(\mathcal D_1)).
\tag{2}
\]

In particular, for every joint test \(h\in\mathcal S(\mathbb R^{4n})\), \(A_n(h)\Phi\) is a vector in \(\mathcal D_1\subset\mathcal H\), and pairing it with any fixed test vector is continuous in \(h\). Part (B) supplies the finite-cutoff domain action; Part (C) supplies the independent joint tests. These are the finite-cutoff assertions used here. No adiabatic limit is invoked.

For fixed \(\Phi\in\mathcal D_1\), the map

\[
\mathcal S(\mathbb R^{4n})\longrightarrow\mathcal H,
\qquad h\longmapsto A_n(h)\Phi
\tag{3}
\]

is continuous for the positive Fock norm. To see this directly, let \(h_j\to h\) in Schwartz space and \(A_n(h_j)\Phi\to v\) in that norm. For every \(\Xi\in\mathcal D_1\), the operator-valued distribution property and continuity of the Krein pairing give

\[
(\Xi\mid v)=(\Xi\mid A_n(h)\Phi).
\]

Density of \(\mathcal D_1\), nondegeneracy of the Krein pairing, and boundedness of its fundamental symmetry imply \(v=A_n(h)\Phi\). Thus (3) has closed graph; the closed-graph theorem for the Fréchet space \(\mathcal S\) and Hilbert space \(\mathcal H\) gives

\[
\|A_n(h)\Phi\|\leq C_\Phi P_m(h)
\tag{4}
\]

for a finite Schwartz seminorm. This argument would not follow from scalar forms alone without the existence of the vector in (3).

Polarize the degree-three coefficient in its three switching tests; the degree-one coefficient is already linear. For independent tests, define

\[
\mathcal U(h_0,h_{123})
=(A_1(h_0)\Psi\mid A_3(h_{123})\Phi),
\quad
h_0\in\mathcal S(\mathbb R^4),\quad
h_{123}\in\mathcal S(\mathbb R^{12}).
\tag{5}
\]

Equation (4) makes (5) a continuous sesquilinear map. After conjugating the first test variable, the Schwartz kernel theorem identifies it with one fixed scalar tempered distribution \(U\in\mathcal S'(\mathbb R^{16})\). On a tensor product \(h_1\otimes h_2\otimes h_3\), it is the corresponding polarized \(1+3\) cut. The conjugation or momentum reflection prescribed on the bra Fourier test preserves every Schwartz estimate below.

Consequently the actual cut for \(g_\epsilon\) is a pairing of \(U\) with the four independent scaled Fourier switching tests, returned to the same diagonal switch only at the end. This is an identity for the finite-cutoff expression, not an assumption that an independently normalized family of adiabatic limits exists.

There is also a direct source formulation of this last step: the statement below `eq:op_valued_dist` says that products of operator-valued Schwartz distributions in independent variables remain operator-valued Schwartz distributions, by the nuclear theorem. Apply it to the first-order adjoint and the third-order coefficient on their invariant finite-cutoff domain. This gives the same scalar cut distribution after pairing with \(\Psi,\Phi\). The argument (3)–(5) additionally supplies the norm-continuity justification used in the compact-test estimates.

## Removing large actual injection before any output restriction

Choose an even smooth cutoff \(\chi\) supported in a sufficiently small actual-momentum ball of radius \(\delta\), equal to one in a smaller ball. Let

\[
\Xi(q_0,q_1,q_2,q_3)=\prod_{i=0}^3\chi(q_i).
\]

For Fourier tests \(F_i\in\mathcal S(\mathbb R^4)\), write

\[
F_{i,\epsilon}(q)=\epsilon^{-4}F_i(q/\epsilon).
\]

Temperedness of \(U\) gives

\[
\left\langle U,
(1-\Xi)\prod_{i=0}^3F_{i,\epsilon}(q_i)
\right\rangle=O(\epsilon^L)
\tag{6}
\]

for every prescribed \(L\). On the support of \(1-\Xi\), at least one \(|q_i|\) is bounded below by a fixed positive number. Dilation prefactors, derivatives and the finite polynomial weight in a tempered-distribution seminorm cost a fixed power of \(\epsilon^{-1}\). Arbitrarily high Schwartz decay in that variable absorbs it. The other switching factors control the remaining variables and polynomial weights.

Equation (6) concerns the full cut distribution. It therefore includes any high-energy photon component, enlarged massive support, or extra particle component generated by a large injection. No estimate for the global output norm of a separately truncated \(A_3\) is substituted for this argument.

For the retained term, the first-order actual injection is small. Energy positivity and the massive gap imply that its output is confined to the two-electron/one-photon channel, with both massive momenta in one fixed compact set \(\mathcal K_\delta\). Choosing \(\delta\) small compared with the input packet's same-side velocity gap keeps this set separated from massive coincidence. The photon support of a retained dyadic component is described next; the whole retained state need only have \(h^0\leq C\delta\).

## Uniform compact-test estimate

The compact-support argument of [forward-radiative.md](forward-radiative.md) has the following seminorm form. Fix a ball \(B\subset\mathbb R^4\). For four Fourier switching tests \(f_i\in C_c^\infty(B)\), a common scale \(0<\lambda<\lambda_0\), and their dilations \(f_{i,\lambda}(q)=\lambda^{-4}f_i(q/\lambda)\), there are finite \(m,N\) such that

\[
\left|
\mathcal U\bigl(f_{0,\lambda},
f_{1,\lambda}\otimes f_{2,\lambda}\otimes f_{3,\lambda}\bigr)
\right|
\leq C\lambda^{1-\kappa}
(1+|\log\lambda|)^N
\prod_{i=0}^3\|f_i\|_{C^m(B)}.
\tag{7}
\]

The inputs in (7) are independent. No condition \(g_i(0)=1\), or equivalently \(\int f_i=1\), is required for this bound. The first-order cancellation uses the fixed profile normalization \(\widetilde\eta(0)=1\) and the same first-order switch on its microscopic and asymptotic terms. It is linear in that switch. The third-order argument is a power estimate for polarized coefficients, and its finite distribution seminorms apply to arbitrary independent compact tests. Normalization of each test would be inappropriate after dyadic decomposition.

For completeness, the two norm factors giving (7) are

\[
\|A_1(f_{0,\lambda})\Psi\|
\leq C\lambda\|f_0\|_{C^m},
\tag{8}
\]

and, on the first factor's output region,

\[
\|P_\lambda A_3(f_{1,\lambda}\otimes f_{2,\lambda}\otimes f_{3,\lambda})\Phi\|
\leq C\lambda^{-\kappa}(1+|\log\lambda|)^N
\prod_{i=1}^3\|f_i\|_{C^m}.
\tag{9}
\]

Here \(P_\lambda\) restricts the photon energy to \(h^0\leq C\lambda\) and massive momenta to \(\mathcal K_\delta\). It is valid for this compact-test tuple, not for the final full Schwartz state.

The finite-seminorm uniformity in (8) follows from the first-order delta difference. At \(h=\lambda H\), its scaled integrand contains the difference between the exact shell delta \(\delta(2p\cdot(H-Q)+\lambda(H-Q)^2)\) with the shifted packet, and the ray delta \(\delta(2p\cdot(H-Q))\) with the unshifted packet and profile. The energy derivative in \(Q\) is bounded away from zero on the fixed compact support. Taylor expansion of this smooth distribution family gives an \(O(\lambda)\) difference, cancelling the prefactor \(\lambda^{-1}\). Thus the output wave function is bounded by a finite \(C^m\) seminorm, and its photon measure contributes the norm factor \(\lambda\). The QED spinor differences are smooth on the same compact set and obey the same estimate.

For (9), the connected radiative forward block uses the uniform constrained distribution family and transfer-shell sum in the preceding note; the charged one-electron block uses the joint \(s=1\) estimate in a finite test seminorm; the modifier terms use the Cauchy-transform bounds and finite massive derivatives recorded there. At this fixed order there are finitely many terms, so one maximum \(m\) and one finite logarithmic power \(N\) suffice. This explains why (7) controls bounded families of compact tests rather than only one chosen switching function.

## Dyadic decomposition and narrow rescaled test

Choose an even smooth dyadic partition \(\{\theta_R\}\), indexed by \(R=1,2,4,\ldots\), with \(\theta_1\) supported in a fixed ball and, for \(R>1\), \(\theta_R\) supported where \(|Q|\asymp R\). Decompose each retained normalized switching factor as

\[
\chi(\epsilon Q)F_i(Q)
=\sum_R\chi(\epsilon Q)\theta_R(Q)F_i(Q).
\tag{10}
\]

For a four-tuple \(\mathbf R=(R_0,R_1,R_2,R_3)\), set

\[
M=\max_iR_i,\qquad \lambda=\epsilon M.
\]

Express all four factors at this common scale by defining

\[
f_{i,R_i,M,\epsilon}(X)
=M^4\chi(\lambda X)\theta_{R_i}(MX)F_i(MX).
\tag{11}
\]

Then the exact original factor equals

\[
\epsilon^{-4}\chi(q)\theta_{R_i}(q/\epsilon)F_i(q/\epsilon)
=\lambda^{-4}f_{i,R_i,M,\epsilon}(q/\lambda).
\tag{12}
\]

All tests in (11) are supported in one fixed ball \(B\), regardless of the ratios \(R_i/M\). If \(R_i\ll M\), their support is narrow and their derivatives grow. Those losses are explicitly bounded: for every desired Schwartz weight \(L\),

\[
\boxed{
\|f_{i,R_i,M,\epsilon}\|_{C^m(B)}
\leq C_{m,L}\,M^{4+m}R_i^{-L}\,P_{m,L}(F_i).
}
\tag{13}
\]

Each \(X\)-derivative on \(F_i(MX)\) or \(\theta_{R_i}(MX)\) costs at most \(M\); derivatives on the latter also provide harmless \(R_i^{-1}\leq1\). The factor \(M^4\) is the four-dimensional Fourier dilation Jacobian. On the dyadic support, the Schwartz derivatives of \(F_i\) are \(O(R_i^{-L})\). Derivatives of \(\chi(\lambda X)\) cost nonnegative powers of \(\lambda\), bounded uniformly in the localized region. This proves (13), including the arbitrarily narrow-support case.

A nonzero localized tuple has \(\epsilon M\leq C\delta\). Choose \(\delta\) sufficiently small that this upper bound lies below the \(\lambda_0\) in (7). Its first-order output obeys \(h^0\leq C\epsilon R_0\leq C\lambda\), and its massive output stays in \(\mathcal K_\delta\). Thus (7) applies to every tuple, with its own \(\lambda\). No fixed small-photon projection is applied to the sum in advance.

## Uniform summation

Combining (7) and (13) gives

\[
|\mathcal U_{\epsilon,\mathbf R}|
\leq C\epsilon^{1-\kappa}
M^{17+4m-\kappa}
(1+|\log(\epsilon M)|)^N
\prod_{i=0}^3R_i^{-L},
\tag{14}
\]

with fixed switching seminorms absorbed into \(C\). Because \(M\geq1\) and \(\epsilon M<1\), the logarithm is bounded by \(1+|\log\epsilon|\). Group tuples by their maximum \(M\). At least one \(R_i=M\); choose that index in at most four ways. For \(L>0\),

\[
\sum_{R\leq M}R^{-L}\leq C_L
\]

on the dyadic set. Therefore the sum of the right side of (14) is bounded by a constant times

\[
\epsilon^{1-\kappa}(1+|\log\epsilon|)^N
\sum_{M\in2^{\mathbb N_0}}M^{17+4m-\kappa-L}.
\tag{15}
\]

Choose \(L>17+4m-\kappa\), possible because all four switching tests are Schwartz. The series in (15) converges uniformly in \(\epsilon\). The actual localized dyadic sum is finite at each positive \(\epsilon\), so its equality to the localized cut involves no unproved interchange of limits. Equation (15), followed by the tail estimate (6), proves (1).

The same proof allows four different fixed Schwartz switching tests and their bra conjugations. Returning to the original diagonal real switch is a specialization. It also applies to the reversed \(3+1\) pairing after interchanging the fixed states and taking the Krein adjoint.

## Consequence and scope

For the fixed compact two-electron packets and the joint scheme of the preceding note, both \(1+3\) terms in finite-cutoff unitarity vanish for every allowed Schwartz switching function. The source's strong second-order limit therefore gives

\[
\lim_{\epsilon\downarrow0}
(\Psi\mid(A_{4,\epsilon}+A_{4,\epsilon}^*)\Phi)
=-(A_2\Psi\mid A_2\Phi),
\tag{16}
\]

independently of the switching shape. Forward and exchanged-forward transfer are included. The conclusion uses the actual first- and third-order cut pairing, not a substitute with a photon cutoff fixed at \(C\epsilon\).

The scalar tail localization handles all output tails of that pairing. It does not by itself prove a global norm bound for \(A_{3,\epsilon}\Phi\), nor extend the compact massive-packet result to arbitrary Schwartz massive packets. Those stronger statements are unnecessary for (16). The anti-Hermitian fourth-order part, the complete higher-order graph assembly, and the all-order proposition remain unresolved by this estimate.

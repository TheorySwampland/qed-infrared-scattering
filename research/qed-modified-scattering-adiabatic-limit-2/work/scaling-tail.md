# From a local switching point value to a Schwartz point value

For a fixed tempered distribution, convergence under dilation on compactly supported tests already implies convergence on all Schwartz tests. This removes a separate switching-tail problem once a complete fixed coefficient has been identified and its local point value proved. It does not apply directly to a moving output vector or to a region whose defining cutoff itself depends on the adiabatic scale.

The lemma and its applications below are research derivations awaiting independent review. The proof is elementary and does not require an asymptotic expansion of a Feynman integral outside the local switching region.

## Qualitative lemma

Let \(t\in\mathcal S'(\mathbb R^d)\), and define its dilation by

\[
\langle t_\epsilon,\phi\rangle
=\epsilon^{-d}\langle t,\phi(\cdot/\epsilon)\rangle.
\]

Suppose that, for some constant \(c\),

\[
t_\epsilon\longrightarrow c
\quad\text{in }\mathcal D'(\mathbb R^d)
\quad(\epsilon\downarrow0).
\tag{1}
\]

Then

\[
\boxed{t_\epsilon\longrightarrow c
\quad\text{in }\mathcal S'(\mathbb R^d).}
\tag{2}
\]

Convergence means convergence of all pairings; the proof also gives a uniform finite Schwartz seminorm for the dilated family. Subtract the constant distribution and put \(v=t-c\). It suffices to treat a zero limit.

Fix a compact ball \(K\) large enough to contain the unit annulus and the origin. Since \(v_\lambda\to0\) on compact tests, the family \(\{v_\lambda:0<\lambda\leq\lambda_0\}\) is pointwise bounded on \(\mathcal D_K\). The part with \(\lambda\) bounded away from zero is bounded by continuity of dilation. Uniform boundedness on the Fréchet test space gives finite \(m,C\) such that

\[
|\langle v_\lambda,\psi\rangle|
\leq C\|\psi\|_{C^m(K)},
\qquad 0<\lambda\leq\lambda_0,quad\psi\in\mathcal D_K.
\tag{3}
\]

Choose an actual-momentum cutoff \(\chi\), equal to one near zero and supported in a sufficiently small ball. Split

\[
\langle v_\epsilon,\phi\rangle
=\langle v_\epsilon,\chi(\epsilon\cdot)\phi\rangle
+\epsilon^{-d}\langle v,(1-\chi)\phi(\cdot/\epsilon)\rangle.
\tag{4}
\]

The second term is \(O(\epsilon^L)\) for any prescribed \(L\), with a suitable finite Schwartz seminorm of \(\phi\). Indeed, the test is supported away from actual momentum zero. Each derivative and the dilation prefactor cost a fixed inverse power of \(\epsilon\), while arbitrarily high Schwartz decay of \(\phi(q/\epsilon)\) absorbs that cost and the fixed polynomial weight in the seminorm of the tempered distribution \(v\).

For the first term take a smooth dyadic partition \(\theta_R(Q)\), \(R=1,2,4,\ldots\), where \(\theta_1\) is supported in a ball and the other pieces in \(|Q|\asymp R\). Changing variables to \(Q=RX\) gives

\[
\langle v_\epsilon,
\chi(\epsilon\cdot)\theta_R\phi\rangle
=\langle v_{\epsilon R},\psi_{R,\epsilon}\rangle,
\]

\[
\psi_{R,\epsilon}(X)
=R^d\chi(\epsilon R X)\theta_R(RX)\phi(RX).
\tag{5}
\]

Every \(\psi_{R,\epsilon}\) has support in \(K\). A nonzero term with \(R>1\) has \(\epsilon R\leq C_0\operatorname{rad}(\operatorname{supp}\chi)\). Choose the cutoff radius so that this upper bound is at most \(\lambda_0\). For every desired Schwartz weight \(L\),

\[
\|\psi_{R,\epsilon}\|_{C^m(K)}
\leq C_{m,L}R^{d+m-L}P_{m,L}(\phi).
\tag{6}
\]

The factor \(R^d\) is the Jacobian; derivatives of \(\phi(RX)\) cost at most \(R^m\). The normalized annular cutoff has bounded derivatives. Derivatives of \(\chi(\epsilon RX)\) are uniformly bounded because \(\epsilon R\leq\lambda_0\). The remaining factor \(R^{-L}\) comes from Schwartz decay on the annulus. The same bound holds for the ball piece \(R=1\).

Choose \(L>d+m\). Equations (3) and (6) give a summable majorant on the dyadic set, independent of \(\epsilon\). For every fixed \(R\), the actual cutoff equals one on its normalized support for sufficiently small \(\epsilon\), and (1) makes the pairing in (5) tend to zero. Dominated summation proves that the first term of (4) tends to zero. The second term was already negligible. This proves (2).

The argument shows why compact-test convergence alone is enough: its uniform finite derivative order is obtained from uniform boundedness, and the polynomial derivative losses under dilation are absorbed by the Schwartz tail. No uniform bound in an infinite collection of test seminorms is assumed.

## Quantitative version

Suppose instead that the compact-test estimate is known explicitly as

\[
|\langle t_\lambda-c,\psi\rangle|
\leq C\lambda^a(1+|\log\lambda|)^N
\|\psi\|_{C^m(K)},
\qquad 0<\lambda\leq\lambda_0<1,
\tag{7}
\]

where \(a>0\) and \(N\geq0\) are fixed. Equation (5) and the same bound yield

\[
|\langle t_\epsilon-c,
\chi(\epsilon\cdot)\theta_R\phi\rangle|
\leq C\epsilon^a
R^{d+m+a-L}(1+|\log\epsilon|)^N
P_{m,L}(\phi).
\tag{8}
\]

Here \(R\geq1\) and \(\epsilon R<1\), so \(|\log(\epsilon R)|\leq|\log\epsilon|\). Choosing \(L>d+m+a\) makes the sum convergent. The actual-momentum complement can be made smaller than \(\epsilon^a\). Consequently

\[
|\langle t_\epsilon-c,\phi\rangle|
\leq C'\epsilon^a(1+|\log\epsilon|)^N P(\phi)
\tag{9}
\]

for one finite Schwartz seminorm \(P\). The local power and logarithmic loss are retained. The same argument gives bounds with other fixed real powers when only boundedness, rather than convergence, is wanted.

## Application to scattering coefficients

For fixed \(\Psi,\Phi\in\mathcal D_2\subset\mathcal D_1\), the finite-cutoff coefficient in the authoritative problem is a fixed scalar tempered distribution in its independent switching injections. The relevant finite-cutoff source statement is Theorem 5.8(C), label `eq:S_mod_sym_dist`, in [the pinned scattering source](../input/arxiv-1906.00940v3/source/ir_problem.tex). Polarization identifies the joint symmetric kernel before dilation, as in [soft-factor.md](soft-factor.md).

Therefore, once that coefficient has a constant point value on **all compact independent switching tests**, the same point value holds on Schwartz tests. A separate estimate for arbitrary large normalized switching momentum is not an additional mathematical requirement for that fixed scalar coefficient. One still has to prove the local point value; this lemma supplies no soft cancellation.

The same reasoning applies to a finite-cutoff cut pairing when it is first assembled into a fixed scalar tempered distribution. The [forward-cut tail argument](forward-cut-tail.md) constructs precisely such a distribution for the one-plus-three cut and makes the polynomial losses explicit for four separately decomposed switching factors. It illustrates why the complete cut's output tails can be handled without a uniform global norm bound on the third-order state.

For a selected local graph group, the use of this lemma requires identifying its fixed actual-injection distribution. This can often be done with a fixed smooth actual-injection cutoff and a regular hard attachment, but it must be part of the construction. It is not enough that each scale-dependent annular expression is a distribution after its own rescaling. A local graph theorem stated for arbitrary joint compact tests can then be upgraded once its undilated distribution is known to be tempered.

## Boundary of the lemma

The following tasks remain separate:

* A proof only for one normalized diagonal switching function does not establish (1). Independent compact tests must first be recovered, for example by the polarization argument in the switching-point-value note.
* A pairing with a vector that itself changes with \(\epsilon\) need not be the dilation of one fixed distribution. The fixed-kernel property must be proved before using (4).
* An individual inner region, a cutoff such as \(|k|\leq C\epsilon\), or an independently chosen hard/soft partition may depend on \(\epsilon\). Temperedness of an unassembled expression does not remove that dependence.
* Compact massive-packet convergence does not imply convergence for every state in \(\mathcal D_2\). The lemma varies only the switching test; it supplies no uniform massive-momentum or velocity-separation estimate.
* No assertion is made about summing perturbative orders or about a norm limit of the scattering operator.

The reduction is nevertheless useful for the all-order task: after a complete fixed coefficient is assembled, the essential switching problem is local in the actual injection variables. The separate hard, self, and BRST estimates should aim at that local distributional statement, with the fixed-kernel identification recorded explicitly.

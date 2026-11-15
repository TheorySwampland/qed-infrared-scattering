# Soft factor and distributional reduction

The all-order existence clause remains unresolved. This note proves a reduction that is stronger than the sufficient distributional criterion in the previous unit: for each fixed pair of states, convergence for every normalized diagonal switching function is equivalent to a full distributional point value of the symmetric switching-momentum coefficient. No topology on the state domain is added to the proposition.

The derivation is internal to the present investigation and has not undergone independent review. It does not prove a new QED infrared cancellation.

## Source and inherited result

The authoritative target is the [revised proposition](../input/109-qed-modified-scattering-adiabatic-limit.md). The input explicitly excludes reuse of the old sign counterexample.

The pinned [Duch source](../input/arxiv-1906.00940v3/source/ir_problem.tex) supplies the following ingredients.

* Theorem 5.8(C), at source lines 1529–1533, writes every order as a symmetric tempered distribution in the switching momenta.
* Comment (2) after Conjecture 5.12, at lines 1816–1824, relates the desired limit to infrared factorization and identifies the regulator mismatch with classical soft-factor arguments.
* Appendix A, at lines 3627–3635, defines the distributional point value used below.

The read-only [previous soft-convergence note](../../qed-modified-scattering-adiabatic-limit/work/soft-convergence.md) already proves the attachment-order eikonal identity, a toy forest-subtraction estimate, and a restricted one-soft-variable estimate away from propagator poles. Those results are inherited as starting points. They leave the potential region, overlapping soft regions, and the region where a soft momentum is comparable with the switching momentum uncontrolled.

## Equivalence theorem

Fix an order $n\geq1$, a profile, a sector, a scheme, and states $\Psi,\Psi'\in\mathcal D_2$. Let

\[
t(q_1,\ldots,q_n)
=(\Psi\mid S_{\rm mod}^{[n]}(\eta;q_1,\ldots,q_n)\Psi')
\in\mathcal S'(\mathbb R^{4n})
\]

be the symmetric switching-momentum distribution, with the normalization of Theorem 5.8(C). Set

\[
P_\epsilon(g)
=(\Psi\mid[e^n]S_{\rm mod}(\eta,g_\epsilon)\Psi'),
\qquad
g_\epsilon(x)=g(\epsilon x).
\]

The following statements are equivalent for a number $B\in\mathbb C$.

1. For every real $g\in\mathcal S(\mathbb R^4)$ with $g(0)=1$, $P_\epsilon(g)\to B$.
2. $t(\epsilon q_1,\ldots,\epsilon q_n)\to B$ in $\mathcal S'(\mathbb R^{4n})$, where the right side is the constant distribution.

In the second statement the convention is that a constant $B$ acts on a test function $\Phi$ by $B\int d^{4n}q\,\Phi(q)/(2\pi)^{4n}$. Equivalently, using ordinary Lebesgue measure in the distribution pairing just moves these fixed Fourier factors into the test function.

The implication $2\Rightarrow1$ follows immediately by testing with $\prod_i\widetilde g(-q_i)$ and using $\int d^4q\,\widetilde g(-q)/(2\pi)^4=g(0)$.

### Extension from normalized switching

Every coefficient at order $e^n$ is homogeneous of degree $n$ in $g$. This holds for the whole modified product: a linear-current insertion has degree one in both $e$ and $g$, and a Coulomb insertion has degree two in both. Thus $P_\epsilon$ is a continuous homogeneous polynomial of degree $n$ on the real Schwartz space.

For a real $g$ with $g(0)\ne0$, homogeneity and hypothesis 1 give

\[
P_\epsilon(g)=g(0)^nP_\epsilon\bigl(g/g(0)\bigr)
\longrightarrow B g(0)^n.
\]

If $h(0)=0$, fix any real $g_*$ with $g_*(0)=1$. The polynomial in a real parameter $z$,

\[
z\longmapsto P_\epsilon(g_*+zh),
\]

has degree at most $n$. Its values at any $n+1$ distinct real numbers converge to the same number $B$. Inverting the fixed Vandermonde matrix proves that all its nonconstant coefficients tend to zero. Its top coefficient is $P_\epsilon(h)$, so $P_\epsilon(h)\to0$. We have therefore established

\[
P_\epsilon(g)\longrightarrow B g(0)^n
\]

for every real Schwartz function, without any normalization restriction.

### Polarization

Let $A_\epsilon$ be the symmetric continuous $n$-linear form with diagonal $P_\epsilon$. The finite-difference polarization identity gives

\[
A_\epsilon(g_1,\ldots,g_n)
=\frac1{n!}\sum_{I\subseteq\{1,\ldots,n\}}
(-1)^{n-|I|}
P_\epsilon\left(\sum_{i\in I}g_i\right).
\]

Consequently,

\[
A_\epsilon(g_1,\ldots,g_n)
\longrightarrow B\prod_{i=1}^n g_i(0).
\]

Complexification extends this to arbitrary complex Schwartz functions. Because the Fourier transform is an automorphism of the Schwartz space, this is precisely convergence of $t(\epsilon\cdot)$ on every elementary tensor test function and hence on every finite sum of such tensors.

### Uniform bound and completed test space

Convergence on tensor tests alone must not be confused with convergence on all Schwartz tests. The required uniform bound follows from the Baire argument below.

For each tuple $(g_1,\ldots,g_n)$, the numbers $A_\epsilon(g_1,\ldots,g_n)$ are bounded for $0<\epsilon\leq1$. Their boundedness near zero follows from their limit, and their boundedness on each compact subinterval of $(0,1]$ follows from continuity of dilation in the Schwartz space. Define the closed sets

\[
E_M=\left\{(g_1,\ldots,g_n):
\sup_{0<\epsilon\leq1}|A_\epsilon(g_1,\ldots,g_n)|\leq M\right\},
\qquad M\in\mathbb N.
\]

They cover the Fréchet space $\mathcal S(\mathbb R^4)^n$. By the Baire theorem, some $E_M$ has interior and therefore contains a product of neighborhoods centered at functions $a_1,\ldots,a_n$. Taking an $n$-fold finite difference in these neighborhoods yields

\[
|A_\epsilon(u_1,\ldots,u_n)|\leq2^nM
\]

whenever each $u_i$ lies in a suitable fixed neighborhood of zero. Rescaling the $u_i$ produces continuous Schwartz seminorms $p_i$ and a constant $C$, independent of $\epsilon$, such that

\[
|A_\epsilon(g_1,\ldots,g_n)|
\leq C\prod_{i=1}^np_i(g_i).
\]

The completed projective tensor product of $n$ Schwartz spaces is the Schwartz space on the product. This identifies the displayed bound with equicontinuity of the family $t(\epsilon\cdot)$ on $\mathcal S(\mathbb R^{4n})$. Equivalently, one may expand a general test function in product Hermite functions: its coefficients decay faster than every polynomial, while each fixed Schwartz seminorm of a Hermite function grows at most polynomially, so the displayed bound makes the expansion uniformly summable in $\epsilon$.

Finite sums of tensor tests are dense. Approximate a general test function by such a sum, use equicontinuity to bound the approximation error uniformly in $\epsilon$, and then use the established limit on the finite sum. This proves statement 2.

The theorem concerns each fixed state pair separately. Its constants can depend on the states, profile, sector, order, and scheme. It does not introduce a uniformity requirement absent from the target.

## Consequence for the all-order route

For the exact symmetric coefficient, the full Schwartz-distribution point-value target is an equivalent formulation of clause (1), rather than merely a sufficient strengthening. The distinction does not make soft estimates easier, but removes a possible ambiguity about whether diagonal switching tests permit additional singular behavior invisible to a general switching-momentum test.

The result also gives joint switching independence: at a fixed order one may use different real switching functions at the $n$ symmetrized insertion slots, each with value one at the origin, and obtain the same limit $B$. This follows from polarization; it does not assume an unsymmetrized graph-by-graph limit.

The use of the full modified coefficient is essential. Neither a single Feynman graph nor an arbitrary selected attachment ordering need have a point value. A proof still has to show the required cancellation in the complete coefficient before applying this criterion.

## External soft leg

For a massive on-shell momentum $p$ in a compact set and a future null momentum $k=r(1,\omega)$, there is a uniform $c>0$ such that

\[
p\cdot k=r(p^0-\vec p\cdot\omega)\geq cr.
\]

Therefore a single eikonal photon factor obeys $|p^\mu/(p\cdot k)|\leq C/r$. Since

\[
d\mu_0(k)=\frac{r\,dr\,d\omega}{2(2\pi)^3},
\]

this factor is locally integrable when paired with a bounded smooth photon wavefunction. A product of such factors for independent external photon momenta is also locally integrable by the product estimate. Squaring one factor would instead give a logarithmic radial integral. This is a concrete simplification provided by the proposition's form formulation.

This observation only treats independent external soft legs on a massive momentum compact set. It does not control virtual soft loops, coincident angular or threshold singularities in a hard subamplitude, large massive momenta, or poles in switching-dependent propagators. A uniform Schwartz estimate is still required to pass from compact massive momentum support to every permitted wavefunction.

## Remaining obstacle

The old forest-subtraction target remains the leading constructive route. The first missing calculation is a complete one-virtual-soft correction to a nonzero hard $e^2$ scattering coefficient at order $e^4$, retaining the switching momenta and every relevant Dollard-product term. It must include the potential region and self-energy normalization, rather than only the region away from propagator poles. At order $e^6$, one must then control both singly soft and jointly soft regions for two exchanges.

Neither classical exponentiation nor the proved distributional equivalence supplies these estimates. No affirmative all-order conclusion or counterexample follows from the present note.

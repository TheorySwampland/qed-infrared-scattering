# Schwartz tail for the one-soft remainder

The pole-inclusive local estimate in [one-soft-boundary.md](one-soft-boundary.md) extends from compactly supported switching tests to Schwartz switching tests, provided the smooth hard factor has polynomially bounded derivatives in its switching variables. The key is a polynomial seminorm bound on dyadic switching-momentum annuli. No transversality constant at $t=0$ is assumed uniform on an unbounded set of switching variables.

This is a constructive extension of the specified model-kernel lemma. Its derivation has not undergone independent review. It does not identify the model kernel with the complete modified QED coefficient.

## Assumption

Use the momenta, signs, prescriptions, and kernel $\Delta_\epsilon$ from [the local lemma](one-soft-boundary.md). The pair $(p_1,p_2)$ ranges over a fixed compact subset of $H_m^2$ disjoint from the diagonal. Write $Q=(Q_1,Q_2)\in\mathbb R^8$.

Replace the original compact-support assumption on $F$ by

\[
F\in\mathcal S(\mathbb R^8).
\]

Assume that $h(k,q_1,q_2)$ is supported in a sufficiently small fixed compact set in $k$, and that every derivative needed below has at most polynomial growth in $(q_1,q_2)$, uniformly on this $k$ support. It is sufficient to assume polynomial growth for all derivatives; compact support in $q$ is a stronger admissible choice. A merely smooth hard factor without a growth condition cannot be paired with every Schwartz switching test.

The small upper bound on $|k|$ can be chosen using only the compact velocity set and a fixed neighborhood of zero in the scaled variables $tQ$, independently of the particular Schwartz function $F$.

## Polynomial distribution bound

On the fixed outer annulus $1/2\leq|K|\leq2$, set

\[
w_i=\sigma_iK+tQ_i,\qquad
u_i=2p_i\cdot w_i+r w_i^2,
\]

\[
T_{r,t}
=\frac1{K^2+i0}\prod_{i=1}^2\frac1{u_i+i0},
\qquad 0\leq r\leq r_0,\quad0\leq t\leq1.
\]

Let $\theta_R(Q)$ be a smooth dyadic partition on $|Q|\asymp R$, $R=1,2,4,\ldots$, with the first term covering a ball. For each fixed finite number of parameter derivatives there are integers $M,N$ and a constant $C$, independent of $R,r,t$, such that

\[
\left|\left\langle
\partial_r^a\partial_t^bT_{r,t},\phi_R
\right\rangle\right|
\leq C R^M
\max_{|\alpha|\leq N}\|\partial_{K,Q}^{\alpha}\phi_R\|_\infty
\tag{1}
\]

whenever $\phi_R$ is supported on the stated $K$ annulus and a fixed enlargement of the $Q$ annulus. It suffices for the remainder argument to use $a\leq1$ and continuity in $t$.

### Small shifted variable

Choose a fixed sufficiently small $\delta>0$ and a smooth partition separating $|tQ|\leq2\delta$ from $|tQ|\geq\delta$. In the first region $w_i$ stays in a fixed compact set, even though $Q$ itself can be large.

At $r=0$, a photon pole cannot meet either massive pole if $\delta$ is small: on the null cone in the $K$ annulus, $|p_i\cdot K|$ has a positive lower bound uniform on the compact velocity set. At a simultaneous pair of massive poles, their $K$ differentials are perturbations of $2\sigma_i p_i$ and are independent because the velocities are separated. Small fixed $r_0$ preserves these statements.

A finite collection of coordinate charts in the compact variables $(K,tQ,p_1,p_2)$ therefore suffices. Near a photon pole, only its defining function is singular; near one or two massive poles, choose the corresponding one or two $K$ components as coordinates. The remaining factors are smooth in the respective charts. This is exactly the local coordinate argument of the compact-support lemma, applied to the bounded shifted variables rather than to bounded $Q$.

Derivatives in $r$ have bounded coefficients on this compact set. Derivatives in $t$ can bring down factors of $Q$, bounded by powers of $R$ on the dyadic annulus. The $Q$ volume and differentiation of the partitions also cost at most powers of $R$. This proves (1) in the small-shift region.

### Large shifted variable

On the other part of the $Q$ annulus,

\[
|tQ|\geq\delta
\quad\Longrightarrow\quad
t\geq c/R.
\tag{2}
\]

This lower bound, rather than a uniform positive lower bound on $t$, supplies the missing quantitative control.

Localize each massive boundary value into a neighborhood $|u_i|\leq u_*$ of its pole and a smooth complement, where $u_*>0$ is fixed and $r_0u_*<m^2/2$. On the pole neighborhood,

\[
(p_i+r w_i)^2=m^2+r u_i\geq m^2/2.
\]

Consequently,

\[
|p_i^0+r w_i^0|\geq m/\sqrt2,
\qquad
\left|\frac{\partial u_i}{\partial Q_i^0}\right|
=2t|p_i^0+r w_i^0|
\geq c_m/R.
\tag{3}
\]

Keep $K$ as a coordinate, and independently replace $Q_i^0$ by $u_i$ for every massive factor whose pole neighborhood is present. The positive- and negative-energy sheets are covered separately. There are only two such branches per massive factor. Equation (3) bounds the inverse Jacobian by a power of $R$.

All derivatives of $u_i$ in the original variables are polynomials in $(K,Q,r,t,p_i)$. Implicit differentiation therefore shows that the inverse coordinate maps and Jacobians have derivatives bounded by powers of $R$ on these supports. For example,

\[
\partial_r Q_i^0
=-\frac{w_i^2}{2t(p_i^0+r w_i^0)}
\]

has only polynomial loss in $R$. This implicit formula avoids introducing artificial inverse powers of $r$ from an explicit quadratic formula. Higher derivatives introduce further powers of the same nonzero Jacobian and polynomial numerators, hence remain polynomially bounded in $R$.

In these coordinates the singular distribution is a fixed tensor product of the photon boundary value in $K$ and one-variable massive boundary values in the selected $u_i$. The $u_i$ supports are fixed compact sets. The remaining $Q$ coordinates range over sets of polynomial volume in $R$. Its finite distribution order, together with the polynomial chart bounds, proves (1). On the complement of a massive pole neighborhood, that factor is an ordinary smooth function with polynomially bounded derivatives, so the same estimate applies.

The argument also covers the region where a second, negative-energy massive sheet first enters a large $Q$ annulus. Such a sheet can escape to infinity as $r\to0$, but the chart bound is polynomial in its location and the Schwartz test suppresses that location. No inverse power of $r$ is required in (1).

## Summation over the switching tail

For $F\in\mathcal S(\mathbb R^8)$ and a smooth test factor $H$ with polynomially bounded derivatives, the test

\[
\phi_R(K,Q)=\theta_R(Q)F(Q)H(K,Q)
\]

satisfies, for every $L$, a bound of the form

\[
\max_{|\alpha|\leq N}\|\partial^\alpha\phi_R\|_\infty
\leq C_L R^{-L}p_L(F),
\]

where $p_L$ is a finite Schwartz seminorm and the growth exponent of $H$ has been absorbed by increasing $L$. Choose $L>M+1$ in (1). The resulting geometric series in $R$ converges uniformly in $(r,t)$, also after the finitely many parameter derivatives used above.

Thus $T_{r,t}$ is a smooth distribution family when tested against Schwartz functions in $Q$ and compactly supported smooth functions in $K$. In particular,

\[
T_{r,t}-T_{0,t}
=r\int_0^1(\partial_rT)_{sr,t}\,ds
=O(r)
\tag{4}
\]

in a fixed Schwartz test-function seminorm, uniformly for $0\leq t\leq1$. The outer-scale $O(r)$ shell estimate from the local lemma therefore holds after integrating all Schwartz switching tails.

For the application, $H$ contains the dyadic $K$ cutoff and $h(rK,rtQ_1,rtQ_2)$. Its required seminorms have polynomial growth in $Q$, uniformly for the allowed parameters, by the stated assumption on $h$.

## Inner scale

For $k=\epsilon K$ with $K$ in a fixed ball, including $K=0$, the massive factors have defining functions

\[
v_i=2p_i\cdot(\sigma_iK+Q_i)
+\epsilon(\sigma_iK+Q_i)^2.
\]

The same massive-pole coordinate construction applies with $t=1$. Near a massive pole,

\[
|\partial_{Q_i^0}v_i|
=2|p_i^0+\epsilon(\sigma_iK^0+Q_i^0)|\geq c_m.
\]

Retaining $K$ as a coordinate leaves the full photon distribution $(K^2+i0)^{-1}$ untouched, so its critical point at $K=0$ causes no coordinate degeneration. On each dyadic $Q$ annulus the coordinate derivatives again have polynomial bounds. Summation against Schwartz $F$ gives a smooth family in $\epsilon$ at zero and hence an $O(\epsilon)$ difference from the eikonal product in a fixed Schwartz seminorm.

The kernel scaling $\epsilon^{-4}$ cancels the measure $d^4k=\epsilon^4d^4K$ as in the local lemma. The complete inner contribution remains $O(\epsilon)$ after including the Schwartz tails.

## Conclusion and limitation

With the growth assumption above, the pairing

\[
\left\langle\Delta_\epsilon,
F(Q_1,Q_2)h(k,\epsilon Q_1,\epsilon Q_2)\right\rangle
\]

has a finite limit for every Schwartz $F$. Its dependence on $F$ is only through $\int F$: outside any fixed small ball in $k$, the distribution family converges to one independent of $Q$, while the outer and inner bounds make the small-ball contribution uniformly $O(\delta)$.

This removes the compact-switching-support restriction for this kernel. It also establishes uniformity sufficient to pass through Schwartz approximations, rather than taking a compact cutoff after the adiabatic limit without a bound.

The independent switching injections, separated compact massive velocities, and smooth hard factor remain essential hypotheses of the present argument. A correlated insertion constraint, a singular hard subgraph, a self-energy configuration with coincident velocities, or a second nested soft loop requires additional work. Matching the complete QED graph and Dollard-product sum to this model remains a separate unresolved step.

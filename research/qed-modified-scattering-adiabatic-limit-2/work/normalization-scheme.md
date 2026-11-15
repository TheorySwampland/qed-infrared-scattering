# Multivariate mass normalization and serial attachment

The classical mass-normalization result supplies a bound in independent switching variables, not merely a statement about a translation-invariant function \(\Sigma(p)\). For a mass-normalized reduced electron kernel at an on-shell base momentum, that bound gives \(O(\epsilon^\delta)\), with \(\delta<1\) arbitrarily close to one. If the total injection of a self block remains independent of its relative injections, attaching one serial electron propagator costs only one power of \(\epsilon^{-1}\). This yields useful power bounds for attached and sequential self blocks, but does not identify their finite switched parts with the Weyl factors.

The source identification and the derived attachment lemmas below await independent review. They do not prove the full scattering conjecture. A separate distinction is necessary between the known central scheme and a scheme with an on-shell electron mass condition.

## Primary source input

[Blanchard–Seneor, 1975](https://www.numdam.org/article/AIHPA_1975__23_2_147_0.pdf), journal pp. 176, 178–179, 186–187, defines reduced kernels by removing their total momentum delta. Its induction A′1, equations (II.4.7)–(II.4.8), concerns all independent remaining injections. Sections 4.4–4.5 close that induction and normalize the electron mass. Their matrix convention subtracts both invariant coefficients in \(\Sigma(p)=\slashed p\Sigma_1(p^2)+\Sigma_2(p^2)\) at \(p^2=m^2\). The base momentum ranges over \(0<p^2\leq m^2\), \(p^0>0\); no estimate for base momenta above that region is asserted. The source does not use gauge conditions in this argument.

In our notation, for \(d=4(n-1)\), the usable estimate is

\[
|\langle u_p,\phi\rangle|
\leq A(p)\left|\int\phi\right|
+C\sum_{|\alpha|\leq M}
\sup_q |q|^{d+|\alpha|+\delta}|\partial^\alpha\phi(q)|,
\qquad
A(p)\leq C_\theta|p^2-m^2|^\theta,
\tag{1}
\]

where \(u_p(q)=t_r(p+q_1,q_2,\ldots,q_{n-1})\), tests have sufficiently small compact support, and constants are uniform on the indicated compact base-momentum sets. The spinor norm is understood. The exponents \(\delta,\theta\) can be chosen below and sufficiently close to one at each fixed order. This is the multivariate input used below; its equation and page references should not be replaced by a citation to a one-variable on-shell limit alone.

## Derived scaling lemma

For \(\phi_\epsilon(q)=\epsilon^{-d}\phi(q/\epsilon)\), the weighted seminorm on the right of (1) scales as \(\epsilon^\delta\). At \(p\in H_m\), \(A(p)=0\), and therefore

\[
|\langle u_p(\epsilon\cdot),\phi\rangle|
\leq C\epsilon^\delta P_M(\phi).
\tag{2}
\]

This is a finite-seminorm distribution estimate uniform on compact on-shell \(p\). The variables \(q_1,\ldots,q_{n-1}\) remain independent and can have either energy sign. Keeping the base point \(p\) on shell does not set the shifted argument \(p+\epsilon q_1\) on shell. In particular, it does not remove the threshold cut reached by that shifted argument.

The extraction of the constant term can also be justified directly from the seminorm structure. Suppose an unnormalized kernel obeys the first inequality in (1) with a bounded constant coefficient. Choose \(h\in C_c^\infty\) with \(\int h=1\) and set \(h_a(q)=a^{-d}h(q/a)\). Applying the bound to \(h_a-h_b\) shows that \(\langle u_p,h_a\rangle\) has a limit \(L(p)\). Applying it to \(\phi-(\int\phi)h_a\) and sending \(a\to0\) gives

\[
\left|\langle u_p,\phi\rangle-L(p)\int\phi\right|
\leq C P_{\delta,M}(\phi).
\tag{3}
\]

A local linear polynomial has the same remainder bound for \(\delta<1\): on a fixed small ball, \(\int |q||\phi(q)|dq\) is controlled by \(P_{\delta,0}(\phi)\), since its radial comparison is \(\int_0^R r^{-\delta}dr<\infty\). Thus subtracting the Lorentz-covariant polynomial that removes the on-shell constant preserves the positive-power remainder. This explains how the multivariate estimate is retained; mere pointwise vanishing of \(L(p)\) would not by itself imply (2).

Equation (2) controls simultaneous switching scaling. It is not an estimate for every nested soft subregion, and it does not specify the coefficient of \(\epsilon\log\epsilon\), the absorptive prescription of a finite term, or its dependence on ratios of injections.

## One serial propagator

Consider a two-open-fermion block with \(n\) interaction vertices. Route the external on-shell momentum \(p\) into its first endpoint. Write its actual vertex injections as \(\epsilon Q_j\), and make the invertible linear change

\[
A=(Q_1,\ldots,Q_{n-1}),\qquad
B=\sum_{j=1}^nQ_j.
\tag{4}
\]

The numerical reduced kernel depends on \(A\) through \(u_p(\epsilon A)\); translation invariance assigns \(B\) to the momentum entering the adjacent serial propagator. Its scalar denominator is

\[
\frac1{(p+\epsilon B)^2-m^2+i0}
=\frac1\epsilon\frac1{2p\cdot B+\epsilon B^2+i0}.
\tag{5}
\]

On compact \(B\) support, \(B^0\mapsto2p\cdot B+\epsilon B^2\) has derivative bounded away from zero, uniformly for compact on-shell \(p\) and small \(\epsilon\). The second factor of (5) is consequently a bounded smooth family of distributions in \(B\). Its Dirac numerator is a smooth multiplier.

The crucial fact is that \(A\) and \(B\) are independent. Apply the serial distribution to a joint test \(\Phi(A,B)\) first. Its finite derivative seminorms as a test in \(A\) are bounded by finitely many seminorms of \(\Phi\). Equation (2) then gives

\[
\boxed{
u_p(\epsilon A)\,
\frac{i(\slashed p+\epsilon\slashed B+m)}
{(p+\epsilon B)^2-m^2+i0}
=O_{\mathcal D'}(\epsilon^{\delta-1}).
}
\tag{6}
\]

This is a tensor-product argument followed by a smooth coordinate change, not multiplication of two singular distributions in the same variable. A smooth compact hard factor, including correlated switching tests produced by (4), is allowed in \(\Phi\). An additional singular hard kernel is not covered.

The estimate is weaker than convergence. With \(\delta=1-\kappa\), it permits a loss \(\epsilon^{-\kappa}\), although \(\kappa\) may be arbitrarily small at fixed order. It is already useful for a term carrying an additional explicit derivative-switching factor \(\epsilon\).

## Sequential disjoint block

Suppose \(r\) renormalized two-open-fermion blocks occur in series, with no overlapping numerical block kernels. Let \(A_j\) be the relative injections of block \(j\), \(B_j\) its total, and \(C_j=B_1+\cdots+B_j\). Its incoming base momentum is \(p+\epsilon C_{j-1}\). Rather than applying the source theorem at that potentially off-shell base point, absorb the shift into its first relative variable:

\[
A'_{j,1}=A_{j,1}+C_{j-1},\qquad
A'_{j,l}=A_{j,l}\quad(l>1).
\tag{7}
\]

The block kernel now has the form \(u_{j,p}(\epsilon A'_j)\), with the same on-shell base \(p\). The transformation \((A_j,B_j)\mapsto(A'_j,C_j)\) is triangular and invertible. All \(A'_j\) remain independent of all serial totals \(C_j\). Rectify the energy coordinate of each \(C_j\) separately as in (5). The finite spinor matrix sum then gives

\[
\text{sequential block product}
=O_{\mathcal D'}\!\left(\epsilon^{\sum_{j=1}^r\delta_j-r}\right).
\tag{8}
\]

For a fixed finite chain, choose the exponents close enough to one that \(\sum_j(1-\delta_j)<1\). Multiplication by an extra \(\epsilon\) then makes (8) vanish. This is a genuinely multivariate serial-chain consequence; it does not replace the block kernels by their zero-switching values before their serial poles are tested.

The argument does not apply directly to overlapping self subgraphs, blocks coupled by another singular loop variable, or current insertions with a different external structure. Nor does it prove that an entire BRST insertion decomposes into this chain class.

## Schwartz switching in the independent-variable lemma

For the block/serial products just described, the same bounds extend to Schwartz switching tests. This does not require a global off-shell mass-shell estimate. Before dilation, each reduced numerical kernel is tempered in its relative variables and each free serial propagator is tempered in its independent total variable. Their tensor product, followed by the fixed triangular transformations above, is a tempered distribution in all actual injections.

Localize all actual relative and total injections to a sufficiently small fixed neighborhood of zero. The complement contributes \(O(\epsilon^L)\) for every prescribed \(L\), by the ordinary finite-seminorm tempered localization argument. On the retained part, the tests of (1) are compactly supported in actual variables even when their normalized variables range to \(O(\epsilon^{-1})\). Rescaling its explicit weighted seminorm still gives \(\epsilon^\delta\) times a finite Schwartz seminorm; derivatives of the fixed actual-injection cutoff give only nonnegative powers of \(\epsilon\).

For each serial total, use the global cutoff extension of its energy coordinate from [the self-energy tail estimate](self-energy-tail.md): it agrees with \(2p\cdot B+\epsilon B^2\) on the retained region and transforms Schwartz tests uniformly, with polynomial derivative bounds. Applying these serial factors first preserves the weighted relative-variable seminorm needed in (1). Thus (6) and (8) retain their powers for arbitrary Schwartz switching tests, still on compact on-shell base momenta and with a smooth localized hard factor.

This extension uses the tensor structure, not multiplication of unrelated tempered distributions. If another subgraph constrains the relative and total variables, or contributes a singular hard factor on them, that argument no longer applies without a new product/pushforward estimate.

## Tangential regularity from covariance

For the covariant two-endpoint numerical kernel, the base point's limited normal regularity does not prevent smooth dependence along the positive mass shell. Let \(p_0=(m,\mathbf0)\), and choose the smooth canonical boost \(\Lambda_p p_0=p\), with its spin lift \(S_p\). The reduced kernel obeys the distributional covariance relation

\[
u_p(A)=S_p\,u_{p_0}(\Lambda_p^{-1}A)\,S_p^{-1},
\tag{9a}
\]

with the corresponding finite-dimensional tensor factors if uncontracted photon indices are retained. Every relative four-momentum is transformed by the same Lorentz transformation; omitting the total momentum delta causes no extra determinant factor.

The pullback of a distribution by this smooth family of invertible linear maps depends smoothly on \(p\). Tangential derivatives act on the smooth representation matrices and on test functions through linear vector fields \(A^\mu\partial_{A^\nu}\). Dilation by \(\epsilon\) commutes with the linear pullback. Therefore, on any compact \(K\subset H_m\), for every fixed finite number of tangential derivatives,

\[
\sup_{p\in K}
\bigl|\langle \partial_p^\beta u_p(\epsilon\cdot),\phi\rangle\bigr|
\leq C_{K,\beta}\epsilon^\delta P_{K,\beta}(\phi).
\tag{9b}
\]

The derivative raises the required finite test seminorm but does not lose an \(\epsilon\) power. This statement concerns derivatives along \(H_m\); it makes no differentiability claim in the normal variable \(p^2-m^2\).

As a consequence, a finite-order hard distribution depending only on these external tangential variables can act after the relative injection variables have been tested, while preserving the same \(\epsilon^\delta\) bound on compact external support. It is not a product theorem for a hard distribution singular in the relative injection variables themselves. Canonical boost matrices and their derivatives have polynomial growth in energy, which gives a route to global wave-packet bounds; the actual-injection localization and its shrinking boosted radius still have to be included in such a global argument.

## Full matrix versus projected mass normalization

The clean form of (2) uses the full-matrix normalization described in the primary source. It is stronger than only requiring the physical positive-energy projection of the self energy to vanish. It does **not** impose a derivative condition at the electron mass shell; the logarithmic derivative problem remains.

At one fixed renormalization step, with lower products held fixed, a projected-mass-zero choice can differ from the full-matrix-zero choice by a local kinetic polynomial

\[
c(\slashed k-m).
\]

For \(k=p+\epsilon A_1\), its product with the adjacent serial numerator obeys

\[
(\slashed p-m)(\slashed p+m)=0,
\]

so

\[
c(\slashed p+\epsilon\slashed A_1-m)
(\slashed p+\epsilon\slashed B+m)=O(\epsilon)
\]

as a matrix on compact injection sets. After (5) its contribution is bounded, and does not worsen (6). The analogous identity holds when the serial numerator is on the left. This fixed-step algebra does not prove an all-order comparison after lower-order counterterms have also been changed: those changes create nonlocal insertions at later orders and must be tracked by the normalization induction.

## Local Ward freedom

There is no elementary Ward obstruction to the scalar mass constant. Let

\[
\Delta_n(x)=\prod_{i<n}\delta(x_i-x_n)
\]

and change a self-energy numerical product with charged endpoints \(\slashed A\psi\) and \(\bar\psi\slashed A\) by \(c\mathbf1\Delta_n\). Its Ward contact variation is

\[
c\mathbf1\,[ -\delta(y-x_1)+\delta(y-x_n)]\Delta_n=0.
\tag{9}
\]

This identity holds before any switching momentum is set to zero. A derivative counterterm is different. In an amputated momentum convention, a finite change \(\Delta\Sigma(p)=a+b\slashed p\) has Ward difference

\[
\Delta\Sigma(p+k)-\Delta\Sigma(p)=b\slashed k;
\]

the scalar \(a\) drops out, while the kinetic coefficient is linked to a local current/vertex term proportional to \(b\gamma^\mu\), with the fixed convention's overall factors retained.

[Dütsch–Fredenhagen, Appendix B](https://arxiv.org/abs/hep-th/9807078v2), especially (B.18)–(B.25), provides the corresponding local Ward-anomaly correction mechanism and explains why the single-current self-energy/vertex identity permits the required permutation symmetry. Equations (9) and its kinetic variant describe local normalization freedom; they do not themselves prove that an entire infrared induction survives every finite redefinition.

## Central normalization is a different condition

The pinned [weak-adiabatic source](../input/arxiv-1801.10147v2/source/weak_adiabatic.tex), labels `norm:gc`, `norm:qed_spinor`, `eq:one_A2`, and `eq:proof_ward`, constructs full central normalization and proves its compatibility with the standard axioms, including N.FE and N.W. The full central QED condition fixes all sub-polynomial products at zero external momenta. In particular, its self-energy composite has zero-momentum IR index two and its constant normalization is already fixed.

Consequently that theorem must not be cited as saying that the very same fully central charged scheme can subsequently be given an independent on-shell mass condition without change. The [scattering source](../input/arxiv-1906.00940v3/source/ir_problem.tex), labels `eq:renormalizaion_conditions_t` and `eq:renormalizaion_conditions_s`, instead proposes pure-photon/vacuum central conditions together with an on-shell electron condition, and leaves a wave-function normalization choice. Its derivative-only zero-momentum condition on the self-energy composite leaves the constant slot available.

The scalar mass freedom (9), the linked kinetic/current freedom, and the primary mass-normalization induction show that a simple incompatibility argument is not available. The subsequent [joint-normalization construction](joint-normalization.md) develops a combined induction: it strengthens the connected photon index, preserves the field equation, imposes unitarity before the on-shell mass subtraction, and confines the relative Ward repair to the constant charged vertex. That new synthesis awaits review. The weak Green-function theorem alone does not supply this identification and in any case supplies no dressed scattering limit.

## Reusable conclusion

The secure analytical input is the all-order, independently switched mass-shell estimate (1)–(2) in the source's normalized electron kernel class. The new usable consequences are the independent-total serial bound (6), the disjoint-chain bound (8), and their stability under a fixed-step projected-mass-zero kinetic change. These estimates can assist power bounds and BRST remainders. They do not determine finite switched self/Weyl matching, control overlapping soft regions, or establish any of the full scattering clauses without the remaining graph and scheme arguments.

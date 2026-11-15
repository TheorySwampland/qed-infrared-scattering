# Schwartz switching for the self-ray group

The local self-ray convergence result in [self-energy.md](self-energy.md) extends from compact Fourier switching support to every real Schwartz switching function with \(g(0)=1\). The massive wave packets and hard-transfer support remain compact and separated as in that result. The extension uses a uniform Schwartz-distribution expansion of the mass-normalized serial block and a Schwartz bound for the actual profile convolution. No extra hypothesis on the switching tail is needed.

The derivation below is an exploration result awaiting independent review. It strengthens the switching scope of the self-ray group; it does not remove the external momentum restrictions or prove all-order convergence.

## Localize the actual injection

Let \(q=(q_1,\ldots,q_n)\) denote the actual switching momenta, and choose \(\chi\in C_c^\infty\) equal to one on a neighborhood of \(q=0\). Its support is chosen small enough that the compact external wave-packet charts, hard-transfer bounds, and positive-energy branches used in the self-energy calculation remain valid.

For a tempered coefficient distribution \(t\), the contribution

\[
\left\langle t(q),(1-\chi(q))\prod_j
\epsilon^{-4}\widetilde g(q_j/\epsilon)\right\rangle
\]

is \(O(\epsilon^L)\) for every prescribed \(L\). To see this, use a finite tempered-distribution seminorm. On the support of \(1-\chi\), at least one component of \(q\) has size bounded below, while differentiation and the displayed prefactors cost only a fixed power of \(\epsilon^{-1}\). The Schwartz decay in that component absorbs any such power. This is the same localization used in the source's Lemma 6.2.

This applies to the finite set of fixed-state coefficient distributions occurring here. Thus kinematically forbidden spectator terms still disappear: their support is absent in a fixed neighborhood of actual \(q=0\), and their contribution for a Schwartz switching function comes only from the rapidly vanishing complement. Exact compact support of \(\widetilde g\) is unnecessary for that exclusion.

After \(q=\epsilon Q\), the retained tests have the form

\[
F(Q)\chi(\epsilon Q)H(\epsilon Q,z),
\tag{1}
\]

where \(F\) is a product of Schwartz switching transforms, \(z\) denotes compact external chart variables, and the localized hard factor \(H\) has bounded derivatives. This is a uniformly bounded Schwartz family in \(Q\), with bounds in finite seminorms of \(F\). Linear transformations such as \((Q_1,Q_2)\mapsto(A,B)=(Q_1,Q_1+Q_2)\) preserve this statement.

## Global coordinate extension

Fix \(p\) in the compact massive-momentum set. In the physical local region, the loop and serial off-shell coordinates are

\[
a_\epsilon=2p\cdot A+\epsilon A^2,
\qquad b_\epsilon=2p\cdot B+\epsilon B^2.
\tag{2}
\]

A compact \(Q\) assumption is not needed to rectify them. Choose a smooth cutoff \(\theta\) equal to one for \(|q|\leq\delta\), supported in \(|q|\leq2\delta\), and use the globally defined extension

\[
\widehat a_\epsilon(A)=2p\cdot A+
\epsilon A^2\theta(\epsilon A).
\tag{3}
\]

Here Euclidean norms describe supports; \(A^2\) remains Minkowskian. Choose \(\delta\) sufficiently small depending on the compact velocity set. Then

\[
\partial_{A^0}\widehat a_\epsilon
=2p^0+2\epsilon A^0\theta(\epsilon A)
+\epsilon^2A^2\partial_0\theta(\epsilon A)
\geq c>0
\tag{4}
\]

uniformly for \(0\leq\epsilon\leq1\) and all \(A\). The last two terms are \(O(\delta)\) wherever they are nonzero. Outside their support the map is linear. Therefore \((A^0,\mathbf A)\mapsto(\widehat a_\epsilon,\mathbf A)\) is a global diffeomorphism. Use the independent analogous map for \(B\).

Both the map and its inverse have uniformly polynomially bounded derivatives, including any fixed number of \(p\) and \(\epsilon\) derivatives. For example, implicit differentiation gives

\[
\partial_\epsilon A^0
=-\frac{\partial_\epsilon\widehat a_\epsilon}
{\partial_{A^0}\widehat a_\epsilon},
\qquad
|\partial_\epsilon\widehat a_\epsilon|
\leq C(1+|A|)^2.
\]

Higher derivatives introduce only further polynomial factors and powers of the denominator in (4). The coordinates also have comparable weights:

\[
1+|A|\asymp1+|\widehat a_\epsilon|+|\mathbf A|,
\tag{5}
\]

uniformly in the parameters. This follows from \(|\epsilon A^2\theta(\epsilon A)|\leq C\delta|A|\) and the strictly positive coefficient of \(A^0\).

Consequently the induced test-function transformations, including their Jacobians, map Schwartz space to itself with uniform finite-seminorm bounds. Denote this map on the combined \((A,B)\) tests by \(U_\epsilon\). For each seminorm \(P_N\) there are a seminorm \(P_M\) and a constant such that

\[
P_N(U_\epsilon\Phi)\leq CP_M(\Phi),
\qquad
P_N((U_\epsilon-U_0)\Phi)\leq C\epsilon P_M(\Phi).
\tag{6}
\]

The second estimate follows by integrating the uniformly polynomially controlled parameter derivative. On the support of (1), the extension agrees with the physical coordinates (2). The extension outside that support is only an analytic device; it does not change a propagator or add another energy sheet to the calculation.

## Uniform serial expansion

Let \(K_\epsilon(p;A,B)\) denote the projected causal self-energy followed by its serial propagator, using the mass-zero normalization and the revised Wick convention of [self-energy.md](self-energy.md). Its overall graph phase is immaterial to the estimate; that phase remains fixed as in the cited derivation.

In the independent coordinates (2), the singular distributions needed for its expansion are tensor products of

\[
\frac1{b+i0},\qquad
a\log(-a-i0),\qquad a,
\tag{7}
\]

with smooth or polynomial factors in the remaining coordinates. Each is tempered. The positive-energy localization keeps \((p+\epsilon A)^2\) near \(m^2>0\), so every rational coefficient of the one-loop self-energy is smooth there. The only nonanalytic factor is the threshold logarithm retained in (7).

Mass normalization removes the constant projected numerator. Taylor expansion of the remaining smooth matrix coefficients gives

\[
K_\epsilon=(\log\epsilon)T_0+T_1
+O_{\mathcal S'}\bigl(\epsilon(1+|\log\epsilon|)\bigr),
\tag{8}
\]

after multiplication by the actual-injection localization. More precisely, for the tests (1), the error is bounded by

\[
C\epsilon(1+|\log\epsilon|)P_M(F),
\tag{9}
\]

uniformly in the compact external parameters. Here \(T_0,T_1\) are the fixed leading distributions specified by the serial expansion in the earlier note, with the full causal logarithm. In particular, up to the displayed graph phase and spinor row, \(T_0\) is

\[
\frac1{4\pi^2}\frac{2p\cdot A}{2p\cdot B+i0}.
\]

There is a direct finite-seminorm proof of (8). After (6), the denominator is \(\epsilon^{-1}(b+i0)^{-1}\) and the leading logarithmic numerator is \(\epsilon a(\log\epsilon+\log(-a-i0))\). A first-order change of a smooth coefficient costs \(\epsilon\) times a polynomial in \((A,B)\). Analytic numerator remainders cost \(\epsilon^2\) times such a polynomial. Division by the serial \(\epsilon\) leaves precisely the error (9), since multiplication by a fixed polynomial only increases the Schwartz seminorm. Finally, changing \(U_\epsilon\) to \(U_0\) uses the second bound in (6). No compact bound on \(|Q|\), and no estimate of absolute values of principal-value kernels, enters this argument.

The same proof gives

\[
|\langle K_\epsilon,\Phi_\epsilon\rangle|
\leq C(1+|\log\epsilon|)P_M(F)
\tag{10}
\]

for every uniformly Schwartz test family \(\Phi_\epsilon\) of the form (1). If the hard factor is replaced by its value at zero insertion, its difference divided by \(\epsilon\) is another such family: the fundamental theorem of calculus supplies a polynomial factor \(Q\), absorbed by \(F\). Therefore the hard-freezing error remains \(O(\epsilon(1+|\log\epsilon|))\) for arbitrary Schwartz switching.

## Recover the exact model tests

The localized test in (1) need not factor into the one-dimensional product required by the exact half-ray identity. This is resolved before applying that identity, rather than assumed away.

For every pair of Schwartz seminorm indices and every \(L\),

\[
P_N\bigl((\chi(\epsilon Q)-1)F(Q)\bigr)
\leq C_{N,L}\epsilon^L P_M(F).
\tag{11}
\]

Indeed, \(\chi(\epsilon Q)-1\) is supported where \(|Q|\geq c/\epsilon\); derivatives of the cutoff cost only nonnegative powers of \(\epsilon\), and arbitrary extra Schwartz weights give (11). Thus \(\chi(\epsilon Q)\) can be removed from the fixed tempered distributions \(T_0,T_1\), even with the prefactor \(\log\epsilon\), with a superpolynomially small error.

After hard freezing and this removal, integrate the transverse switching variables. This is a continuous map between Schwartz spaces. The resulting tests are exactly the independent Fourier factors of \(h(t)=g(tv)\), or its reversed-ray version. The normalized value \(h(0)=g(0)=1\) is unchanged. Therefore the spectral identity

\[
M_{\epsilon,\rm ren}-\frac12 C_\epsilon
\longrightarrow\frac{i\pi C}{4}
\]

from the earlier note applies to the original switching function, not to a succession of cutoff-dependent substitutes. The linear analytic symbol difference again gives a switching-independent constant by symmetrization, and (9) controls the remaining threshold terms.

## Schwartz bound for the Weyl comparison

Write \(F(Q)=\widetilde g(Q)/(2\pi)^4\) for one switching factor and suppress harmless factors of \(v^\mu\). For arbitrary Schwartz \(F\), set

\[
f_{\epsilon,k}(Q)
=F(Q)\frac{\widetilde\eta(k-\epsilon Q)-\widetilde\eta(k)}\epsilon
=-F(Q)\int_0^1Q\cdot\partial\widetilde\eta(k-s\epsilon Q)\,ds.
\tag{12}
\]

Peetre's elementary inequality gives

\[
(1+|k|)^N\leq C_N
(1+|k-s\epsilon Q|)^N(1+|Q|)^N.
\]

After differentiating (12), every \(Q\) derivative either differentiates \(F\), a polynomial factor, or the profile, with only nonnegative powers of \(\epsilon\). Consequently, for every finite Schwartz seminorm \(P_M\),

\[
P_M(f_{\epsilon,k})
\leq C_{M,N}(1+|k|)^{-N}P_{M'}(F)
\tag{13}
\]

uniformly for \(0<\epsilon\leq1\). The constant also uses finitely many fixed profile seminorms. This controls the region \(Q\sim k/\epsilon\) directly; no uniform decay of the shifted profile by itself is asserted there.

Marginalize along \(u=v\cdot Q\), a continuous Schwartz map uniform on compact timelike velocity sets. A one-dimensional Cauchy transform satisfies

\[
\left|\int\frac{\varphi(u)}{z-u+i0}\,du\right|
\leq \frac{CP_M(\varphi)}{1+|z|}.
\]

Since \(v\cdot k\geq cr\), \(r=k^0\), applying this estimate at \(z=v\cdot k/\epsilon\) to (13) proves

\[
|j_{\eta,\epsilon}(k)-\widetilde\eta(k)j_{0,\epsilon}(k)|
\leq C_N\frac{\epsilon}{r+\epsilon}(1+r)^{-N}.
\tag{14}
\]

The individual coefficients satisfy the corresponding estimate without the numerator \(\epsilon\). Any fixed number of massive-momentum derivatives preserves this bound after increasing the Schwartz seminorms: a derivative of the Cauchy argument brings \(r/\epsilon\), while the differentiated transform gains an inverse power of \(1+|z|\), so \(r^j/(r+\epsilon)^{j+1}\leq(r+\epsilon)^{-1}\).

Thus the actual quadratic Weyl contraction and the reference contraction still differ by

\[
O\!\left(\epsilon\int_0^1\frac{r\,dr}{(r+\epsilon)^2}\right)
=O(\epsilon(1+|\log\epsilon|))
\tag{15}
\]

for arbitrary Schwartz switching. The large-photon-momentum part is bounded by the rapid decay in (14).

## Mixed remainder and conclusion

Localized smooth hard factors in the real-soft mixed terms have bounded derivatives in the actual injections. After scaling, multiplication by them preserves uniform Schwartz bounds. The pole-inclusive Cauchy estimates of [the radiative calculation](radiative-tree.md) therefore remain applicable. First-order numerator, profile, or hard-factor differences supply the same bounded convolution error as before, and their photon pairing is dominated by \(Cr/(r+\epsilon)\,dr\). Equation (14) handles the actual profile convolution. Fixed nonzero photon momenta have the ordinary switching-independent limit, while the inner region contributes \(O(\epsilon)\).

Equations (8)–(11) extend the microscopic serial and model comparison, and (14)–(15) extend the mixed and Weyl comparison. Together they remove the compact-Fourier restriction from the self-ray group theorem. The actual-injection localization also extends the kinematic spectator exclusion used in the fourth-order assembly.

The result keeps the compact separated external wave packets, smooth hard region, chosen mass normalization, and real-soft localization of the earlier self-ray derivation. It supplies the missing switching-tail input for the [generic fourth-order assembly](fourth-order-assembly.md); the remaining restrictions on external momentum and particle content, and the all-order problem, are not changed.

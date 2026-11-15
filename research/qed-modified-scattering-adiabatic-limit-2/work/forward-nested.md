# Transported subtraction in nested forward exchange

The nested forward two-exchange kernel has a subtraction that retains the exact one-exchange momentum transfer. Its outgoing soft endpoint uses \(p+r_2\), not \(p\). With that transported endpoint, the normalized microscopic remainder vanishes both when the smaller scale vanishes and when the common recoil scale vanishes. A two-parameter Taylor argument then supplies the smaller-scale gain required for summability.

This proves a local forest estimate for the two-exchange box/crossed-box block with its actual external mass-shell constraints and compact switching-momentum tests. It extends the comparable-scale result in [forward-exchange.md](forward-exchange.md). The calculation awaits independent review. It does not by itself establish all forward fourth-order graph classes or the all-order proposition.

## Exact line and transported projection

Let the two momenta injected into one electron line be \(r_1,r_2\), each including its own switching injection. The initial momentum \(p\) is future on shell. Write

\[
A_i=2p\cdot r_i+r_i^2,\qquad
C=2p\cdot(r_1+r_2)+(r_1+r_2)^2.
\]

After integrating the outgoing mass shell, the sum of the two scalar attachment orders is

\[
L_p=\delta(C)\left\{\frac1{A_1+i0}+\frac1{A_2+i0}\right\}.
\tag{1}
\]

On \(C=0\),

\[
A_2=-2(p+r_2)\cdot r_1-r_1^2.
\]

Consequently the second summand in (1) has the alternative restriction

\[
\frac{\delta(C)}{A_2+i0}
=-\frac{\delta(C)}{2(p+r_2)\cdot r_1+r_1^2-i0}.
\tag{2}
\]

This is an equality of restrictions of a single boundary value, not a product of two opposite prescriptions. Keeping the two summands separate avoids the spurious pinch obtained by replacing (1) with \(\delta(C)/(A_1A_2)\).

The leading projection as \(r_1\to0\), while retaining the exact larger exchange, is therefore

\[
\boxed{
P_1L_p=
\delta(A_2)
\left\{
\frac1{2p\cdot r_1+i0}
-\frac1{2(p+r_2)\cdot r_1-i0}
\right\}.
}
\tag{3}
\]

On \(\delta(A_2)\), the transported momentum \(p+r_2\) is exactly on shell. Positive-energy restrictions remain in place; in the small compact forward neighborhood this momentum is uniformly future directed. Formula (3) is the pair of soft endpoints on the two sides of the actual one-exchange transition.

Freezing the transported momentum would lose

\[
\frac1{2(p+r_2)\cdot r_1-i0}
-\frac1{2p\cdot r_1-i0}
=-\frac{2r_2\cdot r_1}
{(2(p+r_2)\cdot r_1-i0)(2p\cdot r_1-i0)}.
\tag{4}
\]

The product in (4) has a common prescription and is interpreted with compatible regularization. Its size relative to the leading soft endpoint is \(O(|r_2|)\), but its absolute soft behavior is still \(O(|r_2|/|r_1|)\). It cannot be dropped before the smaller exchange is integrated.

## Dirac numerator

For photon 1 carrying the smaller momentum, let \(P=p+r_1+r_2\). The two microscopic line numerators are

\[
\overline u(P)\gamma^\nu
(\slashed p+\slashed r_1+m)\gamma^\mu u(p),
\qquad
\overline u(P)\gamma^\mu
(\slashed p+\slashed r_2+m)\gamma^\nu u(p).
\]

The on-shell identities at the two ends give respectively

\[
2p^\mu\overline u(P)\gamma^\nu u(p)+O(r_1),
\qquad
2P^\mu\overline u(P)\gamma^\nu u(p)+O(r_1).
\]

Thus the transported soft projection of the line is

\[
\delta(A_2)\,
\overline u(p+r_2)\gamma^\nu u(p)
\left\{
\frac{2p^\mu}{2p\cdot r_1+i0}
-\frac{2(p+r_2)^\mu}{2(p+r_2)\cdot r_1-i0}
\right\}.
\tag{5}
\]

It retains the exact hard current, spinor momentum, and outgoing endpoint. Smooth extensions off the massive shell may be used to compare the two expressions before applying their deltas; the result is independent of the extension because the restrictions themselves are on shell. The remaining numerator terms have an explicit factor of the smaller momentum.

Equation (5) is also the operator-order statement needed for matching: an outgoing charge-density factor multiplies the one-exchange kernel at its outgoing momenta, while an incoming factor multiplies it at its incoming momenta. No density multiplier has been commuted through the Born transfer.

## Nested scaling with switching retained

Take two separated incoming massive velocities \(p,p'\) in a compact set. Orient the photon momenta from the first line to the second and write

\[
k_1=trK_1,\qquad k_2=rK_2,\qquad
\epsilon=tr s,
\qquad 0<t\leq1,\quad0\leq s\leq1,
\]

where \(K_1,K_2\) lie in fixed annuli. On the first line set

\[
r_1=trW_1,\quad W_1=K_1+sQ_1,
\qquad
r_2=rW_2,\quad W_2=K_2+tsQ_2.
\tag{6}
\]

The second line uses \(-K_i\) and independent endpoint injections \(Q_i'\). The scaled switching variables range over a fixed compact set. In particular, the larger-exchange switching term \(tsQ_2\) is retained even in the projected kernel.

Define

\[
B=2p\cdot W_2+rW_2^2,
\quad d=2p\cdot W_1+trW_1^2,
\quad h=2(p+rW_2)\cdot W_1+trW_1^2.
\]

Then \(C=r(B+th)\), \(A_1=trd\). After extracting the line factor \((tr)^{-1}r^{-1}\), (1)–(2) become exactly

\[
\mathcal L_{r,t,s}
=\delta(B+th)
\left\{\frac1{d+i0}-\frac1{h-i0}\right\}.
\tag{7}
\]

The normalized transported projection is

\[
\mathcal P_1\mathcal L_{r,t,s}
=\delta(B)
\left\{\frac1{2p\cdot W_1+i0}
-\frac1{2(p+rW_2)\cdot W_1-i0}\right\}.
\tag{8}
\]

Equations (7) and (8) coincide at \(t=0\), for every small \(r\). They also coincide at \(r=0\), for every \(t,s\), because

\[
\delta(B+ta)
\left\{\frac1{a+i0}-\frac1{a-i0}\right\}
=-2\pi i\delta(a)\delta(B),
\qquad a=2p\cdot W_1.
\tag{9}
\]

The retained \(tsQ_2\) in \(W_2\) is necessary for the second equality. Setting it to zero only in the projection would leave an \(O(t)\) term without a recoil gain.

## Uniform distribution family

Multiply the two line expressions by the fixed scaled photon propagators \((K_1^2+i0)^{-1}(K_2^2+i0)^{-1}\). Each product is expanded into summands containing only one intermediate massive boundary value on each line. It is a smooth distribution family in \((r,t,s)\) on the stated compact scaled support, including the boundaries \(r=0,t=0,s=0\).

The coordinate and conormal argument is as follows.

* If \(t,s>0\), each line's total constraint and its selected intermediate denominator can be made independent coordinates using its two independent switching-injection blocks. Photon distributions are retained in \(K_1,K_2\).
* At \(t=0,s>0\), the smaller-exchange pole still has its independent \(Q_1\) coordinate. The two larger-exchange constraints use the independent massive normals \(p,p'\) in \(K_2\). A nonzero null \(K_2\) cannot obey either on-shell massive exchange constraint for small recoil.
* At \(r=0,s=0\), the total constraints say that \(U=tK_1+K_2\) is orthogonal to both timelike velocities. A selected massive pole makes \(K_1\), and hence \(K_2\), orthogonal to its timelike velocity, excluding both photon poles. The two massive normals remain independent.
* If only photon poles are active on that constraint surface, a positive conormal cancellation would force \(K_1,K_2\) to have the same null orientation for \(t>0\). Their combination \(U\) would then be a nonzero null vector orthogonal to a timelike velocity, a contradiction. At \(t=0\), the larger photon is already excluded from the light cone by its transverse constraint, and the smaller-photon argument is the one-soft case.

The same reasoning applies to (8): its larger-exchange delta pair fixes a spacelike transverse exchange at zero recoil, leaving the smaller exchange with two separated massive endpoint normals. It also applies with the roles of photons interchanged. Deltas allow arbitrary signs of their conormals; the sign condition is imposed only on the active Feynman boundary values. At no point is a product of both opposite-prescription denominators on one line introduced.

These conditions are uniform by compactness. Small recoil preserves them, including derivatives in \(r,t,s\). Standard local-coordinate pullback, or the positive-parameter representation for the remaining common-prescription factors, gives a uniform finite test-function seminorm bound. Dirac numerators, compact wave-packet coefficients, and their shifted massive arguments are smooth multipliers in this family.

## Smaller-scale gain

Let \(\mathcal G\) be the two-line normalized microscopic kernel, with the photon factors and the smooth packet/numerator factors included. Let \(\mathcal P_1\mathcal G\) use (8) on both lines and the exact one-exchange hard numerator and packet arguments, as in (5). The preceding endpoint identities imply

\[
(\mathcal G-\mathcal P_1\mathcal G)\big|_{t=0}=0,
\qquad
(\mathcal G-\mathcal P_1\mathcal G)\big|_{r=0}=0.
\]

For the smooth distribution family, the two-variable fundamental theorem of calculus therefore gives

\[
\boxed{
\mathcal G-\mathcal P_1\mathcal G
=rt\int_0^1\!du\int_0^1\!dv\;
\partial_r\partial_t
(\mathcal G-\mathcal P_1\mathcal G)(ur,vt,s)
=O_{\mathcal D'}(rt).
}
\tag{10}
\]

This is the required gain of the smaller scale \(tr\), rather than only of the common recoil scale \(r\). Differences of hard packet arguments or Dirac remainders carrying \(r_1\) satisfy the same bound directly.

The scale counting is marginal before subtraction. The measures contribute \((tr)^4r^4\), the two photons \((tr)^{-2}r^{-2}\), and the two line factors \((tr)^{-2}r^{-2}\). Thus one double-annulus contribution of the difference in (10) is \(O(tr)\). Summing the nested sector gives

\[
\int_0^1\frac{dt}{t}\int_0^{r_0}\frac{dr}{r}\;tr<\infty.
\tag{11}
\]

The estimate remains uniform when \(\epsilon\) reaches the smaller scale. If \(|k_1|\lesssim\epsilon\leq|k_2|\), set \(k_1=\epsilon K_1\), keep its photon distribution on a ball including zero, and use its independent switching variables for the massive factors. Formula (10) gives \(O(\epsilon)\) per larger shell, whose sum is \(O(\epsilon(1+|\log\epsilon|))\). The region with both photons of order \(\epsilon\) has the comparable-scale bound from [forward-exchange.md](forward-exchange.md).

## Symmetric forest and overlap

The reverse projection \(\mathcal P_2\mathcal G\) is defined by exchanging the photon labels in (3)–(5). Its exact one-exchange hard momentum is \(p+r_1\). The common zero-recoil overlap \(\mathcal P_{12}\mathcal G\) is obtained from (9) on each line and has the two independent transverse one-exchange kernels.

In the sector \(|k_1|=tr\leq|k_2|=r\), the difference \(\mathcal P_2\mathcal G-\mathcal P_{12}\mathcal G\) depends on the remaining hard recoil only through \(r_1=trW_1\). The same smooth-family argument gives

\[
\mathcal P_2\mathcal G-\mathcal P_{12}\mathcal G
=O_{\mathcal D'}(tr).
\]

Consequently the explicit forest remainder

\[
\boxed{
\mathcal R_{12}
=\mathcal G-\mathcal P_1\mathcal G
-\mathcal P_2\mathcal G+\mathcal P_{12}\mathcal G
=O_{\mathcal D'}(\min(|k_1|,|k_2|))
}
\tag{12}
\]

has a summable bound in both ordered sectors. The projection operators have not been assumed to commute: each is defined by its explicit transported kernel, and the overlap is their common zero-recoil kernel, not an unexamined composition of momentum multipliers.

## Relation to the actual modifier

For the smaller photon, (5) is exactly the soft endpoint current of a one-exchange transition with incoming momentum \(p\) and outgoing momentum \(p+r_2\). The [distinct-ray matching calculation](fourth-order-pair.md) applies to its four endpoint pairs. In the present box block every small-photon pair joins different particles; their velocities remain separated uniformly as the larger transfer tends to zero. The transported projection therefore identifies the microscopic one-soft kernel that the mixed Weyl/Coulomb terms must subtract. It also identifies why a frozen momentum replacement is insufficient.

The pure modifier expansion fixes the overlap coefficient in (12). Give the two photon contractions independent labels. The Gaussian quadratic exponent has labelled second coefficient equal to the product of its one-edge coefficients: the \(1/2!\) is cancelled by the two label assignments. Hence the common overlap occurs with \(+1\). This statement preserves the endpoint operator order; outgoing and incoming density factors act on their respective momentum slots of the exact one-exchange kernel.

The one-edge Gaussian reference leaves a finite advanced outgoing–incoming term, rather than cancelling every finite term. That reference is smooth in the compact velocity variables, including the forward diagonal, by the Schwartz profile/advanced-support estimate. Such a smooth coefficient can multiply the source's one-exchange finite-part distribution; the [angular note](forward-angular.md) also controls compositions with smooth angular multipliers. The exact profile and endpoint order must be retained when assembling these finite reference terms. They are not automatically \(\tfrac12\) times a frozen universal angular operator squared.

Thus (12) removes the nested analytic obstruction for the specified two-exchange microscopic forest. It does not by itself serve as a complete assembly formula for every fourth-order diagram: self-energy or vertex subgraphs multiplying a forward Born kernel, the associated radiative \(1+3\) term, and other particle channels require their own grouping.

## Scope of the result

The proved estimate uses compact scaled switching tests, two incoming velocities in a compact set separated from coincidence, the actual on-shell total constraints, and the two-photon exchange denominator block with its Dirac endpoint numerators and smooth packet factors. It includes the nested switching boundary and both orderings of photon scales. It supplies an explicit transported subtraction and shows that the omitted frozen-momentum term is not a counterexample: the actual outgoing density factor retains it.

An arbitrary-Schwartz switching-tail extension of this new constrained forest has not been written here. The earlier one-soft tail proof is not a substitute, because the present total constraints and transported massive sheets have different coordinate bookkeeping. No conclusion about the complete forward fourth-order coefficient or higher orders should be inferred until those remaining assembly and domain issues are resolved.

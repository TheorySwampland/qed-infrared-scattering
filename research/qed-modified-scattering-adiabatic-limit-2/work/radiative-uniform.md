# Uniform radiative cancellation and the fourth order sector term

The compact nonforward radiative channel of [the third-order calculation](radiative-tree.md) satisfies a stronger estimate than the separate \(C/(r+\epsilon)\) bounds proved there. After testing the massive momenta, the **sum** of the microscopic tree emission and its linear Dollard terms is uniformly \(O(1)\) as \(r=k^0\) and \(\epsilon\) tend to zero independently. The same estimate holds for absorption. Cancellation occurs with the same switched eikonal boundary prescription before either limit is taken; it includes the delta part of the pole.

This estimate proves a switching-independent limit for the fourth-order sector-conjugation contribution on compact nonforward four-electron wave packets. It closes that particular part of the restricted fourth-order assembly. It does not establish the sector-free fourth-order coefficient or extend the result to the full \(\mathcal D_2\) domain. The derivation is awaiting independent review.

See [the fourth-order assembly](fourth-order-assembly.md) for its combination with the sector-free pieces under the corresponding support restrictions.

## Support and localized switching

Use the compact massive supports of equation (1) in [radiative-tree.md](radiative-tree.md): incoming and outgoing electron pairs have distinct velocities, and every incoming–outgoing momentum transfer is bounded away from zero. Denote the total outgoing-minus-incoming massive momentum by

\[
P=p_3+p_4-p_1-p_2.
\]

There is no external photon in the fourth-order matrix element considered below. At intermediate third order, retain one uncontracted creation or annihilation operator with signed photon momentum

\[
K=\sigma k,\qquad k=r(1,\omega),\quad r>0,\quad \sigma\in\{+1,-1\}.
\tag{1}
\]

Use one switching injection \(q\) for the photon-emitting or absorbing microscopic vertex and two independent injections \(q_1,q_2\) for the hard Born vertices. Put

\[
\ell=K-q,\qquad Q_h=q_1+q_2.
\tag{2}
\]

The microscopic conservation distribution is \(\delta(P+\ell-Q_h)\); its Dollard-times-Born counterpart is \(\delta(P-Q_h)\). Their difference must be retained.

All injections may first be restricted by common smooth cutoffs, equal to one near zero, to a sufficiently small fixed neighborhood of zero. The same cutoff in \(q\) is used in the microscopic and matching Dollard term. With \(q_j=\epsilon s_j\), the functions \(\chi(\epsilon s_j)\widetilde g(s_j)\) are uniformly bounded in every fixed Schwartz seminorm. Thus the argument does not require compact support of \(\widetilde g\). At the end, the omitted switching tails vanish by the tempered localization argument applied to the entire tested homogeneous coefficient. This argument uses the finite-cutoff distributions specified in the proposition and source Theorem 5.8, as in Lemma 6.2.

For a polarized switching coefficient, pair the same independent switch at the photon vertex and at its matching linear modifier. The two remaining switches stay at the hard vertices. Expanding the degree-three homogeneous polynomial and identifying its unique photon vertex gives these pairings with the same weights: the three choices of photon vertex cancel the change from the microscopic \(1/3!\) to the hard \(1/2!\). Direct and exchange Born terms retain their individual fermionic signs. No equality between different switching injections is imposed.

## Identical pole prescription at finite cutoff

Let \(\zeta=+1\) for an outgoing electron endpoint and \(\zeta=-1\) for an incoming endpoint. With the proposition's Fourier convention and interaction \(+ieJA\), the half-line currents have Fourier transforms

\[
\widetilde j_{\rm out}^{\mu}(\ell)
=\frac{i\widetilde\eta(\ell)p^\mu}{p\cdot\ell+i0},
\qquad
\widetilde j_{\rm in}^{\mu}(\ell)
=\frac{-i\widetilde\eta(\ell)p^\mu}{p\cdot\ell-i0}.
\tag{3}
\]

Their linear Dollard coefficients are therefore

\[
\frac{\zeta\widetilde\eta(\ell)p^\mu}
{p\cdot\ell+i\zeta0}.
\tag{4}
\]

For the microscopic endpoint, its internal electron momentum is \(p+\zeta\ell\), and its Feynman denominator is

\[
D_\zeta(p,\ell)=2\zeta p\cdot\ell+\ell^2+i0.
\tag{5}
\]

The Dirac equation extracts the leading numerator \(2p^\mu\); the additional vertex and propagator have relative factor \(i^2=-1\). Consequently the leading microscopic coefficient is

\[
-\frac{\zeta p^\mu}{p\cdot\ell+i\zeta0}.
\tag{6}
\]

Equations (4) and (6) use the **same** prescription for each endpoint. For example, on an incoming endpoint the exact denominator \(-2p\cdot\ell+\ell^2+i0\) yields \(+p^\mu/(p\cdot\ell-i0)\), and the incoming Dollard term has its negative with the same \(-i0\). The argument holds for both signs of \(K\). There is therefore no uncancelled distribution proportional to \(\delta(p\cdot\ell)\) in the leading matching at \(r\sim\epsilon\).

## Matching the hard factor while holding the emitter fixed

For each endpoint, retain its on-shell momentum \(p\) as an independent integration variable. Use the total momentum of the opposite-side electron pair to eliminate the conservation delta. The opposite pair has distinct velocities, so its sum map to \(\mathbb R^4\) is a submersion. A finite coarea chart cover on the compact packet support gives smooth densities with uniformly bounded derivatives; the emitter momentum does not change when the conservation delta is displaced.

After this change of coordinates, let

\[
F_a(\ell;q_1,q_2,k,p,z)
\]

denote the hard factor of the microscopic attachment at endpoint \(a\), including the external packet, coarea Jacobian, and leading Born spinor kernel. The other variables are collectively \(z\). It incorporates the constraint \(P=Q_h-\ell\) and the shifted internal electron endpoint \(p+\zeta\ell\). The corresponding hard factor in the Dollard term is precisely

\[
F_a(0;q_1,q_2,k,p,z).
\tag{7}
\]

At \(\ell=0\), the microscopic hard momentum routing is the Born routing with the same two injections \(q_1,q_2\), and the conservation constraint is \(P=Q_h\). This proves (7); it is not an assumption of a translation-invariant hard amplitude. Each direct or exchange graph is paired with its own Born term. Smooth hard denominators and the finite chart cover make the equality and its Taylor estimate uniform.

Suppressing the regular parameters, the combined leading eikonal integrand is thus

\[
\frac{\zeta p^\mu}{p\cdot\ell+i\zeta0}
\left\{\widetilde\eta(\ell)F_a(0)-F_a(\ell)\right\}.
\tag{8}
\]

The expression in braces vanishes at \(\ell=0\). Since \(\widetilde\eta(0)=1\), it has the exact form

\[
\widetilde\eta(\ell)F_a(0)-F_a(\ell)
=\sum_{\alpha=0}^3\ell^\alpha B_{a,\alpha}(\ell),
\tag{9}
\]

with smooth uniformly bounded \(B_{a,\alpha}\) and all required derivatives. One can take the coefficients from the integral Taylor formula along \(t\ell\), \(0\leq t\leq1\), using coordinate components consistently. This includes the displaced conservation delta, the shifted hard transfer, and the profile difference in one estimate.

## Uniform bound after switching convolution

The Cauchy-transform estimate proved in [radiative-tree.md](radiative-tree.md) gives, for a uniformly Schwartz family \(f_\epsilon(s)\), compact massive \(p\), and either branch,

\[
\left|\int d^4s\,
\frac{f_\epsilon(s)}{p\cdot(K-\epsilon s)\pm i0}\right|
\leq\frac{C}{r+\epsilon}.
\tag{10}
\]

The corresponding exact massive denominator has the same bound, and its difference from the linear denominator has uniformly bounded convolution. These conclusions hold for signed \(K=\pm r(1,\omega)\). They integrate the energy pole as a Cauchy boundary value before taking absolute values, so they remain valid when \(r\) is comparable to \(\epsilon\).

Multiplying the numerator in (10) by a smooth function \(N(\ell)\) with \(N(0)=0\) improves the bound to \(O(1)\). Indeed, write \(N(\ell)=\ell^\alpha B_\alpha(\ell)\). The families

\[
f_\epsilon(s)B_\alpha(K-\epsilon s),
\qquad
s^\alpha f_\epsilon(s)B_\alpha(K-\epsilon s)
\]

remain uniformly Schwartz after the fixed local cutoffs. Using \(\ell^\alpha=K^\alpha-\epsilon s^\alpha\) in (10) gives

\[
\left|\int d^4s\,
\frac{f_\epsilon(s)N(K-\epsilon s)}
{p\cdot(K-\epsilon s)\pm i0}\right|
\leq C\frac{r+\epsilon}{r+\epsilon}=C.
\tag{11}
\]

The independent hard switching variables can be integrated before this estimate: their Schwartz factors and the smooth hard kernels leave uniformly Schwartz families in \(s\). Their injections remain independent; there is no substitution such as \(q_2=-q_1\).

Apply (11) to (8)–(9). The remaining microscopic corrections also have uniformly bounded convolutions:

* The exact-minus-eikonal denominator difference is \(O(1)\) by the same Cauchy-transform lemma, with its smooth numerator left intact.
* The Dirac numerator remainder contains an explicit component of \(\ell\), so (11), or its exact-denominator version, applies.

Thus the complete third-order creation and annihilation coefficients, after massive testing on the chosen supports, satisfy

\[
\boxed{\quad
|\mathcal A^{[3],\mu}_{\epsilon,\pm}(k)|\leq C,
\qquad 0<r<r_0,
\quad 0<\epsilon<\epsilon_0.
\quad}
\tag{12}
\]

Here \(\mathcal A_\epsilon=D_{{\rm out},\epsilon}S_\epsilon D_{{\rm in},\epsilon}\) is the series before sector conjugation. The bound is for the localized switching expression; the complete tested fourth-order term is restored by the localization argument below. On the hard-transfer support all other third-order modifier combinations have a massive spectator or entirely diagonal massive momenta and hence do not contribute. This is the same support reduction as in the original third-order note.

Equation (12) is the new estimate. The bounded zero-cutoff soft limit alone would not imply it: the common \(i0\) prescription and the exact equality (7) are needed to control \(r\sim\epsilon\).

## Sector conjugation at fourth order

Write

\[
R_\epsilon=\exp(e r_\epsilon),
\qquad
S_{{\rm mod},\epsilon}=R_\epsilon\mathcal A_\epsilon R_\epsilon^{-1}.
\]

The degree-four sector dependence is

\[
[r_\epsilon,\mathcal A^{[3]}_\epsilon]
+\frac12[r_\epsilon,[r_\epsilon,\mathcal A^{[2]}_\epsilon]]
+\frac16[r_\epsilon,[r_\epsilon,[r_\epsilon,\mathcal A^{[1]}_\epsilon]]].
\tag{13}
\]

On the chosen no-photon four-electron matrix elements, the last two terms vanish after switching localization. The hard part of \(\mathcal A^{[2]}\) contains no photon operators and commutes with the total charge; it therefore commutes with \(r_\epsilon\). Its other parts, and every term from \(\mathcal A^{[1]}\), have spectator or diagonal massive support. Sector conjugation changes photon operators and depends on massive operators only through \(Q\), so it cannot remove this support obstruction. The order-zero nested commutator vanishes identically.

Consequently the relevant sector term is exactly the first commutator in (13). On the charge-two subspace the sector measure is the fixed compact finite-variation measure

\[
d\nu=d\varrho_0+2d\varrho_1.
\]

Let \(r_{\epsilon,\pm}^{\mu}(k)\) be its creation and annihilation coefficients. Integrating the bound (10) over \(d\nu\) gives

\[
|r_{\epsilon,\pm}^{\mu}(k)|\leq\frac{C_\nu}{r+\epsilon},
\qquad 0<r<r_0.
\tag{14}
\]

The compactness of the sector support gives the uniform timelike gap used in (10), and finite total variation suffices for the measure integral. No smooth density or exclusion of coincident sector velocities is required.

The vacuum photon contraction in \([r_\epsilon,\mathcal A^{[3]}_\epsilon]\) is a finite signed sum of products of \(r_{\epsilon,\pm}\) with \(\mathcal A^{[3]}_{\epsilon,\mp}\), contracted with the photon metric. Equations (12) and (14) yield the soft radial majorant

\[
C\frac{r}{r+\epsilon}\,dr\,d\omega\leq C\,dr\,d\omega.
\tag{15}
\]

In particular, the region \(r<\epsilon\) contributes \(O(\epsilon)\), rather than a possible finite switching-shape term. For each fixed \(r>0\), the sector kernel and the radiative kernel have the switching-independent limits obtained by the usual approximate identity. Dominated convergence therefore proves the switching-independent limit of the soft part of the commutator.

## Complementary photon momentum and switching tail

The sector conclusion can be extended beyond a compact soft-photon cutoff while retaining the stated compact massive supports. Choose the fixed injection neighborhood small enough relative to the hard-transfer gap and to \(r_0\).

For a microscopic radiative tree, its total conservation delta implies \(K=Q_h+q-P\). With compact external momenta and the localized injections, this confines \(k\) to a fixed compact set. On \(r\geq r_0\) the exact external electron denominator is uniformly away from zero when the injection neighborhood is small: its leading term is \(\pm2p\cdot k\), with a uniform timelike gap, and the injection corrections are smaller. The exchanged photon momentum can be routed through the nonemitting line, where it is an incoming–outgoing massive transfer plus a small hard injection. Condition (1) of the preceding note keeps that denominator away from the light cone. The remaining microscopic kernels are thus bounded smooth functions on a compact region, after the same coarea pushforward.

The linear-dressing part need not have compact photon support. It instead has the rapidly decreasing factor \(\widetilde\eta(K-q)\); the sector coefficient has the same property. For localized injections and \(r\geq r_0\), the eikonal denominators are bounded below by a constant times \(r\). Hence these tails have uniform integrable bounds, with arbitrary inverse powers of \(1+r\) supplied by the Schwartz profile. Their fixed-\(k\) limits are again switching independent.

Finally, apply switching localization directly to the **full degree-four tested commutator**, not separately to an unintegrated photon kernel. It is a scalar tempered distribution in its four independent switching momenta. The difference made by the common compact injection cutoffs is supported away from simultaneous zero and pairs with the dilated Schwartz switching tensor as \(O(\epsilon^N)\) for any chosen \(N\). The bounds and cancellation above apply to the retained part because the corresponding scaled switching families remain uniformly Schwartz. This restores arbitrary real Schwartz \(g\) with \(g(0)=1\).

Thus the entire sector-conjugation contribution at fourth order has a switching-independent limit on the specified compact nonforward four-electron states. This statement concerns the difference between sector choices, or equivalently the explicitly isolated term (13). It does not assert that the sector-free \(\mathcal A^{[4]}_\epsilon\) itself converges.

## Consequence for the remaining fourth-order analysis

On this support class, arbitrary compact signed sector measures introduce no additional fourth-order obstruction once the uniformly dressed radiative coefficient has been used. Treating its microscopic and Dollard terms separately would miss this conclusion: two separate \(1/(r+\epsilon)\) estimates give a logarithmic bound and do not eliminate a finite inner-region switching dependence. Equations (7)–(12) give the required cancellation at the actual cutoff.

The remaining restricted fourth-order problem is the sector-free hard scattering coefficient, including the distinct-ray matching, mass-normalized external self-energy groups, and complementary hard regions. The local analyses in [virtual-matching.md](virtual-matching.md), [self-energy.md](self-energy.md), and [fourth-order-hard.md](fourth-order-hard.md) address those separate terms. The support restrictions, and higher-order nested and overlapping soft regions, remain outside this result.

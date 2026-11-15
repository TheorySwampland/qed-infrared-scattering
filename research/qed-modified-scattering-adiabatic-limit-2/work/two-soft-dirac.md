# Two-soft Dirac matching on an outgoing pair

The two-ray forest calculation extends to the actual ordered Dirac numerators and to recoil of a smooth Born hard kernel. The leading singly-soft factors are exactly the factors supplied, with opposite sign, by the linear outgoing modifiers. The numerator remainder gains the smaller soft scale, and hard recoil produces mixed finite differences with a product of the two scales.

For a concrete modified-scattering group, select two outgoing electron rays on compact generic nonforward four-electron support, and select two additional photons, each connecting this same distinct pair. The complete group includes its mixed Wightman terms and its Weyl and Coulomb terms. The same-side Gaussian reference cancels at finite switching. The remaining local two-soft forest terms have a switching-independent limit for compact Fourier switching tests.

This is a local group at order $e^6$ relative to a Born process of order $e^2$. It excludes self-energy pairs, other two-loop graph groups, singular hard support, and Schwartz switching tails. It is a research derivation awaiting independent review.

## Group and notation

Use the compact generic support and massive wave-packet pushforward of [fourth-order-pair.md](fourth-order-pair.md): the chosen outgoing momenta $p,p'$ are distinct, all relevant hard photon transfers stay away from zero, and the Born hard kernel is smooth. Treat the Born exchange term with its original fermion sign.

Introduce two bookkeeping photon colors. Select one endpoint on each chosen ray for each color. Different colors do not contract. This isolates precisely two photons connecting the selected distinct pair and excludes a self-pair on either ray. Removing the color labels restores the usual identical-photon factorial. No physical field content or renormalization condition is changed by this graph bookkeeping.

Orient each photon from the first ray to the second, and keep independent switching injections:

\[
r_i=k_i+\epsilon Q_i,
\qquad s_i=-k_i+\epsilon Q_i',
\qquad i=1,2.
\]

For the first ray define

\[
R=r_1+r_2,
\quad a_i=2p\cdot r_i,
\quad A_i=a_i+r_i^2,
\quad C=2p\cdot R+R^2,
\quad z=2r_1\cdot r_2.
\]

The second ray has the corresponding primed quantities with $p',s_i$. All cumulative denominators carry the compatible sum prescription: at positive regulators, $A_i$ carries $i\delta_i$ and $C$ carries $i(\delta_1+\delta_2)$. The photon prescriptions retain their microscopic or mixed-branch values.

The column $H(\zeta)$ is the Born hard spinor kernel with the two selected outgoing spinor indices left open; all other external spinors and the tested momentum-conservation Jacobian are included in it. Here $\zeta$ records the recoil of both selected endpoints. On the chosen support its required derivatives are bounded. Matrix factors below always multiply $H$ from the left, so no commutation with the hard spin structure is assumed.

## Exact one-attachment numerator

The outgoing on-shell identity is

\[
\bar u(p)\gamma^\mu(\slashed p+\slashed r+m)
=\bar u(p)\left(2p^\mu+\gamma^\mu\slashed r\right).
\]

Set

\[
J_i^\mu=\frac{2p^\mu+\gamma^\mu\slashed r_i}{A_i+i0},
\qquad
e_i^\mu=\frac{2p^\mu}{a_i+i0}.
\tag{1}
\]

Thus the exact one-attachment row is $\bar uJ_i^\mu$, while its leading ray row is $e_i^\mu\bar u$. The scalar part of $e_i$ commutes with all Dirac matrices. The difference $J_i-e_i$ gains one soft power after extracting the one-propagator scaling.

The actual signs agree with the switched modifier. A microscopic outgoing attachment contributes

\[
(ie)i\,\bar uJ_i^\mu=-e\,\bar uJ_i^\mu,
\]

whereas the linear outgoing modifier contributes

\[
(-ie)\widetilde j_{\rm out}^\mu(r_i)
=+e\,\widetilde\eta(r_i)\frac{2p^\mu}{a_i+i0}.
\tag{2}
\]

The velocity normalization cancels as in the proposition. A charge-density eigenvalue multiplies both formulas; it is $+1$ for the selected electron rays. Profile factors can be retained exactly by replacing $e_i$ by $\widetilde\eta(r_i)e_i$. Their difference from the unprofiled factor gains one soft power because $\widetilde\eta(0)=1$.

## Ordered two-attachment numerator

Keep the gamma ordering in the microscopic chain:

\[
\begin{aligned}
T_p^{\mu\nu}
=\bar u(p)\bigg[&
\frac{\gamma^\mu(\slashed p+\slashed r_1+m)
\gamma^\nu(\slashed p+\slashed R+m)}{A_1C}\\
&+\frac{\gamma^\nu(\slashed p+\slashed r_2+m)
\gamma^\mu(\slashed p+\slashed R+m)}{A_2C}
\bigg].
\end{aligned}
\tag{3}
\]

Define matrix numerators

\[
N_0^{\mu\nu}
=4p^\mu p^\nu
+2p^\mu\gamma^\nu\slashed r_2
+2p^\nu\gamma^\mu\slashed r_1,
\]

\[
B_1^{\mu\nu}
=4p^\mu r_1^\nu-a_1\gamma^\mu\gamma^\nu
+\gamma^\mu\slashed r_1\gamma^\nu\slashed R,
\]

\[
B_2^{\mu\nu}
=4p^\nu r_2^\mu-a_2\gamma^\nu\gamma^\mu
+\gamma^\nu\slashed r_2\gamma^\mu\slashed R.
\]

Moving $\slashed p$ to the external row with the Clifford relation and using $\bar u\slashed p=m\bar u$ gives the exact identity

\[
T_p^{\mu\nu}
=\bar u\left[
N_0^{\mu\nu}\left(\frac1{A_1C}+\frac1{A_2C}\right)
+\frac{B_1^{\mu\nu}}{A_1C}
+\frac{B_2^{\mu\nu}}{A_2C}
\right].
\tag{4}
\]

For example, the term $4p^\mu r_1^\nu$ results from
$\gamma^\nu\slashed r_1+\slashed r_1\gamma^\nu=2r_1^\nu$; it is retained rather than absorbed into a scalar leading numerator.

Using $C=A_1+A_2+z$, (4) becomes

\[
T_p^{\mu\nu}
=\bar u\left[J_1^\mu J_2^\nu+\mathcal Q_p^{\mu\nu}\right],
\tag{5}
\]

where the exact recoil matrix is

\[
\begin{aligned}
\mathcal Q_p^{\mu\nu}
={}&-\frac{zN_0^{\mu\nu}}{A_1A_2C}
+\frac{B_1^{\mu\nu}}{A_1C}
+\frac{B_2^{\mu\nu}}{A_2C}\\
&-\frac{\gamma^\mu\slashed r_1\gamma^\nu\slashed r_2}{A_1A_2}.
\end{aligned}
\tag{6}
\]

This factorization fixes the order $J_1J_2$. Reversing it changes a term with two explicit soft factors, since

\[
[J_1^\mu,J_2^\nu]
=\frac{[\gamma^\mu\slashed r_1,\gamma^\nu\slashed r_2]}{A_1A_2}.
\]

It is not the recoil-translation commutator of the previous note: no translation of the external momentum has been commuted through a ray denominator.

If the soft scales are $\rho_1\leq\rho_2$, $N_0$ is bounded, $B_i=O(\rho_i)$, and $z=O(\rho_1\rho_2)$. Each term in (6), after extracting the line scaling $(\rho_1\rho_2)^{-1}$, has a factor at least $\rho_1$. For example, $B_1/(A_1C)$ scales as $1/\rho_2$, and $z/(A_1A_2C)$ has the same scaling. This is the smaller-scale gain needed at a nested boundary.

All denominators in (6) belong to the family already controlled by the positive-cone argument of [two-soft-forest.md](two-soft-forest.md). The gamma numerators are smooth polynomial multipliers. Therefore the gain holds in the compact distribution seminorms of that note, including the cumulative poles, rather than only pointwise away from them.

## Actual singly-soft ray factor

Taking photon 1 soft in the summed chain (3), with photon 2 retained, gives

\[
P_1T_p^{\mu\nu}=e_1^\mu\bar uJ_2^\nu.
\]

The other singly-soft factor and the overlap are

\[
P_2T_p^{\mu\nu}=e_2^\nu\bar uJ_1^\mu,
\qquad
P_1P_2T_p^{\mu\nu}=e_1^\mu e_2^\nu\bar u.
\tag{7}
\]

These follow from (5)–(6): $\mathcal Q_p$ has no leading singly-soft singularity, and $J_i$ has the leading factor $e_i$. Thus the ray momentum in the projection is the external on-shell $p$, not $p+r_j$. The leading projections commute; gamma ordering and recoil survive in (6).

Equation (2) now identifies the actual mixed linear-modifier terms: a photon-1 modifier vertex and a microscopic photon-2 vertex have the relative factor $-e_1J_2$, and vice versa. Two linear modifier vertices supply $+e_1e_2$. Their two color assignments cancel the $1/2!$ in the exponential. This is the common double-soft overlap in (7), with the actual endpoint sign and prescription.

This endpoint statement does not identify different photon contractions. Microscopic vertices contract with a Feynman propagator, while mixed vertices contract with an ordered Wightman function. The quadratic Weyl and Coulomb terms are needed to combine those contractions into the full ray reference.

## Two-ray matrix forest

Contract the two photon indices with the Feynman-gauge metrics and define operators on the two open spinor indices,

\[
K_i=g_{\mu\rho}J_i^\mu\otimes J_i'{}^\rho,
\qquad
E_i=g_{\mu\rho}e_i^\mu e_i'{}^\rho\,\mathbf1,
\qquad\Delta K_i=K_i-E_i.
\]

The microscopic two-ray chain sum is

\[
G_{12}=K_1K_2+\mathcal Q_{12},
\tag{8}
\]

where $\mathcal Q_{12}$ is the metric contraction of

\[
\mathcal Q_p\otimes J'_1J'_2
+J_1J_2\otimes\mathcal Q_{p'}
+\mathcal Q_p\otimes\mathcal Q_{p'}.
\tag{9}
\]

The first two terms have the relative smaller-scale gain; the last has its square. Each $\Delta K_i$ has the relative gain $\rho_i$. The singly-soft factors are exactly $E_1K_2$ and $K_1E_2$, with common overlap $E_1E_2$. Consequently the two-ray matrix forest is

\[
G_{12}-E_1K_2-K_1E_2+E_1E_2
=\Delta K_1\Delta K_2+\mathcal Q_{12}.
\tag{10}
\]

This retains the full matrix ordering. The factors $E_i$ are scalar on spinor space; no other matrix commutations are used.

## Hard recoil

Let $\zeta_i=(r_i,s_i)$ denote the endpoint recoil of color $i$, and write

\[
H_{12}=H(\zeta_1+\zeta_2),\quad
H_i=H(\zeta_i),\quad H_0=H(0).
\]

The appropriate microscopic forest, including its different hard arguments, is

\[
G_{12}H_{12}-E_1K_2H_2-K_1E_2H_1+E_1E_2H_0.
\]

An exact expansion gives

\[
\begin{aligned}
={}&\mathcal Q_{12}H_{12}
+\Delta K_1\Delta K_2H_{12}\\
&+E_1\Delta K_2(H_{12}-H_2)
+\Delta K_1E_2(H_{12}-H_1)\\
&+E_1E_2(H_{12}-H_2-H_1+H_0).
\end{aligned}
\tag{11}
\]

The fundamental theorem of calculus gives

\[
H_{12}-H_2=O(\rho_1),\qquad
H_{12}-H_1=O(\rho_2),
\]

\[
H_{12}-H_2-H_1+H_0
=\int_0^1\!du\int_0^1\!dv\,
D^2H(u\zeta_1+v\zeta_2)[\zeta_1,\zeta_2]
=O(\rho_1\rho_2).
\tag{12}
\]

Every term in (11) except the cumulative recoil term therefore gains the product $\rho_1\rho_2$. The cumulative recoil term gains $\min(\rho_1,\rho_2)$. The same conclusion holds with the profile factors included in $E_i$, because their first-order differences enter $\Delta K_i$ with the required gain.

For the virtual branch, the pole-inclusive two-soft estimate now applies with no scalar-numerator assumption. In ordered coordinates $\rho_1=tr$, $\rho_2=r$, the worst double-shell contribution is $O(tr)$.

## Complete branch matching

The endpoint projections in (7) are inserted into the complete colored modified-scattering expansion, before identifying its photon contractions. They leave the other color's exact one-attachment matrix and its hard argument intact. The eikonal factors are numbers at fixed external momenta and commute with the other color's photon field and spin matrices.

For a fully projected color, its microscopic Feynman term, its mixed Wightman terms, its pure Weyl terms, and its Coulomb term are precisely the one-color coefficient of

\[
D_o(j_o)\,U(j_o)\qquad
\text{for the selected outgoing ray pair}.
\]

The exact Gaussian identity in [fourth-order-pair.md](fourth-order-pair.md) makes this distinct-pair coefficient zero at finite switching. The same cancellation holds with the other color as a spectator. Projecting both colors gives the common Gaussian overlap, with coefficient $+1$ in inclusion–exclusion. Normal ordering does not alter either selected edge, since each connects distinct particles. Sector conjugation is also absent from this selected reference coefficient: the reference remainder is a c-number at fixed charge.

Thus a complete branch sum cancels the eikonal color-1 spectator term, the eikonal color-2 spectator term, and their overlap. It is not legitimate to replace a linear modifier contraction by $-E_i/(k_i^2+i0)$ individually. The subtraction in (10)–(11) is the virtual representation of the leading kernels; its actual implementation uses the whole branch group.

After this cancellation, terms with only one independent endpoint error occur together with the other color's vanishing Gaussian coefficient. The surviving terms are the independent one-color errors, the mixed finite differences in (11), and the cumulative microscopic recoil matrices in (9). This is the branch-level reason that a single first-order numerator gain is not left multiplying an unsubtracted logarithmic divergence of the other color.

## Mixed contraction boundary

A mixed contraction puts its photon on a fixed positive- or negative-energy null shell. A shell delta has both normal wavefront directions, so the virtual positive-cone argument must not be transferred blindly to two arbitrary shell factors.

The actual endpoint placement supplies the needed restriction. If a color is mixed, at least one endpoint is a modifier vertex. The ray at that endpoint has no microscopic attachment of that color and therefore no cumulative two-attachment propagator involving both colors. Consequently:

* With two virtual colors, both cumulative ray denominators can occur, and the proof of the previous note applies.
* With one mixed color, at most one ray has a cumulative microscopic denominator. On the mixed null shell its individual endpoint denominators are nonzero at zero switching. If the other photon is also on its Feynman pole, a cumulative pole on the remaining single timelike ray cannot produce a wavefront cancellation: its timelike normal cannot be proportional to a null normal. If that photon is off its pole, independence of the two external timelike vectors supplies the same exclusion.
* With two mixed colors, either each ray has only one microscopic attachment, so there is no cumulative denominator, or both microscopic attachments lie on one ray. In the latter case only one timelike cumulative normal is available, which again cannot cancel a nonzero null normal. The Wightman orientations follow from the actual branch placement and are not reassigned independently.

At positive switching ratio, the independent endpoint injection blocks control the massive poles. At the nested boundary the cumulative denominator reduces to the remaining one-color denominator with the compatible prescription. In the inner region, retain the shell measure as a fixed distribution and use the same injection blocks. These give the compact parameter-family bounds used in the one-color mixed estimate, now with the explicitly permitted cumulative factor.

Thus the matrix gains in (6) and (11) persist for the actual mixed branches. The corresponding outer estimate is again $O(tr)$; the region with one photon of order $\epsilon$ contributes $O(\epsilon)$ per shell of the other photon, and the region with both photons of order $\epsilon$ contributes $O(\epsilon)$.

## Momentum delta and conclusion

The full microscopic hard delta contains all switching injections, whereas a modifier endpoint preserves the massive momentum and omits its injection from the hard delta. Apply the massive submersion pushforward before comparing them, as in the fourth-order pair calculation. The resulting hard factors and external velocity parameters differ smoothly by $O(\epsilon)$ on compact Fourier switching support. An unsubtracted two-color eikonal kernel has at most $O((1+|\log\epsilon|)^2)$ from its two marginal soft scales. Hence this additional common-parameter replacement error is

\[
O\!\left(\epsilon(1+|\log\epsilon|)^2\right)\longrightarrow0.
\]

The genuine hard recoil in photon momenta is retained in (11)–(12), rather than put into this smaller switching-only error.

The double-shell sum and inner estimates now give a finite switching-independent local limit for the complete colored two-outgoing-ray group on the stated compact support. Restoring the identical-photon factorial and the Born pairing's Fermi sign preserves the result. The proof handles a specified two-soft contribution to order $e^6$; it does not prove the entire sixth-order coefficient or any all-order assertion.

The next extension is a group with different incoming/outgoing ray choices. Its Gaussian reference contains the finite advanced phase instead of zero. Products of that phase with a one-color subtracted remainder must be retained. Schwartz tails, forward support, overlapping hard singularities, same-ray self-energy attachments, and the other two-loop graph classes remain separate work.

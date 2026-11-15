# Polynomial domain bound for radial ray forms

Status: new quantitative extension, awaiting independent review. For a fixed completed regular non-self ray group, the radial-only estimate of [profile-ray-radial.md](profile-ray-radial.md) can be made polynomial in massive energy and inverse same-side separation. A direct finite-cutoff tensor estimate retains the same photon radial domain and controls the complementary switching range. Dyadic switching summation then admits arbitrary Schwartz switching; Hilbert-valued flatness admits full massive \(\mathcal D_2\) tails.

The theorem below assumes a fixed smooth hard core and hard momentum-delta parametrization with the explicitly stated polynomial bounds. It does not prove that the entire QED coefficient has such a global hard decomposition. Singular hard thresholds, forward hard kernels, and missing self-ray matching are not absorbed into that assumption without proof.

## Fixed group and hard-core hypothesis

Fix a finite completed group from the radial theorem: non-self physical photon colors, all actual microscopic/mixed/Weyl/Coulomb placements and ray orderings, arbitrary real creation/annihilation half-edges, and the allowed sector Wightman closures. Selected physical rays have distinct same-side momenta. Every actual endpoint switching injection remains independent. Hard photons outside the selected soft group may be genuine identity spectators.

Let \(P\) denote the selected massive spatial momenta on both sides and put

\[
E(P)=1+\sum_a p_a^0,
\qquad
s(P)=\left(1+\sum_{a<b,\ s_a=s_b}
|\mathbf p_a-\mathbf p_b|^{-2}\right)^{-1/2}.
\tag{1}
\]

If the pair set is empty, set \(s=1\). Up to fixed constants, \(s\) is the minimum of one and the same-side Cartesian momentum separation. It does not measure an incoming–outgoing gap. Every inverse-distance loss in this theorem is a power of this same-side quantity.

The hard-core hypothesis is quantitative. There is one common hard momentum-delta pushforward retaining every selected ray anchor and every real photon momentum as a parameter. The resulting hard spinor kernel, the coordinate pullbacks, and their Jacobians have the following properties for the finite derivative orders required by the group:

* They are smooth on a recoil neighborhood of radius at least \(cE^{-a_H}s^{b_H}\).
* Their needed derivatives there are bounded by \(CE^{A_H}s^{-B_H}\), with fixed finite exponents and derivative orders.
* For the finite-cutoff complement they have a fixed smooth extension with polynomially bounded derivatives in the residual and hard switching variables, again with polynomial \(E,s^{-1}\) constants. The chart acts on massive variables; it does not differentiate or change the external photon angles in a test packet.

These are hypotheses on the selected fixed regular kernel. A globally smooth core with polynomial finite jets satisfies them. A physical hard kernel containing a threshold or a forward pole may not, even when its selected ray denominators satisfy the estimates below.

Choose a smooth, fixed, momentum-dependent soft radius

\[
R(P)=cE(P)^{-a_*}s(P)^{b_*}\leq1
\tag{2}
\]

small enough for both the hard neighborhood and the quantitative recoil margin proved below. Use the same smooth color cutoff \(\chi(k/R(P))\) in every branch, and an analogous active real-photon cutoff. This cutoff depends on \(P\), but not on \(\epsilon\). Its derivatives have polynomial \(E,s^{-1}\) bounds. The theorem concerns this fixed localized group. Its complementary photon regions must belong to a separately controlled hard decomposition in an application to the full QED coefficient.

## Radial state norm

Fix \(0\leq\nu<1\) and \(D_j=r_j\partial_{r_j}\). The local state norm is

\[
\mathcal R_{\nu,M,L,B}(u)^2
=\sum_{|\alpha|\leq M,\,|\beta|\leq L}
\int d\mu_m(P)\,d\mu_0(k)
\left|
\prod_j(1+r_j^{-\nu})(1+r_j)^B
\partial_P^\alpha D^\beta u(P;r,\omega)
\right|^2.
\tag{3}
\]

It contains no angular derivative. Finite particle, spin, and species sums are understood. Its massive-supremum variant may be used instead. Polynomial massive weights will be added at the end. Every fixed finite index choice is finite on the prescribed \(\mathcal D_1\) photon class with compact massive support, including unbounded spectator energies and their correlations with angular frequency.

## Polynomial radial denominator margin

The [domain denominator argument](domain-tail.md) applies with one change of tested variables. Include internal photon coordinates, normalized endpoint injections, and real normalized radii in \(z\), but keep real directions \(\omega_j\in S^2\) as parameters. The radial no-pinch theorem proves that the corresponding conormal sum cannot vanish: its real-radius component is \(2\sigma_j n(\omega_j)\cdot x_{a,i}\), which forces its timelike endpoint event to zero. Remaining events are the many-ray virtual problem.

All normalized defining functions are polynomial in \(p_a^0,\mathbf p_a,z\), the scale ratios, and the components of \(\omega_j\). Impose the mass-shell and sphere equations as polynomial constraints. The inner real parameters satisfy a finite union of compact algebraic face conditions: either the normalized real scale or its switching ratio is one. Inner virtual photons use their fixed-distribution conormal cones, as in the domain note.

With the allowed conormal signs and \(\sum|\lambda_j|=1\), use the combined margin

\[
\mathcal H_{\rm rad}
=\left(
\left|\sum_j\lambda_jd_zf_j\right|^2
+\sum_j|\lambda_jf_j|^2
\right)^{1/2}.
\tag{4}
\]

The gradient contains no real angular component. Positivity follows from the radial theorem at every closed hierarchy boundary. Minimize on the compact semialgebraic family \(E\leq t^{-1}\), same-side separation at least \(t\), with all normalized parameters and angular spheres included. The one-variable semialgebraic growth argument used in [domain-tail.md](domain-tail.md) gives finite exponents with

\[
\mathcal H_{\rm rad}\geq cE^{-A_0}s^{B_0}.
\tag{5}
\]

Thus the existing finite integration-by-parts construction gives

\[
|\langle\partial_P^\alpha\partial_\vartheta^\beta
T_{P,\vartheta,\omega},\phi\rangle|
\leq CE^{A_1}s^{-B_1}
\max_{|\gamma|\leq m}\|\partial_z^\gamma\phi\|_\infty,
\tag{6}
\]

uniformly in all angular parameters. The derivative order \(m\) depends on the fixed graph, not on energy or separation. Pole cutoffs have width a smooth polynomial lower bound from (5); their derivatives cost only powers of \(E,s^{-1}\). No angular derivative of the photon wave function is introduced.

Exact recoil changes the normalized defining functions and their gradients by the largest soft scale times a polynomially bounded smooth factor. Hence a radius of the form (2), with fixed finite exponents, keeps the exact margin above half the linearized one. The small-switching radius can likewise be taken to satisfy

\[
\lambda_0(E,s)\geq cE^{-u}s^v.
\tag{7}
\]

On an energy/separation dyadic piece, the radii (2) are comparable to a fixed polynomial radius for that piece. Use that fixed radius for the photon annular coordinates, treating the original \(P\)-dependent cutoff as a smooth multiplier. Its massive derivatives cost only polynomial powers. This avoids an unrecorded angular or nonradial change of photon variables.

## The rest of the compact estimate

The forest is finite at a fixed group order. Its Hadamard divisions use only finitely many scale derivatives, already covered by (6). Ordered Dirac numerators, current prefactors, profile factors, and the assumed hard-core jets have polynomial \(E,s^{-1}\) bounds. The radial Sobolev conversion consumes a fixed number of massive and radial derivatives. Massive measure/chart comparisons have polynomial energy costs. Photon dyadic square sums are the explicit convergent sums in [profile-ray-radial.md](profile-ray-radial.md); inserting the polynomial radius (2) and its derivatives produces only further polynomial losses.

The integrated Gaussian references also have the required dependence. For a cross-side reference, use the uncut advanced expression first. Advanced support requires the profile displacement to compensate the sum of a future and a past proper-time displacement. Since \(v^0\geq1\), Schwartz profile decay controls every needed proper-time moment; current prefactors and massive derivatives cost polynomial energy. The difference introduced by the fixed momentum cutoff is a regular complement away from the photon origin. Apply (6) on its momentum annuli, with profile decay at large momentum. The lower annular endpoint (2) contributes at worst powers and finite logarithms of \(R(P)^{-1}\), hence polynomial \(E,s^{-1}\) loss. Same-side physical references cancel, and sector closures have zero reference. Compact sector integration costs finite total-variation factors without an inverse physical–sector velocity gap.

Consequently, for packets supported in \(E\leq E_*\), \(s\geq s_*\), and independent normalized switching tests \(f_i\) supported in a fixed unit ball, the completed small-cutoff estimate is

\[
|\mathcal B_{G,\lambda}(u,v;f_1,\ldots,f_n)|
\leq C E_*^a s_*^{-b}
\prod_iP_m(f_i)
\mathcal R_{\nu,M,L,B}(u)
\mathcal R_{\nu,M,L,B}(v),
\quad 0<\lambda\leq cE_*^{-u}s_*^v.
\tag{8}
\]

All exponents and seminorm orders are fixed for the group. Here \(P_m\) is a finite compact-test seminorm. The estimate is multilinear in the independently polarized switches; it does not require each dyadic test to have integral one. The matching microscopic and modifier endpoint always carry the same assigned test.

## Coarse finite-cutoff estimate with the same photon domain

A coarse bound retaining the photon norm is needed outside (7). For this regular ray class it follows directly from the actual finite-cutoff kernel; a closed-graph assertion on a topology lacking angular derivatives is unnecessary.

On each microscopic chain change its independent actual injections to cumulative residual momenta,

\[
R_{a,j}=\sum_{i\leq j}(\sigma_{a,i}k_i+q_{a,i}),
\qquad
q_{a,j}=R_{a,j}-R_{a,j-1}-\sigma_{a,j}k_j.
\tag{9}
\]

This is triangular with Jacobian one, with all internal photon momenta and active real photon momenta retained. For an asymptotic endpoint use its individual residual \(\ell_{a,i}=\sigma_{a,i}k_i+q_{a,i}\). Every exact microscopic singular factor is now the Dirac Feynman propagator in its own variable \(p_a+s_aR_{a,j}\). Shift that variable to obtain the fixed tempered propagator. Each asymptotic singular factor is independent as well: using \(t=\ell^0-(\mathbf p/p^0)\cdot\boldsymbol\ell\) gives \((p\cdot\ell\pm i0)^{-1}=(p^0)^{-1}(t\pm i0)^{-1}\). Internal photon Feynman, shell, and PV factors retain their own independent color variables.

Thus all singular factors form a fixed finite tensor product of tempered distributions. Correlations are carried by the smooth switching, profile, cutoff, numerator, and hard-core test. Finite-order Weyl and Coulomb expansions are finite sums of such expressions. Density diagonals identify massive labels or spectators; they do not impose a hidden relation between the endpoint injections in (9).

Translations by \(p\), the asymptotic linear changes, the fixed soft cutoffs, and their needed derivatives have polynomial \(E,s^{-1}\) costs. The assumed hard extension is polynomially controlled in the remaining residual variables. A fixed Schwartz seminorm of the tensor product therefore yields, for all \(\lambda>0\),

\[
\boxed{
|\mathcal B_{G,\lambda}(u,v;f_1,\ldots,f_n)|
\leq C E_*^{a_0}s_*^{-b_0}
\lambda^{-K}(1+\lambda)^{2K}
\prod_iP_{m_0}(f_i)
\mathcal R_{\nu,M_0,L_0,B_0}(u)
\mathcal R_{\nu,M_0,L_0,B_0}(v).
}
\tag{10}
\]

The power \(K\) need not be small. Dilation of each switching transform contributes a fixed inverse power for \(\lambda<1\); polynomial growth of the hard test is allowed for large \(\lambda\). The derivative orders remain independent of \(E_*,s_*,\lambda\).

Real photon momenta are parameters during this tensor estimate. Internal test derivatives act on smooth hard pullbacks and consume massive packet derivatives; they do not differentiate an external photon angle. The final real shell integrations are controlled by radial \(L^2\) weights and finite massive Sobolev embedding. Identity spectators are integrated by Cauchy–Schwarz. Thus (10) retains the domain (3), rather than replacing it by an angular Schwartz seminorm. The independent-injection and smooth massive-chart hypotheses are essential to this conclusion.

For a more general selected QED expression, a coarse estimate may instead be supplied by the fixed-coefficient domain/adjoint closed-graph argument of [massive-state-extension.md](massive-state-extension.md), but its state seminorm must first be shown to retain the needed photon domain. The tensor construction above establishes that point for the present fixed regular ray group only.

## Arbitrary Schwartz switching, uniformly in the states

Let \(F_i=\widetilde g_i/(2\pi)^4\) be arbitrary Schwartz switching transforms. Decompose each into a ball and dyadic annuli \(R_i=1,2,4,\ldots\), with smooth cutoffs \(\theta_{R_i}\). On a tuple put \(T=\max_iR_i\), \(\lambda=\epsilon T\), and

\[
f_{i,\mathbf R}(X)=T^4\theta_{R_i}(TX)F_i(TX).
\tag{11}
\]

These tests have fixed unit-ball support. For any desired Schwartz weight \(D\),

\[
P_{m_*}(f_{i,\mathbf R})
\leq C T^{4+m_*}R_i^{-D}\,
S_{m_*,D}(F_i),
\tag{12}
\]

where \(m_*=\max(m,m_0)\) and \(S\) is a finite Schwartz seminorm. This includes the derivative loss from a much smaller annulus \(R_i\ll T\).

Use (8) when \(\lambda\) is below (7). If it is above that radius but below one, (10) costs at most an additional \(E_*^{uK}s_*^{-vK}\). If \(\lambda>1\), its large-scale cost is at most \(T^K\), since \(\epsilon\leq1\). Thus, after enlarging the finite state indices, each dyadic tuple is bounded by

\[
C E_*^A s_*^{-B'}
T^{n(4+m_*)+K}\prod_iR_i^{-D}
\prod_iS_{m_*,D}(F_i)
\mathcal R_*(u)\mathcal R_*(v),
\tag{13}
\]

with, for example, \(A\geq\max(a,a_0+uK)\) and \(B'\geq\max(b,b_0+vK)\). The norm \(\mathcal R_*\) dominates both norms in (8) and (10).

At least one \(R_i=T\), and for dyadic scales

\[
\sum_{\max R_i=T}\prod_iR_i^{-D}\leq C_{n,D}T^{-D}.
\]

Choosing

\[
D>n(4+m_*)+K
\tag{14}
\]

makes the tuple sum absolutely convergent, uniformly in \(0<\epsilon\leq1\) and in the stated state norms. The tail \(T>H\) is \(O(H^{n(4+m_*)+K-D})\). Consequently

\[
\boxed{
|\mathcal B_{G,\epsilon}(u,v;g_1,\ldots,g_n)|
\leq C E_*^A s_*^{-B'}
\prod_iS(F_i)\,
\mathcal R_*(u)\mathcal R_*(v)
}
\tag{15}
\]

for arbitrary Schwartz switching tests. This is a state-uniform estimate, not merely a fixed-vector scalar scaling lemma.

Each fixed tuple has the compact-test local limit as \(\epsilon\to0\). Dominated summation passes that limit through the switching decomposition. The integrals of (11) are the original dyadic switch integrals, so their sums restore \(\prod_i\int F_i\). On the physical diagonal this is \(g(0)^n=1\). The local switching independence is therefore preserved. At fixed positive cutoff, equality with the original switching expression follows from the fixed tensor-distribution construction and Schwartz convergence of the switching decomposition.

## Hilbert-valued massive flatness

Let \(\mathcal H_{\nu,L,B}^{\rm rad}\) be the photon Hilbert space with the finite radial derivatives and weights in (3). A prescribed \(\mathcal D_1\) packet is Schwartz in massive momentum with values in this Hilbert space: the radial Schwartz estimates are uniform in all angles, the angular spaces have finite volume, and the only small-energy integral is \(\int_0^1r^{1-2\nu}dr\).

For a \(\mathcal D_2\) packet, every massive jet vanishes on each same-side coincidence set, pointwise in the photon variables and hence in \(\mathcal H_{\nu,L,B}^{\rm rad}\). Taylor's formula along the nearest-pair normal segment therefore gives

\[
\|\partial_P^\alpha u(P)\|_{\mathcal H_{\nu,L,B}^{\rm rad}}
\leq C_N s(P)^N
\sup_{0\leq t\leq1}
\|\partial_P^{\leq|\alpha|+N}
u(\pi P+t(P-\pi P))\|_{\mathcal H_{\nu,L,B}^{\rm rad}}.
\tag{16}
\]

The normal segment has bounded length when \(s<1\), so polynomial massive weights remain comparable. The original zero neighborhood may shrink with massive energy, photon energy, or angle. Only the vanishing jets and the uniform radial Schwartz bounds are used; no photon-independent neighborhood width is assumed.

Take a massive energy/separation partition \(u_{j,l}=\chi_j(E)\theta_l(s)u\), with \(E\asymp2^j\), \(s\asymp2^{-l}\). Derivatives of the separation cutoff cost finite powers of \(2^l\). For any required decay exponents \(J,N\), equation (16), massive Sobolev embedding, and the radial Hilbert-valued Schwartz bounds give

\[
\mathcal R_*(u_{j,l})
\leq C\,2^{-Jj}2^{-Nl}\,
\mathcal Q(u),
\tag{17}
\]

where \(\mathcal Q\) is one finite polynomially weighted massive/radial Sobolev norm, with more massive derivatives but no photon angular derivatives. It is finite for every \(u\in\mathcal D_2\). One can choose the normal Taylor order above \(B'+M_*+1\) and the massive energy weight above \(A+\tfrac12\dim P+1\), with the finite Sobolev increment added, to make the sum below geometric. The Cartesian same-side separation in (1) is used; velocity and rapidity gaps have already been absorbed by polynomial energy factors in the denominator bound.

For bra and ket pieces, bound the combined energy and inverse separation by products of their individual powers. Equations (15)–(17) then give an absolutely summable fourfold packet series, uniformly in \(\epsilon\). Choose \(J>A+1\), \(N>B'+1\), increasing the finite indices in \(\mathcal Q\) if necessary. Compact-piece limits pass through that series, and finite-cutoff equality follows from the same coarse construction. Thus the selected group extends to the full massive \(\mathcal D_2\) tails with

\[
\boxed{
|\mathcal B_{G,\epsilon}(u,v;g_1,\ldots,g_n)|
\leq C\prod_iS(F_i)\,\mathcal Q(u)\mathcal Q(v),
\qquad u,v\in\mathcal D_2,
}
\tag{18}
\]

and its compact-piece adiabatic limit extends with switching independence. The photon part of \(\mathcal Q\) remains radial only, so arbitrary joint angular-frequency/spectator-energy correlations allowed by the input domain are included.

## What this does and does not globalize

Equations (15) and (18) provide the quantitative interface requested by [massive-state-extension.md](massive-state-extension.md), now retaining the full prescribed radial photon domain. They apply to the fixed smooth polynomially controlled hard core and its fixed momentum-dependent soft group. Their proof supplies the denominator margin, small-radius dependence, completed forest constants, coarse finite-cutoff estimate, switching summation, and same-side flatness summation.

They do not construct a global QED hard decomposition with those hypotheses. An inverse incoming–outgoing transfer gap or a hard threshold distance cannot be absorbed by \(\mathcal D_2\) flatness, which concerns same-side coincidence only. Nor does a shrinking soft cutoff prove the complementary hard region. Self-ray hard jets and matching constants require their own quantitative completed estimates before they can be substituted for the present regular core. The fixed-anchor massive parametrization and independent injections must be retained throughout; imposing a singular constraint among injections or moving photon angles in a hard chart would invalidate the stated norm argument.

For relative-profile passage beyond compact massive support, the photon-mode estimates have polynomial energy losses by the timelike bound \(p\cdot n\geq m^2/(2E)\), and the same Hilbert-valued packet summation applies. The explicit scalar-phase argument in the “Relative mode and scalar phase” section of [profile-fourth-order-full.md](profile-fourth-order-full.md) supplies compact finite-derivative convergence and polynomial energy/same-side-gap bounds for the quadratic BCH and Coulomb-difference generators. At any fixed particle content and formal order, their finite sums and products have the same type of bounds. These are separate one-color estimates, not consequences of coefficientwise intertwiner norm convergence alone.

There is now an essential domain qualification. The estimates in this note use infinite-order flatness, so they also extend the selected regular forms to a larger flat-at-coincidence class. The [explicit domain counterexample](profile-domain-counterexample.md) shows that a relative photon annihilator can send an original joint-neighborhood \(\mathcal D_2\) vector into that larger class without leaving an open zero neighborhood. Thus the norm estimates can control the image, but do not prove that it belongs to the literally stated \(\mathcal D_2\). Any profile passage using the enlarged flat-space extension must be named as such; it cannot establish the original clause (2) on its declared domain without a formulation change. The regular-group estimates themselves remain valid, and no full-QED scheme or hard-kernel assertion is included in this transfer theorem.

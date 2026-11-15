# Massive domain extension for the completed forward group

The completed fourth-order exchange-only, vacuum-polarization, and sector-conjugation groups extend from compact massive packets to arbitrary pure two-electron packets in the stated $\mathcal D_2$ domain. Their compact estimates have only polynomial losses in massive energy and inverse same-side separation, and their allowed switching radius shrinks only polynomially. The transfer theorem in [massive-state-extension.md](massive-state-extension.md) then applies.

The extension concerns the three groups already completed in [forward-box.md](forward-box.md), [forward-polarization.md](forward-polarization.md), and [forward-sector.md](forward-sector.md). It does not add the unresolved dispersive off-shell vertex/self group, other particle contents, or arbitrary external photon tails. The derivation awaits independent review.

## Quantitative statement

Fix $m>0$, the profile, an allowed Schwartz switch, and the joint normalization used in the three component notes. For the sector term fix a compact finite-variation measure $\nu=\varrho_0+2\varrho_1$. All constants below may depend on finitely many profile and switching seminorms, $m$, and that fixed sector data.

Initially restrict the two incoming and two outgoing electron momenta to

\[
1+\sum_a p_a^0\leq R,
\qquad
|\mathbf p_1-\mathbf p_2|\geq\delta,
\qquad
|\mathbf p'_1-\mathbf p'_2|\geq\delta,
\qquad0<\delta\leq1.
\]

Increasing a fixed lower bound on $R$ if necessary, put $W=R/\delta\geq1$. Incoming–outgoing equality is allowed, including both forward routings.

For each of the three completed groups $G_\epsilon$, there are fixed finite integers $A,B,L$ and constants $C,c>0$ such that

\[
|G_\epsilon(f,g)|
\leq C W^A P_L(f)P_L(g),
\qquad
0<\epsilon\leq cW^{-B}.
\tag{1}
\]

The order $L$ is independent of $R,\delta$. The compact-packet limits from the component notes are the limits in (1). The sections below establish the polynomial support dependence of every ingredient, including the hard complements. No assertion is made that an unspecified compact constant is automatically polynomial.

## Massive geometry and coordinate radius

For $p=(E_x,x)$ and $q=(E_y,y)$ on the mass shell, with their energies at most $R$, the Hessian of $E_x=\sqrt{m^2+|x|^2}$ gives

\[
\left|\frac{x}{E_x}-\frac{y}{E_y}\right|
\geq\frac{m^2}{R^3}|x-y|,
\]

\[
p\cdot q-m^2
\geq\frac{m^2}{2R^2}|x-y|^2.
\tag{2}
\]

Thus the relevant same-side velocity gap is at least $c_m\delta R^{-3}$. In the pushforward of the total momentum delta, first use the three spatial conservation equations and then select a component of the remaining energy gradient. At least one component has magnitude $c_m\delta R^{-3}$. Every derivative of the massive energy functions on these sets is bounded by a fixed power of $R$ (indeed many are bounded uniformly because $m>0$). The implicit-function Jacobian, its fixed finite derivatives, and a permissible chart radius therefore lose only finite powers of $R$ and $\delta^{-1}$.

A finite cover may be chosen with polynomially many such charts: the massive support has polynomial volume in $R$, and the chart radii have polynomial lower bounds. Smooth partitions on this cover have polynomial derivative bounds. The direct and exchanged forward neighborhoods can be made disjoint using a radius at most a fixed multiple of $\delta$; reducing it further by any polynomial factor preserves this property.

Spinors cause no additional type of loss. The explicit boost formula in the proposition has denominator $\sqrt{2m(p^0+m)}$, bounded away from zero, and numerator linear in $p$. Spinors and all required finite momentum derivatives are polynomially bounded. The on-shell measure factors are bounded by powers of $m^{-1}$ and $R$.

For a future null momentum $k=r(1,\omega)$,

\[
p\cdot k\geq\frac{m^2}{2R}r,
\qquad
1-\frac{\mathbf p}{p^0}\cdot\omega
\geq\frac{m^2}{2R^2}.
\tag{3}
\]

These inequalities control real-photon denominators and radial coarea even at large boosts. They require no separation between a sector velocity and an external electron velocity.

## Soft and forward distribution chart

The normalized defining functions in the completed box forest, the polarization group, and the radiative kernels entering sector conjugation are polynomial in the four-momenta, normalized photon variables, switching injections, and scale ratios, after adjoining the polynomial mass-shell equations. Their delta factors have signed conormals; only the actual Feynman factors have the one-sided conormals. The component notes prove absence of the relevant conormal cancellation on their compact normalized domains.

Apply the combined-margin construction of [domain-tail.md](domain-tail.md) to these actual constrained families. For normalized allowed coefficients $\lambda$, use

\[
\mathcal H^2
=\left|\sum_j\lambda_jdf_j\right|^2
+\sum_j|\lambda_jf_j|^2,
\qquad\sum_j|\lambda_j|=1.
\tag{4}
\]

The already proved geometric exclusions make $\mathcal H$ positive. The conditions $R\leq t^{-1}$, $\delta\geq t$, mass-shell equations, normalized annuli or fixed-photon inner charts, and closed ratio cubes are semialgebraic. Compact minimization followed by the semialgebraic one-variable growth property gives

\[
\mathcal H\geq cW^{-N}
\tag{5}
\]

for some finite fixed $N$. This includes the signed delta conormals of the actual constrained forward kernels; it does not apply the unconstrained outgoing-ray theorem to those deltas.

Pole partitions of width $cW^{-N}$ and a fixed number of integrations by parts give finite distribution seminorm bounds with polynomial $W$ losses. The number of integrations and test derivatives depends only on the fixed fourth-order group. It is not increased when the gap decreases. Exact recoil and the momentum-delta coordinate changes are smooth perturbations with polynomial derivative bounds, so the permissible common soft radius can be chosen as

\[
\rho_*(R,\delta)=cW^{-N_*}.
\tag{6}
\]

The gains already established in the component notes are preserved: the box forest gains $rt$ in its two ordered scales; polarization gains two powers of transfer; the grouped radiative kernels have logarithmic rather than inverse real-photon growth. Summing their normalized shells introduces at most powers of $1+|\log\rho_*|$, which are bounded by a further fixed power of $W$.

## Exchange-only hard complement

The following estimates apply to the completed group of [forward-box.md](forward-box.md), including its reconstruction and finite Gaussian contact.

### Physical two-electron cut

For a same-side pair,

\[
s=(p_1+p_2)^2,
\qquad s-4m^2\geq\frac{m^2\delta^2}{R^2}.
\tag{7}
\]

In the center-of-mass frame the internal two-electron cut has radius

\[
\kappa=\sqrt{s/4-m^2}\geq\frac{m\delta}{2R}.
\]

The radial energy coordinate has derivative $2\kappa/\sqrt{m^2+\kappa^2}$, whose inverse is at most a fixed multiple of $R^2/\delta$. A Lorentz boost to this frame and its inverse have matrix entries bounded by $C_mR$, and their required parameter derivatives are polynomially bounded. The cut and the accompanying principal-value boundary value therefore have polynomial coarea constants and polynomial chart radii. The physical cut is retained; it is not discarded or replaced by a pointwise analytic function at threshold.

### Compact loop region

Choose a loop bound $|k|\leq C_mR$ and remove only the photon-origin neighborhoods of radius (6), using the forward partitions of the completed proof. All defining functions and the exclusion conditions are algebraic. The compact hard obstruction analysis in [forward-box.md](forward-box.md) leaves no new zero conormal sum: an adjacent on-shell photon cannot connect two equal-mass on-shell massive momenta unless its momentum is zero; a dependent intermediate-electron pair would reach the excluded two-electron threshold or the corresponding forbidden crossed-channel configuration. At forward zero transfer, repeated photon factors have the same Feynman prescription.

The combined-margin minimization may now include the loop radius $C_mR$ and the lower bound (6) on the removed photon-origin distances. These are polynomial parameter constraints. It therefore gives a polynomial lower margin on this hard region too. The finite chart cover, derivatives, and its volume cost only powers of $W$. The two-body radial description above explicitly covers the physical-cut coordinate and identifies its only threshold loss.

### Ultraviolet loop

For the fully microscopic box, on $|k|=U\gg R$ all four normalized propagator defining functions approach $K^2$, with the same Feynman prescription. Their coincident light-cone normals have the same allowed sign and do not cancel. The normalized distribution family is uniform for $R/U$ in a sufficiently small fixed interval. The two electron numerators and four-dimensional loop measure give the ultraviolet shell degree $U^{-2}$. Required finite external derivatives retain a summable degree, with polynomial external factors. Thus the microscopic ultraviolet sum has a polynomial $R$ bound.

This same-sign argument is not applied to mixed shell factors. Their unbounded regions are handled directly by endpoint placement:

* With one virtual and one mixed Wightman exchange, the charged line having only the virtual microscopic endpoint bounds that virtual transfer by a difference of two packet momenta, hence by $O(R)$ for small actual injections. The other line then bounds the real photon momentum by $O(R)$. There is no linked ultraviolet region in this case.
* With two Wightman exchanges, a nonempty unbounded region can have a Compton pair on one microscopic line and asymptotic endpoints on the other. Its final massive radial coarea has the lower bound (3). The two real energies are comparable with factors at most polynomial in $R$, and each color has an asymptotic profile supplying arbitrary decay. Coalescing shell variables are treated by this energy coarea, not by pretending their conormals have a common Feynman sign.
* Pure Weyl or Coulomb colors have independent profile-decaying ultraviolet integrals. Their finite ray distribution orders and derivatives cost polynomial powers of $R$, $\delta^{-1}$, and photon energy; Schwartz profile decay absorbs them.

The reference multiplier $b_\eta(p',p)$ and its finite derivatives are polynomially bounded. In its advanced-support representation, the required profile displacement has time component at least $r+t+s$ for future normalized velocities. Differentiating a velocity adds polynomial factors in proper time, absorbed by higher Schwartz moments of the profile; the prefactor $v\cdot u$ is polynomial in $R$. No inverse incoming–outgoing separation is introduced. The Schur reconstruction term and its diagonal contact therefore obey (1).

## Vacuum polarization complement

For the one-loop normalization in [forward-polarization.md](forward-polarization.md), the scalar function $a(z)=\pi(z)/z$ admits the Feynman-parameter representation, up to the fixed overall convention,

\[
a(z)=C\int_0^1dx\,x^2(1-x)^2
\int_0^1du\,
\frac1{m^2-u x(1-x)z-i0}.
\tag{8}
\]

For $z\leq0$, every denominator in (8) is at least $m^2$ in absolute value. Hence

\[
|a^{(j)}(z)|\leq C_{j,m},\qquad z\leq0,
\tag{9}
\]

for every fixed $j$. The surviving microscopic forward kernel is $-J_1\cdot J_2\,a(q^2)$, so it and its required finite derivatives have only polynomial massive growth. There is no massive-loop threshold on this spacelike region.

For actual injections sufficiently small by a polynomial radius, the transfer perturbation is $O(\epsilon R^N\delta^{-N})$ and stays a fixed distance from the massive timelike threshold. The soft transfer chart was already covered by (4)–(6).

In the pure modifier complement, the large real-photon momentum $q$ can reach a timelike loop threshold only through the shifted invariant $(q+\epsilon A)^2$. Below $|q|=c/\epsilon$, the slot-symmetrized tensor has the analytic Taylor estimate used in the compact proof, with a fixed polynomial in $|q|$. Above that value, a relative-injection coordinate has derivative of size $\epsilon|q|\geq c$. The one-loop logarithmic boundary kernel has fixed finite distribution order and polynomial growth; its coordinate losses are polynomial in $|q|$, while $\epsilon^{-1}\leq |q|/c$ in that region. The profile absorbs all these powers. No additional external energy or threshold-distance parameter occurs.

This establishes (1) for the entire polarization group, not just its limiting spacelike expression or its soft part. In particular its vanishing mixed and pure completions retain polynomial constants before taking the limit.

## Sector and marked real-photon constant

The sector group is the exact two-commutator expression of [forward-sector.md](forward-sector.md). Its generator uses the fixed compact measure $\nu$. The constant can be bounded by fixed powers of the support energy and by $\|\nu\|_{\rm TV}+\|\nu\|_{\rm TV}^2$; no smooth density is required.

A physical ray coefficient and each fixed finite massive derivative satisfy a bound of the form

\[
|\partial_p^\alpha j_{\eta,\epsilon,p}^\mu(r\omega)|
\leq C_{m,N,\alpha}R^{N_\alpha}
P_L(\widetilde g)P_L(\widetilde\eta)
\frac{(1+r)^{-N}}{r+\epsilon}.
\tag{10}
\]

To obtain (10), take the ray-parallel component of the switching momentum as the one-dimensional Cauchy coordinate. Its Jacobian and the location of the Cauchy pole are controlled by (3). Differentiating the ray momentum supplies another photon momentum in the numerator, so it does not add an extra inverse power of $r$; it only increases the fixed power of $R$ and the finite test seminorm. Compact sector velocities give the corresponding estimate with a fixed constant independent of the external massive energy or separation.

The compact proof's radiative exchange kernels have polynomial constants by the same constrained-family margin (4). Their first-order support condition may enlarge from $r\lesssim\epsilon$ to

\[
r\leq C_mR^2\epsilon
\tag{11}
\]

on an energy-$R$ set. This follows by squaring $p'=p+k-\epsilon T$ and using (3). Such a polynomial enlargement only adds fixed powers of $R$ to the inner estimates and a logarithm of $R$ to a shell count.

The intrinsic marked self/vertex group has no additional off-shell hard-current parameter: its marked photon is real. The fully microscopic term is confined by (11). For the one-loop comparison in [marked-self-ray.md](marked-self-ray.md), boost to the external electron rest frame. The boost and inverse have norm $O_m(R)$, and for a fixed Schwartz seminorm one has

\[
P_L(f\circ\Lambda)\leq C_{m,L}R^{2L}P_L(f).
\tag{12}
\]

The rest-frame spatial comparator, negative-energy gap, mass normalization, and one-loop hard Taylor/current subtraction use fixed scales depending on $m$. Transforming back costs only the finite seminorm powers in (12), finite spinor factors, and polynomial implicit-coordinate Jacobians. The logarithmic one-loop terms contribute at most additional powers of $1+\log R$, absorbed into $R^N$. This quantifies the already completed real-photon group; it makes no claim about the unresolved off-shell dispersive current.

For Compton placements with both external massive momenta bounded by $R$, the two real-photon energies obey

\[
c_mR^{-2}r\leq r'\leq C_mR^2r.
\tag{13}
\]

This follows from the exact massive Compton identity and its inverse process, using $p\cdot(1,\omega)\geq m^2/(2R)$. The energy equation solved for one photon radius has derivative at least $m^2/(2R^2)$ by (3). Its finite derivatives therefore have polynomial constants. At large photon energy, (13) transfers either profile's Schwartz decay to the other energy with only a fixed polynomial loss in $R$.

These bounds cover the first sector commutator's logarithmic marked kernel and the second commutator's two-photon recoil and coherent Compton terms. Coulomb factors multiplying a first-order remainder have polynomial rapidity losses by (2) and the invariant bound in [domain-tail.md](domain-tail.md); their logarithms are multiplied by the already established positive inner power. The marked polarization and vacuum components use the same analytic and threshold estimates as (8)–(9). Thus every component of the complete sector expression has (1), with no inverse distance between sector and electron velocities.

For these marked-ray and Compton subpieces one can choose conservative explicit powers. After enlarging the outer support threshold to $\max(r,r')\geq C_mR^4\epsilon$, the exact grouped Compton numerator and its denominators are bounded by $C_mR^6$ before radial coarea and by $C_{m,\nu}R^8$ after the contraction. A fixed derivative order $d$ can be covered by $R^{10(d+1)}$. Local choices $r_*=c_m\delta R^{-5}$ and $\epsilon_*=c_m\delta R^{-10}$ suffice for these subpieces. The full group uses the minimum of these radii and the polynomial conormal radius (6); no particular exponent $10$ is asserted for every box chart.

## Schwartz switching and the coarse bound

The quantitative estimates first use joint Fourier switching tests in a fixed compact normalized ball. Their derivative order is fixed, and their constants are polynomial as in (1). Choose the actual-injection localization radius to be a fixed small multiple of $cW^{-B}$. Its derivatives cost only powers of $W$.

Inside that localization, the dyadic rescaling of [scaling-tail.md](scaling-tail.md) or the explicit construction in [forward-box.md](forward-box.md) reduces each switching annulus to the same compact-test estimate. Its common actual scale lies within the allowed polynomial radius. Rescaled test derivatives cost fixed powers of the annular radius; Schwartz decay absorbs them. The complement of the actual-injection localization is controlled by the completed group's fixed tempered distribution, with a fixed inverse power of the localization radius. This adds only polynomial $W$ losses. Hence (1) holds for each fixed arbitrary Schwartz switch, with finitely many of its seminorms in $C$.

The coarse complementary switching estimate required by the transfer theorem is available for these completed groups. The exchange group is a finite sum of fixed colored Wick contractions and modifier products; its adjoint has the corresponding reversed Wick-product construction. The polarization group uses the fixed renormalized two-current distribution and the same finite endpoint products. The sector group is the coefficient of the exact finite-cutoff conjugation difference. Each group and its adjoint therefore has the finite-cutoff $\mathcal D_1$ and switching-distribution properties used in [massive-state-extension.md](massive-state-extension.md). Its closed-graph argument gives

\[
|G_\epsilon(f,g)|\leq C\epsilon^{-K}P_M(f)P_M(g)
\tag{14}
\]

for fixed finite $K,M$. This claim is made for the fixed completed group, not for an individual shrinking forward region.

Combining (1) with (14) for $\epsilon\geq cW^{-B}$ gives a polynomial bound uniform for all $0<\epsilon\leq1$. The seminorm orders remain fixed throughout.

## Full two-electron domain

Let $f,g$ be arbitrary pure two-electron Schwartz packets belonging to $\mathcal D_2$, with no external photons or ghosts. They vanish on a neighborhood of their respective two-electron coincidence sets. The neighborhood need not have a uniform width. All derivatives are consequently flat on those diagonals, and the Taylor estimate in [domain-tail.md](domain-tail.md) absorbs every fixed inverse power of same-side separation.

Apply the dyadic energy/separation decomposition of [massive-state-extension.md](massive-state-extension.md) separately to the bra and ket. The uniform polynomial group bound is summable against arbitrary Schwartz energy decay and arbitrary-order coincidence flatness. At positive cutoff the sum equals the original group by (14), and dominated summation passes each compact-packet limit through the four dyadic packet indices.

Thus the exchange-only fourth-order form, the fourth-order polarization-insertion form, and the complete fourth-order sector-conjugation difference each have a switching-independent limit for every such $f,g$. The direct and exchanged routings retain their spin permutation and Fermi sign. The sector conclusion remains linear plus quadratic in the fixed allowed measure $\nu$.

This removes the compact massive restriction from precisely these completed groups. It does not establish the whole fourth-order coefficient, since its separate dispersive off-shell vertex/self group is not supplied by this argument. Nor does it extend the conclusion to arbitrary particle contents, arbitrary external-photon tails, or all perturbative orders.

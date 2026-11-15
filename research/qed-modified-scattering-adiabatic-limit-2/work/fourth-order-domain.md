# Massive domain extension for the remaining fourth-order group

The connected exchange/self-current group completed in [forward-self-reference.md](forward-self-reference.md) and the isolated/spectator groups completed in [isolated-fourth-order.md](isolated-fourth-order.md) admit polynomial massive-momentum bounds. The transfer theorem in [massive-state-extension.md](massive-state-extension.md) therefore extends these particular limits to arbitrary pure two-electron $\mathcal D_2$ packets, with the fixed common normalization and arbitrary Schwartz switching.

The finite particle phase is retained. The isolated fourth-order coefficient also retains its generally nonzero ordered Compton dressing form. This note does not replace the explicit fourth-order graph classification needed for an assertion about the whole coefficient. The new quantitative extension awaits independent review.

## Support and required estimate

Use the same support parameters as [forward-domain.md](forward-domain.md): all external massive energies have total at most $R$, both incoming and outgoing same-side spatial-momentum gaps are at least $\delta$, $0<\delta\leq1$, and $W=R/\delta$. Incoming–outgoing equal momenta remain allowed.

For each group considered here, the target is a bound

\[
|G_\epsilon(f,g)|
\leq C W^A P_L(f)P_L(g),
\qquad 0<\epsilon\leq cW^{-B},
\tag{1}
\]

with fixed finite $A,B,L$. Constants may depend on $m$, finitely many profile and switching seminorms, and the chosen fixed scheme. The derivative order $L$ does not grow with $R$ or $\delta^{-1}$.

The total-momentum pushforward, final massive-shell coordinates, forward partitions, and real-photon coarea already have polynomial bounds in [forward-domain.md](forward-domain.md). In particular,

\[
|\mathbf v_p-\mathbf v_q|\geq c_m\delta R^{-3},
\qquad p\cdot k\geq c_mrR^{-1},
\qquad1-\mathbf v_p\cdot\omega\geq c_mR^{-2}.
\tag{2}
\]

The additional issues are the full-energy self-band constants, their serial division, the finite same-particle reference, and the isolated two-loop hard roots.

## Quantitative full-energy self band

The common-scale and harder-self estimates use complete time-local spatial bands, not a truncated photon-energy kernel. Their exact chronological energy representation is the one used in [self-ray-analytic.md](self-ray-analytic.md). Its denominators have quantitative gaps even when the massive base momentum is not at rest in the chosen auxiliary frame.

For a one-electron intermediate state with open photons,

\[
E\left(\mathbf p-\sum_i\mathbf k_i\right)
+\sum_i|\mathbf k_i|-E(\mathbf p)
\geq(1-|\mathbf v_p|)\sum_i|\mathbf k_i|
\geq c_mR^{-2}\sum_i|\mathbf k_i|.
\tag{3}
\]

The first inequality is convexity of the massive energy. A cut containing at least three charged particles has the bound

\[
\Delta E\geq
\sqrt{9m^2+|\mathbf p|^2}-\sqrt{m^2+|\mathbf p|^2}
\geq c_mR^{-1}.
\tag{4}
\]

Additional photons cannot reduce this minimum at fixed total spatial momentum. At fixed perturbative order there are finitely many chronological sectors and cut denominators. Their required inverse gaps, residues, and finite residual derivatives therefore cost only finite powers of $R$.

A Lorentz transformation to an auxiliary rest frame has matrix norm and inverse norm $O_m(R)$; each fixed derivative of the standard boost is polynomially bounded. Applying the boost as a change of the complete integration variables keeps the spatial filter fixed in its own rest coordinates. It does not differentiate a moving filter through an unestimated photon-energy tail. Transformed profile, switching, and packet seminorms cost only finite powers of $R$.

Consequently the one-loop defect bounds used in the connected forward proof can be written quantitatively as

\[
\|\partial_u^j\Delta\Sigma_r\|
\leq C R^{A_j}r^{2-j}
(1+|\log r|+\log R)^N,
\qquad j\leq2,
\]

\[
\|\partial_u^j\Delta V_r\|
\leq C R^{B_j}r^{1-j}
(1+|\log r|+\log R)^N,
\qquad j\leq1.
\tag{5}
\]

These remain the projected defect estimates of the component proof. Complementary ports retain their ordinary bound and receive the already identified extra soft power from an adjacent propagator or an external projector. No stronger full-matrix defect estimate is introduced.

The below-band Taylor region may shrink to $|u|\leq cR^{-N_0}r$. Its complement in a normalized band is covered by the independent switching-energy coordinates. Their ratio is then bounded below by $cR^{-N_0}$, so their inverse Jacobians and partition derivatives again cost only powers of $R$. This quantifies the overlapping low-switching/high-switching cover in [forward-self-common.md](forward-self-common.md).

The same reasoning controls finite Euler derivatives of a spatial band. They preserve its annular support and the complete energy representation, so the weighted scale derivatives needed for the two-face subtraction have the same polynomial constants and fixed logarithmic powers.

## Transported mass division

The serial estimate must be made at the actual on-shell endpoint $p_*$. On an outgoing placement this is the transported $p'$, not the original incoming $p$. It lies in the energy-$R$ packet set. All coarea derivatives of this transport have polynomial bounds by (2).

For the lower-band mass tail, keep its assigned contact and current partner in the exact quotient

\[
\frac{F_{<\lambda}(p_*+\epsilon A)-F_{<\lambda}(p_*)}
{\epsilon(2p_*\cdot B+\epsilon B^2+i0)}
=
\frac{A^\alpha\int_0^1
\partial_\alpha F_{<\lambda}(p_*+t\epsilon A)\,dt}
{2p_*\cdot B+\epsilon B^2+i0}.
\tag{6}
\]

The relative variable $A$ and serial total $B$ are independent. A time component of $B$ rectifies the denominator; its derivative is $2p_*^0+O(\epsilon)$ and is bounded away from zero. The induced test transformations and their fixed finite derivatives have polynomial massive bounds.

The derivative tail in (6), with its mass forest retained, is bounded by

\[
C R^A\lambda
(1+|\log\lambda|+\log R)^N.
\tag{7}
\]

Thus the serial term has this same positive degree, uniformly in $\epsilon/\lambda$. The proper quadratic remainder at this base is $O(R^A\epsilon^2\log^N)$; its serial division is $O(R^{A'}\epsilon\log^N)$ and hence satisfies (7) for $\epsilon\leq\lambda$.

No estimate of a naked $O(\lambda^2)$ mass tail divided by $\epsilon$ is used. Nor is the base $p_*$ replaced by $p$ before this difference. Either replacement would manufacture an uncontrolled term of the type $|q|^2/\epsilon$.

The polarized kinetic/current conjugation in the compact proof is an exact algebraic identity with the same fixed scheme and independent switches. Polynomial estimates are applied after its complete local orbit, including derivative-switching and mass contacts, has been assembled. The quantitative extension introduces no new counterterm or scale-dependent mass condition.

## Connected forward forest and hard complement

The constrained common, softer-self, and softer-exchange distribution atlases have defining functions algebraic in the massive variables, injections, and normalized ratios. The forward proof excludes their conormal cancellations after mass division and complete band pushforward. The combined-margin method in [domain-tail.md](domain-tail.md), now applied to these actual constrained families, gives polynomial lower margins and a polynomial common recoil radius.

The support exclusions for a hard mixed color are also quantitative. A nonzero null momentum has timelike pairing at least $c_mr/R$. The perturbation from the softer color and injections has polynomial size in $R$ times their scale. Thus the empty-support hierarchy neighborhood can be chosen with ratio at least $cR^{-N}$, and its complementary partition costs only polynomial derivatives. The part between this ratio and one has at most logarithmic width in $R$.

Combining these chart bounds with (5)–(7) preserves the completed forest estimate in both orderings:

\[
|F_{qk,a}^{\lambda,r,\epsilon}(\varphi)|
\leq C W^A\min(\lambda,r)
(1+|\log\lambda|+|\log r|+\log W)^N P_L(\varphi).
\tag{8}
\]

The softer-exchange assertion is after the symmetry-complete self-band pushforward, as in [forward-self-hard-face.md](forward-self-hard-face.md). It is not promoted to an unintegrated loop-momentum identity. Inner photon regions use the independent energy coordinates and the same mass difference (6); their positive switching power and fixed finite seminorms have polynomial constants too.

The remaining hard one-loop self/current complement is polynomially controlled. Once the photon origin is removed by a polynomial radius, an active photon pole cannot meet an adjacent on-shell massive pole except at the removed origin. The two vertex electron factors have the same prescription even at $p'=p$. A positive dependence of opposite-sheet massive normals would require a timelike difference of the external on-shell momenta, whereas $p'-p$ is spacelike or zero. Compact hard conormal margins can therefore be quantified by the same semialgebraic construction.

At large loop momentum the logarithmic vertex and linearly divergent self integrals are estimated after their fixed local extension forest. A subtraction through the allowed degree leaves a summable inverse-loop power. It may be made at a fixed massive reference point for the estimate; matching it to the stipulated scheme adds only its fixed local polynomial and finite lower insertion forest. These additions are polynomial in the external momenta. No energy-dependent normalization is chosen. The complete time-local band and its hard complement are then recombined, retaining the current partner.

This proves a polynomial bound for the causal forest in the connected group, including its finite dispersive part rather than only its cut.

## Finite same-particle multiplier

The reference addback is the actual smooth multiplier

\[
c_\eta(v',v)
=c_2+
\frac i2\{K_\eta(v',v')+K_\eta(v,v)-2K_\eta(v',v)\}
+a(v')-a(v),
\qquad c_2=\frac{i}{8\pi}.
\tag{9}
\]

The endpoint asymmetry $a$ is kept. It is the fixed matched half-endpoint coefficient, not an arbitrary smooth function and not an adjustable finite charge normalization.

The advanced term $K_\eta$ has polynomial derivative bounds by its profile/cone representation. The matched same-half terms have the same property. At a fixed rest velocity their construction is a finite sum of fixed local matching constants, finite cone/midpoint profile moments, and real-soft profile-comparison remainder integrals. Each has a finite Schwartz-seminorm bound. For example the endpoint moments are bounded by integrals of a Schwartz autocorrelation against fixed locally integrable cone weights and $1/|\mathbf Z|$-type spatial weights. In a general frame,

\[
|\pm r(1,\omega)-\tau v|_{\rm E}
\geq c(1+v^0)^{-2}(r+|\tau|),
\]

so every required absolute moment costs only a fixed power of $1+v^0$. Equivalently, boost the complete rest-frame endpoint functional: the transformed profile seminorms and their finite momentum derivatives have polynomial boost bounds. The real-soft remainder uses the ray Cauchy bound already quantified in [forward-domain.md](forward-domain.md).

More explicitly, at rest the matched endpoint is a fixed constant plus a continuous linear/quadratic profile functional $\mathcal A(f)$ satisfying $|\mathcal A(f)|\leq C(1+P_{N,L}(f))^2$ for fixed finite Schwartz indices. Comparing to one fixed normalized reference profile, the only marginal real-soft profile integrals have the forms $\int_0^1\chi(r)\delta\widetilde f(r,\omega)\,dr/r$ and $\int_0^1|\delta\widetilde f(r,\omega)|^2\,dr/r$, where $\delta\widetilde f=O(r)$. Their tails have Schwartz decay. Cone/midpoint rewrites have locally integrable $1/|\mathbf Z|$ weights and the same finite-seminorm bound. This is the actual complete Weyl/local comparison; it is not replacement of the matched mass term by an unshifted raw ray mass.

For the standard rotation-free boost $\Lambda_v$, a safe finite-derivative bound is

\[
P_{N,L}\!\left(\partial_p^\alpha(\eta\circ\Lambda_v)\right)
\leq C_{\alpha,N,L,m}(v^0)^{N+L+2|\alpha|}
P_{N+|\alpha|,L+|\alpha|}(\eta).
\]

Applying the quadratic functional bound after the artificial cutoff complements have been reassembled proves the polynomial estimate for the actual $a(v)$, including its finite asymmetry and centroid matching.

It follows, without imposing $a=0$, that

\[
|\partial_p^\alpha\partial_{p'}^\beta c_\eta(p'/m,p/m)|
\leq C_{\alpha,\beta,\eta}R^{N_{\alpha,\beta}}.
\tag{10}
\]

In particular the Taylor coefficient of $c_\eta-c_2$ at the forward diagonal is polynomially bounded. In the transverse forward chart, $p'_a-p_a$ is $O(W^N|\kappa|)$. The nonconstant multiplier therefore turns the Born $1/|\kappa|^2$ kernel into a locally integrable $O(W^N/|\kappa|)$ kernel. The constant part remains exactly $c_2$ times the already prescribed Born finite part.

Thus the connected reconstruction

\[
B_4^{\mathrm{ex}\times\mathrm{self},a}
=F_{qk,a}+\Gamma_{k,a}B_2^{\mathrm{ex}}
\tag{11}
\]

has (1). Neither the universal diagonal phase nor the fixed endpoint asymmetry is lost in obtaining the bound.

## Isolated fourth-order coefficient

The compact theorem in [isolated-fourth-order.md](isolated-fourth-order.md) has the full form

\[
B^{[4]}_{\rm iso,ch}
=\frac{c_2^2}{2}I+\mathcal H_\eta,
\tag{12}
\]

where $\mathcal H_\eta$ is the ordered incoming/outgoing two-Weyl Compton form. Its polarization-in-self completion tends to zero. Both terms in (12) are retained in the domain extension.

For the proper and reducible microscopic defects, choose the hard spatial root radius to be a fixed small multiple of $m$ in the external electron rest frame. At the fixed two-loop order, the soft forest and hard-root estimates in [self-ray-analytic.md](self-ray-analytic.md) involve only finitely many seminorms and local extension terms. Their rest constants have no external velocity-gap parameter. A boost and its inverse have polynomial matrix bounds, and transform every required switching/profile/packet seminorm by a fixed power of the external energy.

After the independent final massive shell and all serial mass differences have been included, the non-Compton remainder therefore has a quantitative form

\[
O\!\left(R^A\epsilon
(1+|\log\epsilon|+\log R)^N\right)
\tag{13}
\]

for a polynomial small-switching radius. The exact reference retains $c_{2,\epsilon}^2/2\to c_2^2/2$. The remote-endpoint kinetic/current identity is used before photon contraction, including its lower mass products. It does not leave an endpoint field-renormalization factor.

The polarization-in-self hard root has a separate closed charged loop. Its required joint second derivatives use finite polynomial spatial moments, as proved in the isolated note, rather than the chord-only exponential spatial estimate. The high-pass photon connections provide these moments; the bubble and overall-self local forests preserve them under bounded collapses. The charged rest-frame gap and internal threshold distributions are fixed. Boosting these finite weighted distribution seminorms again costs only powers of $R$. Its zero limit and positive remainder bound consequently extend with (1).

## Ordered Compton form and spectator

The actual Compton term in (12) keeps its incoming and outgoing density arguments and Krein contractions in their original order. Its two ray weights have the bound $CR^2/r$ each, the grouped Dirac amplitude has a conservative bound $CR^6$ on a unit massive chart, and the radial coarea costs at most $CR^2$. Hence one may use a bound $CR^{12}$ times finite packet and profile seminorms; any prescribed finite number of massive derivatives merely increases this fixed power.

Its soft radial majorant remains

\[
CR^{12}\,dr
\]

after the exact two-order Compton cancellation and the coarea. At finite switching the inner layer has the established positive $\epsilon$ power, with polynomial support enlargement. At large photon energy, the two real energies are comparable up to factors $CR^{\pm2}$, and the two Schwartz profiles absorb the rational tree growth and these polynomial losses. Thus $\mathcal H_\eta$ satisfies (1), including its generally nonzero off-diagonal massive support.

A spectator electron adds an identity delta, not an inverse same-side velocity gap. Testing it produces smooth packet factors with the same finite seminorms. Fermionic antisymmetrization is a fixed finite permutation sum. The product of two separate one-loop isolated groups is a tensor product in their independent switching variables and tends to $c_2^2I$, without a factor $1/2$. Its compact constants have the same polynomial bounds.

Thus the complete isolated contribution on two-electron packets extends with its actual decomposition

\[
2c_2^2I+\mathcal H_{\eta,1}+\mathcal H_{\eta,2},
\tag{14}
\]

where each $\mathcal H_{\eta,a}$ acts on the indicated particle with the other as spectator. Equation (14) is not a scalar replacement of the isolated group.

## Switching and massive summation

The compact normalized-switch estimates above have fixed finite derivative orders and polynomial radii. The actual-injection localization and dyadic switching-tail construction of [forward-domain.md](forward-domain.md) therefore extend (1) to every fixed Schwartz switch, with polynomial support constants. The complete connected and isolated groups are fixed finite Wick/counterterm/modifier sums; their adjoints have the corresponding reversed construction. Their finite-cutoff domain and switching-distribution properties give the coarse $\epsilon^{-K}$ Schwartz-packet bound used in [massive-state-extension.md](massive-state-extension.md).

Combine the small-switching estimate (1) with that coarse bound in the complementary range. This gives a polynomial bound uniform for all $0<\epsilon\leq1$. The dyadic energy/separation decomposition is then dominated by the arbitrary Schwartz decay and arbitrary-order flatness of the incoming and outgoing two-electron packets at their own coincidence sets.

The compact-packet limits pass through this absolutely summable decomposition. At fixed positive cutoff it reconstructs the original selected group, so the resulting limit is the limit of the prescribed cutoff form rather than a separately defined extension.

Consequently (11), the isolated contribution (12), its polarization-in-self zero term, its spectator versions, and the two separate one-loop product all have switching-independent limits on arbitrary pure two-electron $\mathcal D_2$ packets. No uniform width of the packets' zero neighborhood is assumed. Together with [forward-domain.md](forward-domain.md), this removes the compact massive restriction from the named completed fourth-order groups.

An assertion for the entire fourth-order coefficient still requires an explicit exhaustive grouping of its connected, spectator, disconnected, vacuum, and sector terms with their fixed forest assignments. No such classification is replaced by this domain argument, and no all-order or arbitrary-photon-domain theorem is claimed here.

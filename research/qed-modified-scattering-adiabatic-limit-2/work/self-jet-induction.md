# Pure microscopic self-jet induction

The purely microscopic hard self/current jet is closed under the mass/defect forest when it is extracted from a complete bulk graph group, with the same hard photon partition used in its Ward partners. Its projected degree-one self jet and degree-zero current jet have one scalar kinetic coefficient. Hermiticity fixes the half-derivative of the switching, and time reversal excludes a further real switching-gradient potential. Complete-group mass normalization then fixes the remaining scalar jet, including products of lower kinetic coefficients with the reference mass term.

The construction below supplies that local closure for the proper one-electron photon-chord class. It uses the distribution-family and forest degree estimates in [self-mass-forest.md](self-mass-forest.md), and keeps their regular-hard-core and compact-momentum scope. It does not establish the arbitrary-order mixed/Weyl branch reconstruction or the complete QED scattering conjecture. The derivation awaits independent review.

## Bulk group before half-ray restriction

At a fixed order, collect the complete proper two-fermion microscopic group with a prescribed finite set of internal photon colors, all electron-line orderings, and all lower local counterterm forests. Include the proper current-inserted group obtained by inserting the distinguished current in every electron segment and every contracted local vertex. Retain all independent scalar switching slots.

The group is closed under the required permutations, charge conjugation, parity, time reversal, and the fixed-order adjoint relation. A single chord ordering or a single Hepp sector need not have these properties. Counterterms retain their origin labels when a subgraph is contracted, so that the group can still be identified after contraction.

Extract its bulk hard jet before selecting an incoming or outgoing half-line. This order is substantive. An already one-sided object can carry an orientation label \(s\); a term \(s c\,\partial_t G\) can be time-reversal covariant by exchanging the two sides. Such a label is absent from the bulk microscopic proper kernel considered here.

Choose an auxiliary unit timelike vector \(w\), held fixed during every residual-momentum derivative and Ward operation. Only after the jet is taken set the physical base momentum to \(p=mw\). This is distinct from differentiating a composed function with \(w=p/m\).

## A cut-compatible hard partition

For the jet classification, choose real nonnegative photon-band factors

\[
\chi_r(k;w)=\chi_r\!\left(\sqrt{(w\cdot k)^2-k^2}\right).
\tag{1}
\]

In the rest frame of \(w\), these depend only on \(|\mathbf k|\), with support in a fixed spatial annulus of radius \(r\). The bands form a partition of the photon covariance. A band can be realized by the field multiplier \(\sqrt{\chi_r}\); its covariance is consequently \(\chi_r D^+\), and its chronological propagator is \(\chi_r D_F\). It is local in \(w\)-time even though it is spatially nonlocal. The same band is used in the self block, its current insertion, and all subtraction terms.

This choice repairs a possible misuse of a generic real even four-momentum cutoff. Reality and evenness alone do not make multiplication of a Feynman propagator by a function of its energy equal to chronological ordering of the correspondingly filtered field. A generic energy cutoff therefore cannot establish a per-cell cut or Hermiticity identity by itself.

With the spatial bands in (1), the time-order/cut identities hold before removing the bands. For fixed positive bands, the one-electron chord integrals have compact internal spatial momenta; energy integration can be performed by the usual finite sum over time orderings. A cut separating the charged ends contains one electron and at least one open hard photon, or extra massive charged lines. Properness excludes an intermediate state consisting of only the single electron. In the \(w\)-rest frame its energy therefore exceeds \(m\) by at least a fixed multiple of the smallest hard band radius, or by a fixed massive gap. A cut not carrying the charged ends has positive neutral energy and is likewise excluded near zero independent injection.

Thus, for residual momenta and injections sufficiently smaller than the hard bands, there is no absorptive hard contribution at the expansion point. The hard proper group has a smooth jet and the adjoint reality of a Hermitian local quadratic action. Numerical time-ordered coefficients retain their prescribed factors of \(i\); the reality statement is made after conversion to the physical inverse-kernel convention, not by declaring each raw \(T\)-coefficient real.

Negative-energy intermediate electron terms are included in this argument; they have a massive energy gap. Their omission would not be a legitimate proof of the hard jet identity.

## Unbounded energy in a spatial band

The spatial choice must not lose the bounds used in the two-loop self comparison. They remain valid after integrating all photon energies. The following one-loop estimates give the explicit repair.

Work in the \(w\)-rest frame, \(|\mathbf k|\asymp r\ll m\), with softer residual variables \(u\) satisfying \(|u|\leq cr\).

* In \(|k^0|\lesssim r\), use \(k=rK\). The proper-self no-pinch family controls the photon and electron poles. A self block has shell degree \(r\); replacing its exact electron propagator/numerator by the linear-ray one gains \(r\). Hence the defect and its \(j\) residual derivatives have size \(O(r^{2-j})\). A current insertion adds one electron denominator and gives \(O(r^{1-j})\).
* On an off-cone energy shell \(r\ll \omega=|k^0|\ll m\), the measure is \(O(r^3\omega)\), the photon denominator has size \(\omega^{-2}\), and an exact-minus-ray electron factor is \(O(1)\). The self-defect shell is \(O(r^3/\omega)\); \(j\) residual derivatives add at most \(\omega^{-j}\). Summing the energy shells gives \(O(r^{2-j})\). For the current defect, the extra electron factor gives \(O(r^3/\omega^2)\), whose differentiated sum is \(O(r^{1-j})\).
* Near an electron pole with \(k^0\) of order \(2m\), the photon denominator is nonzero. Rectify the electron energy denominator before integrating. Repeated current-inserted factors have the same causal prescription, so they form a smooth distribution family in the residual variables. The spatial measure supplies \(O(r^3)\), with every fixed number of such derivatives bounded uniformly.
* For \(|k^0|\gg m\), the ordinary and ray electron factors are \(O(|k^0|^{-1})\). The energy tails are summable and again contribute \(O(r^3)\); the current tail decays faster.

Consequently, after full energy integration,

\[
\|\partial_u^j\Delta H_{2,r}\|
\leq C_j r^{2-j}(1+|\log r|)^M,\qquad j\leq2,
\]

\[
\|\partial_u^j\Delta H_{3,r}\|
\leq C_j r^{1-j}(1+|\log r|)^M,\qquad j\leq1.
\tag{2}
\]

Energy subpartitions may be used to prove these bounds, but are recombined before classifying the jet by its adjoint or time-reversal identity. An isolated negative-energy or off-cone cell need not have a real coefficient.

At higher order, fixed spatial bands also admit a time-ordered energy representation. Comparable bands of radius \(R\) give \(2L\) powers from \(L\) photon phase-space measures and at most \(2L+h-1\) inverse energy powers for a proper two-fermion block with \(h\) soft photon ports. This is the canonical \(R^{1-h}\) count. Electron recoil in an energy denominator, a nonleading spin projector, or a pair intermediate state supplies the extra power used for the defect count. Nested bands are organized by the active-component forest of the companion note; a largest band is not used as a substitute for the smallest active band in a derivative estimate.

## Pointwise Ward identity through the forest

Use an unrescaled electron resolvent \(G(r)=(\slashed r-m)^{-1}\) for the algebraic identity, with the compatible boundary values reinstated afterward. Then

\[
G(r+\ell)\slashed\ell\,G(r)
=G(r)-G(r+\ell).
\tag{3}
\]

Sum the distinguished current insertion over every position on the electron line. The differences telescope to the two charged endpoints. The photon momenta and their factors (1) are held fixed, so no derivative of a photon partition appears. The same statement holds with all independent internal switching injections retained.

In an all-incoming Fourier convention the corresponding numerical identity can be written

\[
-i\ell_\mu\Gamma^\mu(\ell;k_F,k_{\bar F},\mathbf k)
=-\Sigma(k_F+\ell,k_{\bar F},\mathbf k)
+\Sigma(k_F,k_{\bar F}+\ell,\mathbf k),
\tag{4}
\]

with the common total momentum constraint understood. Fixed overall numerical phases follow the chosen \(T\)-convention.

The joint Taylor map is

\[
J_H:\quad(\Sigma_H,\Gamma_H^\mu)
\longmapsto(T_u^1\Sigma_H,T_u^0\Gamma_H^\mu).
\tag{5}
\]

Because the contact shifts in (4) are linear,

\[
T^1(\ell_\mu\Gamma^\mu)=\ell_\mu T^0\Gamma^\mu,
\tag{6}
\]

and the degree-one Taylor polynomial of its right side is the endpoint difference of \(T^1\Sigma_H\). Thus (5) preserves the Ward identity exactly. The scalar mass coefficient drops out. A possible total-injection first jet also drops out of (4); Ward alone does not exclude it.

If a lower hard component has already been contracted, its current insertion includes its local vertex partner. Its polynomial identity is

\[
\ell_\mu J_H^\mu(u+\ell,u)=J_H(u+\ell)-J_H(u)
\tag{7}
\]

in the corresponding physical convention. Equation (7) supplies exactly the missing term in telescoping (3) across that contracted vertex. Current insertions outside and inside every contracted component therefore form a derivation of the forest contraction.

Induction on the laminar forest proves Ward closure: perform an inner contraction with the joint map (5), use (7), then contract its parent. Disjoint contractions act on independent slots. No commutation of arbitrary nested Taylor operators is assumed.

Scale-sector weights remain outside the Taylor operations. They depend on internal photon variables and the fixed \(w\), not on the shifted external charged momenta in (4). Sum the complete sector/label orbit with the same weights in the self and current groups. This preserves (4) without discarding an overlap term or moving a derivative through a momentum-dependent cutoff.

## Projected jet classification

Project only after the preceding operations, using \(P_w=(1+\slashed w)/2\) at \(p=mw\). In the rest frame of \(w\), the positive-energy spin space is the irreducible two-dimensional rotation representation. A scalar zero jet is therefore proportional to the identity. A first jet in an independent residual vector \(r_i\) has only the rotational structures

\[
(w\cdot r_i)\mathbf1,\qquad
\boldsymbol\sigma\cdot\mathbf r_{i,\perp}.
\]

Parity excludes the second: spin is axial whereas the residual momentum is polar. The degree-zero current jet likewise has only \(w^\mu\mathbf1\); a spin/magnetic structure needs an additional residual momentum and is outside this jet degree. Derivatives of the external energy projectors add no first-order structure because they are off-diagonal between energy sectors, while the parity-even zero jet is block diagonal.

Let \(g_i(t)\) be independent real scalar switches in the local polarized coefficient and put \(G=\prod_i g_i\). The most general projected Hermitian first-order bulk operator is consequently

\[
K=M G+\frac z2\{G,i\partial_t\}
+\sum_i c_i(\partial_tg_i)\prod_{j\ne i}g_j,
\qquad M,z,c_i\in\mathbb R.
\tag{8}
\]

The coefficients use the adjoint reality obtained from the hard gap. Permutation symmetry is imposed on the complete graph functional, not on an isolated endpoint-labeled cell.

The antiunitary time-reversal action on a slow positive-energy envelope is

\[
\Theta\chi(t)=i\sigma_2\chi^*(-t),\qquad
g_i^T(t)=g_i(-t).
\]

It leaves \(i\partial_t\) and the symmetric kinetic term in (8) covariant. Each real gradient potential instead transforms with the opposite sign from the same term evaluated at \(g_i^T\). Direct time-reversal covariance of the fully symmetry-closed bulk functional forces its independent coefficients \(c_i\) to vanish. If a single labeled cell is mapped to another cell by time reversal, the cancellation is obtained only after their full orbit is summed. For diagonal switching this is equivalently the vanishing of the surviving common gradient coefficient.

This is the applicable use of A.8 for the projected hard jet. Charge conjugation alone is insufficient in the presence of the auxiliary vector: \((w\cdot\partial G)\bar\psi\psi\) is C-even and P-even, but T-odd. The C-based classification of a fully Lorentz-covariant ultraviolet counterterm without an auxiliary vector is a different statement.

For the diagonal switch \(h\), the bulk coefficient at order \(e^{2n}\) is therefore

\[
M_n h^{2n}
+z_n h^{2n}i\partial_t
+\frac{i z_n}{2}\partial_t h^{2n}.
\tag{9}
\]

Its current partner from (4)–(6) is \(z_n e h^{2n+1}\Phi\), with the interaction sign fixed by the original vertex. The factors of \(h\) follow from the exact degree in the original switching slots. Lower contracted vertices retain their original coupling/switching degree, so their products have the same total degree. This establishes the local form from the actual Taylor polynomial and symmetries, rather than postulating an effective operator basis.

## Complete-group normalization, not graphwise mass zero

The mass condition is applied to a complete hard-block graph group. A single chord, dyadic shell, or counterterm placement need not have zero mass value.

If the pure chord family is to be separated from other QED families, its local counterterms require explicit bookkeeping. At a fixed order, decompose the already extended complete proper kernel into the symmetry/current-closed chord family and its complement, retaining provenance labels on lower counterterms. The chord family's finite two invariant mass values determine its assigned local scalar and kinetic subtraction. Assign the complement the remainder of the fixed total local polynomial. The total kernel is unchanged.

Split the kinetic/current partner jointly using (4); the mass scalar is a homogeneous Ward solution. The relative local vertex correction is uniquely fixed in its degree-zero charged slot by its Ward image. Therefore the sum of the family vertex assignments is the original total Ward correction. Each allocation is fixed by numerical coefficients before any switching function or profile is chosen.

Iterating this bookkeeping over lower forests preserves the original full scheme by linearity. A counterterm remembers which expanded graph family generated it; classifying only the collapsed topology would lose this information. This gives a compatible complete-family mass assignment for the chord calculation. If no such assignment is made, only the total QED group may be declared mass normalized.

## Induction for the local mass relation

Assume that all lower proper blocks have been treated with the joint jets (5), including their current insertions and counterterm overlaps. Their local ray operator has the form

\[
\mathscr D_h
=Z(h)(i\partial_t+eh\Phi)
+\frac i2\dot Z(h)+M(h),
\]

\[
Z(h)=1+\sum_{n\geq1}z_n e^{2n}h^{2n},
\qquad M(h)=\sum_{n\geq1}m_n e^{2n}h^{2n}.
\tag{10}
\]

The [mass-forest degree argument](self-mass-forest.md) supplies the following inductive analytic input: after all lower hard defects have had their joint jets removed, the new proper defect has degree at least two at every soft face. Its value and first derivative have integrable infrared shell bounds. Thus its new outer jet exists; its remaining outer mass-subtracted value is zero at joint zero injection by construction. This input concerns the defect, not the logarithmically nondifferentiable full self-energy.

Let

\[
V_{\rm ref}(h)=\sum_{n\geq1}\mu_n e^{2n}h^{2n}
\]

be the reference mass density. The algebraic identity

\[
Z^{1/2}(i\partial_t+eh\Phi+V_{\rm ref})Z^{1/2}
=Z(i\partial_t+eh\Phi)+\frac i2\dot Z+ZV_{\rm ref}
\tag{11}
\]

shows exactly which local mass cross terms accompany the kinetic/current insertions.

At order \(e^{2n}\), after lower terms and the new kinetic coefficient have been included, any remaining local scalar mismatch has the form

\[
e^{2n}d_n h^{2n},\qquad
d_n=m_n-\mu_n-\sum_{j=1}^{n-1}z_j\mu_{n-j}.
\tag{12}
\]

There is no other switching dependence in a degree-zero local polynomial. All degree-one switching terms have already been classified in (9).

Evaluate the complete proper group at its mass-value point. The microscopic group is mass zero by its complete-family normalization. The reference group is mass zero by its prescribed reference mass subtraction, and multiplication by the constant \(Z\) at zero residual momentum preserves that zero. The nonlocal remainder has had its mass value removed. Consequently its only remaining value is \(d_n\), and

\[
\boxed{d_n=0,\qquad M(h)=Z(h)V_{\rm ref}(h)}
\tag{13}
\]

coefficientwise in this local induction.

This step uses the uniqueness of the degree-zero local mismatch after the full injection jet has been extracted. It is not an inference from a one-variable threshold equality to an arbitrary nonlocal multivariable kernel. It also does not set the mass coefficient of each shell to zero. The complete lower products and the overlaps in (12) are required before imposing the value condition.

## Sector weights and extension of the local identity

The hard-jet coefficients are infrared integrable under the degree-two remainder bound: mass coefficients have two powers and kinetic/current coefficients one. The difference between a scale-restricted coefficient and its full sum is therefore \(O(\lambda^2\log^P\lambda)\) or \(O(\lambda\log^P\lambda)\), respectively. These tails have the same improved degree as the remainder forest. Retain them before replacing a scale-dependent jet coefficient by the local constant in (10).

At fixed spatial bands, photon-field and electron-chain identities are regularized identities. In particular the endpoint conjugation following from (11) holds before photon contraction. After summing bands, any ultraviolet extension difference is local. In the two-fermion sector its allowed degree is one, and its one-current partner has degree zero. Such a difference is exactly another coefficient already included in (9)–(12). No independent higher-current local ambiguity has the relevant degree. Finite higher-current Taylor terms may exist, but their soft degree is positive and they remain in the nonlocal/improved remainder rather than in \(Z\).

Thus the local induction does not impose an unmentioned numerical identity on an arbitrary extension. It extracts the possible local mismatch, includes its kinetic coefficient in the computed \(Z\), obtains its vertex partner from the Ward identity, and removes its scalar mismatch by the complete mass value. The field-equation reconstruction and the fixed unitary scheme are kept throughout. The counterterms are not adjusted separately for each switch.

Only after this bulk construction is the same local operator embedded on the incoming or outgoing ray. Its oriented derivative and its half-derivative term are changed together. Equation (11) then gives the endpoint factors of [local-ray-jet.md](local-ray-jet.md), including products of lower \(z_j\) and the finite reference phase.

## What closes, and what remains

The pure microscopic local-jet step is now explicit:

* Fixed auxiliary-\(w\), time-local spatial partitions preserve the pointwise current identity and give the hard jet its required reality.
* Joint self/current Taylor extraction commutes with that identity, and survives nested contractions when every lower current partner is included.
* Complete label/sector symmetry, little-group covariance, parity, Hermiticity, and time reversal give one scalar kinetic/current series and its fixed switching derivative.
* Complete-family mass normalization gives (13), with every lower mass cross product retained.

Together with the companion forest bounds, this is the pure microscopic jet-closure mechanism for the proper chord class. It does not by itself prove that every non-microscopic placement has been included in an arbitrary-order self-ray reconstruction. The harder mixed-endpoint sectors still require the complete softer reference subtraction, its finite addback, and consistent interleaving with the newly established local \(Z\) insertions. Nor does this note cover singular hard embeddings, forward scattering, the full renormalization of other QED graph families, or the complete all-order scattering proposition.

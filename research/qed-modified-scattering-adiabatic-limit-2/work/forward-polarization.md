# Forward vacuum-polarization group

The fourth-order exchange containing one massive-electron vacuum-polarization loop has a forward limit on compact two-electron packets. The photon normalization supplies two extra soft powers in the complete constrained group. Symmetrizing the two vacuum vertices also controls the coinciding real-photon shells in pure modifier placements. The result concerns this polarization group only and awaits independent review.

## Numerical kernel and normalization

Removing the two external photon fields from the two interaction vertices leaves the numerical two-current kernel \(\Pi_{\mu\nu}(\ell)\). After its one overall translation delta is removed, it has one independent four-momentum argument. The independent switching injections at the two vertices are still present in that argument and in the total momentum sent between the adjacent photon lines; they are not identified with zero.

The internal electron loop is massive. Its renormalized kernel is analytic near \(\ell=0\). Lorentz covariance, the Ward identity, and the pure-photon central condition in [joint-normalization.md](joint-normalization.md) give

\[
\Pi_{\mu\nu}(\ell)
=(\ell_\mu\ell_\nu-g_{\mu\nu}\ell^2)\pi(\ell^2),
\qquad \pi(0)=0.
\tag{1}
\]

Thus \(\pi(z)=z a(z)\) with \(a\) analytic near zero, and

\[
\Pi_{\mu\nu}(\ell)=O(|\ell|^4).
\tag{2}
\]

The statement is in a small Euclidean ball in four-momentum, before restricting any attached photon to its null shell. At a fixed nonzero null momentum the tensor in (1) need not have a double zero in \(\ell^2\); the soft estimate (2) must not be replaced by that stronger false assertion.

Choose independent linear combinations of the four vertex injections so that the two adjacent photon momenta are

\[
q_1=q,\qquad q_2=q+\epsilon B,
\qquad \ell=q+\epsilon A.
\tag{3}
\]

The remaining two combinations enter the charged endpoint constraints. This change is invertible: the two vacuum vertices supply their relative and total injection, and the charged vertices supply their independent endpoint injections. Constants and signs can be absorbed into these fixed linear combinations without altering their independence.

## Small transfer with both charged endpoints microscopic

Integrate the incoming or outgoing massive momenta against fixed smooth compact packets. The two charged endpoints retain their actual mass-shell deltas, with distinct same-side velocities. On a transfer annulus \(q=\lambda Q\), put \(t=\epsilon/\lambda\leq1\). The two photon denominators and the polarization kernel are

\[
\frac1{q^2+i0}\frac1{(q+\epsilon B)^2+i0}
\Pi_{\mu\nu}(q+\epsilon A).
\tag{4}
\]

Their explicit scale is \(\lambda^{-4}\lambda^4\). The two external mass-shell deltas cost \(\lambda^{-2}\), and \(d^4q\) supplies \(\lambda^4\). Hence the shell contribution is

\[
O_{\mathcal D'}(\lambda^2).
\tag{5}
\]

The normalized distribution family is uniform through \(t=0\). At zero switching, either charged mass-shell constraint excludes a nonzero null transfer; with both constraints and separated velocities, the transfer annulus is the familiar spacelike transverse region. Thus the coinciding photon factors do not meet their light-cone pole there. At positive \(t\), use the independent charged endpoint energies for the two massive deltas and the vacuum total injection to separate the two photon momentum variables. On compact parameter sets bounded away from \(t=0\), their boundary values are fixed tensor factors after that coordinate change. A finite cover combines these descriptions. The analytic numerator and its normalized derivatives are smooth bounded multipliers.

For \(|q|\lesssim\epsilon\), scale \(q=\epsilon Q\). Retain both photon distributions through their origins and use their independent total-injection coordinate as in (3). The charged energy coordinates remain independent. Equation (2) then gives the inner contribution \(O(\epsilon^2)\). No restriction of a squared photon boundary value to its tip is made.

The loop kernel at the limiting spacelike transfer is regular after the two propagators are contracted with the conserved charged currents. Indeed, at zero switching \(q\cdot J_1=q\cdot J_2=0\), so (1) gives

\[
J_1^\mu\frac{\Pi_{\mu\nu}(q)}{(q^2+i0)^2}J_2^\nu
=-J_1\cdot J_2\,a(q^2)
\tag{6}
\]

away from zero, with its regular extension through the forward tip supplied by the preceding bound. Equation (6) describes the limiting kernel; current conservation is not used to erase the independent finite-switching injections in (4).

## Modifier endpoint

Include every placement in which a charged photon endpoint is supplied by a linear incoming or outgoing modifier. The massive numerical loop and its independent vacuum injections are unchanged. Its incident photon becomes a Wightman contraction; a half-ray denominator has scale \(\lambda^{-1}\), replacing the \(\lambda^{-1}\) charged mass-shell factor at that endpoint. The soft count (5) is therefore unchanged for one or two modifier endpoints.

With one microscopic endpoint, its on-shell massive constraint excludes a nonzero real hard transfer. Near zero actual injection, the photon incident on that endpoint differs only slightly from the real photon at the modifier endpoint. A nonzero null momentum cannot connect two equal-mass future momenta. Thus this mixed annulus has empty support for sufficiently small \(t\).

Two modifier endpoints require a different argument: their photon operators cannot simply be commuted through the quadratic vacuum coefficient. Nonzero hard support can occur when the two real photon momenta have opposite orientations. Write them as \(q\) and \(-q+\epsilon B\). The two vacuum vertices carry the polarized symmetric test, so their relative injection gives the averaged numerical tensor

\[
\Pi_{\rm sym}(q;A,B)
=\tfrac12\{\Pi(q-\epsilon A)
+\Pi(q-\epsilon(B-A))\}.
\tag{7}
\]

The remaining endpoint factors depend on \(q,B\) and their own injections, not on \(A\). Equation (7) follows by exchanging the two vacuum switching tests in the polarized coefficient. Both assignments must be retained; an isolated assignment is not given this cancellation.

On \(q^2=0\), (1) gives \(\Pi(q)=0\) and

\[
D\Pi(q)[B]=2(q\cdot B)q_\mu q_\nu a(0).
\]

The linear Taylor term in (7) is therefore proportional to \(\epsilon q\cdot B\). The second real-photon shell gives the exact relation

\[
(-q+\epsilon B)^2=0,
\qquad 2\epsilon q\cdot B=\epsilon^2B^2.
\tag{8}
\]

Consequently the symmetrized tensor is \(O(\epsilon^2)\) on the two shells in a compact nonzero photon region. The potentially coinciding shell product costs only \(\epsilon^{-1}\): its second delta is

\[
\delta((-q+\epsilon B)^2)
=\epsilon^{-1}\delta(-2q\cdot B+\epsilon B^2)
\quad\text{on }q^2=0.
\tag{9}
\]

The energy derivative in \(B\) is bounded away from zero on that region. Thus this hard pure-modifier contribution is \(O(\epsilon)\). Same-orientation real photons cannot have small total injection unless both are soft, so they introduce no further hard case.

On a small annulus \(q=\lambda Q\), the same argument is uniform in \(t=\epsilon/\lambda\): (7) is \(\lambda^4O(t^2)\) on the two shells, while (9) contributes only \(t^{-1}\) to the normalized family. The remaining delta has a nondegenerate \(B\) coordinate. The resulting shell bound is \(O(\lambda^2t)\), which is stronger than (5). For \(t\) bounded below, direct independent photon-momentum coordinates give the same bound needed in (5). In the inner ball \(|q|=O(\epsilon)\), all photon factors are retained as fixed distributions with independent injections, giving \(O(\epsilon^2)\) directly. This resolves the real-shell overlap without assigning a limit to an unpaired product of coinciding shell deltas.

No quadratic Coulomb endpoint can attach to the numerical two-current kernel: it contains no photon field. Terms in which a Coulomb factor multiplies an unrelated vacuum bubble are a different disconnected vacuum group and retain its vacuum normalization. They are not part of the polarization insertion considered here.

## Complement and Schwartz test

With both charged endpoints microscopic, the limiting transfer outside the soft neighborhood is spacelike and stays away from the photon pole. The massive loop has no threshold at a spacelike momentum. Compact external packets bound that transfer region. Ordinary local ultraviolet extension of the massive loop is already included in (1), and the remaining tested kernel has a regular small-injection limit there.

The hard mixed case has no support near zero actual injection by the massive-shell constraint. The hard pure-modifier case tends to zero by (7)–(9). Schwartz profile factors control its large real-photon energies; their derivative seminorms absorb the polynomial growth of the remaining massive-loop and endpoint factors. Their hard complements therefore contribute no additional adiabatic term. The vacuum-vertex symmetrization is retained before making this division.

For this last tail statement, split the real-photon energy at \(c/\epsilon\), with \(c\) small relative to the massive-loop threshold and the compact normalized injection support. Below that value, \(\ell^2=O(\epsilon|q|)\) stays in the analytic neighborhood of zero; the Taylor remainder in (7) has only polynomial growth in \(|q|\), which the profiles absorb. Above that value, the profiles give arbitrarily high powers of \(\epsilon\). A possible massive-loop threshold is a nondegenerate coordinate in the relative injection there: its derivative has size \(\epsilon|q|\geq c\). The finite distribution-order losses are therefore polynomial in \(|q|\) and \(\epsilon^{-1}\leq |q|/c\), and the same profile decay absorbs them. This justifies the vanishing hard pure-modifier tail without assuming pointwise smoothness through the massive loop's distant timelike cut.

The completed four-vertex polarization group is a fixed tempered distribution in its four actual switching injections. The uniform compact-test bounds and limits just proved therefore extend to Schwartz switching by [scaling-tail.md](scaling-tail.md). No separate compact photon support assumption is imposed on the final Schwartz-switched state.

The direct and exchanged routings are combined with their actual spin permutation and Fermi sign. Their forward neighborhoods are disjoint on compact same-side-separated supports. The result holds for arbitrary allowed profiles; they are retained in the modifier grouping and in the finite-seminorm estimates.

## Result and scope

The complete fourth-order vacuum-polarization insertion in the two-electron exchange channel has a switching-independent form limit through forward transfer. Its small-transfer shells have the summable bound (5), and its switching-scale part vanishes as \(O(\epsilon^2)\). The surviving microscopic forward kernel has the regular limit (6); the mixed and pure modifier completions have no surviving hard real-photon term.

This closes the polarization piece of the compact two-electron fourth-order assembly. It does not settle the soft vertex/self current reference, the intrinsic radiative self-loop needed in sector terms, noncompact massive wave packets, or the all-order proposition. All of these groups must use the same normalization scheme; (1) is the existing photon condition, not a new momentum-dependent adjustment.

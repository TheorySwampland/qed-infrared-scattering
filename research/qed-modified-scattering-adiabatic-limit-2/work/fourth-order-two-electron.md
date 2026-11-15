# The complete fourth-order pure two-electron coefficient

The completed component estimates give a switching-independent limit of the **entire order-\(e^4\) coefficient between pure two-electron vectors in \(\mathcal D_2\)**. Forward and exchanged-forward transfer, noncompact Schwartz massive packets, all allowed profiles, and every allowed fixed sector input are included. One common normalization scheme is used throughout. This is a statement about this coefficient and this particle channel, not about the whole test domain or all perturbative orders.

The remaining step supplied here is an exhaustive, disjoint grouping of the actual cutoff series. It retains both the universal one-particle phase \(c_2=i/(8\pi)\) and the generally nonzero ordered Compton dressing term in the isolated fourth-order coefficient. The assembly, like its new component proofs and joint-normalization construction, awaits independent review.

## Statement and convention

Let
\[
\mathcal D_{2,ee}
=\mathcal D_2\cap
\{\text{exactly two electrons, no positrons, photons, or ghosts}\}.
\]
The wave functions have all their spin components and the fermionic antisymmetry prescribed by the problem. They are Schwartz in the two massive momenta and vanish on a neighborhood of their same-side coincidence set. Neither compact momentum support nor a uniform width of that neighborhood is required.

Use the single scheme constructed in [joint-normalization.md](joint-normalization.md): A.1–A.10, the pure-photon/vacuum central conditions, the multivariate electron mass condition, and the compatible current normalization. Its finite coefficients are fixed before choosing the profile, switching function, cutoff, or external packets. The component assignments of mass and current polynomials below are bookkeeping of that scheme, not additional choices for a graph, profile, or dyadic band.

For every allowed real Schwartz profile \(\eta\), every allowed sector input, every real Schwartz \(g\) with \(g(0)=1\), and \(\Psi,\Phi\in\mathcal D_{2,ee}\), the limit
\[
B^{[4]}_{\eta,\nu;ee}(\Psi,\Phi)
=\lim_{\epsilon\downarrow0}
(\Psi\mid [e^4]S^T_{\mathrm{mod}}(\eta,g_\epsilon)\Phi)
\tag{1}
\]
exists and is independent of \(g\). On this charge-two channel,
\[
\nu=\varrho_0+2\varrho_1.
\]
The measure is compactly supported and has finite total variation; no smooth density is imposed.

For classification, temporarily distinguish the two open charged lines by \(a=1,2\) and fix one incoming-to-outgoing fermion pairing. At the end restore both pairings with their actual spin permutation and Fermi sign. All diagram coefficients and factorials below are inherited from the original series. No new normalization of a direct-channel kernel or antisymmetrizer is introduced.

## Physical endpoint label

Expand the sector-free product
\[
\mathcal A_\epsilon
=S^{\mathrm{as}}_{\mathrm{out}}(\eta,g_\epsilon)
S^T(g_\epsilon)
S^{\mathrm{as}}_{\mathrm{in}}(\eta,g_\epsilon)
\tag{2}
\]
before taking a limit. Each linear asymptotic current on the two-electron component is the sum of its two particle currents. Resolve that finite sum into the labels \(1,2\), while retaining whether a density acts on the incoming or outgoing side.

A photon contraction then has an unordered pair of physical endpoint labels:
\[
11,\qquad 22,\qquad 12.
\]
Here \(11\) or \(22\) is a self color, and \(12\) is an interparticle color. The labels concern the actual particle carrying an endpoint, including an asymptotic endpoint. They do not refer only to the topology of the microscopic \(T\)-product.

The Coulomb exponent is photon independent. Its order-two insertion is counted as an interparticle color with its prescribed symmetric two-endpoint kernel. On this component its Wick-ordered density product is precisely the sum over the two unequal particle labels. It supplies no \(11\) or \(22\) color. Ordinary Weyl contractions, in contrast, retain equal-label products and hence all self colors.

This particle-label expansion is made before multiplying Coulomb and Weyl coefficients. For example, two Coulomb insertions remain two interparticle colors even if a subsequent Wick rewriting of their density product produces lower-degree operator terms. Evaluating the original number densities on the fixed two-particle component makes the label assignment unambiguous.

The asymptotic modifiers preserve the massive particle numbers. Thus an endpoint density is evaluated on one of the external charged lines; it is not assigned to an internal virtual electron–positron pair. Negative-energy parts of the microscopic propagators remain in their original open-line or closed-loop kernels.

## Exhaustive sector-free partition

First exclude diagrams with a closed fermion component. Before local counterterm collapse, an ordinary microscopic vertex or a linear modifier endpoint has one photon field and coupling degree one. A Coulomb insertion has degree two and already supplies one photon-pair color. At total degree four, taking the photon-vacuum matrix element therefore leaves exactly two colors, including any Coulomb colors.

There are only four multisets of physical color types:

| Color multiset | Complete family | Limit used |
| --- | --- | --- |
| \(\{12,12\}\) | Two interparticle colors, including box/crossed-box and all modifier/Coulomb placements | \(B^{[4]}_{\mathrm{ex,ex}}\) |
| \(\{12,aa\}\), \(a=1,2\) | One exchange and one self color, including proper current, both external-self placements, and their modifier/current partners | \(B^{[4]}_{\mathrm{ex,self},a}\) |
| \(\{aa,aa\}\), \(a=1,2\) | Isolated two-loop photon-chord group on line \(a\), with the other line a spectator | \(\frac12c_2^2 I+\mathcal H_{\eta,a}\) |
| \(\{11,22\}\) | One complete isolated one-loop group on each line | \(c_2^2 I\) |

The first and third rows have two colors of the same role. If those colors are artificially distinguished, their physical coefficient has the corresponding \(1/2!\). In the second row the exchange and self roles distinguish the colors, so the two role assignments cancel that factorial. In the fourth row their different particle labels distinguish the two components, giving the product \(c_2^2\), with no additional \(1/2\).

Every microscopic electron-line order is included within its row. Proper and reducible self orderings, including an empty photon prefix, are not separate graph classes. Their different serial estimates are part of the same completed row. A purely asymptotic color or a Coulomb color is likewise a placement within a row rather than an additional family.

### A mixed endpoint on the other particle

This is a substantive boundary of the classification. Suppose two microscopic photon endpoints lie on a Compton kernel on line \(a\), while the two other endpoints come from an incoming and an outgoing Weyl factor. If both Weyl endpoints carry label \(a\), the term belongs to \(\mathcal H_{\eta,a}\). If precisely one carries the other particle label, the color multiset is \(\{aa,12\}\), so it belongs to the exchange/self row. If both carry the other label, the multiset is \(\{12,12\}\), so it belongs to the box row.

The same rule applies to every mixed placement. A graph is not called isolated merely because all its microscopic charged vertices lie on one electron. This prevents counting cross-particle Compton dressings again in \(\mathcal H_{\eta,a}\).

### Closed fermion component

Each connected fermion contraction component is either one of the two open lines or a closed cycle, because every interaction vertex is bilinear in the charged field. A one-current cycle is absent by the first-order Wick normalization and charge conjugation. Odd-current closed components vanish with their orientation-reversed partners.

At coupling degree four a nonvacuum closed component can therefore only be the two-current polarization kernel. Its two photon legs connect to two remaining charged endpoints, microscopic or asymptotic. After collapsing that closed kernel to a decorated photon connection, its physical endpoint labels again decide its class:

* Different labels give the complete polarization-in-exchange family \(B^{[4]}_{\Pi,\mathrm{ex}}\).
* Equal labels give polarization inserted in a self photon on that particle, with the other particle a spectator. Its limit is zero.

Both possibilities include zero, one, or two microscopic charged endpoints. In particular, the two-Weyl placement of a polarization kernel is classified by its two asymptotic particle labels, not by a microscopic external line that need not be present.

If the two photon legs of a two-current closed component contract with one another, that component is a scalar vacuum bubble. Its remaining order-two factor belongs to the vacuum-disconnected family below. A four-current closed cycle with no remaining charged endpoint is also a scalar vacuum term after its photons are contracted. Two closed two-current components, whether joined by photons or disconnected, are likewise wholly vacuum at this order. Uncontracted photon fields have zero matrix element in the photon-vacuum channel.

This exhausts closed fermion components: a nonvacuum four-current loop would require extra charged or modifier endpoints and hence higher coupling degree. There are no ghost interaction vertices or photon self-interaction vertices in the stated QED interaction.

## Counterterm provenance and vacuum factor

The local extension forest is classified using the uncollapsed contraction family that generated each insertion. A collapsed two-fermion mass/kinetic insertion retains its self-photon labels and assigned coupling degree. Its constant current partner retains the same self origin when attached to an exchange. A collapsed two-current photon insertion retains its polarization origin. Reducible products retain the origins of both factors.

The allowed primitive charged local slots are the two-fermion self slot and the two-fermion/one-current slot. A four-fermion numerical kernel has ultraviolet local degree
\[
4-\frac32(4)=-2,
\]
so there is no primitive four-fermion counterterm to add to the table. A local two-fermion/two-photon slot likewise has negative degree. Pure-photon local slots have their fixed vacuum/photon origin; at this order a slot with uncontracted photon fields cannot contribute without additional coupling-bearing endpoints. Its photon-vacuum part, if present in the Wick expansion, is already the corresponding scalar vacuum assignment.

All field-equation contacts, current insertions at a contracted vertex, symmetric derivatives of switching, and lower mass-cross products remain within these assignments. In particular, assigning a complete family its share of the fixed mass polynomial does not set every unrenormalized graph or dyadic cell to zero on shell. The provenance convention is the one used in [self-jet-induction.md](self-jet-induction.md) and [isolated-fourth-order.md](isolated-fourth-order.md).

To avoid overlap with sector conjugation, make the following exact finite-cutoff split. Classify the full sector difference separately, as in the next section. In the sector-free product (2), factor the scalar microscopic vacuum series as
\[
S^T_\epsilon=V_\epsilon S^T_{\epsilon,\mathrm{nv}},
\qquad
V_\epsilon=1+e^2V_{2,\epsilon}+e^4V_{4,\epsilon}+\cdots .
\]
It commutes with the two modifiers. Consequently the vacuum-disconnected part of \(\mathcal A_{4,\epsilon}\) is exactly
\[
V_{4,\epsilon} I
+V_{2,\epsilon}\mathcal A_{2,\epsilon}^{\mathrm{nv}}.
\tag{3}
\]
Here \(V_4\) includes both connected vacuum terms and the product of two order-two vacuum components. The scalar \(V_0=1\) has already been used in the other rows. Odd vacuum coefficients vanish.

The common pure-vacuum central normalization gives a reduced numerical infrared degree at least \(5-\kappa\), for any fixed sufficiently small \(\kappa>0\). Restoring its single overall translation delta costs four powers, so the scalar switched vacuum coefficient is \(O(\epsilon^{1-\kappa})\). Disconnected vacuum products improve that bound after their own component deltas are included, as proved in [joint-normalization.md](joint-normalization.md). In particular \(V_{4,\epsilon}\to0\). For the analytic two-vertex vacuum kernel the sharper bound \(V_{2,\epsilon}=O(\epsilon^2)\) is available.

The complete nonvacuum second-order form is bounded and convergent on the present packet class:
\[
\mathcal A^{\mathrm{nv}}_2
=B_2^{\mathrm{ex}}+2c_2 I
\quad\text{in the limit}.
\tag{4}
\]
The scalar multiplication in (3) therefore tends to zero. This is an ordinary product of the tested vacuum scalar and the completed second-order form; it does not multiply two unspecified weak operator limits.

## Exact sector difference

Keep the whole sector contribution in one separate class:
\[
\Delta^{[4]}_{\nu,\epsilon}
=[e^4]\{R_\epsilon\mathcal A_\epsilon R_\epsilon^{-1}
-\mathcal A_\epsilon\},
\qquad R_\epsilon=e^{e r_\epsilon}.
\]
The finite-cutoff conjugation formula and the fact that \(\mathcal A_1\) is linear in photons give
\[
\Delta^{[4]}_{\nu,\epsilon}
=[r_\epsilon,\mathcal A_{3,\epsilon}]
+\frac12[r_\epsilon,[r_\epsilon,\mathcal A_{2,\epsilon}]],
\tag{5}
\]
since \(\operatorname{ad}_{r_\epsilon}^{2}\mathcal A_{1,\epsilon}=0\). The identity term also has zero commutator.

The coefficients \(\mathcal A_2,\mathcal A_3\) in (5) are the full sector-free ones. Thus any normalized vacuum factor multiplying a lower sector commutator belongs to (5), not again to (3). This convention makes the sector and vacuum rows disjoint at finite cutoff, before their vanishing terms are removed.

The complete marked real-photon and double-Compton estimates in [forward-sector.md](forward-sector.md) prove a finite limit of (5), linear plus quadratic in \(\nu\). They include the intrinsic one-loop self/current marked kernel, its finite scalar reference phase, marked polarization, and the disconnected vacuum factor. The limits use actual ordered contractions with the sector modes; no limiting sector Weyl generator is asserted to exist as an operator on Fock space.

## Component limit

The individual limits in the partition are now supplied by the following completed arguments.

* **Two interparticle colors.** [forward-box.md](forward-box.md) constructs the causal forest through both forward diagonals, including mixed/Weyl/Coulomb placements. Its reconstruction contains its prescribed Schur term and Gaussian contact:
    \[
    B^{[4]}_{\mathrm{ex,ex}}
    =F_{\mathrm{ex,ex}}+\Gamma_{\mathrm{ex}}B_2^{\mathrm{ex}}
    -\tfrac12 b_\eta(p,p)^2 I.
    \tag{6}
    \]
    The factors in (6) are applied in a fixed physical-line routing before fermionic antisymmetrization.
* **One interparticle and one self color.** [forward-self-reference.md](forward-self-reference.md) constructs the full current/external-self forest with independent injections and the actual transported endpoints. For each corrected line,
    \[
    B^{[4]}_{\mathrm{ex,self},a}
    =F_{qk,a}+\Gamma_{k,a}B_2^{\mathrm{ex}}.
    \tag{7}
    \]
    Its same-particle multiplier has diagonal \(c_2\), not zero. The constant term is \(c_2B_2^{\mathrm{ex}}\); the nonconstant multiplier makes the forward Born kernel locally integrable. The common-scale and harder-self estimates are recorded in [forward-self-common.md](forward-self-common.md) and [forward-self-hard-face.md](forward-self-hard-face.md). Serial mass differences are divided only after their contact is paired at the actual on-shell endpoint.
* **Two self colors on one line.** [isolated-fourth-order.md](isolated-fourth-order.md) gives
    \[
    B^{[4]}_{\mathrm{iso,ch},a}
    =\tfrac12c_2^2 I+\mathcal H_{\eta,a},
    \qquad
    \tfrac12c_2^2=-\frac1{128\pi^2}.
    \tag{8}
    \]
    The corresponding polarization-in-self family has zero limit. Formula (8) includes the proper, reducible, mass-cross, mixed, and Weyl reconstruction, rather than only the proper microscopic self symbol.
* **One self color on each line.** The two complete one-loop kernels have independent switching variables. Their tensor product tends to \(c_2^2 I=-I/(64\pi^2)\). This is the fourth row of the table and is not contained in either one-line coefficient (8).
* **Polarization in the exchange.** [forward-polarization.md](forward-polarization.md) retains the two independent photon momenta and the two closed-loop injections. The fixed normalization gives \(\Pi_{\mu\nu}(\ell)=(\ell_\mu\ell_\nu-g_{\mu\nu}\ell^2)\ell^2a(\ell^2)\). The completed soft shell has degree two, and the mixed/pure modifier completions have no surviving hard real-photon term. Its limiting microscopic exchange kernel is regular through forward transfer.
* **Sector and vacuum.** Equation (5) has its convergent ordered contractions from the sector note. Equation (3) tends to zero.

The orders of all reference multiplications in (6)–(8) remain those of the original series. In particular, these are not powers of an ordinary angular Born operator. Both principal-value and cut contributions remain in the causal forest limits.

## Retain the ordered Compton form

The non-scalar term in (8) is defined by the actual cutoff product
\[
\mathcal H_{\eta,a}
=\lim_{\epsilon\downarrow0}
\bigl[
X_{\mathrm{out},a,\epsilon}\,
C_{\mathrm{Compton},a,\epsilon}\,
Y_{\mathrm{in},a,\epsilon}
\bigr]_{\text{two real-photon contractions}},
\tag{9}
\]
with the other electron a spectator. Here \(C_{\mathrm{Compton}}\) is the microscopic order-two, two-photon kernel; the signs, Krein contractions, and incoming/outgoing density arguments are inherited from \(X_{\mathrm{out}}\) and \(Y_{\mathrm{in}}\) in the original expansion.

At nonzero photon energies its support includes
\[
p+k=p'+k',\qquad
p^2=p'^2=m^2,\qquad k^2=k'^2=0,
\]
so \(p'\neq p\) is allowed. It cannot be replaced by a scalar \(c_4I\). The two Compton orders cancel their inverse soft-energy terms before an estimate. After the massive radial coarea and the two ray factors, the small common photon scale has majorant \(C\,dr\). Thus the region below a cutoff \(\delta\) is \(O(\delta)\), and the switching-scale layer vanishes. The large-energy part is controlled by the profile factors and the polynomial tree kernel.

Calling (9) a hard dressing term describes its surviving nonzero-real-energy kinematics; the definition is the full convergent form, with its integrable soft boundary, and does not depend on an arbitrary hard cutoff. Its generally nonzero profile dependence is compatible with the prescribed dressing. There is no local mass or kinetic coefficient that absorbs its off-diagonal support.

Adding the two same-line terms (8) and the independent product gives the complete isolated contribution
\[
2c_2^2 I+\mathcal H_{\eta,1}+\mathcal H_{\eta,2}
=-\frac1{32\pi^2}I
+\mathcal H_{\eta,1}+\mathcal H_{\eta,2}.
\tag{10}
\]
This is before sector conjugation; (5) adds its finite coherent terms separately.

## Full massive and switching domain

The component proofs first use compact massive packets separated from same-side coincidence and compact independent Fourier switching tests. The two quantitative domain notes remove both restrictions:

* [forward-domain.md](forward-domain.md) covers the box, polarization-in-exchange, and full sector difference.
* [fourth-order-domain.md](fourth-order-domain.md) covers the exchange/self-current forest, the isolated chord and polarization-self terms, their spectator versions, and the product of two one-loop self groups.

On an external energy bound \(R\) and same-side momentum gap \(\delta\), every completed group has fixed finite-seminorm estimates with only polynomial losses in \(R\) and \(\delta^{-1}\); the allowed small-switching radius is bounded below by a fixed inverse polynomial. The underlying quantitative ingredients include the massive coarea, the physical charged cut gap, the projected defect forest, and the divided mass difference at the transported \(p_*\). The orders of the test seminorms do not grow as the support expands or the gap shrinks.

The dyadic massive decomposition of [massive-state-extension.md](massive-state-extension.md) is therefore summable against arbitrary Schwartz energy decay and arbitrary-order flatness at the two coincidence sets. The finite-cutoff coarse bound reconstructs the original form at each positive cutoff; dominated summation then passes the compact-packet limit through that decomposition. Incoming–outgoing velocity equality is allowed throughout.

For switching tails, use the compact point-value estimate of each fixed completed coefficient and the fixed-tempered-kernel extension in [scaling-tail.md](scaling-tail.md), or the explicit polynomial version in the two domain notes. Independent endpoint injections are retained until this step. No tail argument for a detached eikonal kernel is substituted for the actual fourth-order coefficient.

The vacuum scalar bounds are independent of the massive support parameters. Their products in (3) use the same uniform second-order form bound, so their zero limits pass through the massive decomposition as well. All sums in the classification are finite.

Finally, restore the two external fermion pairings. On compact same-side-separated supports, the direct and exchanged forward neighborhoods can be chosen disjoint. Each component proof treats the relabeled neighborhood with the corresponding spin permutation and sign. The quantitative extension then gives the same antisymmetrized form on \(\mathcal D_{2,ee}\), with no additional overlap term.

## Assembled form and scope

Writing all terms as the actual antisymmetrized two-electron forms, the result is
\[
\boxed{
\begin{aligned}
B^{[4]}_{\eta,\nu;ee}
={}&B^{[4]}_{\mathrm{ex,ex}}
+\sum_{a=1}^2B^{[4]}_{\mathrm{ex,self},a}
+B^{[4]}_{\Pi,\mathrm{ex}}\\
&+2c_2^2 I
+\mathcal H_{\eta,1}+\mathcal H_{\eta,2}
+\Delta^{[4]}_\nu .
\end{aligned}}
\tag{11}
\]
The polarization-self and scalar-vacuum contributions have zero limits. Each surviving term in (11) is the limit of its finite-cutoff class above, with its actual diagram weights. In particular, the subtraction contacts and finite phases in (6)–(10) are fixed by that class and the common scheme.

The physical-label partition, the closed-cycle count, the counterterm provenance, and the exact sector split exhaust the pure two-electron coefficient at this order without overlap. Combining their limits proves (1).

This does not prove convergence on sectors with external photons, ghosts, positrons, or other massive particle number. It does not prove the all-order proposition, nor by itself its profile-intertwiner or BRST identities on the full domain. Those identities can involve intermediate test vectors outside \(\mathcal D_{2,ee}\). The new result is precisely the complete switching-independent order-four form on the pure two-electron part of the stated test domain.

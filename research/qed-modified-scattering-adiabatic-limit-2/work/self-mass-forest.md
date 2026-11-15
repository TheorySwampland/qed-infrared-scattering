# Self-ray mass forest and defect degree

A proper one-electron-line photon graph has a useful exact scale count. After harder components are contracted, let \(v_h\) count two-fermion hard components with \(h\) softer photon ports. If \(m\) photons remain soft, their superficial proper degree is

\[
d=1-v_0+\sum_{h\geq2}(h-1)v_h.
\]

The mass-value zero of each ordinary \(h=0\) block restores one power, so every proper soft face has degree at least one. A microscopic-minus-ray defect needs more: subtract through degree one from a hard two-fermion defect, through degree zero from its one-current defect, and nothing from a hard block with at least two soft photon ports. These are exactly the degrees that give an additional soft power.

The result below gives the forest count and contraction algorithm for arbitrary proper photon-chord words, including nested and rainbow words. The analytic input is supplied by [self-ray-analytic.md](self-ray-analytic.md), the local-jet closure by [self-jet-induction.md](self-jet-induction.md), and the mixed reconstruction by [self-ray-all-order.md](self-ray-all-order.md), within their common regular-hard-core chord class. The improved block estimate is positive-energy projected; a complementary port instead uses its adjoining propagator gain, as specified below. No all-order conclusion for the full QED expansion follows from the Gaussian comparator or the count alone. All derivations await independent review.

## Graph class and analytic input

Consider a single oriented massive electron line with finitely many virtual photons whose two endpoints lie on that line. Photon edges may be nested or crossed. The line is proper in the following combinatorial sense: after every internal endpoint, at least one photon remains open. Its final empty-prefix serial propagator is amputated. A word with an earlier empty prefix is split there into proper blocks and later treated by serial composition.

The mass-shell base momentum ranges over a fixed compact set. All actual endpoint switching injections remain independent; in the scale bounds below their normalized tests have compact support. The hard attachment is regular. The electron propagators keep their actual common causal prescriptions and ordered Dirac numerators. Local counterterm graphs are included with their fixed-scheme values.

The [proper-self theorem](self-ray-recursion.md) and [mixed-ray amputation theorem](mixed-ray-pinch.md) supply the analytic fact needed for counting: after normalizing each electron denominator by the largest **currently open** photon scale, the products are uniformly bounded distribution families at every hierarchy boundary. Finite parameter derivatives are allowed. In particular, repeated soft poles surrounding a closed harder block do not have to be bounded pointwise.

The degree statements below use the full-matrix mass-value normalization in [normalization-scheme.md](normalization-scheme.md). The result is simpler in that convention than if only one positive-spinor projection is set to zero. No derivative of the full self-energy at its mass shell is assumed to exist.

## Contracting the harder component

Fix one scale boundary. Let \(S\) contain the \(m\) softer photons, and regard the complementary photons as harder. A harder photon covers the interval of electron-line cuts between its first and second endpoints. The union of these covered cuts decomposes into maximal consecutive components. Each component, together with its vertices and harder photon lines, has exactly two fermion ports. A softer photon endpoint inside it is an external photon port of that hard component.

This construction is concrete for every chord word. Crossing harder chords merge into a single component when their covered intervals overlap. Distinct components are disjoint intervals. As the scale threshold changes, the components merge or are nested, producing a laminar high-component tree. No incompatible overlapping Taylor operations are imposed within one such scale sector.

Let a component have \(h\) softer photon ports and let \(v_h\) be their number. Contract each hard component to a two-fermion vertex with those \(h\) ports. There are \(2m\) soft endpoints in total. Of these, \(\sum_h h v_h\) have been absorbed into hard vertices. The quotient line therefore has

\[
V=2m-\sum_h h v_h+\sum_hv_h
\]

vertices and

\[
\boxed{
n_{\rm soft}=V-1
=2m-1+\sum_h(1-h)v_h
}
\tag{1}
\]

internal electron propagators.

Every remaining electron cut is controlled by a soft open photon. If it were empty after the contraction, the original cut would have had no open hard photon, by its position outside the contracted components, and no open soft photon. That would contradict properness of the original word. Thus (1) counts precisely the soft-scale electron factors, rather than all propagators indiscriminately.

Each soft photon integration and propagator together contribute two powers of its common scale \(\lambda\). The electron factors contribute minus one each. Equation (1) gives

\[
\boxed{
d_{\mathrm{bare}}=2m-n_{\rm soft}
=1-v_0+\sum_{h\geq2}(h-1)v_h.
}
\tag{2}
\]

This is a distributional scaling degree on the normalized compact family. A pole of an electron factor on that family does not change the explicit power in (2).

## Examples of the deficit

For a strict rainbow word with \(N\) photons, the nonempty open sets are

\[
\{1\},\{1,2\},\ldots,\{1,\ldots,N\},
\{1,\ldots,N-1\},\ldots,\{1\}.
\]

If a proper soft subset has \(m\) edges and its initial consecutive outer prefix has length \(l<N\), exactly \(2l\) electron factors are controlled by that subset. Its degree is \(2m-2l\). It is marginal only when the soft subset is that outer prefix itself. The completed harder inner block is then an \(h=0\) insertion, and its mass-value zero supplies the missing power.

A branching example makes the relevance of every inner mass subtraction clearer. Let one outer soft photon surround \(c\) harder proper self blocks arranged in series. Then \(m=1\), \(v_0=c\), and the quotient has \(c+1\) soft electron propagators. Its bare degree is \(1-c\), which is negative for \(c\geq2\). The numerator zeros of all \(c\) mass-normalized hard blocks restore \(c\) powers and yield degree one.

For example, with two hard blocks and a scalar soft shell variable \(x\), the leading structure is

\[
\frac{\Sigma_{H_1}(x)\Sigma_{H_2}(x)}{(x+i0)^3}.
\]

Mass-zero blocks have one soft power each, giving a net single soft denominator. In the switched kernel the three arguments need not be identical. The conclusion is the same because each block has one explicit soft power in its own smooth relative variables, and the normalized joint boundary values are controlled with their independent injections retained. This is not an identification of the different serial variables before taking a limit.

## Ordinary mass forest

Write \(u\) for all softer residual momenta and all actual injections entering a hard component. A comparable hard block at scale \(R\), with \(|u|\leq cR\), has canonical proper degree

\[
H_{h,R}(u)=O_{\mathcal D'}(R^{1-h}),
\qquad
\partial_u^jH_{h,R}=O_{\mathcal D'}(R^{1-h-j}),
\tag{3}
\]

up to finite logarithmic powers after its already normalized lower components are included. This follows directly from counting its hard loop measures, photon propagators, and electron propagators. With \(L\) hard photons and \(h\) soft photon ports, there are \(2L+h-1\) internal electron factors, giving \(4L-2L-(2L+h-1)=1-h\). The denominator theorem justifies the parameter derivatives through their poles.

For a harder component with internal scale hierarchies, this argument is repeated on its component tree before its Taylor estimate is used. The derivative loss is controlled by its smallest active hard scale, not automatically by its largest photon scale. Keeping the lower component forests is therefore part of the inductive hypothesis in (3). A hard momentum sum may vanish even when all its edges are on annuli; its control comes from the proper-skeleton distribution estimate, not a pointwise definition of hardness.

For \(h=0\), the fixed mass-value condition is implemented in the hard/soft decomposition by adding and subtracting \(H_{0,R}(0)\), including its local counterterm placements. Taylor's integral formula gives a factor \(u\), hence a factor \(\lambda\), in the value-subtracted part. The full counterterm is fixed before the switch is chosen; the shellwise subtraction is an exact proof decomposition, not a new scale-dependent renormalization scheme.

The restricted sum of mass addbacks over \(R\gtrsim\lambda\) differs from their full mass-normalized sum only by the lower shells. Since a mass coefficient has canonical shell degree one,

\[
\sum_{R\lesssim\lambda}O(R\log^M R)
=O(\lambda(1+|\log\lambda|)^M).
\tag{4}
\]

Those omitted lower shells provide the same power as the value-subtracted part. Keeping the addback is therefore essential; deleting a hard constant cell without its overlap would not represent the fixed theory.

Every \(h=0\) component consequently supplies the power counted above. Combining with (2),

\[
d_{\mathrm{mass}}\geq1+\sum_{h\geq2}(h-1)v_h\geq1.
\tag{5}
\]

This establishes the mass-forest power count for an arbitrary proper chord quotient. It includes downward changes of the active maximum when a harder self photon closes. Hard one-current blocks are marginal and need no mass zero; hard blocks with at least two soft photon ports already improve the soft degree by topology.

The resulting bound is consistent with, but more local than, the independent-injection mass estimate in the primary source. In a completed compact mass-forest decomposition, the proper kernel has a shell bound by the smallest photon scale times finite logarithmic factors. Its outer mass-value difference then gives at most \(O(\epsilon\log^P\epsilon)\) after summing scales; restoring one independent serial propagator costs \(\epsilon^{-1}\). This gives a power bound, not a finite self/Weyl matching statement.

## Which defect jet must be subtracted

Let \(\Delta H_{h,R}\) be the positive-energy projected hard microscopic-minus-linear-ray defect, after its lower counterterm and defect-jet placements have been retained. A telescoping difference of an exact propagator or projected Dirac residue supplies one recoil power at a hard scale. For a comparable hard block the degree is

\[
\partial_u^j\Delta H_{h,R}
=O_{\mathcal D'}(R^{2-h-j}\log^M R).
\tag{6}
\]

Equation (6) is established at one hard loop in [the two-loop defect calculation](self-ray-matching.md), and at higher chord orders after full energy integration in [the analytic induction](self-ray-analytic.md). It is not a bound for an unsubtracted full microscopic block. In particular, \(\gamma_\mu P\gamma^\mu=P+3(1-P)\) already leaves a canonical complementary block at one loop. Such a port uses the ordinary full-matrix estimate and gains its additional softer power from \(S_F(p+\ell)(1-P)\), or is killed by an external on-shell projector. For a self block its full-matrix mass zero must also be retained. The improved quotient count therefore applies to the completed physical contraction, not to a bare complementary matrix block.

The minimal useful Taylor degrees are

| Hard defect | Canonical degree | Jet to retain | Remainder at softer scale \(\lambda\) |
| --- | ---: | --- | --- |
| Two fermion ports, no soft photon | \(1\) | Full degree-one jet in \(u\) | \(O(\lambda^2\log^M R)\) |
| Two fermion ports, one soft photon | \(0\) | Degree-zero current jet | \(O(\lambda\log^M R)\) |
| Two fermion ports, \(h\geq2\) soft photons | \(1-h\) | No nonnegative-degree jet | Already gains \(h-1\) powers in the quotient |

For the first two rows the remainder bounds follow from (6) and Taylor's integral remainder. A mass-value subtraction alone would retain a linear two-fermion defect. It would restore the ordinary degree-one count but would not produce the extra power needed for an irrelevant defect after serial attachment.

The variables in these Taylor polynomials are **all** softer residual momenta and independent injections entering the block. Taking a derivative only in the ordinary translation-invariant electron off-shell energy is insufficient. A degree-one dependence on an internal injection can survive division by the final serial denominator even when it vanishes on that one-variable slice.

## Defect degree on every soft face

Distinguish one recoil defect in a term of the telescoping expansion. Ordinary hard components obey the mass count (5). At a chosen soft boundary there are three possibilities.

1. The defect remains in the soft quotient. Its explicit recoil factor adds one power to (5), giving degree at least two.
2. It lies in a contracted hard component with \(h=0\) or \(h=1\). After the displayed defect-jet subtraction, that component supplies one more power than its ordinary normalized counterpart: \(\lambda^2\) instead of \(\lambda\), or \(\lambda\) instead of a constant. Again the degree is at least two.
3. It lies in a hard component with \(h\geq2\). No Taylor operation is required there, because the quotient already gains \(h-1\geq1\) powers in (5). The proper degree is at least two.

Thus a **completed hard-defect remainder forest** has

\[
\boxed{d_{\rm defect}(S)\geq2}
\tag{7}
\]

at every nonempty soft face \(S\). This conclusion includes the global face where all photons soften, where the ordinary proper degree is one and the elementary recoil defect adds the second power.

To organize the operations, use the laminar high-component tree of a fixed scale sector. Disjoint component operations commute. For nested components apply the inner operation before the outer one; do not assume that arbitrary nested Taylor projections commute. Keep the scale-sector weight outside each Taylor operation. The current partner of a projected self jet is inserted at every position required by the same fixed Ward identity. These instructions specify the forest remainder whose degree is counted in (7).

This is the precise conditional step: it requires that every harder defect with zero or one soft photon port has been subtracted and added back in its complete local-jet class. A list of self-energy graphs alone is not closed under this operation, because its current partners are needed.

## Multiscale remainder estimate

For \(N\) photon scales ordered as \(\rho_1\leq\cdots\leq\rho_N=r\), put \(t_j=\rho_j/\rho_{j+1}\). Assume the inductive lower-forest bounds and their finite parameter derivatives, as specified in (3) and (6). The denominator theorem supplies the bounded normalized distribution families. The powers (7) then give

\[
\|\mathcal D_{G,\boldsymbol\rho}\|
\leq C\rho_1^2
\left(1+|\log r|+\sum_j|\log t_j|\right)^M
\tag{8}
\]

in a finite compact-test seminorm. Here \(\mathcal D_G\) is the proper defect with its hard subcomponent jets removed, before its outer local jet is extracted. The reason the smallest scale appears is that every adjacent ratio face has degree at least two; \(r^2\prod_jt_j^2=\rho_1^2\). At fixed graph order the logarithmic exponent is finite and need not be uniform in \(N\).

One derivative in an actual external injection costs at most one inverse \(\rho_1\). Therefore the defect's value and first derivative have summable infrared shell bounds. Its outer degree-one Taylor jet exists as a finite distributional coefficient, even though the derivative of the full microscopic self-energy may diverge.

If only the outer mass value is removed, its injected difference has shell bound \(O(\epsilon\rho_1\log^M)\) for \(\rho_1\geq\epsilon\). After its independent final serial propagator, the bound is

\[
O(\rho_1\log^M),
\tag{9}
\]

summable in every ordered scale. This is the direct generalization of the positive smallest-scale remainder in the two-loop note.

If the entire outer degree-one jet is extracted as well, Taylor's second remainder gives \(O(\epsilon^2\log^M)\) per outer scale cell. Summing the finite number of scale variables and restoring the serial propagator yields

\[
O\!\left(\epsilon(1+|\log\epsilon|)^P\right)\longrightarrow0
\tag{10}
\]

for some finite \(P\). Inner photons \(|k|\lesssim\epsilon\) are assigned the common scale \(\epsilon\), with their photon distributions retained through the origin and their independent injections used for the massive factors. Equation (8), and the corresponding bounds for its constant and linear outer jets, give \(O(\epsilon^2\log^P)\) for this proper inner part. It gives the same vanishing bound (10) after serial attachment.

The serial total is kept independent of the proper relative injections. This is the tensor structure of [normalization-scheme.md](normalization-scheme.md); correlating those variables by an unproved singular restriction would invalidate the last step.

## Addback, Ward identity, and mass cross term

The defect jet coefficients are infrared integrable by (8): their degree-zero coefficient has two powers, and their degree-one coefficient has one. Replacing a scale-restricted jet sum by its full local coefficient loses at most

\[
O(\lambda^2(1+|\log\lambda|)^P)
\quad\text{for the mass coefficient},
\]

\[
O(\lambda(1+|\log\lambda|)^P)
\quad\text{for the kinetic/current coefficient}.
\tag{11}
\]

These are the lower-shell tails of the corresponding summable coefficients. Their reinsertions have the same improved degree as (7). This is how an outer-momentum-dependent partition coefficient can be replaced by a genuine local addback without discarding its overlap.

The local addback cannot be deleted merely because its coefficient is finite. When the full relative Ward, permutation, and adjoint identities give the local jet described in [local-ray-jet.md](local-ray-jet.md), its ray operator is

\[
\mathscr D_h
=Z(h)(i\partial_t+eh\Phi)
+\frac i2\dot Z(h)+M(h).
\]

Its matched reference form requires

\[
M(h)=Z(h)V_{\rm ref}(h).
\tag{12}
\]

Only then does conjugation by \(Z^{1/2}\) turn the entire kinetic/current/mass jet into endpoint factors. The current coefficient, derivative-switching term, and products of lower kinetic constants with the reference mass density all belong to this identity. For example, the order-four mass cross term \(z_1\mu_1h^4\) cannot be omitted.

For a hard photon partition depending on an auxiliary timelike \(w\), that vector is held fixed during the current Ward derivative. The common partition is used for the self block, its current insertions, and their counterterms. Setting \(w=p/m\) before differentiating would introduce partition derivatives and would not be the same identity.

The power count proves that the required jet coefficients and their lower-scale overlap errors are finite. It does not itself prove that every arbitrary-order microscopic addback has exactly this Ward-covariant form, or that (12) holds after all mixed-branch and lower-counterterm insertions are assembled. Those are algebraic closure requirements of the induction, not consequences of a scalar degree.

## Explicit obstruction to stopping at mass normalization

Mass normalization alone gives (5), not (7). After a serial propagator, a homogeneous degree-one proper term gives degree zero. A term such as

\[
\frac{|a|}{b+i0}
\]

in independent normalized injections can therefore leave a finite switching-dependent form. The primary \(O(\epsilon^{1-\kappa})\) mass bound permits such a term. A one-variable threshold check can miss it if \(a\) is an internal injection set to zero on that slice. This is an obstruction to that inference, not an assertion that such an unmatched term occurs in QED.

Likewise an unremoved scalar \(\Delta M\) in (12) is a relevant ray potential. Its integral extends along the whole switched half-line and can carry an inverse switching power. It is not an endpoint field redefinition. The local algebra records it explicitly rather than assuming that a constant-coupling mass condition has already canceled every switched placement.

## Result and scope

The quotient count (1)–(2), its mass-forest correction (5), the minimal self/current Taylor degrees, and the degree-two implication (7) give the stated positive smallest-scale estimate. The companion analytic and jet-induction notes supply the required lower-forest hypotheses in the proper chord class, with complementary ports handled only after attachment. Disjoint proper blocks can then be composed using independent cumulative serial totals.

The count alone does not complete self-ray matching. The required arbitrary-color microscopic/mixed/Weyl/counterterm closure is supplied separately by [the colored reconstruction](self-ray-all-order.md). In a harder mixed placement, recoil of the hard color alone supplies its hard scale, not the smallest scale. The complete softer self-reference is subtracted and later added back, with its nonzero finite Gaussian phase retained. Completed hard microscopic clusters interleaved with mixed endpoints require the full local-jet conjugation, not a separate exponentiation of proper self energies.

The estimates here apply to a regular hard core and compact independent scale tests. They make no claim about arbitrary singular hard embeddings, forward recoil, the full BRST insertion, or the complete three-clause QED conjecture.

If a completed group is separately identified as a fixed tempered distribution in all actual switching injections, [the scaling-tail transfer](scaling-tail.md) can extend a proven compact-test point value or power estimate to Schwartz tests. That transfer does not apply to an individual scale-dependent forest cell before the group and its addbacks have been reassembled.

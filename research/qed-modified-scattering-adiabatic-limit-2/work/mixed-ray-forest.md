# Mixed self and interparticle attachment forest

For a finite set of massive external rays attached to one common regular hard core, the paired attachment forest closes with both self-ray and interparticle photons present. A harder interparticle microscopic endpoint creates a persistent suffix on its ray. Harder self intervals overlapping that suffix are absorbed into it; all bounded components left before it are pure one-ray self blocks. Their complete mass/current jets are the blocks controlled by the self-ray analytic induction.

The remaining hard suffixes may be coupled by an arbitrary hard interparticle graph. They are retained as one joint hard kernel. An exact global quotient count identifies its marginal soft configurations, and a joint Taylor transport gives their complete multiray Gaussian projection. Inclusion–exclusion then supplies a positive smallest-scale gain.

This is a restricted all-order paired attachment theorem, awaiting independent review. It assumes a common smooth hard-core parametrization, compact selected massive momenta with distinct velocities on each side, and the fixed complete-family normalization of the self blocks. It does not cover singular hard scattering kernels, uncontracted real-photon or ghost half-edges, or sector insertions.

## Group and reference convention

Fix finitely many oriented massive rays \(a\), with future physical momenta \(p_a\), charges \(q_a\), and orientations \(s_a=+1\) for outgoing and \(s_a=-1\) for incoming. Put \(v_a=s_ap_a\). Momenta range over a compact set, and velocities on each side are separated. Equality between an incoming and an outgoing velocity is allowed.

Every photon color has two prescribed ray endpoints. It can be a self color, with both endpoints on one ray, or an interparticle color, with endpoints on different rays. Its complete branch group includes every microscopic endpoint order, every corresponding MA placement, pure Weyl contractions, and the allowed Coulomb terms. The Coulomb density product retains distinct-particle pairs and omits its particle self-pairs. Incoming–outgoing ordinary density products are not normal ordered away.

There is one common hard kernel \(H(P_{\mathrm{out}},P_{\mathrm{in}};\zeta)\), smooth with bounded derivatives in the relevant compact recoil neighborhood. It includes the tested conservation-law parametrization. Selected ray momenta remain fixed external parameters. Different microscopic/modifier placements retain their actual different recoil arguments \(\zeta\); no common value of \(H\) is substituted before the soft projection.

All original endpoint switching injections remain independent. Initially their normalized tests have compact support. Proper relative injections and empty-prefix serial totals are also independent. The self mass/current counterterm allocation and its provenance are those of [self-ray-analytic.md](self-ray-analytic.md). A separate graph is not independently mass normalized.

Use time-local spatial bands for virtual self photons, with each ray's auxiliary \(w_a=p_a/m\) fixed during its Ward derivatives. Use a common even compact four-momentum cutoff \(\chi_e=\chi_{0,e}^2\) for each interparticle color, supported in a sufficiently small fixed neighborhood of zero, in all its Feynman, Wightman, and Coulomb placements. The latter cutoff is a post-Wick color partition; it is not used as a time-local field filter to justify a self-jet reality identity. Hard spatial self complements are first treated by the analytic hard-root construction of the self-ray note. Hard interparticle structure outside the selected soft attachment group belongs to the assumed regular \(H\).

A consistent auxiliary reference makes the finite phase bookkeeping explicit. Choose a real even Schwartz spatial filter \(f_a\) in the rest hyperplane of each \(w_a\), with

\[
\widetilde f_a(0)=1,\qquad
\widetilde f_a(k)-1=O(|k|^2)
\tag{1}
\]

near zero. It is time-local in \(w_a\)-time. Use this same filter at the microscopic and asymptotic endpoints of the reference on that ray. The reference also uses its own cross-side advanced kernel, with these auxiliary profiles and the same interparticle color cutoff.

The actual profile is recovered by the exact endpoint expansion

\[
\widetilde\eta(\sigma k+\epsilon Q)
=\widetilde f_a(k)
+\bigl[\widetilde\eta(\sigma k+\epsilon Q)-\widetilde f_a(k)\bigr],
\tag{2}
\]

with the relevant orientation/reflection convention. On a compact normalized shell, the bracket is \(O(\rho)\); in the inner ball it is \(O(\epsilon)\). The pointlike microscopic endpoint differs from its filtered reference by (1), with an even stronger gain. A term containing a bracket in (2) is retained as a profile defect in the same forest.

Thus universal spectral half-ray reference phases are never combined with the *actual* \(\eta\)-advanced kernel without their compensating finite terms. Those finite terms are in the retained profile defects and endpoint matching. Equally, one could use an actual spacetime-profile reference with its correctly matched self endpoint values; the two conventions cannot be mixed by discarding their difference.

## Geometry of a harder component

Fix a soft/hard scale boundary. On each ray, a harder self-MM photon covers the cuts between its two microscopic endpoints. A harder interparticle-MM endpoint covers every cut after that endpoint toward the core, because that color has no second endpoint on the same ray. A harder MA microscopic endpoint has the same persistent property.

The union of these covered cuts decomposes on each ray into:

* Bounded covered intervals, which necessarily contain only harder self-MM photons.
* At most one suffix reaching the hard core, if a harder interparticle or MA endpoint occurs.

Take transitive overlap closure. For example,

\[
\begin{array}{ll}
\text{ray 1:}& B^+\;S\;A\;B^-,\\
\text{ray 2:}& S\;A,
\end{array}
\tag{3}
\]

has a hard self color \(B\), hard interparticle color \(A\), and soft interparticle color \(S\). The persistent suffix on ray 1 begins at \(B^+\), not at \(A\). Its soft endpoint \(S\) is already inside the suffix.

Several persistent suffixes can be connected by harder interparticle photons, with repeated edges or cycles. They form a coupled terminal kernel; no factorization over the participating rays is asserted. An unpierced ray retains its original hard-core port as its anchor.

At every cut inside a persistent suffix, the active hard set is nonempty. It contains a preceding interparticle/MA endpoint or an open self chord. A cancellation such as \(k_1+k_2=0\) does not close that set. Normalize its denominator by the largest currently active scale and use the joint distribution bound below.

As the boundary changes, bounded intervals are nested or disjoint and may merge into persistent suffixes. This gives the same laminar contraction order as in the pure self forest.

## Full-energy joint denominator family

The spatial self partition and the four-dimensional interparticle partition must be combined without leaving an uncontrolled self-energy tail. Keep interparticle momenta as shared variables and integrate the self-photon energies exactly on each ray.

This can be done in each ray's own rest frame. Transform only its electron/self variables and treat every interparticle endpoint as an external source with energy \(w_a\cdot k_e\). The interparticle covariance remains in its common momentum variable. Sum the chronological orders of that ray's vertices as in [self-ray-analytic.md](self-ray-analytic.md); no global time ordering of all rays is imposed.

In a chronological term, a pair cut has energy gap at least

\[
2m-C_N\delta\geq m
\tag{4}
\]

when the common soft radius is small enough. Its conormal coefficient is zero. Every remaining one-electron cut is a natural fermion prefix, by the charged crossing count \(r(I)=1+2N_{01}(I)\).

In ray \(a\)'s rest frame, a surviving denominator can be written, with its actual common prescription,

\[
D_{a,j}
=s_aw_a\cdot(R^{\mathrm{inter}}_{a,j}+q_{a,j})
-\sum_{f\in O_{a,j}}r_f
-\bigl(E(\mathbf P_{a,j})-m\bigr)+i0,
\qquad r_f=|\boldsymbol\ell_f|.
\tag{5}
\]

Here \(O_{a,j}\) is its currently open virtual self set. For an open self photon,

\[
\partial_{r_f}D_{a,j}
=-1-\frac{\mathbf P_{a,j}}{E(\mathbf P_{a,j})}
\cdot\partial_{r_f}\mathbf P_{a,j}<0,
\qquad
|\partial_{r_f}\mathbf P_{a,j}|=1.
\tag{6}
\]

Outside its open interval the derivative vanishes. The self photon now has only the smooth annular measure \(r_f\,dr_f\,d\Omega_f/2\). In a positive-conormal relation, radial stationarity therefore removes all nonnegative electron coefficients on every open self interval.

For an actual MA shell color, the individual asymptotic denominator is nonzero on a nonzero outer shell. Its radial microscopic derivative is of the form \(\pm1-\mathbf v_E\cdot\mathbf n\), with a fixed nonzero sign. It removes the later microscopic prefix coefficients. This applies whether the asymptotic endpoint belongs to the same ray or another ray. The pure asymptotic factors and the interparticle Coulomb assignments have the actual-branch control of [many-ray-pinch.md](many-ray-pinch.md).

After these removals, delete self endpoints and aggregate repeated prefix coefficients. The remaining leading relation is exactly the interparticle event relation excluded by the earliest-future/latest-past argument. The incoming sign remains in \(v_a=s_ap_a\); it is not pulled through \(+i0\). Small exact recoil preserves the uniform cone separation.

At a hierarchy boundary, each normalized prefix keeps its highest active scale class. Equation (6) removes the self coefficients in that class, and the remaining cuts project to selected or repeated interparticle prefixes. Independent cumulative endpoint energies control the lowest class where switching survives. A closing self edge may lower the active maximum; the class projection still applies.

For inner self momenta use \(r\,dr\,d\Omega/2\). Inner interparticle propagators remain fixed distributions through their origins. The independent energy-coordinate rectification leaves their variables unchanged. Compactness gives uniform finite-derivative seminorms on every ratio face.

This is a bound on the **joint distribution** in self spatial momenta, interparticle momenta, and injections. A self-pushed kernel need not be pointwise smooth at comparable interparticle momenta: self thresholds can occur there. Form the joint product with the interparticle photon distributions first, and only then push forward the self variables.

Each photon still contributes two scale powers: \(d^3\ell/(2|\ell|)\) for an integrated virtual self photon, or a four-dimensional measure times the virtual/shell/PV distribution for the other actual assignments. Pair denominators are bounded factors. At comparable scales each non-natural chronological order gains a scale power. At separated scales that power is transferred by the complete self mass/current forest, rather than being declared a smallest-scale gain by itself.

## Global quotient count

Let \(m_{\mathrm{MM}},m_{\mathrm{MA}},m_{\mathrm{AA}}\) count the softer colors of the three types; MM includes both self and interparticle photons. Put \(h_t=\sum_a h_{t,a}\), where \(h_{t,a}\) counts soft microscopic endpoints inside ray \(a\)'s persistent suffix. Let \(v_h\) count bounded harder self components, over all rays, having \(h\) soft photon ports.

After these components are contracted, a ray with \(V_a\) remaining soft/effective vertices before its anchor has exactly \(V_a\) propagators into that anchor, including its final propagator. This remains true for an unpierced ray, and \(V_a=0\) contributes none. Thus there is no extra per-ray Euler term.

Summing all rays gives

\[
n_e
=2m_{\mathrm{MM}}+m_{\mathrm{MA}}
-h_t+\sum_h(1-h)v_h,
\tag{7}
\]

while the asymptotic factors supply

\[
n_{\mathrm{as}}
=m_{\mathrm{MA}}+2m_{\mathrm{AA}}.
\tag{8}
\]

A shared interparticle color is counted once in the photon measure and once at each of its two endpoints. Consequently

\[
\begin{aligned}
d_{\mathrm{bare}}
&=2(m_{\mathrm{MM}}+m_{\mathrm{MA}}+m_{\mathrm{AA}})
-n_e-n_{\mathrm{as}}\\
&=h_t-v_0+\sum_{h\geq2}(h-1)v_h.
\end{aligned}
\tag{9}
\]

Full-matrix mass-value subtraction supplies one power for every bounded \(h=0\) component. Its complete addback and lower-shell overlap are retained. Empty-prefix serial factors require the separate mass-value difference in their independent total variables: its factor \(\epsilon\) cancels the serial \(\epsilon^{-1}\), with at most one inverse active-scale derivative loss. They are not individually bounded by \(\lambda^{-1}\) when \(\epsilon\ll\lambda\).

After that restoration the effective count is exactly

\[
\boxed{
d_{\mathrm{mass}}
\geq h_t+\sum_{h\geq2}(h-1)v_h\geq0.
}
\tag{10}
\]

For separately amputated proper two-fermion blocks the familiar extra proper degree one still applies. Equation (10) is for the attached graph with its one fixed common hard core; it does not address several independently integrated hard cores.

## Defect and port placement

The only marginal configurations in (10) have \(h_t=0\) and bounded harder components with zero or one soft port.

For positive-energy projected bounded defects, subtract the complete degree-one self jet when \(h=0\), and the degree-zero current jet when \(h=1\). Their remainders gain a soft power by the all-order analytic theorem. When \(h\geq2\), (10) already improves the degree.

Complementary ports are retained through their adjoining propagators. With \(P_{\mathrm{phys}}\) the physical energy projector and \(r_0\) its arrow momentum,

\[
S_F(r_0+\ell)(1-P_{\mathrm{phys}})
=i\,\frac{\slashed\ell(1-P_{\mathrm{phys}})}
{2r_0\cdot\ell+\ell^2+i0}.
\tag{11}
\]

A soft adjoining propagator gains one \(\lambda\); an external physical projector kills the component. Therefore a full-matrix mass-zero \(h=0\) nonprojected block, or an ordinary \(h=1\) nonprojected block, has the needed positive attached degree. This does not require a false full-matrix scalar-ray defect bound.

Do not apply (11) to a port directly inside the unprojected coupled hard terminal. If a soft endpoint enters that terminal, it contributes to \(h_t\) and already improves (10). If none enters it, the entire terminal remains in the harder factor.

The other sources of a distinguished defect are the exact-minus-linear propagator/numerator, a non-natural chronological order, the first variation of the common smooth hard kernel, and a profile bracket in (2). Each supplies one comparable soft power. If its color stays harder than a softer subset, the reference subtraction below transfers that power to the smaller scale.

## Transport through the coupled terminal

Apply the complete polarized local identity on each bounded self component,

\[
\mathscr D_a
=Z_a^{1/2}
\bigl(i\partial_{t_a}+J_a+V_{\mathrm{ref},a}\bigr)
Z_a^{1/2},
\qquad
G_a=Z_a^{-1/2}G_{\mathrm{ref},a}Z_a^{-1/2}.
\tag{12}
\]

The current vertex \(Z_aJ_a\) cancels its two interior endpoint factors. This happens before a soft photon is contracted, so it also holds when that photon joins a vertex on another ray, or crosses several completed hard self blocks. The derivative-switching term and every lower mass product in \(M_a=Z_aV_{\mathrm{ref},a}\) are part of (12).

Keep the remaining endpoint factors on their original sides of the hard spinor kernel. Let

\[
K_H^{\mathrm{ren}}(u_1,\ldots,u_A)
\]

denote the resulting **joint** hard kernel, including all coupled persistent suffixes and local endpoint factors. It is not a tensor product over rays.

The left boundaries \(b_a\) of these suffixes are frozen by one joint Taylor operation. For a softer displacement \(\delta u=O(\lambda)\),

\[
K_H^{\mathrm{ren}}(u+\delta u)-K_H^{\mathrm{ren}}(u)
=\int_0^1\sum_a
\delta u_a\cdot
\partial_{u_a}K_H^{\mathrm{ren}}(u+t\delta u)\,dt.
\tag{13}
\]

The joint normalized family gives a derivative cost at most \(R^{-1}\), where \(R\) is the smallest retained hard scale. Hence (13) is \(O(\lambda/R)\). It freezes both the displaced prefix origins and the endpoint \(Z_a(b_a)\) factors on the normalized face. No pointwise time bound on \(b_a\), no independent convergence of moving hard vectors, and no factorization of the hard graph are used.

## Complete multiray reference

The surviving marginal microscopic vertices lie in the exterior prefixes. After (12)–(13), their scalar ray factors form the collective source

\[
J_{\mathrm{soft}}=\sum_a J_{\mathrm{soft},a}.
\tag{14}
\]

Use its Gaussian Wick algebra as a whole. Replacing it by independent ray evolutions would discard the soft interparticle covariances.

For orientation, write \(D_{\mathrm{sym}}=(D_{\mathrm{ret}}+D_{\mathrm{adv}})/2\), with charges in the currents. Before the self mass subtraction, the complete quadratic reference is the Wick expression

\[
Q_\epsilon
=m_{\mathrm{ref},\epsilon}
-\frac i2\sum_a
D_{\mathrm{sym}}(J_{a,\epsilon},J_{a,\epsilon})
-i\sum_{\substack{a\in\mathrm{out}\\b\in\mathrm{in}}}
D_{\mathrm{adv}}(J_{a,\epsilon},J_{b,\epsilon}),
\tag{15}
\]

with the stated color cutoffs applied consistently. Its generating function is \(\exp(e^2Q_\epsilon)\).

Equation (15) follows by retaining the Feynman and Wightman contractions separately in the microscopic/Weyl product. For distinct rays on the same side, the symmetrized Feynman/Wightman remainder is canceled by the distinct-particle Coulomb term. The omitted Coulomb diagonal leaves the self term in (15); it is not zero. The outgoing–incoming term is the advanced kernel and uses the ordinary density product.

For a self color in the chosen time-local reference, its complete integrated value is the mass-subtracted spectral quantity

\[
b_{aa,\epsilon}
=-\kappa q_a^2 E_{a,\epsilon},
\qquad
E_{a,\epsilon}
=M_{a,\epsilon,\mathrm{ren}}-\frac12C_{a,\epsilon},
\qquad
E_{a,\epsilon}\longrightarrow i\pi C_a/4.
\tag{16}
\]

For distinct same-side colors the complete reference kernel is zero. For a cross-side color its value is the finite auxiliary advanced pairing in (15). The latter uses the auxiliary profiles selected above, not the actual \(\eta\) with the profile defects omitted.

The common compact interparticle multiplier can be split into smooth endpoint multipliers for estimating this pairing. Together with \(f_a,f_b\), they give uniformly Schwartz effective profiles. The advanced-support argument then gives bounded cross-side values and their limits on compact velocities, including opposite-side equality. This use of support concerns the effective full advanced pairing; it does not treat a momentum-truncated propagator as if it still had strict advanced support.

For actual spacetime-smeared currents one can instead use (15) with their matched self mass subtraction. The separate same-half endpoint values may then depend on the time profile and compensate the actual cross advanced term. In particular, the universal isolated full-line phase derived in [full-line-self-phase.md](full-line-self-phase.md) is a statement about the reconstructed actual coefficient, not permission to combine arbitrary half-ray conventions.

For a set \(A\) of independent photon colors, retain the complete unintegrated kernels and write

\[
\mathfrak B_A=\bigotimes_{e\in A}\mathfrak B_e,
\qquad \mathfrak B_\varnothing=1.
\tag{17}
\]

This is factorization over colors, including the ordered reference mass placements. It is not factorization over rays or exponentiation of a proper self-energy.

## Exact soft face and inclusion–exclusion

Let \(S\) be a nonempty softer color set. After the proper mass/current forest, (10) has two possibilities. A terminal soft port, a bounded component with at least two ports, or a retained projected/complementary remainder gives positive degree. Otherwise (12) reduces the bounded zero/one-port orbit to its endpoint factors, and (14) supplies the complete Gaussian prefix.

Retaining the actual order of every harder Dirac matrix gives

\[
\boxed{
P_S\widehat{\mathfrak M}_E
=(P_S\mathfrak B_S)\,
P_S\widehat{\mathfrak M}_{E\setminus S}.
}
\tag{18}
\]

Here \(P_S\) is the normalized face restriction. The hat means the common endpoint convention after the exact proper-jet forest, with every addback and provenance label retained. The lower colored family includes the joint renormalized hard terminal from (13). Stripping colors does not mean deleting endpoints from a single word.

The identity also applies with a marked profile defect. If its color is in \(S\), its leading projection is zero by (2); otherwise it remains in the harder factor. Thus the auxiliary-reference choice changes neither the projection nor the reconstructed actual family.

Define

\[
\mathfrak F_E
=\sum_{A\subseteq E}(-1)^{|A|}
\mathfrak B_A\,\widehat{\mathfrak M}_{E\setminus A}.
\tag{19}
\]

All reference color variables are still unintegrated. Splitting \(A\) into its parts in \(S\) and its complement, (18) makes every term contain the same projected soft factor. The sum over \(A\cap S\) vanishes. Thus

\[
P_S\mathfrak F_E=0
\tag{20}
\]

on every nonempty soft face, including faces of coupled hard interparticle graphs.

Möbius inversion is exact:

\[
\widehat{\mathfrak M}_E
=\sum_{A\subseteq E}\mathfrak B_A\,\mathfrak F_{E\setminus A}.
\tag{21}
\]

The cross-side raw advanced kernels and the self kernels participate in (19) before integration. Their bounded integrated values do not imply that their normalized raw momentum kernels vanish.

As in the self forest, local root constants have their exact addback representation or remain explicit hard decorations. They are not assigned a fictitious soft integration variable. In the latter convention, \(E\) labels the colors still represented by integrations in that forest summand, while hard-root provenance remains in its coefficient and in \(H\). Reassembling the original perturbative order sums all such choices. The identities apply coefficientwise in this forest representation, before identical-color factorials are restored.

## Gain and reconstruction

The joint denominator lemma, full self mass/jet estimate, and count (10) leave a bounded marginal normalized family at each face. At the global soft face the exact-minus-reference difference has one power from recoil, a complementary port, a profile defect, a non-natural time order, or smooth hard recoil. The lower local matching terms have already been incorporated through (12).

On ordered scales

\[
0<\rho_1\leq\cdots\leq\rho_N=r,\qquad
t_j=\rho_j/\rho_{j+1},\qquad \epsilon\leq\rho_1,
\]

successive division by the face zeros (20) gives

\[
\|\mathfrak F_{E,\boldsymbol\rho,\epsilon}\|
\leq C\,r\prod_{j<N}t_j\,
\left(1+|\log r|+\sum_{j<N}|\log t_j|\right)^P
=C\,\rho_1\,\mathcal L_{\boldsymbol\rho}^{P}.
\tag{22}
\]

Division is performed in the underlying normalized distribution families, with finite derivative seminorms. Already summed self-forest logarithms are retained as bounds; they are not differentiated as though a logarithmic bound were itself a smooth kernel. The right side is integrable against the logarithmic scale measures.

The inner region uses the common lowest scale \(\epsilon\), fixed interparticle photon distributions, and the independent self/serial energy coordinates. Its attached remainder is

\[
O\!\left(\epsilon(1+|\log\epsilon|)^Q\right),
\tag{23}
\]

and tends to zero. Away from the soft union, ordinary parameter convergence removes the injections. Equation (22) supplies the uniform tail needed to pass to the limit.

Only in (21) are independent reference colors integrated. The same-side distinct factors vanish, while self and cross-side factors are bounded and converge. Outgoing scalar density factors remain evaluated at \(P_{\mathrm{out}}\), and incoming factors at \(P_{\mathrm{in}}\). Their action on \(H(P_{\mathrm{out}},P_{\mathrm{in}})\) is multiplication at those fixed arguments, not commuting an outgoing density through \(H\) and replacing it by an incoming density.

For an addback whose reference colors have an upper soft cutoff \(R\), the self phase has the scaling \(E_{\epsilon,R}=E_{\epsilon/R,1}\), with a uniformly bounded rescaled profile family. A cross reference has the same dimension-zero rescaling and uniformly Schwartz effective profiles from its common compact color cutoff. Both are bounded for \(0<\epsilon/R\leq1\). Reassemble the complete reference label/time orders before using these bounds.

Multiplying such a bounded reference by a harder defect of degree \(R\), or by an already improved lower remainder, gives a summable addback. The region \(R=O(\epsilon)\) vanishes by its explicit defect power. Its reference phase is not replaced by its endpoint limit uniformly at ratios \(\epsilon/R\) of order one.

## Restricted theorem and remaining scope

At every fixed finite photon order, the complete paired self/interparticle attachment family on one common regular hard core has a switching-independent compact-injection adiabatic limit under the stated complete-family mass/Ward normalization. The proof includes crossed and nested self chords, arbitrary interparticle cycles, hard-momentum cancellations, coupled persistent suffixes, every actual MA/AA/Coulomb placement, complementary energy ports, and the finite Gaussian self and cross phases.

For a complete fixed scalar tempered coefficient, [scaling-tail.md](scaling-tail.md) extends the compact-injection result to Schwartz switching after the forest is reassembled. This is not applied to an isolated scale-dependent piece. Compact selected momenta and same-side separation are still part of the local theorem.

No unhandled paired-color configuration remains within these assumptions. The next extensions are genuinely different: uncontracted real or ghost half-edges, sector-reference insertions, unbounded massive supports, and singular or constrained hard embeddings. In particular, a forward hard kernel cannot be inserted into (13) merely because the attachment forest itself is controlled.

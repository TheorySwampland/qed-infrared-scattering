# Microscopic self-ray analytic induction

For the proper one-electron photon-chord class, the analytic input used by the self-ray forest can be proved after the full photon-energy integrations. A time-local spatial partition gives an exact finite sum over chronological vertex orders. Every intermediate cut contains either one electron and an open photon, or at least three charged particles. This gives the ordinary comparable-band bound; a pair cut, electron recoil, or a nonleading positive-energy residue supplies the projected defect bound.

The distinction between a projected block and a full matrix block is essential. The improved defect estimate holds between positive-energy ray projectors. A complementary port has only the ordinary bound, and acquires its extra soft power from an adjacent electron propagator. Full-matrix mass normalization is what makes that alternative mechanism work for a two-fermion self block.

Combining these estimates with the actual mass/current-jet forest closes the compact analytic induction at every finite chord order and for every number of external current ports. The final section gives a hard-root extension argument with an explicit exponentially weighted Euclidean bound; it does not infer uniform ultraviolet regularity merely from a finite-band gap. The result remains restricted to this graph class and the stated fixed normalization. It is not the complete QED scattering theorem. The derivation awaits independent review.

## Class and normalization

Let \(G\) have one open electron line, \(L\geq1\) internal photon chords, and \(h\geq0\) external current vertices. A proper hard block has two fermion ports and has an open internal photon across every internal cut in its natural electron-line order. Current vertices outside the first or last covered cut belong to the adjoining block, rather than to this proper block.

There are no closed charged loops and no internal photon vertex. Keep every endpoint switching injection independent, together with the external current momenta and the two fermion-port residual variables. Remove only the common translation constraint. The collection of independent residual variables is denoted \(u\).

Work initially in the rest frame of a fixed auxiliary unit timelike vector \(w\), with base momentum \(p=mw\). The auxiliary vector is held fixed during all \(u\)-derivatives and Ward operations. Compact sets of physical massive momenta are obtained by the corresponding bounded changes of frame.

Use the time-local spatial covariance partition

\[
\chi_r(k;w)=\chi_r\!\left(\sqrt{(w\cdot k)^2-k^2}\right).
\tag{1}
\]

The same factor occurs in the microscopic and reference graphs and in every current partner. All photon energies are integrated; no energy cutoff is used to justify an adjoint or cut identity.

The fixed complete-family normalization includes full-matrix mass-value zero and the Ward-related current insertions. Its allocation to the chord family retains lower counterterm provenance, as described in [self-jet-induction.md](self-jet-induction.md). An isolated chord or dyadic shell is not independently declared mass zero. Counterterm values are fixed numerical coefficients, independent of the switching functions.

Write

\[
P=\frac{1+\slashed w}{2},\qquad Q=1-P.
\tag{2}
\]

Ordinary estimates below are full-matrix estimates. A ray defect with no explicit complementary-port gain means \(P H P-H_{\mathrm{ray}}\), after the lower matched local vertices have been included.

## Exact energy integration on a finite spatial band

Suppose all internal photons have compact spatial support away from zero. At fixed spatial momenta, the photon Feynman function is the sum of its two time-ordered shell functions, and the electron Feynman function is the sum of its positive- and negative-energy time functions. Divide the vertex-time domain into its finitely many chronological orders.

On each such order, every intermediate particle has positive energy. Electron segments oriented against the natural charge flow represent positrons. Integrating the ordered time differences gives one causal energy denominator for every intermediate cut:

\[
\prod_{j=1}^{V-1}
\frac{i}{p^0+U_{I_j}^0-E_{I_j}+i0},
\qquad V=2L+h.
\tag{3}
\]

Here \(I_j\) is the set of the first \(j\) chronological vertices, \(U_{I_j}^0\) is the appropriate linear sum of independent source and current energies, and \(E_{I_j}\) is the sum of the positive energies of all particles crossing that cut. The remaining integration measure is

\[
\prod_{e=1}^{L}\frac{d^3\mathbf k_e}{2|\mathbf k_e|}
\tag{4}
\]

times the spatial filters, bounded electron energy projectors, vertex matrices, and the fixed overall conventions.

This is an exact time-sector representation, not an approximation which keeps only photon residues in a loop-energy contour. At finite spatial support the momenta of all electron segments are bounded linear combinations of the photon and residual spatial momenta. Their fixed-spatial-momentum time functions are bounded step functions times oscillatory exponentials. Products away from their time-order boundaries and their time integrals define (3) directly, with a positive damping parameter if needed before taking its boundary value. No unestimated photon-energy tail remains.

Local lower vertices are treated by their explicit polynomial insertions. Their differentiated contact terms are kept as part of their fixed forest; they are not dropped when the time sectors are assembled.

## The charged cut count

Number the \(V\) vertices in their natural electron-line order. For a nonempty proper subset \(I\), put \(b_a=1_I(a)\). The number of charged particles crossing the corresponding time cut is

\[
\begin{aligned}
r(I)
&=1-b_1+b_V+\sum_{a=1}^{V-1}|b_{a+1}-b_a|\\
&=1+2N_{01}(I),
\end{aligned}
\tag{5}
\]

where \(N_{01}\) counts transitions \(0\to1\) along the natural word. Thus \(r(I)\) is odd and is one exactly when \(I\) is a natural prefix. The number of positrons is \(N_{01}(I)\).

If \(r(I)=1\), properness forces an internal photon across the cut. If \(r(I)\geq3\), the intermediate state has at least three massive charged particles. At zero residual variables,

\[
E_I-m\geq
\begin{cases}
\displaystyle\sum_{e\text{ crosses }I}|\mathbf k_e|,
&r(I)=1,\\[6pt]
2m+\displaystyle\sum_{e\text{ crosses }I}|\mathbf k_e|,
&r(I)\geq3.
\end{cases}
\tag{6}
\]

Every chronological order different from the natural order contains a non-prefix initial set \(I_j\), and hence at least one pair cut. Conversely, if every initial set is a prefix, the chronological order is the natural electron order.

The positivity in (6) concerns the sum of photon energies. Cancellation of photon spatial momenta cannot remove it.

## Comparable-band estimate for every port number

Let

\[
cR\leq|\mathbf k_e|\leq CR,\qquad
0<R\leq\delta\ll m,
\qquad |u|\leq\eta R,
\tag{7}
\]

where \(\eta\) is chosen sufficiently small for the fixed vertex number. All cumulative energy injections in (3) are then small compared with \(R\).

A one-electron denominator has a gap at least \(c'R\). A pair denominator has a gap at least \(m\). Electron residues and all their fixed-order residual derivatives are bounded because their energies are at least \(m\). Equation (4) supplies \(R^{2L}\), while (3) contains \(2L+h-1\) denominators. Consequently, for every fixed derivative order \(j\),

\[
\boxed{
\|\partial_u^jH_{L,h,R}\|
\leq C_jR^{1-h-j}.
}
\tag{8}
\]

The estimate holds for the full matrix block. Derivatives of a denominator cost at most \(R^{-1}\); derivatives of its energy or residue cannot worsen that bound. The photon band is fixed under these derivatives.

For a non-natural chronological order, one denominator is \(O(m^{-1})\) rather than \(O(R^{-1})\). Its contribution therefore satisfies

\[
\|\partial_u^jH^{\mathrm{non\text{-}natural}}_{L,h,R}\|
\leq C_jR^{2-h-j}.
\tag{9}
\]

In the natural order there is one electron at each intermediate time. Its spatial momentum is the sum of the currently open photon momenta and cumulative residual momenta. Thus

\[
E(\mathbf P_j)-m=O(R^2),\qquad
\Lambda_+(\mathbf P_j)-P=O(R).
\tag{10}
\]

After projection at both ports, the static residues obey \(P\gamma^\mu P=w^\mu P\), so their chain is the actual linear-ray chain. A telescoping difference of the denominators and residues in (10) gives

\[
\boxed{
\left\|
\partial_u^j\bigl(PH_{L,h,R}P-H_{L,h,R}^{\mathrm{ray}}\bigr)
\right\|
\leq C_jR^{2-h-j}.
}
\tag{11}
\]

All independent internal injections are included in \(u\). This proves the full-energy comparable-band starting estimate needed for \(h=0\), \(h=1\), and \(h\geq2\).

## Complementary port

Equation (11) is not a full-matrix statement. Already at one loop,

\[
\gamma_\mu P\gamma^\mu=2-\slashed w=P+3Q.
\tag{12}
\]

The \(Q\)-block can have the ordinary \(O(R)\) self degree. It must not be assigned an \(O(R^2)\) scalar-ray defect bound.

Instead, keep the port projections in the graph contraction. For an adjoining soft electron propagator,

\[
S_F(p+\ell)Q
=i\,\frac{\slashed\ell Q}
{2p\cdot\ell+\ell^2+i0},
\qquad
QS_F(p+\ell)
=i\,\frac{Q\slashed\ell}
{2p\cdot\ell+\ell^2+i0}.
\tag{13}
\]

For \(\ell=\lambda L\), either expression gains a factor \(\lambda\) relative to the leading soft propagator. This is a numerator factor in the normalized distribution family, not a pointwise cancellation of a denominator. An external on-shell \(P\) instead kills its adjoining \(Q\).

For a hard two-fermion block with no other port, full-matrix mass-value subtraction supplies one \(\lambda\); a non-\(P\)-to-\(P\) port component supplies another through (13). A hard block with one current port is ordinary marginal and needs only the factor (13). A block with at least two ports already has the positive topological quotient degree derived below. Thus no full-matrix kinetic-jet defect estimate is required.

Every complementary port used in this argument must meet a soft quotient propagator or an external on-shell projector. A port meeting an unprojected hard terminal with no adjoining soft propagator is not covered by (13); it belongs to the terminal-component analysis in [self-ray-all-order.md](self-ray-all-order.md), or remains part of the given smooth hard attachment.

## Why the mass forest is still necessary

A pair gap by itself does not give the smallest-scale improvement. Consider the natural word

\[
S^+\;H^+\;H^-\;S^-,
\]

with soft scale \(\lambda\) and hard scale \(R\), and its chronological order

\[
S^+\;H^-\;H^+\;S^-.
\]

Its denominator scales are \((\lambda,m,\lambda)\). The photon measures give \(\lambda^2R^2\), so the unnormalized term can be \(O(R^2)\), without a \(\lambda\) gain.

The pair cut has improved the hard self block. The actual inner mass/defect forest must then remove its complete value and linear jet before that improvement is transferred to the outer scale. The Taylor remainder is \(O(\lambda^2)\). This example distinguishes the comparable-band lemma from the multiscale theorem.

## Quotient count with external current ports

Fix a hierarchy boundary and let \(m_s\) internal photons be softer. There are \(h\) external current ports in the complete block. After contracting the harder covered intervals, let \(v_{a,b}\) count the hard components containing \(a\) endpoints of the softer internal photons and \(b\) of the external current ports.

The quotient has \(h-\sum b v_{a,b}\) unabsorbed external current vertices and

\[
n_{\mathrm{soft}}
=2m_s+h-1+\sum_{a,b}(1-a-b)v_{a,b}
\tag{14}
\]

soft electron propagators. Properness ensures that each remaining internal cut is covered by a soft internal photon. Its bare degree is therefore

\[
d_{\mathrm{bare}}
=1-h+\sum_{a,b}(a+b-1)v_{a,b}.
\tag{15}
\]

The \(a+b=0\) components are exactly the hard self blocks to which ordinary full-matrix mass-value subtraction applies. It supplies one soft power per such component. Hence

\[
\boxed{
d_{\mathrm{mass}}
\geq1-h+\sum_{a+b\geq2}(a+b-1)v_{a,b}
\geq1-h.
}
\tag{16}
\]

For a distinguished projected defect, the needed Taylor degree depends on the total number \(q=a+b\) of ports of its hard component:

* \(q=0\): retain the full joint degree-one self jet.
* \(q=1\): retain the degree-zero current jet.
* \(q\geq2\): no nonnegative-degree defect jet is required.

The first two remainders gain a soft power by (11) and Taylor's integral formula. The last case already gains at least one power in (16). If the distinguished component has a complementary port, use the ordinary estimate (8), full-matrix mass zero for \(q=0\), and (13). If the defect remains in the soft quotient, its recoil numerator or complementary propagator supplies the power there. In every case the completed physical defect contraction has

\[
\boxed{d_{\mathrm{defect}}\geq2-h.}
\tag{17}
\]

This extends the zero-current count to arbitrary external ports. A negative value of \(2-h\) for \(h\geq3\) is not a contradiction: such a block is used with a positive lower internal scale and is not assigned an infrared-finite zero-momentum Taylor coefficient.

## Actual subtraction and induction order

For each fixed scale sector, harder covered intervals form a laminar component tree. Apply its operations from children to parents, retaining the sector weight outside every residual-momentum Taylor map. Expand a block as its Taylor remainder plus its exact Taylor addback. Disjoint operations act on independent variables. Nested operations are composed in this order; arbitrary overlapping Taylor maps are not assumed to commute.

For ordinary self blocks, the full mass counterterm cancels the sum of complete mass-value addbacks. A restricted sum omits lower shells, whose degree-one coefficients have tail

\[
\sum_{r\lesssim\lambda}O(r\log^M r)
=O\!\left(\lambda(1+|\log\lambda|)^M\right).
\tag{18}
\]

Keep that tail: it supplies the same power as the mass-value difference in (16). This is an exact decomposition of the fixed normalized group, not a new cellwise mass prescription.

For projected defects, the joint self/current Taylor map preserves the pointwise Ward identity. The complete lower jet orbit includes its derivative-switching term, every current insertion, and every mass cross term. Its local form is

\[
\mathscr D_h
=Z(h)(i\partial_t+eh\Phi)+\frac i2\dot Z(h)+M(h),
\qquad M=ZV_{\mathrm{ref}}.
\tag{19}
\]

The proof of this local statement, including independent switching polarization and the fixed family allocation, is in [self-jet-induction.md](self-jet-induction.md). The purely reference part is retained in the exact Gaussian source; its ordinary kinetic coefficients need not have convergent infrared sums. Only the matching-defect coefficients are treated as the finite \(Z\) coefficients.

There is no circular use of a new jet to prove its own existence. At order \(N\):

1. Include the complete mass/current forests and matched \(Z\) vertices of orders below \(N\).
2. Apply (8), (11), and (13) on comparable new components, and the already established lower bounds on their children.
3. Use (16)–(17) to prove the new proper ordinary and defect bounds before extracting the new outer defect jet.
4. The new defect value and first derivative are infrared integrable. Extract its outer joint jet; classify it by the fixed Ward, permutation, parity, adjoint, and time-reversal identities; then apply the complete full-matrix mass value.
5. The resulting new coefficient belongs to (19) and is available at order \(N+1\).

The new outer local counterterm has no internal photon integration variable and is retained as a local root addback in this procedure. It is not assigned an artificial all-soft cell. All lower relevant local terms have already been matched by (19); an unmatched scalar mass potential is therefore not silently included in the comparable recoil estimate.

## Quantitative all-order bound

Let the internal photon scales of a proper \(h\)-port block satisfy

\[
\rho_1\leq\cdots\leq\rho_L\leq\delta,\qquad
|u|\leq\eta\rho_1.
\]

The initial estimates (8) and (11) apply for every finite \(L,h\). The component induction just given proves, for every fixed number \(j\) of residual derivatives,

\[
\|\partial_u^j H^{\mathrm{mass}}_{G,\boldsymbol\rho}(u)\|
\leq C_j\rho_1^{1-h-j}\,\mathcal L_{\boldsymbol\rho}^{M_j},
\tag{20}
\]

\[
\|\partial_u^j \mathcal D^{PP}_{G,\boldsymbol\rho}(u)\|
\leq C_j\rho_1^{2-h-j}\,\mathcal L_{\boldsymbol\rho}^{M_j}.
\tag{21}
\]

Here \(\mathcal D^{PP}\) has its lower joint defect jets removed, before its new outer jet is extracted, and

\[
\mathcal L_{\boldsymbol\rho}
=1+|\log\rho_L|
+\sum_{a<L}\left|\log\frac{\rho_a}{\rho_{a+1}}\right|.
\]

Complementary-port terms obey (20) as matrix blocks and obey the same improved quotient degree as (21) only after the factors in (13) are included. This is the corrected form of the all-port defect induction.

One way to see the powers is to use the global comparable degree and the face count at every adjacent ratio. For an ordinary block the resulting power is \(\rho_L^{1-h}\prod_a(\rho_a/\rho_{a+1})^{1-h}=\rho_1^{1-h}\), and similarly for the defect. The finer actual face degrees can only improve this bound. Summing internal harder scale assignments adds a finite power of \(\mathcal L\). Parameter derivatives increase the denominator count by at most \(j\), giving the displayed loss.

At \(h=0\), the defect value and first derivative have positive powers \(\rho_1^2\) and \(\rho_1\), so their full infrared sums exist. Their omitted lower-shell tails are \(O(\lambda^2\log^P\lambda)\) and \(O(\lambda\log^P\lambda)\). At \(h=1\), the defect current value has the same integrable degree-one bound. These are precisely the jet/addback estimates required by the colored reconstruction.

## Inner scale and independent switching

The remaining region has internal photons of size at most the adiabatic scale. Put \(\mathbf k_e=\epsilon\mathbf K_e\) for these photons, with the \(\mathbf K_e\) in fixed balls. After the energy integrations, their measures are locally integrable:

\[
\frac{d^3\mathbf K_e}{2|\mathbf K_e|}
=\frac12 r_e\,dr_e\,d\Omega_e.
\tag{22}
\]

For each chronological order, use its independent cumulative source energies as coordinates. The map from vertex energies to the cumulative energies of its intermediate cuts, together with one total energy, is triangular with unit determinant. A one-electron denominator is then

\[
\epsilon\left(
A_j-\sum_{e\text{ crosses }I_j}|\mathbf K_e|
-\frac{E(\epsilon\mathbf P_j)-m}{\epsilon}
+i0
\right).
\tag{23}
\]

Translation of \(A_j\) rectifies these to a fixed tensor product of Cauchy distributions. The recoil term in (23) is smooth in \(\epsilon\), beginning at order \(\epsilon\). The nonsmooth radial function \(|\mathbf K_e|\) is only a translation in an independent energy coordinate; it causes no product of singular distributions in \(\mathbf K_e\). Integrating against (22) is bounded by a finite seminorm in the independent energy tests.

Pair denominators remain separated by a mass gap and are ordinary smooth factors. Contracted local vertices retain independent sums of their original endpoint injections; polynomial derivative insertions act on the tests. Thus the same construction applies after a lower forest contraction.

The inner proper self defect is \(O(\epsilon^2)\), and its independent final serial propagator costs \(\epsilon^{-1}\). Complementary-port terms obtain their additional power from (13), with \(\ell=O(\epsilon)\). After the finitely many remaining scale sums, the inner attached contribution is

\[
O\!\left(\epsilon(1+|\log\epsilon|)^P\right).
\tag{24}
\]

For photons outside the inner ball, the positive energy gaps give the ordinary compact parameter estimates; at the transition use an enlarged inner ball so that no Taylor estimate is forced across a comparable-scale threshold. This completes the compact independent-injection bound for a fixed spatial ultraviolet cutoff.

## Hard spatial root and local extension

To remove that auxiliary ultraviolet cutoff, separate a fixed small spatial threshold \(\delta>0\). A hard root has all its internal photon covariances multiplied by a smooth high-pass function supported in \(|\mathbf k|\geq c\delta\). Softer photons are external ports of this root and are treated by the preceding component forest.

The following extension bound supplies the required hard-root regularity. It is stronger than a statement that each finite ultraviolet cutoff has a gap:

\[
e^{\eta W}\,
e^{m(\tau_{\mathrm{out}}-\tau_{\mathrm{in}})}
R t_{G,E}\ \in\ \mathcal S',
\qquad
W=\sum_{a<V}\bigl(|\tau_a-\tau_V|+|\mathbf x_a-\mathbf x_V|\bigr),
\tag{25}
\]

for some \(\eta>0\), where \(t_{G,E}\) is the Euclidean proper hard kernel, \(R\) is its full local extension forest, and translation has been removed. A smooth equivalent of \(W\) may be used when multiplying a distribution. The renormalized ultraviolet-cutoff approximants converge in a slightly weaker exponential weight, uniformly in each finite test seminorm.

Here is a direct proof for the chord class.

### Decay away from the coincidence diagonal

The high-pass Euclidean photon covariance has positive frequencies at least \(c\delta\). Away from its ultraviolet diagonal it has exponential \(e^{-c'\delta|\tau|}\) time decay and arbitrarily strong spatial polynomial decay. The massive Euclidean electron kernel has the usual polynomial factors times \(e^{-m\sqrt{\tau^2+|\mathbf x|^2}}\).

Divide Euclidean vertex times into chronological sectors. After multiplying by the external electron factor in (25), the cut count (5) gives a remaining time gap at least \(\min(c'\delta,2m)\) at every cut: a single-electron cut has a crossing hard photon, and a pair cut has the charged mass gap.

Retain some spatial decay as well by using

\[
\sqrt{\tau^2+|\mathbf x|^2}
\geq(1-a)|\tau|+a|\mathbf x|,
\qquad 0<a<1.
\tag{26}
\]

Choose \(a\) sufficiently smaller than the time gap divided by \(mV\). The resulting loss in the electron time exponent is absorbed by that gap. The remaining \(am\sum_{\mathrm{electron\ edges}}|\Delta\mathbf x|\) controls every relative spatial coordinate, since the electron path connects all vertices. This proves (25) away from the ultraviolet diagonals, with finite-order local singularities.

The spatial high-pass filter can leave a bounded cusp at \(\tau=0\) away from a spacetime coincidence. Write the high-pass covariance as the unfiltered covariance minus the bounded low-spatial covariance. Replacing one photon by that bounded piece improves the subgraph ultraviolet degree by two; every potentially divergent chord subgraph has degree at most one. After its lower forests, that piece is integrable and creates no new ultraviolet counterterm family. Keep equal-time derivatives distributionally; kinetic counterterm derivatives can remain on fermion legs and source derivatives on tests. This avoids introducing an undefined product by gratuitously differentiating a cusp.

### Uniform local extension estimate

A two-fermion subgraph with \(h'\) external photon ports has ultraviolet degree

\[
\omega=1-h'.
\tag{27}
\]

This follows directly from its \(2L'+h'-1\) electron kernels of Euclidean scaling degree three, its \(L'\) photon kernels of degree two, and its \(4(2L'+h'-1)\) relative-coordinate dimension. Subgraphs with more external fermion ports have negative degree in this chord class. Thus only the self slot \(\omega=1\) and the current slot \(\omega=0\) need new local Taylor subtractions.

Use a local forest extension with subtraction cutoffs supported in fixed-radius neighborhoods of the partial coincidence diagonals. In an ultraviolet cluster of radius \(r=2^{-j}\leq1\), the unsubtracted scaling estimate is \(r^{-\omega}\), up to a finite power of \(|\log r|\) after lower extensions. Subtracting the test jet through degree \(\omega\) leaves \(r^{\omega+1}\). The shell pairing therefore has the summable bound

\[
C\,2^{-j}(1+j)^M\,p_K(f).
\tag{28}
\]

Resolve overlapping short-distance clusters by a finite sector partition into nested or disjoint cluster trees. Apply (28) in every divergent cluster, retaining all forest overlap terms and local addbacks. Each short-distance ratio then has a positive power. This proves convergence in finite distribution seminorms, rather than only graphwise formal cancellation of ultraviolet degrees.

The estimate also holds after multiplication by the exponential weight in (25). A collapse inside a radius-one cluster changes \(W\) by a bounded amount; its finite Taylor derivatives only change the seminorm constant. A proper subgraph contraction preserves properness of a strict quotient. Hence the quotient kernel of every local insertion has the same type of charged/photon gap. A whole-graph local addback is supported at the total diagonal and is automatically exponentially tempered.

The unweighted local step is the scaling-degree extension construction of [Brunetti–Fredenhagen, Theorems 5.2–5.3 and equation (38), printed pages 23–25](https://arxiv.org/abs/math-ph/9903028). The preservation of the exponential weight is the additional argument here: bounded collapses and proper quotient gaps make the same local construction uniform in the remaining relative coordinates.

Induction on the local forest therefore proves (25) and the stated weighted convergence of ultraviolet-regularized forest approximants. The finite local normalization constants may be chosen arbitrarily at this stage. No ultraviolet estimate \(R^{1-h}\) for each individual old-fashioned term at \(R\gg m\) was used; pair cuts alone would not justify such an estimate.

### Joint analyticity and the fixed scheme

Equation (25) implies that the Fourier-Laplace transform is holomorphic in a neighborhood of the physical external energy \(p^0=m\) and zero residual/current/source momenta. The neighborhood includes all independent injection directions, because \(W\) controls every relative coordinate. In particular, for a fixed \(\delta\), every fixed derivative order has a finite bound

\[
\sup_{|u|\leq c_\delta}
\|\partial_u^j H_{G,>\delta}(u)\|
\leq C_{G,\delta,j}.
\tag{29}
\]

For a concrete identification with the physical Feynman germ, introduce the same Pauli–Villars photon regulator on both sides:

\[
\chi_{>\delta}(|\mathbf k|)
\bigl[D_0(k)-D_M(k)\bigr].
\tag{30}
\]

This is a finite signed Gaussian covariance with a time-local spatial filter. Both spectral masses retain the photon time gap at least \(c\delta\). Every loop-containing chord subgraph contains a photon, and the propagator difference improves its Euclidean ultraviolet degree by two per internal photon. Its degree is therefore \(1-h'-2N_\gamma<0\) in the previously divergent two-fermion slots. At finite \(M\), the convergent Euclidean integrals and the Feynman ordered spectral integrals have the same Laplace continuation throughout the gapped physical neighborhood.

Apply identical local forest subtractions to these finite-\(M\) amplitudes. The weighted convergence in (25) passes their common analytic germ to the limit \(M\to\infty\), locally uniformly together with every derivative. Thus (29) is the physical Feynman hard-root germ. This explicit regulator identity supplies the continuation step; ultraviolet convergence alone would not have justified it.

Finally match the fixed microscopic scheme. Once all lower extensions agree, two extensions at the next order differ by a local polynomial of degree at most (27). Before the lower extensions agree, the full difference is a finite forest of such local insertions into lower quotient graphs, not one local polynomial. This is the order-by-order content of the local renormalization map in [Brunetti–Dütsch–Fredenhagen, Theorem 4.1 and equations (49)–(59), printed pages 20–21](https://arxiv.org/abs/0901.2038). Match those insertions recursively with their provenance labels. The quotient graphs retain the hard gap, and derivatives of their local vertices preserve (25). Therefore (29) is preserved in the specified fixed scheme.

This argument uses precisely locality and the scaling-degree bound of the extension, together with the hard spectral gap. It does not impose a switching-dependent normalization. The fixed Ward and full-matrix mass assignments are applied to these finite hard jets together with the infrared-integrable soft jet coefficients.

## Result

The proper chord class now has the analytic induction needed by [self-mass-forest.md](self-mass-forest.md) and [self-ray-all-order.md](self-ray-all-order.md):

* Full-energy comparable estimates hold for every \(L,h\) and every finite independent-residual derivative.
* The ordinary mass forest has degree \(1-h\); the projected or properly attached defect forest has degree \(2-h\).
* Complementary ports are retained through their actual adjoining propagators, rather than being assigned a false full-matrix scalar-ray estimate.
* The independent inner-energy coordinates control the switching boundary.
* Proper hard roots have a jointly analytic germ after their full local extension forest, and the finite insertion forest transfers that germ to the fixed scheme.

Consequently the analytic hypothesis in the colored single-ray reconstruction closes at every finite order for this complete photon-chord family with a regular hard attachment and independent switching injections. Its reference phase and endpoint matching factors remain those of that reconstruction. This result neither normalizes an isolated graph separately nor extends the conclusion to charged loops, singular hard embeddings, or the complete multiray QED coefficient.

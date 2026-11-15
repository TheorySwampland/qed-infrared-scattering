# Current result for the revised QED scattering proposition

The revised [Physics Atlas 109 proposition](../input/109-qed-modified-scattering-adiabatic-limit.md) remains unresolved. This unit has begun a new exploration of its all-order convergence, profile covariance, and BRST clauses. No counterexample to the revised formulation has been obtained, and no single all-order renormalization scheme has been proved to satisfy all three clauses.

The results below are the research team's derivations and remain **awaiting independent review**. The old unit's second-order sign counterexample is repaired by the authoritative revision and is not evidence against this proposition.

## Established reduction

For each fixed order and pair of test vectors, switching-independent convergence for every real normalized switching function is equivalent to convergence of the full symmetric switching-momentum distribution to a constant in \(\mathcal S'\). Homogeneity extends the allowed switching tests, polarization recovers independent insertion tests, and a Baire bound permits completion from tensor tests to all Schwartz tests. This sharpens the earlier sufficient criterion without adding a topology on the state domain. See the [distributional derivation](../work/soft-factor.md).

The [local-to-Schwartz point-value lemma](../work/scaling-tail.md) further reduces this criterion for a fixed tempered coefficient: convergence to a constant on all compact independent switching tests already implies convergence in \(\mathcal S'\). Uniform boundedness supplies a finite local derivative order, and dyadic dilation makes every tail loss polynomial. Quantitative positive-power estimates transfer as well. This reduces the switching problem to a local one once the complete fixed kernel is identified; it does not apply directly to moving vectors or scale-dependent pieces of a graph.

The arbitrary signed sector measure introduces no extra algebraic phase in a profile change. Its charge–sector and sector–sector BCH terms combine into exactly the prescribed ordinary product of \(d\rho-d\widehat\varrho\). Compact finite-total-variation sector measures cause no coincident-velocity singularity in that Weyl phase. See the [sector calculation](../work/profile-sector.md).

On the compact spectral subclass specified in that note, the difference between the third-order coefficients for two profiles has a finite limit even without assuming either third-order coefficient converges separately:

\[
\lim_{\epsilon\downarrow0}
\bigl(S_{\rm mod}^{[3]}(\eta',g_\epsilon)
-S_{\rm mod}^{[3]}(\eta,g_\epsilon)\bigr)
=[F,S_{\rm mod}^{[2]}(\eta)]
\]

as forms, where \(F=[e]V_{\rm out}(\eta',\eta)\). This uses a scheme satisfying the known second-order normalization conditions, compact Fourier support for both profiles and switching, compact momentum support for the test vectors, and separation from massive coincidence. The source's infrared-weighted first-order estimate controls the moving-vector term. Extending the argument to arbitrary Schwartz tails remains open.

A [second-order weighted bilinear estimate](../work/profile-fourth-order.md) also controls the fourth-order term \(L_\epsilon^{[1]}A_\epsilon^{[2]}R_\epsilon^{[1]}\), with both relative-dressing vectors depending on the cutoff, on the same compact spectral pieces. It uses photon weights \(r^\delta\), \(1/2<\delta<1\), without photon derivatives. The one-sided third-order terms and unrestricted profile tails are subsequently controlled on the generic two-electron channel described below; the general-domain covariance problem remains open.

## Third order radiative channel

For two electrons scattering into two electrons and one photon, the actual third-order cutoff form has a switching-independent limit on compact massive wave packets separated from both same-side coincidence and every forward incoming–outgoing transfer. The photon has sufficiently small compact energy support and may be nonzero at zero energy. This result holds for every allowed scheme, sector input, and profile. It is a restricted channel result, not existence of the full third-order coefficient on \(\mathcal D_2\).

The [radiative derivation](../work/radiative-tree.md) keeps the switching-dependent electron propagator pole and proves a \(C/(|k|+\epsilon)\) bound after massive wave-packet testing. The region \(|k|\lesssim\epsilon\) contributes \(O(\epsilon)\). In the limiting sum, the linear dressings cancel the \(1/|k|\) term; the difference between \(\delta(P+k)\) and \(\delta(P)\) leaves a finite derivative contribution. The resulting radiative coefficient is transverse, which verifies the longitudinal-photon test in this channel.

## Local virtual estimate

A new [one-soft-loop estimate](../work/one-soft-boundary.md) includes the photon light cone and both massive propagator poles. For two separated timelike momenta and independent compact switching injections, subtracting the eikonal product from the exact pair of massive propagators gives \(O(r)\) per dyadic soft shell. The inner region \(|k|=O(\epsilon)\) contributes \(O(\epsilon)\). These are distributional estimates, obtained from uniform transversality and smooth dependence of boundary-value distributions; they are not pointwise bounds on pole denominators.

The [Schwartz-tail extension](../work/one-soft-tail.md) removes compact switching support when the smooth hard factor has polynomially bounded switching-momentum derivatives. Dyadic switching annuli have only polynomial distribution-seminorm losses, which Schwartz decay absorbs.

The result closes the pole-exclusion gap for that local model. The [fourth-order matching reduction](../work/virtual-matching.md) shows how massive wave-packet testing preserves independent soft injections and makes a change in the hard conservation delta cost only \(O(\epsilon(1+|\log\epsilon|))\). An exact Gaussian reference calculation leaves a finite advanced outgoing–incoming cross phase.

A same-ray model has an explicit \(1/t\) pinch, with \(t=\epsilon/r\), so the distinct-ray estimate cannot be extended by taking equal velocities. The separate self-energy analysis described below supplies the needed local cancellation at fourth order. The pinch is not a counterexample to the conjecture.

## Fourth order on generic electron packets

The [fourth-order assembly](../work/fourth-order-assembly.md) gives an actual switching-independent limit between compact two-electron packets with all four velocities separated and both forward exchange channels excluded. It allows every profile, switching function, and sector input, and uses a scheme satisfying the stated low-order vacuum/photon conditions and the revised electron mass normalization. The [self-ray tail estimate](../work/self-energy-tail.md) removes the earlier compact-Fourier switching restriction. This does not cover all particle contents or the full \(\mathcal D_2\) domain.

The derivation combines four pieces:

* [Hard one-loop kernels](../work/fourth-order-hard.md) are smooth in switching momenta after their soft tips are removed and local ultraviolet extensions are made, including inside the physical two-electron cut away from threshold.
* [Distinct-ray terms](../work/fourth-order-pair.md) match the microscopic Feynman, mixed Wightman, and pure Weyl/Coulomb contributions with their actual weights and prescriptions. Their reference leaves a finite advanced cross phase.
* [Same-ray self terms](../work/self-energy.md) use a direct Wick calculation in the revised Dirac convention. Mass normalization permits hard-factor freezing, and a causal spectral comparison cancels both logarithmic and finite switching dependence against the mixed/Weyl terms. Merely importing the reference's printed self-energy matrix would give the wrong nonlocal coefficient.
* [Uniform radiative cancellation](../work/radiative-uniform.md) bounds the dressed third-order coefficient at photon energies comparable to the switching scale. This controls the fourth-order sector conjugation for every allowed compact signed measure.

The [midpoint phase calculation](../work/self-phase-midpoint.md) records a useful failed shortcut: a naive unshifted subtraction of a smeared ray's self phase can create finite switching-shape dependence. The self-ray proof instead compares mass-normalized causal symbols; it does not alter the prescribed modifier.

The actual fourth-order profile covariance identity is also established on this channel, with the same scheme for both profiles. The [coefficient calculation](../work/profile-fourth-order-channel.md) accounts for all fifteen terms of the exact cutoff identity. Its [tail extension](../work/profile-fourth-order-tail.md) covers arbitrary Schwartz profiles and switching functions by controlling the massive-dependent relative photon modes and the Born photon-spectator contraction. No global third- or fourth-order operator limit is assumed.

The [profile boundary-layer calculation](../work/profile-boundary.md) explains the extra continuity needed beyond fixed-vector limits. At every positive cutoff a relative mode has an angularly constant trace at zero photon energy; its limiting mode can have a nonzero first angular harmonic there. Nevertheless their difference tends to zero in photon norms weighted by \(r^{-\delta}\), for every \(0<\delta<1\), at rate \(O(\epsilon^{1-\delta})\). A uniform scattering-form bound in these weighted norms would justify the moving-vector limit at any fixed order. The trace example is a functional distinction, not an asserted QED boundary contact.

## Common normalization

The [primary mass-normalization estimate](../work/normalization-scheme.md) retains every independent switching injection. At an on-shell base momentum, the reduced electron kernel is \(O_{\mathcal D'}(\epsilon^\delta)\), with \(\delta<1\) arbitrarily close to one at each fixed order. Separating its total injection from its relative injections makes a serial electron propagator an independent distribution of size \(\epsilon^{-1}\). This gives an attached-block bound \(O(\epsilon^{\delta-1})\) and the corresponding product bound for disjoint serial chains, including Schwartz switching tails. Covariance preserves the power under tangential mass-shell derivatives. These are power estimates, not finite self/Weyl matching.

The [joint-normalization argument](../work/joint-normalization.md) constructs a compatible induction for the interaction sub-polynomial algebra: pure-photon central conditions, the multivariate full-matrix mass condition, the field equation, unitarity, and the Ward identity. The key relative extension keeps the mass constants fixed and repairs the charged Ward identity only in the constant current-vertex slot. Choosing unitarity before mass subtraction and using below-threshold cut bounds gives the required reality of the mass constants. This is a new synthesis of the cited causal-extension constructions, awaiting independent review; it is not an identification with the fully central charged scheme. It addresses the common normalization needed by these estimates, but does not establish the three scattering clauses.

## Route beyond one soft photon

The [two-soft forest calculation](../work/two-soft-forest.md) derives an exact inclusion–exclusion remainder for a scalar two-ray kernel with four independent switching injections. In ordered scales \(|k_1|\sim tr\), \(|k_2|\sim r\), its double-shell contribution is \(O(tr)\), including cumulative propagator poles and the switching boundary. The [Dirac extension](../work/two-soft-dirac.md) retains gamma ordering and hard recoil and matches the complete two-colored-photon group joining two outgoing rays, including mixed Wightman and Coulomb terms. This is one local order-\(e^6\) group with compact switching tests, not the complete sixth-order coefficient.

The [many-ray denominator lemma](../work/many-ray-pinch.md) applies to any fixed finite number of photons joining distinct rays, with only same-side velocity separation. It covers nested scales, incoming and outgoing prescriptions, actual mixed branches, independent compact switching injections, and inner photon origins. A geometric argument excludes the relevant conormal pinch and gives uniform distribution seminorm bounds.

The [all-order ray forest](../work/all-order-ray-forest.md) supplies the corresponding infrared gains for the complete non-self attachment group on a fixed regular hard kernel. It derives the soft-subset projection from the ordered Dirac chains, subtracts the unintegrated Gaussian reference, and obtains a positive power of every nested scale. This is an arbitrary-finite-order local group theorem with compact selected momenta and switching tests. It does not cover self-ray loops, singular hard kernels, arbitrary hard momentum-delta embeddings, or the complete sector and external-particle expansion.

The [hard-threshold extension](../work/hard-threshold-transport.md) replaces the smooth hard factor by a finite-order distribution when its recoil can be absorbed into a small diffeomorphism of the tested external coordinates. The distribution acts after the soft pairing, preserving the forest gain with finitely more external derivatives. An explicit two-particle invariant chart verifies this condition for a clean tangential threshold. General off-shell restrictions, dependent threshold intersections, and singularities sharing a degenerating soft variable remain outside this class.

The [massive-domain estimate](../work/domain-tail.md) makes the denominator constants polynomial in massive energy and inverse same-side separation. A normal Taylor estimate shows that the prescribed \(\mathcal D_2\) wave functions absorb every such power, even without a uniform width of their zero neighborhood. This extends the controlled normalized denominator families; a full scattering extension still needs bounds for the hard factors and the complement of the parameter-dependent soft region.

A different [causal deformation route](../work/causal-remainder.md) gives an exact marked-vertex recursion, including quadratic density terms. Its stationary-phase calculation identifies the marginal late clusters: on compact \(\mathcal D_2\) packets, regular bounded clusters with multiple active massive particles on either side decay rapidly, but a one-electron bilocal cluster can retain a \(t^{-3}\) term. Thus the free one-current asymptote alone cannot supply an all-order Cook estimate.

## Self-ray extension

The [Gaussian self-ray comparator](../work/self-ray-comparator.md) has an exact finite-cutoff identity and a finite, switching-independent remainder at every fixed order. Its two-loop proper threshold logarithm agrees with the independently extracted [massive QED threshold coefficient](../work/two-loop-threshold.md). The accompanying symbolic calculation checks that extraction. Agreement of a translation-invariant threshold symbol is necessary evidence for matching; it does not determine the distribution in independent switching injections.

The [on-shell expansion source map](../work/on-shell-expansion.md) identifies useful heavy-line and defect-forest constructions, but none of the inspected theorems supplies the required joint real-injection remainder. The [local ray-jet identity](../work/local-ray-jet.md) resolves one algebraic part of that task: matched kinetic and current jets give exact endpoint conjugation at every fixed order. It keeps the mass mismatch explicit and includes the cross term generated by the reference mass subtraction. Applying this identity to QED still requires an actual defect expansion with uniform remainder bounds.

The [proper-self recursion](../work/self-ray-recursion.md) removes empty-prefix serial factors and proves a no-pinch bound for the remaining single-ray skeleton. Its explicit nested one-loop mass subtraction removes the extra inverse outer-soft power. The [mixed-ray extension](../work/mixed-ray-pinch.md) then permits arbitrary mixtures of self-ray and inter-ray photons. A closing self photon can make the largest active scale decrease; normalizing by the currently open edges still gives a uniform distribution family on every hierarchy face. All remaining positive-cone obstructions lie at empty-prefix serial factors. Repeated soft denominators can nevertheless worsen power counting, so this denominator theorem requires a mass forest and finite microscopic matching before it yields a scattering limit.

The [two-loop self-ray matching argument](../work/self-ray-matching.md) supplies that next finite-order step on a regular hard core. It subtracts the degree-one harder self defect and its degree-zero current partner, retains the mass-counterterm overlap, and obtains a summable \(O(tr)\) attached remainder at ordered scales \(tr,r\). The local jets become endpoint factors through the Ward identity. Hard mixed placements additionally require subtraction of the complete softer Gaussian group, including its finite phase, before the softer variables are integrated. With that branch closure and Schwartz switching tails, the complete selected two-color self-ray group has a switching-independent limit. This remains a local two-loop group result awaiting review, not the complete sixth-order coefficient or an all-order self-ray induction.

The [self-mass forest count](../work/self-mass-forest.md) extends the scale organization to arbitrary proper single-electron photon-chord graphs. Contracting hard components with \(h\) softer photon ports gives the exact degree \(1-v_0+\sum_{h\geq2}(h-1)v_h\). Ordinary mass zeros restore degree one; a completed defect forest with degree-one self jets and degree-zero current jets restores degree two at every soft face. Under the stated lower-forest and local-jet closure hypotheses, this gives a positive smallest-scale gain after serial attachment. Actual arbitrary-order mixed-branch and addback closure remains unproved; the count alone is not an all-order matching theorem.

## Forward region

The [forward angular operator](../work/forward-angular.md), with its diagonal value subtracted, has spherical-harmonic eigenvalues \(-4\pi H_\ell\). All finite powers act continuously on smooth angular packets. The [microscopic forward analysis](../work/forward-exchange.md) retains the actual mass-shell constraints, identifies the double-exchange attachment identity, and controls comparable-scale recoil. Its [nested-scale refinement](../work/forward-nested.md) retains the transported outgoing momentum and obtains the smaller-scale gain for the constrained two-exchange forest. The angular operator is not asserted to equal the full fourth-order answer.

The [forward box reconstruction](../work/forward-box.md) completes the two-interparticle-photon group, including mixed, Weyl, and Coulomb placements, for compact massive packets and arbitrary Schwartz switching. The full causal forest has a summable smallest-scale gain, and its reference multiplies the incoming/outgoing kernel with both momentum arguments retained. The exact reconstruction is \(B_4^{\rm ex}=F_4+\Gamma_\eta B_2-\tfrac12b_\eta(p,p)^2I\). For the same real profile the two displayed reference terms are Hermitian, so the dispersive exchange contribution is the anti-Hermitian part of the convergent causal forest. This fixes the Gaussian contact without replacing the box by a cut or an angular-operator square. Vertex/self, vacuum-polarization, and sector groups are outside this result.

The [forward-radiative bound](../work/forward-radiative.md) controls the region selected by the first-order state without assuming a smooth Born factor. For emitted photon energy \(O(\epsilon)\), the connected third-order wave function is \(O(\epsilon^{-1}(1+|\log\epsilon|))\), uniformly through the independent forward-transfer scales. The charged one-photon normalization estimate controls the spectator radiative loop; a separate modifier classification completes the bound. Its [Schwartz-tail extension](../work/forward-cut-tail.md) treats the actual cut as a fixed distribution in four independent switching momenta, then sums dyadic switching scales with their derivative losses. Consequently the complete relevant \(1+3\) and \(3+1\) cuts vanish for compact massive packets and every allowed Schwartz switching function. Writing \(A_{j,\epsilon}=[e^j]S_{\rm mod}\) and \(A_2\) for its strong second-order limit gives

\[
\lim_{\epsilon\downarrow0}
(\Psi\mid(A_{4,\epsilon}+A_{4,\epsilon}^{*})\Phi)
=-(A_2\Psi\mid A_2\Phi).
\]

This proves the fourth-order Hermitian-part limit on that class, including forward transfer. The complete dispersive coefficient still needs the groups outside the box result, as well as extension to noncompact massive packets. The full radiative limit with unrestricted soft-scale ratios remains open. The tail argument proves the required cut pairing without claiming a global third-order norm bound.

## BRST reduction

The explicit revised oscillator conventions give an exact cutoff identity expressing the BRST commutator as the microscopic current insertion minus its two asymptotic approximants. The sector endpoint terms cancel exactly. The explicit profile intertwiners commute with the BRST charge; after profile covariance is established, BRST compatibility therefore needs to be proved at only one profile.

An external radial-angular Schwartz ghost packet decays as \(t^{-2}\) along a massive trajectory, including packets nonzero at zero photon energy. This proves uniform form bounds for isolated half-line and sector ghost insertions. Their actual derivative-switching versions are \(O(\epsilon)\), improving to \(O(\epsilon^2(1+|\log\epsilon|))\) for even switching on compact velocity sets. See the [BRST derivation](../work/brst.md).

The [marked ray power bound](../work/brst-ray-power.md) gives \(O((1+|\log\epsilon|)^N)\) for a ghost insertion in the specified smooth-core, distinct-ray attachment class with \(N\) paired soft photons. The actual derivative source supplies an additional \(\epsilon\), so its BRST remainder vanishes. This estimate includes the tested ghost's zero-energy region and allowed sector-velocity coincidences; microscopic self-ray and singular hard subgraphs remain excluded.

The [charged-block extension](../work/brst-self-chain.md) includes three self-interaction classes, with compact switching tests and a smooth hard factor: disjoint self blocks before all soft endpoints; initial charged blocks whose incident photons have energy \(O(\epsilon)\), including a marked current inside a block; and an elementary ghost before self blocks when their effective base momentum is subthreshold. Independent injection coordinates make the first two classes tensor products of the multivariate normalization bounds and serial propagators. The third uses the below-shell estimate and a new fixed-null-half-edge denominator bound. Each has an explicit positive power after the derivative-switching factor. Above-shell bases, a current inside a block at larger relative ghost momentum, and interwoven self/virtual subgraphs remain open.

For the full series, the [contact analysis](../work/brst-contact.md) identifies two missing statements: exclusion of degree-\(-1\) marked-current residues at nonzero ghost momentum, and a radial scaling bound excluding zero-energy derivative-delta contacts. Existence of the unmarked scattering-form limit and the Ward identity alone do not supply either statement. The complete dressed microscopic-current estimate is still unproved.

## Remaining advance

The next constructive targets are the remaining forward/external-momentum regions, mass-normalized same-ray multi-soft groups, and attachment of the regular ray forest to general renormalized hard subgraphs. The common smooth-core and fixed-ray-parameter hypotheses must be discharged rather than assumed for the full QED coefficient. The causal recursion offers a complementary route to a uniform all-order estimate.

An all-order conclusion still requires the complete soft-region estimates in the jointly normalized scheme, passage through profile boundary layers, and the dressed-current BRST estimate. The known first- and second-order theorem and the partial results here do not establish that conclusion. The [work record](../work/README.md) identifies the available derivations and the next calculations.

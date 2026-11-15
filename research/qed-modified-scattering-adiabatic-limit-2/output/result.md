# Current result for the revised QED scattering proposition

The revised [Physics Atlas 109 proposition](../input/109-qed-modified-scattering-adiabatic-limit.md) remains unresolved. This unit has begun a new exploration of its all-order convergence, profile covariance, and BRST clauses. No counterexample to the revised formulation has been obtained, and no single all-order renormalization scheme has been proved to satisfy all three clauses.

The results below are the research team's derivations and remain **awaiting independent review**. The old unit's second-order sign counterexample is repaired by the authoritative revision and is not evidence against this proposition.

## Established reduction

For each fixed order and pair of test vectors, switching-independent convergence for every real normalized switching function is equivalent to convergence of the full symmetric switching-momentum distribution to a constant in \(\mathcal S'\). Homogeneity extends the allowed switching tests, polarization recovers independent insertion tests, and a Baire bound permits completion from tensor tests to all Schwartz tests. This sharpens the earlier sufficient criterion without adding a topology on the state domain. See the [distributional derivation](../work/soft-factor.md).

The arbitrary signed sector measure introduces no extra algebraic phase in a profile change. Its charge–sector and sector–sector BCH terms combine into exactly the prescribed ordinary product of \(d\rho-d\widehat\varrho\). Compact finite-total-variation sector measures cause no coincident-velocity singularity in that Weyl phase. See the [sector calculation](../work/profile-sector.md).

On the compact spectral subclass specified in that note, the difference between the third-order coefficients for two profiles has a finite limit even without assuming either third-order coefficient converges separately:

\[
\lim_{\epsilon\downarrow0}
\bigl(S_{\rm mod}^{[3]}(\eta',g_\epsilon)
-S_{\rm mod}^{[3]}(\eta,g_\epsilon)\bigr)
=[F,S_{\rm mod}^{[2]}(\eta)]
\]

as forms, where \(F=[e]V_{\rm out}(\eta',\eta)\). This uses a scheme satisfying the known second-order normalization conditions, compact Fourier support for both profiles and switching, compact momentum support for the test vectors, and separation from massive coincidence. The source's infrared-weighted first-order estimate controls the moving-vector term. Extending the argument to arbitrary Schwartz tails remains open.

A [second-order weighted bilinear estimate](../work/profile-fourth-order.md) also controls the fourth-order term \(L_\epsilon^{[1]}A_\epsilon^{[2]}R_\epsilon^{[1]}\), with both relative-dressing vectors depending on the cutoff, on the same compact spectral pieces. It uses photon weights \(r^\delta\), \(1/2<\delta<1\), without photon derivatives. Full fourth-order covariance still requires the one-sided terms involving the third-order scattering coefficient.

## Third order radiative channel

For two electrons scattering into two electrons and one photon, the actual third-order cutoff form has a switching-independent limit on compact massive wave packets separated from both same-side coincidence and every forward incoming–outgoing transfer. The photon has sufficiently small compact energy support and may be nonzero at zero energy. This result holds for every allowed scheme, sector input, and profile. It is a restricted channel result, not existence of the full third-order coefficient on \(\mathcal D_2\).

The [radiative derivation](../work/radiative-tree.md) keeps the switching-dependent electron propagator pole and proves a \(C/(|k|+\epsilon)\) bound after massive wave-packet testing. The region \(|k|\lesssim\epsilon\) contributes \(O(\epsilon)\). In the limiting sum, the linear dressings cancel the \(1/|k|\) term; the difference between \(\delta(P+k)\) and \(\delta(P)\) leaves a finite derivative contribution. The resulting radiative coefficient is transverse, which verifies the longitudinal-photon test in this channel.

## Local virtual estimate

A new [one-soft-loop estimate](../work/one-soft-boundary.md) includes the photon light cone and both massive propagator poles. For two separated timelike momenta and independent compact switching injections, subtracting the eikonal product from the exact pair of massive propagators gives \(O(r)\) per dyadic soft shell. The inner region \(|k|=O(\epsilon)\) contributes \(O(\epsilon)\). These are distributional estimates, obtained from uniform transversality and smooth dependence of boundary-value distributions; they are not pointwise bounds on pole denominators.

The [Schwartz-tail extension](../work/one-soft-tail.md) removes compact switching support when the smooth hard factor has polynomially bounded switching-momentum derivatives. Dyadic switching annuli have only polynomial distribution-seminorm losses, which Schwartz decay absorbs.

The result closes the pole-exclusion gap for that local model. The [fourth-order matching reduction](../work/virtual-matching.md) shows how massive wave-packet testing preserves independent soft injections and makes a change in the hard conservation delta cost only \(O(\epsilon(1+|\log\epsilon|))\). An exact Gaussian reference calculation leaves a finite advanced outgoing–incoming cross phase.

A same-ray model has an explicit \(1/t\) pinch, with \(t=\epsilon/r\), so the distinct-ray estimate cannot be extended by taking equal velocities. The separate self-energy analysis described below supplies the needed local cancellation at fourth order. The pinch is not a counterexample to the conjecture.

## Fourth order on generic electron packets

The [fourth-order assembly](../work/fourth-order-assembly.md) gives an actual switching-independent limit between compact two-electron packets with all four velocities separated and both forward exchange channels excluded. It allows every profile and sector input, uses a scheme satisfying the stated low-order vacuum/photon conditions and the revised electron mass normalization, and currently restricts switching functions to compact Fourier support. It does not cover all particle contents or the full \(\mathcal D_2\) domain.

The derivation combines four pieces:

* [Hard one-loop kernels](../work/fourth-order-hard.md) are smooth in switching momenta after their soft tips are removed and local ultraviolet extensions are made, including inside the physical two-electron cut away from threshold.
* [Distinct-ray terms](../work/fourth-order-pair.md) match the microscopic Feynman, mixed Wightman, and pure Weyl/Coulomb contributions with their actual weights and prescriptions. Their reference leaves a finite advanced cross phase.
* [Same-ray self terms](../work/self-energy.md) use a direct Wick calculation in the revised Dirac convention. Mass normalization permits hard-factor freezing, and a causal spectral comparison cancels both logarithmic and finite switching dependence against the mixed/Weyl terms. Merely importing the reference's printed self-energy matrix would give the wrong nonlocal coefficient.
* [Uniform radiative cancellation](../work/radiative-uniform.md) bounds the dressed third-order coefficient at photon energies comparable to the switching scale. This controls the fourth-order sector conjugation for every allowed compact signed measure.

The [midpoint phase calculation](../work/self-phase-midpoint.md) records a useful failed shortcut: a naive unshifted subtraction of a smeared ray's self phase can create finite switching-shape dependence. The self-ray proof instead compares mass-normalized causal symbols; it does not alter the prescribed modifier.

## Route beyond one soft photon

The [two-soft forest calculation](../work/two-soft-forest.md) derives an exact inclusion–exclusion remainder for a scalar two-ray kernel with four independent switching injections. In ordered scales \(|k_1|\sim tr\), \(|k_2|\sim r\), its double-shell contribution is \(O(tr)\), including cumulative propagator poles and the switching boundary. This controls singly-soft and jointly-soft regions for that kernel. Actual QED numerator and modifier matching, same-ray groups, and unrestricted switching tails at this level remain open.

A different [causal deformation route](../work/causal-remainder.md) gives an exact marked-vertex recursion, including quadratic density terms. Its stationary-phase calculation identifies the marginal late clusters: on compact \(\mathcal D_2\) packets, regular bounded clusters with multiple active massive particles on either side decay rapidly, but a one-electron bilocal cluster can retain a \(t^{-3}\) term. Thus the free one-current asymptote alone cannot supply an all-order Cook estimate.

## BRST reduction

The explicit revised oscillator conventions give an exact cutoff identity expressing the BRST commutator as the microscopic current insertion minus its two asymptotic approximants. The sector endpoint terms cancel exactly. The explicit profile intertwiners commute with the BRST charge; after profile covariance is established, BRST compatibility therefore needs to be proved at only one profile.

An external radial-angular Schwartz ghost packet decays as \(t^{-2}\) along a massive trajectory, including packets nonzero at zero photon energy. This proves uniform form bounds for isolated half-line and sector ghost insertions. Their actual derivative-switching versions are \(O(\epsilon)\), improving to \(O(\epsilon^2(1+|\log\epsilon|))\) for even switching on compact velocity sets. See the [BRST derivation](../work/brst.md).

The unresolved estimate concerns the complete dressed microscopic-current bracket. Its coefficients must be \(o(\epsilon^{-1})\) as forms. The free ghost decay estimate does not alone control products with cutoff-dependent scattering coefficients.

## Remaining advance

The next constructive targets are to extend the restricted fourth-order result through its remaining support and switching restrictions, and to match the two-soft forest subtraction to the actual higher-order QED/Dollard expansion. Forward hard singularities, unrestricted external momentum tails, same-ray multi-soft groups, and overlapping regions require additional work. The causal recursion offers a complementary route to a uniform all-order estimate.

An all-order conclusion still requires one consistent scheme, the complete soft-region estimates at every order, passage through profile boundary layers, and the dressed-current BRST estimate. The known first- and second-order theorem and the partial results here do not establish that conclusion. The [work record](../work/README.md) identifies the available derivations and the next calculations.

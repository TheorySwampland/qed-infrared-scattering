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

The complete QED graph sum has not yet been matched to the required subtraction. A same-ray model has an explicit \(1/t\) pinch, with \(t=\epsilon/r\), so the distinct-ray estimate cannot be extended by taking equal velocities. This identifies the external self-energy cancellation as a separate task; it is not a counterexample to the conjecture. Overlapping virtual soft loops remain untreated.

## BRST reduction

The explicit revised oscillator conventions give an exact cutoff identity expressing the BRST commutator as the microscopic current insertion minus its two asymptotic approximants. The sector endpoint terms cancel exactly. The explicit profile intertwiners commute with the BRST charge; after profile covariance is established, BRST compatibility therefore needs to be proved at only one profile.

An external radial-angular Schwartz ghost packet decays as \(t^{-2}\) along a massive trajectory, including packets nonzero at zero photon energy. This proves uniform form bounds for isolated half-line and sector ghost insertions. Their actual derivative-switching versions are \(O(\epsilon)\), improving to \(O(\epsilon^2(1+|\log\epsilon|))\) for even switching on compact velocity sets. See the [BRST derivation](../work/brst.md).

The unresolved estimate concerns the complete dressed microscopic-current bracket. Its coefficients must be \(o(\epsilon^{-1})\) as forms. The free ghost decay estimate does not alone control products with cutoff-dependent scattering coefficients.

## Remaining advance

The strongest constructive route is to match a complete fourth-order virtual correction on a nonzero hard scattering process to the explicit modifier subtraction, preserving switching injections throughout. The local estimate above can handle separated-ray kernels after a smooth wave-packet pushforward. External self-energy normalization, forward hard singularities, unrestricted external momentum tails, and then nested soft regions require additional work.

An all-order conclusion still requires one consistent scheme, the complete soft-region estimates at every order, passage through profile boundary layers, and the dressed-current BRST estimate. The known first- and second-order theorem and the partial results here do not establish that conclusion. The [work record](../work/README.md) identifies the available derivations and the next calculations.

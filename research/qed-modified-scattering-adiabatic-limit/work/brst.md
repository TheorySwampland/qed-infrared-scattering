# Gauge descent and profile passage

Date: 2026-11-15. This note records a conditional reduction and a domain observation from the initial exploration. It does not prove all-order BRST descent. The [phase-sign derivation](obstruction.md) gives a second-order obstruction to the literal fixed proposition, awaiting independent review; the analytic reductions here remain useful for a corrected formulation.

## Source

All line references refer to [the pinned Duch source](../input/arxiv-1906.00940v3/source/ir_problem.tex).

* Lines 1382–1408 define the radial-angular Schwartz test domain and state its invariance under the free BRST charge.
* Lines 1490–1496 define the cutoff modified scattering series.
* Lines 1567–1623 define the profile intertwiners and state their cutoff limits.
* Lines 1910–1930 give the finite-cutoff BRST identity and the required remainder estimate.
* Lines 1939–1963 state the established first- and second-order bounds, including the ghost-insertion limits.

## Conditional descent lemma

Write \(Q_B\) for the free BRST charge, to distinguish it from the electric charge. Let

\[
B_{\eta,\epsilon}^{[n]}(\Psi,\Psi')
=(\Psi\mid [e^n]S_{\rm mod}(\eta,g_\epsilon)\Psi').
\]

Suppose these forms converge on \(\mathcal D_2\times\mathcal D_2\). Define the coefficient of the one-ghost insertion by

\[
E_{\eta,\epsilon}^{[n]}(\Psi,\Psi';h)
=\left(\Psi\,\middle|\,[e^n]\left.
\partial_\lambda S_{\rm mod}(\eta,g_\epsilon,\lambda h_{\mu,\epsilon})
\right|_{\lambda=0}\Psi'\right),
\qquad h_{\mu,\epsilon}(x)=h_\mu(\epsilon x).
\]

The extended series replaces each microscopic, asymptotic, and sector vertex by its source-prescribed ghost extension. Set \(h_\mu=\partial_\mu g\); no normalization of \(h_\mu(0)\) is needed for this identity. The finite-cutoff Ward identity gives

\[
B_{\eta,\epsilon}^{[n]}(Q_B\Psi,\Psi')
-B_{\eta,\epsilon}^{[n]}(\Psi,Q_B\Psi')
=-i\epsilon E_{\eta,\epsilon}^{[n]}(\Psi,\Psi';\partial g).
\]

Here the form is even, so the displayed commutator is the relevant one. Since \(Q_B\mathcal D_2\subset\mathcal D_2\), both terms on the left converge by the hypothesized scalar convergence. Consequently, the sufficient condition

\[
E_{\eta,\epsilon}^{[n]}(\Psi,\Psi';\partial g)=o(\epsilon^{-1})
\]

implies the limiting form-commutation clause. A bound \(O(\epsilon^{-1+\delta})\) for any \(\delta>0\), or any finite power of \(\log\epsilon\), suffices. This argument passes the charge only between fixed test vectors; it does not require convergence of an unbounded operator applied to a varying vector.

On BRST-closed vectors, commutation gives

\[
B_\eta^{[n]}(Q_B\chi,\Psi')
=B_\eta^{[n]}(\chi,Q_B\Psi')=0,
\qquad
B_\eta^{[n]}(\Psi,Q_B\chi')=0.
\]

Together with the exact ghost-number invariance, this yields the prescribed quotient form. Thus the missing analytic input is the one-ghost insertion estimate, not an additional operator-domain limit for \(Q_B\).

The source's sentence imposing \(g_\mu(0)=1\) is stronger than needed and is incompatible with the following specialization \(g_\mu=\partial_\mu g\) for generic \(g\). Treating the insertion as an arbitrary Schwartz vector switching removes that incidental restriction; it does not supply the missing estimate.

## Profile boundary layer

The ordinary pointwise convergence of scattering forms cannot by itself justify inserting cutoff-dependent profile-intertwiner vectors. The source proves Hilbert-space convergence of the relative dressing, whereas the natural test topology controls radial derivatives and angular dependence down to zero photon energy.

An explicit obstruction to convergence in that test topology is available already in the first-order photon coefficient. Translate a profile by a nonzero spatial vector \(a\). With the source's Fourier convention,

\[
\widehat\eta'(k)-\widehat\eta(k)=i(a\cdot k)+O(|k|^2).
\]

The limiting relative-dressing coefficient is

\[
v_0^\mu(p,k)=
\bigl(\widehat\eta'(k)-\widehat\eta(k)\bigr)
\frac{p^\mu}{p\cdot k}.
\]

For \(p=(m,\mathbf0)\) and \(k=r n\), \(n=(1,\omega)\), this tends to \(i(a\cdot n)\delta_0^\mu\) as \(r\downarrow0\). It has nonconstant angular dependence. At every positive cutoff, the corresponding convolution in four-momentum is smooth at \(k=0\), so its restriction to \(r=0\) is independent of \(\omega\). Hence the finite-cutoff coefficients cannot converge uniformly in the radial-angular \(C^0\) seminorm, and cannot converge in the radial-angular Schwartz topology. A compact electron wave packet near rest retains this obstruction. A charge-zero electron–positron packet with two separated velocities also gives a generically angular-dependent coefficient and avoids any sector term.

This observation is not a counterexample to profile covariance. It identifies why a proof based only on scalar form convergence and a general uniform-boundedness argument would be insufficient: the moving vectors do not converge in the needed test topology. A genuine proof must bound the soft boundary layer in its pairing with the scattering coefficients, or use a stronger infrared-adapted continuity statement.

## Exact profile factorization

Put \(R_\eta=R(\eta,g_\epsilon)\), \(D_{\sigma,\eta}=S^{\rm as}_\sigma(\eta,g_\epsilon)\), and suppress \(\epsilon\). The exact algebraic identity is

\[
S_{\rm mod}(\eta',g_\epsilon)
=A_\epsilon S_{\rm mod}(\eta,g_\epsilon)B_\epsilon,
\]

\[
A_\epsilon=R_{\eta'}D_{{\rm out},\eta'}D_{{\rm out},\eta}^{-1}R_\eta^{-1},
\qquad
B_\epsilon=R_\eta D_{{\rm in},\eta}^{-1}D_{{\rm in},\eta'}R_{\eta'}^{-1}.
\]

This follows by cancellation of adjacent factors and has no analytic premise. The incoming cutoff limit printed in source lines 1618–1620 uses the opposite placement of the inverses on the two sector operators. That line is a claimed theorem rather than the normative definition of \(V\); its inconsistency alone does not refute the fixed proposition.

There is also a sign discrepancy between the explicit Coulomb phase in Definition 5.4 and that in Definition 5.9. Unlike the incoming-sector typo, both definitions are normative for the fixed proposition. The separate obstruction calculation derives a contradiction using neutral states, eliminating the sector operators entirely. At coefficient order two, the first-order mixed terms in the exact factorization can be controlled without moving-vector continuity: move the first-order modified scattering coefficient onto a fixed bra or ket using its anti-self-adjointness, apply the source's strong vanishing theorem, and use boundedness of the first-order relative dressing on the remaining fixed vector.

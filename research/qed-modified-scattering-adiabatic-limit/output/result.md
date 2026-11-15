# Second order obstruction to the fixed profile identity

The proposition in [Physics Atlas 109](../input/109-qed-modified-scattering-adiabatic-limit.md), interpreted with its explicitly normative v3 definitions, is false. The Coulomb phase in Definition 5.9 has the opposite sign from the profile change forced by Definition 5.4 and the cutoff product (5.66). A neutral electron–positron test state detects the discrepancy at order \(e^2\), independently of the renormalization scheme.

This is the research team's derived result, **awaiting independent review**. It concerns the literal fixed proposition. Reversing the Coulomb signs in (5.74) removes this obstruction; the all-order convergence and BRST problem for that corrected formulation is not solved here.

## Counterexample

Take \(m=1\), \(\varrho_0=0\), and \(\varrho_1=\delta_{(1,0,0,0)}\). On the charge-zero subspace, the sector operator is the identity. Choose a real even Schwartz profile \(\eta\) with integral one, and

\[
\eta_\lambda(x)=\lambda^{-4}\eta(x/\lambda),\qquad \lambda>1.
\]

One may choose \(\widehat\eta\) real, even, smooth, and compactly supported, with \(\widehat\eta(0)=1\). Thus both profiles obey all requirements, including the simplifying support assumption used in the source's low-order proof. Choose an even real Schwartz switching function with \(g(0)=1\).

Let \(\Psi\) be a nonzero state with one electron, one positron, and no photon or ghost. Choose its smooth momentum wave function compactly supported in two disjoint massive-momentum neighborhoods. Then \(\Psi\in\mathcal D_2\), and its indefinite pairing agrees with the positive Hilbert pairing.

Define the positive multiplier

\[
d_\lambda(p,q)
=\frac{p\cdot q}{2\pi\sqrt{(p\cdot q)^2-1}}\log\lambda,
\qquad p\ne q,
\]

and denote its operator on this two-particle component by \(D_\lambda\). Compact disjoint support makes \(0<(\Psi\mid D_\lambda\Psi)<\infty\).

The cutoff definitions imply, for every allowed scheme \(T\),

\[
\lim_{\epsilon\downarrow0}
(\Psi\mid [e^2]\{S^T_{\rm mod}(\eta_\lambda,g_\epsilon)
-S^T_{\rm mod}(\eta,g_\epsilon)\}\Psi)
=+i(\Psi\mid D_\lambda\Psi).
\tag{1}
\]

If the two individual limits exist and obey the required profile identity with Definition 5.9, that identity instead gives

\[
B^{[2]}_{\eta_\lambda}(\Psi,\Psi)-B^{[2]}_\eta(\Psi,\Psi)
=-i(\Psi\mid D_\lambda\Psi).
\tag{2}
\]

Equations (1) and (2) contradict each other. A scheme for which an individual limit fails already violates the proposition; every remaining scheme violates its profile clause.

## Mechanism

Write \(C_\sigma(\eta,g)\) for the normal-ordered quadratic current integral in (5.57), without its prefactor \(ie^2/2\), where \(\sigma\) is out or in. The modifier has the sign

\[
S^{\rm as}_\sigma(\eta,g)
=W_\sigma(\eta,g)\exp(+ie^2 C_\sigma(\eta,g)/2).
\]

The exact dilation law for the scalar Coulomb integral is

\[
\Phi_\sigma(\eta_\lambda,\eta_\lambda,g_\epsilon,p,q)
=\Phi_\sigma(\eta,\eta,g_{\lambda\epsilon},p,q).
\]

Its logarithmic asymptotic, from Theorem 5.3, therefore gives

\[
\Delta\Phi_\sigma(p,q)
=-\frac{\log\lambda}{4\pi\sqrt{(p\cdot q)^2-1}}.
\]

The two ordered electron–positron charge pairs each have weight \(-1\). Including the factor \(p\cdot q\) in the QED phase yields

\[
\lim_{\epsilon\downarrow0}
\{C_\sigma(\eta_\lambda,g_\epsilon)-C_\sigma(\eta,g_\epsilon)\}
=D_\lambda.
\]

On the neutral subspace set

\[
U_{\rm out,\epsilon}
=S^{\rm as}_{\rm out}(\eta_\lambda,g_\epsilon)
S^{\rm as}_{\rm out}(\eta,g_\epsilon)^{-1},
\quad
U_{\rm in,\epsilon}
=S^{\rm as}_{\rm in}(\eta,g_\epsilon)^{-1}
S^{\rm as}_{\rm in}(\eta_\lambda,g_\epsilon).
\]

The exact cutoff factorization is

\[
S^T_{\rm mod}(\eta_\lambda,g_\epsilon)
=U_{\rm out,\epsilon}S^T_{\rm mod}(\eta,g_\epsilon)U_{\rm in,\epsilon}.
\]

For these real-even profiles the limiting Weyl commutator phase vanishes. If \(A\) is the limiting first-order outgoing Weyl generator, the incoming one is \(-A\). Through second order, the two ratios have limiting coefficients

\[
1+eA+e^2(A^2/2+iD_\lambda/2),
\qquad
1-eA+e^2(A^2/2+iD_\lambda/2).
\]

The source's first-order estimate \(S^{[1]}_{\rm mod}(\eta,g_\epsilon)\Psi\to0\), together with bounded first-order ratio coefficients on fixed test states, removes the two cross terms with \(S^{[1]}_{\rm mod}\). For the cross term with the scattering coefficient on the left, use its first-order Krein anti-self-adjointness to move it to the fixed bra, then apply the same estimate. The remaining Weyl terms cancel as \(A^2/2+A^2/2-A^2=0\). The two Coulomb terms add to \(+iD_\lambda\), proving (1). This uses only low-order vector estimates, not an exchange of an unbounded operator with an all-order form limit.

In contrast, Definition 5.9 assigns \(-iD_\lambda/2\) to \(V_{\rm out}(\eta_\lambda,\eta)\). The reversed profile arguments in \(V_{\rm in}(\eta,\eta_\lambda)\) turn its displayed plus sign into another \(-iD_\lambda/2\). Its Weyl factors again cancel, proving (2).

The scheme-dependent microscopic second-order coefficient occurs identically in both profiles and cancels before the limit. First-order coefficients are fixed by axiom A.1. Consequently no allowed finite renormalization repairs this discrepancy.

## Source and scope

The full calculation, including the limiting ratio argument and source locations, is recorded in [the obstruction derivation](../work/obstruction.md). The primary source is the [pinned local TeX](../input/arxiv-1906.00940v3/source/ir_problem.tex): (5.57), (5.66), (5.74)–(5.76), Theorem 5.3, the linear-coefficient part of the proof of Theorem 5.10, and Theorem 6.1(A). The [arXiv v3 HTML](https://arxiv.org/html/1906.00940v3#S5.SS5) also displays the same opposing signs. The source's claimed identification of the full ratio limit with Definition 5.9 is not used as a premise.

The necessary sign repair is \(\mp\mapsto\pm\) in (5.74), leaving (5.57) unchanged. This is a proposed revision of the problem, not an alteration of its authoritative input. The exploratory [soft convergence derivation](../work/soft-convergence.md) and [BRST derivation](../work/brst.md) retain useful reductions for a revised task. They do not establish the corrected all-order theorem.

# Massive adiabatic theorem and hard kernel transfer

The massive strong-adiabatic theorem cannot be imported merely because the distinct-ray residual has positive soft degree. Its proof also uses spectral isolation of the one-particle shell to normalize and compose self-energy kernels. Two concrete replacement routes are available: a wave-packet-level adiabatic estimate that treats hard thresholds collectively, and a microlocal recoil lemma that extends the existing clean-threshold transport argument to a larger distributional class. Neither replacement has been established for every remaining QED hard kernel.

The transfer lemmas below are derived in this unit and await independent review. They concern the remaining hard assembly; the [causal remainder note](causal-remainder.md) already treats the different late-cluster route.

## Primary source

The pinned [Duch source](../input/arxiv-1906.00940v3/source/ir_problem.tex), Section 2.4 and bibliography entry `duch2018strong`, summarizes a generalization whose separate paper is listed as in preparation. A bounded current search located no published proof under that title. [Duch's thesis](https://arxiv.org/abs/1709.09907), Section 4.3, printed p. 57, explicitly does not prove the strong limit. It attributes the compact Hölder-domain result to Epstein–Glaser and identifies isolation of both the vacuum and one-particle shell as essential.

The accessible [Epstein–Glaser author report CERN-TH-1344](https://inspirehep.net/files/41eaac8c98a90d583d87935e1d2b9829) treats one self-interacting massive scalar field. Its printed pp. 30–34 formulate wave-packet Hölder estimates A/B and self-energy conditions \(C_1,C_2,D\). The latter remove zeroth and first switching-momentum jets on shell. Lemma 10, p. 38, controls massive phase-space integration. Pages 62–73 use cut-support gaps, causal splitting, and analyticity below the two-particle threshold to implement the self-energy normalization. [INSPIRE record 105879](https://inspirehep.net/api/literature/105879?format=json) associates this report with the 1976 chapter, pp. 193–254; formulas here refer to the inspected report's pagination, not an unverified typeset-page correspondence.

The report's Hölder domain is not this problem's coincidence-excluding \(\mathcal D_2\). Nor does its one-scalar theorem by itself establish a spinor/gauge or general multi-mass theorem. The useful transfer object is its kernel-estimate structure, not an assertion that the theories are interchangeable.

## What the gap supplies

The obstruction can be stated directly in present notation. For a massive scalar with the one-particle shell below the first multi-particle cut, a self-energy discontinuity vanishes in a neighborhood of that shell. The advanced and retarded boundary values therefore continue to a common analytic germ there. Finite local subtractions can remove its value and first normal derivative. When this kernel is inserted between propagators, the resulting quotients retain the regularity required by the induction.

In QED the electron–photon cut begins at \(p^2=m^2\). A typical mass-normalized nonanalytic term is

\[
\Sigma(p)\sim (p^2-m^2)\log|p^2-m^2|.
\tag{1}
\]

Its first normal derivative is singular. A local finite counterterm cannot convert (1) into an analytic double zero. This is already recognized in the pinned scattering source's discussion following its proposed normalization conditions: the stronger on-shell derivative normalization is unavailable. Thus the missing hypothesis concerns spectral cuts and insertions of self-energy kernels, not only an integrable large-time remainder.

The complete self-ray/Weyl group may cancel the offending terms in scattering forms, as the restricted calculations in [self-energy.md](self-energy.md) demonstrate. Such cancellation has to be carried through the relevant kernel compositions. It does not turn the microscopic local self-energy into the massive theorem's analytic kernel. The joint scheme construction in [joint-normalization.md](joint-normalization.md) should consequently retain its stated mass condition; no second on-shell jet condition is added here.

## A form version of the wave-packet estimate

The following reduction treats arbitrary hard thresholds after incoming wave-packet integration, without resolving each threshold into a smooth invariant coordinate. It is weaker in its outgoing regularity requirement than the massive strong theorem and is tailored to the present form conclusion.

Fix an order and compact external momentum pieces. Let \(q\in\mathbb R^D\) denote the independent relative switching injections and \(Q\in\mathbb R^4\) the total injection. Typically \(D=4(n-1)\). Let \(h\) be a fixed incoming packet. Integrate the incoming on-shell variables and the full conservation delta in the complete residual coefficient, leaving a distribution in \(q\) with values in functions of \(Q\) and outgoing variables \(x\).

Choose a compact outgoing chart \(X\). Let \(E_J(X)\) be the Banach dual of the completion of compactly supported \(C^\infty(X)\) tests in a fixed \(C^J\) norm. Its elements are distributions of finite order at most \(J\) on that chart. Set

\[
\mathcal B=C^{0,\alpha}(\overline O_Q;E_J(X)),
\qquad 0<\alpha<1,
\]

where \(O_Q\) is a neighborhood of zero total injection. Denote the resulting \(\mathcal B\)-valued relative-injection distribution by \(\mathcal T_h\). A sufficient hypothesis is

\[
\boxed{
\|\mathcal T_h(\phi)\|_{\mathcal B}
\leq C_h\left(\left|\int\phi(q)dq\right|
+P_{\delta,M}(\phi)\right),\qquad \delta>0,
}
\tag{2}
\]

for tests supported in one fixed neighborhood of \(q=0\), with

\[
P_{\delta,M}(\phi)
=\sum_{|\beta|\leq M}\sup_q
|q|^{D+\delta+|\beta|}|\partial^\beta\phi(q)|.
\tag{3}
\]

For uniform statements in incoming packets, \(C_h\) must be bounded by a specified finite packet seminorm. The norm in (2) simultaneously requires a positive relative-injection index and Hölder control of the total injection. Scalar convergence at each fixed \(Q\) would not imply it.

### Relative injection

Take \(\phi_\epsilon(q)=\epsilon^{-D}\phi(q/\epsilon)\), \(\int\phi=1\). Since

\[
P_{\delta,M}(\phi_\epsilon)=\epsilon^\delta P_{\delta,M}(\phi),
\]

the difference of any two normalized approximate identities has zero integral and obeys

\[
\|\mathcal T_h(\phi_\epsilon)
-\mathcal T_h(\psi_{\epsilon'})\|_{\mathcal B}
\leq C_h\left(\epsilon^\delta P(\phi)
+(\epsilon')^\delta P(\psi)\right).
\tag{4}
\]

Completeness gives a limit \(U_h\in\mathcal B\), independent of the normalized test, and

\[
\|\mathcal T_h(\phi_\epsilon)-U_h\|_{\mathcal B}
=O(\epsilon^\delta).
\tag{5}
\]

### Total injection

Smear next with \(G_\epsilon(Q)=\epsilon^{-4}G(Q/\epsilon)\), \(\int G=1\). Hölder continuity in \(Q\) gives

\[
\left\|\int dQ\,G_\epsilon(Q)
\mathcal T_h(\phi_\epsilon)(Q)-U_h(0)\right\|_{E_J}
\leq C\left(\epsilon^\delta+\epsilon^\alpha\right).
\tag{6}
\]

The result also holds for a joint compact test \(\Phi(q/\epsilon,Q/\epsilon)\), rather than a tensor product. For fixed \(Z=Q/\epsilon\), apply (5) to the slice \(\Phi(\cdot,Z)\), whose zeroth moment is \(m(Z)\); its limit is \(m(Z)U_h(Q)\). The slice seminorms are uniformly bounded on the compact \(Z\) support. Integrating \(Z\) gives \(U_h(0)\int\Phi\), with the same positive-power remainder. After pairing with a fixed outgoing test, [the scaling-tail lemma](scaling-tail.md) extends this point value and rate to Schwartz switching whenever the undilated scalar coefficient is tempered. A stronger assertion in the full \(E_J\) norm would require its corresponding vector-valued tail control.

Pairing (6) with any fixed outgoing test proves the adiabatic form limit on the compact piece. Threshold singularities in the outgoing variables are permitted: they live in \(E_J\), not in a pointwise amplitude. This is the concrete advantage over demanding a smooth hard coefficient.

Condition (2) is not proved here for the complete QED residual. The massive proof supplies a model for establishing it by induction under tensor products, massive phase-space integration, and causal Cauchy splitting. A QED transfer must prove closure for the actual ray-subtracted groups, including their self-energy terms and massless cuts. Checking (2) on an isolated numerical hard kernel while multiplying it by arbitrary cutoff-dependent soft distributions would not suffice; it must control the combined wave-packet expression or be supplemented by a product theorem.

## A microlocal recoil transfer

There is a broader local product theorem than the explicit invariant-coordinate transport in [hard-threshold-transport.md](hard-threshold-transport.md). It identifies a checkable hard-kernel hypothesis, and also the threshold configurations where that hypothesis can fail.

Let \(H\in\mathcal D'(X\times U)\) be an amputated hard coefficient. The variable \(x\in X\) labels physical external coordinates after treating the overall conservation delta; \(u\in U\) labels the remaining independent recoil or off-shell deformations. Assume

\[
\operatorname{WF}(H)\cap
\{(x,0;0,\zeta):\zeta\ne0\}=\varnothing
\tag{7}
\]

on the compact external support. This is the noncharacteristic trace condition at \(u=0\), not a consequence of temperedness. Closedness of the wavefront set and compactness of its unit directions give, after shrinking \(U\), a cone bound

\[
|\zeta|\leq C_H|\xi|
\quad\text{for }(x,u;\xi,\zeta)\in\operatorname{WF}(H).
\tag{8}
\]

The trace \(H_0\) exists, and parameter restrictions \(H_u\) are smooth as distribution-valued functions locally in \(u\). The primary mathematical input is the pullback and product calculus in [Hörmander, *Fourier integral operators I*, Theorems 2.5.10 and 2.5.11′, pp. 126–128](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6118-11511_2006_Article_BF02392052.pdf), *Acta Math.* 127 (1971), 79–183.

Let \(K_\vartheta(x,z)\) be a normalized soft family from the ray analysis, smooth in its scale parameters in a common distribution wavefront topology. The no-pinch condition in the internal variables yields a uniform cone estimate

\[
|\eta_x|\leq C_S|\eta_z|
\quad\text{for }(x,z;\eta_x,\eta_z)
\in\operatorname{WF}(K_\vartheta).
\tag{9}
\]

Indeed, the internal part of every allowed conormal sum has a positive lower bound times its normalized coefficient size, while its external part has a finite upper bound times that size. This uses the stronger wavefront estimate supplied by the denominator construction, not merely smooth dependence of \(K\) in \(x\) as a distribution-valued function.

In a microscopic branch, the hard coefficient is pulled back by

\[
F_\rho(x,z)=(x,R_\rho(x,z)),
\qquad R_\rho=O(\rho)\text{ in the required }C^L\text{ seminorms},
\tag{10}
\]

where \(\rho\) is the largest soft scale. A pulled-back hard covector is

\[
\left(\xi+(D_xR_\rho)^T\zeta,
(D_zR_\rho)^T\zeta\right).
\]

By (8), for small \(\rho\) its internal component is at most \(C\rho\) times its external component. It cannot cancel an opposite soft covector satisfying (9): cancellation would require

\[
|\xi_{\rm hard,x}|
\leq C_S|\xi_{\rm hard,z}|
\leq CC_S\rho|\xi_{\rm hard,x}|,
\]

which is impossible once \(CC_S\rho<1\). Therefore

\[
(F_\rho^*H)K_\vartheta
\tag{11}
\]

is a well-defined distribution, uniformly for sufficiently small \(\rho\), with smooth parameter dependence and finite-order seminorm estimates on the compact piece. All prescribed finite derivatives are covered by the same cone separation, with larger finite distribution order. This proves the product transfer without representing \(H\) as a single transported one-invariant distribution.

If the branch recoil maps agree with their lower-attachment maps on each soft face, the existing Dirac projection and Gaussian forest identities still give face cancellation. The product construction is continuous under smooth regularization in the common wavefront topology, so the identities may be proved for smooth hard regularizations and passed to (11). Distribution-valued Hadamard division then preserves the positive scale factor of the regular-ray forest estimate. Reconstruction of removed reference colors additionally requires the same recoil independence already specified in the hard-threshold transport note.

This extends the hard class locally, but does not prove (7) for all QED hard kernels. A threshold tangent to the physical external manifold can violate it. For example, the conormal of a singular factor depending on \(x^2+u\) is purely in the \(u\) direction at \(x=u=0\). Some such restrictions may nevertheless exist by a more delicate argument; failure of (7) is failure of this sufficient transfer test, not a QED counterexample. External one-particle poles must also be treated in their self-ray groups before applying the hard-core lemma.

## Why the vacuum limit does not settle the trace

A positive distributional index before mass-shell restriction need not survive the restriction. The elementary family

\[
d(q,u)=\frac{q^2}{u^2+q^2}
\]

satisfies, after integrating against a fixed smooth compact test in \(u\), an \(O(|q|)\) bound as \(q\to0\). At \(u=0\), however, it equals one for \(q\ne0\). The operation of taking the trace has removed the vanishing index. This is why the known weak adiabatic theorem cannot be applied first and then restricted to charged scattering shells without a separate uniform trace estimate.

The example is not a model of the QED kernel. It isolates the logical role of (2) after on-shell wave-packet integration, or of the microlocal condition (7) before that integration.

## Remaining hard assembly

The source-level route now has two explicit targets. One can prove the form-valued wave-packet estimate (2) for complete renormalized residual groups, which includes thresholds collectively. Alternatively, on noncharacteristic hard pieces one can prove (7), use the recoil product (11), and retain the established forest gains. The remaining characteristic threshold pieces and repeated self-ray groups still require a direct causal or phase-space estimate.

The massive theorem's spectral gap supplies more than infrared power counting: it supplies cut-support vanishing, self-energy analyticity, and stable kernel composition. Ray subtraction must replace those particular inputs. The present note supplies transfer lemmas and source anchors, not a claim that all replacements have already been proved.

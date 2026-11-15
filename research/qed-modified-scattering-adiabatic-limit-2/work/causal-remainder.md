# Causal deformation and late cluster

An exact smooth-switching identity expresses a variation of the modified series as a microscopic insertion minus incoming and outgoing ray insertions, together with explicit quadratic density terms. It supplies a causal recursion target without assuming that renormalized time-ordered products admit a sharp-time interaction Hamiltonian. A stationary-phase calculation then identifies a specific obstruction to a naive Cook induction: a late cluster with two active massive external legs has a matrix element of order \(t^{-3}\), independently of its number of vertices. Its spatially integrated contribution need not decay.

These are exploratory derivations awaiting independent review. They do not prove the required all-order estimate. The definitions are those of the [revised proposition](../input/109-qed-modified-scattering-adiabatic-limit.md). The pinned [source](../input/arxiv-1906.00940v3/source/ir_problem.tex), Section 5.1 and label `sec:asymp_current_behavior`, gives the fixed-vector one-current asymptote used as the starting comparison.

## Smooth variation identity

Fix the profile and sector, and write \(o,i,c\) for outgoing, incoming, and sector currents. Define

\[
A_a(f)=\int d^4x\,f(x)J_a^\mu(x)A_\mu(x),
\qquad J_c=\underline J,
\]

\[
[A_a(f),A_b(h)]=i\Delta_{ab}(f,h).
\tag{1}
\]

Thus \(\Delta_{ab}\) is the bilinear pairing of the two currents with \(D_{\rm comm}=D_{\rm ret}-D_{\rm adv}\), including the Minkowski contraction and the ordinary product of massive densities. All \(\Delta_{ab}\) commute with every \(A_d\). This follows from the commuting massive density algebra and the photon CCR; it is not a claim that these density operators commute with the microscopic scattering series.

Let \(C_s(f,h)\), \(s=o,i\), be the symmetric polarization of the normal-ordered Coulomb functional:

\[
C_s(f,h)=\int d^4x\,d^4y\,
f(x)h(y)g_{\mu\nu}D(x-y)
{:}J_s^\mu(x)J_s^\nu(y){:}.
\tag{2}
\]

In this notation,

\[
D_s(g)=\exp(-ieA_s(g))\exp(ie^2C_s(g,g)/2),
\qquad R(g)=\exp(-ieA_c(g)).
\]

Put

\[
L_g=R(g)D_o(g),\qquad P_g=D_i(g)R(g)^{-1},
\qquad M_g=L_gS^T(g)P_g.
\]

For real Schwartz \(g,h\), denote the directional derivative at \(g\) by \(\delta_h\). The exact identity is

\[
\boxed{
\delta_hM_g
=L_g\bigl(\delta_hS^T(g)+a_g[h]S^T(g)
+S^T(g)b_g[h]\bigr)P_g,
}
\tag{3}
\]

where \(a_g[h]=L_g^{-1}\delta_hL_g\) and \(b_g[h]=(\delta_hP_g)P_g^{-1}\). The two-step nilpotence of the ray photon algebra makes their formulas terminate exactly:

\[
\begin{aligned}
a_g[h]={}&-ie\bigl(A_o(h)+A_c(h)\bigr)\\
&+ie^2\left(C_o(g,h)
+\tfrac12\Delta_{oo}(g,h)
+\tfrac12\Delta_{cc}(g,h)
+\Delta_{oc}(g,h)\right),\\
b_g[h]={}&-ie\bigl(A_i(h)-A_c(h)\bigr)\\
&+ie^2\left(C_i(g,h)
-\tfrac12\Delta_{ii}(g,h)
-\tfrac12\Delta_{cc}(g,h)
+\Delta_{ic}(g,h)\right).
\end{aligned}
\tag{4}
\]

To check the signs, for \(X=-ieA(g)\),

\[
e^{-X}\delta_he^X
=\delta_hX-\tfrac12[X,\delta_hX],
\qquad
(\delta_he^X)e^{-X}
=\delta_hX+\tfrac12[X,\delta_hX].
\]

Here \([X,\delta_hX]=-ie^2\Delta(g,h)\). Conjugating the sector linear term through the outgoing or incoming factor gives respectively \(+ie^2\Delta_{oc}\) or \(+ie^2\Delta_{ic}\). These formulas prove (4) directly, with no limit taken.

The microscopic derivative is also exact:

\[
\delta_hS^T(g)
=ie\sum_{r\geq0}\frac{(ie)^r}{r!}
\int d^4x\,d^{4r}y\,
h(x)\prod_{j=1}^rg(y_j)
T\bigl(\mathcal L(x),\mathcal L(y_1),\ldots,\mathcal L(y_r)\bigr).
\tag{5}
\]

At first order the bracket in (3) is simply

\[
ie\bigl(\mathcal L(h)-A_o(h)-A_i(h)\bigr).
\]

At higher orders a current-defect-only replacement drops the quadratic terms in (4) and is incorrect. In the sector-free part, the ordinary-density version of \(C_o+\Delta_{oo}/2\) contains the retarded kernel \(D_{\rm ret}\), while \(C_i-\Delta_{ii}/2\) contains the advanced kernel \(D_{\rm adv}\). The actual \(C_s\) is normal ordered, so each also subtracts its symmetric self-pair functional. This is the same self-pair distinction isolated in [the virtual matching calculation](virtual-matching.md).

## Coefficient recursion

Write \(a=ea_1+e^2a_2\), \(b=eb_1+e^2b_2\), and \(S_j=[e^j]S^T(g)\), with \(S_j=0\) for \(j<0\). If \(\mathfrak D_j\) is the coefficient of the bracket in (3), then

\[
\mathfrak D_j[g;h]
=\delta_hS_j+a_1S_{j-1}+S_{j-1}b_1
+a_2S_{j-2}+S_{j-2}b_2,
\tag{6}
\]

\[
\delta_hM_g^{[n]}
=\sum_{l+j+r=n}L_g^{[l]}\mathfrak D_j[g;h]P_g^{[r]}.
\tag{7}
\]

This is a precise insertion recursion: one marked microscopic vertex at order \(j\), linear ray subtractions multiplying order \(j-1\), and the required quadratic memory terms multiplying order \(j-2\). It keeps the same scheme \(T\) throughout. It is not yet a closed induction in estimates, since the marked microscopic term contains the new order and the surrounding dressing coefficients depend on the cutoff.

If the support of the marked vertex is strictly later than every other vertex support, causality makes its chronological product equal to \(\mathcal L(h)S^T(g)\). This explains the current-defect picture on that causal region. It does not control a group of vertices that move to late times together. A smooth partition into causal regions leaves precisely such late clusters to estimate. Using a discontinuous time cutoff instead would require additional restriction and multiplication results for the renormalized distributions; none is assumed here.

## Dilation criterion

For \(g_\epsilon(x)=g(\epsilon x)\), let \(h(y)=y\cdot\partial g(y)\). Then

\[
\epsilon\frac{d}{d\epsilon}M_{g_\epsilon}
=\delta_{h_\epsilon}M_{g_\epsilon},
\qquad h_\epsilon(x)=h(\epsilon x),\qquad h(0)=0.
\tag{8}
\]

Suppose, for a fixed order and fixed test pair, the right side of (8) is bounded by \(\omega(\epsilon)\) with

\[
\int_0^1\omega(\epsilon)\frac{d\epsilon}{\epsilon}<\infty.
\tag{9}
\]

Then integrating (8) proves that this coefficient has a finite limit. A positive-power bound is sufficient. Merely proving that the derivative tends to zero is insufficient for this absolute-integrability argument.

For switching independence, join two normalized switches by \(g_\tau=(1-\tau)g_0+\tau g_1\), and set \(h=g_1-g_0\), so \(h(0)=0\). A bound

\[
\sup_{0\leq\tau\leq1}
\left|(\Psi\mid[e^n]\delta_{h_\epsilon}M_{g_{\tau,\epsilon}}\Psi')\right|
\longrightarrow0
\tag{10}
\]

implies equality of the two limits by integration in \(\tau\). Equations (9) and (10) are sufficient analytic targets for the exact recursion (6)–(7). They are not assumed properties of the proposition and have not been established at all orders.

## Bounded late cluster

There is a useful local classification of the terms left by causal decomposition. Take a fixed Wick contraction pattern and keep all vertex offsets \(z_j\) in a compact region where its numerical contraction coefficient is smooth. Translate the common center to \(X=\lambda v\), with \(v\) in a compact subset of the unit future hyperboloid. Take compact massive wave packets in \(\mathcal D_2\).

Each active massive momentum contributes a phase \(\pm\lambda p\cdot v\). On \(H_m\), its unique stationary point is \(p=mv\), irrespective of the sign. If the contraction has at least two active massive particles on either side of the matrix element, the stationary point forces a same-side momentum coincidence. The wave packet vanishes near that set. Repeated nonstationary integration by parts therefore gives \(O(\lambda^{-N})\) for every \(N\), uniformly on the stated compact sets.

This observation uses the actual domain restriction, not generic dispersion alone. It concerns the active legs of the fixed contraction; spectators remain parameters and may be integrated afterward over their compact supports.

The surviving charged case has one active massive particle on each side. Consider its simplest bilocal form,

\[
B_\Gamma(X,z)={:}\overline\psi(X+z)\Gamma(z)\psi(X){:},
\tag{11}
\]

where \(\Gamma\) is smooth on the chosen compact offset set. For one-electron packets \(f,f'\), ordinary stationary phase gives

\[
\begin{aligned}
\lim_{\lambda\to\infty}\lambda^3
(f\mid B_\Gamma(\lambda v,z)f')
={}&\frac{m}{4(2\pi)^3}
\sum_{\sigma,\sigma'}
\overline{f(\sigma,mv)}f'(\sigma',mv)\\
&\times e^{imv\cdot z}
\overline u(\sigma,mv)\Gamma(z)u(\sigma',mv).
\end{aligned}
\tag{12}
\]

The remainder is \(O(\lambda^{-4})\) before multiplying by \(\lambda^3\), uniformly with finitely many offset and velocity derivatives on the compact sets. To obtain the normalization, evaluate at \(v=(1,0)\): each massive oscillatory integral contributes \(m^{1/2}\lambda^{-3/2}/[2(2\pi)^{3/2}]\), with opposite Gaussian phases. Lorentz covariance gives the stated proper-time expression. For \(z=0\), \(\Gamma=\gamma^\mu\), the identity \(\overline u\gamma^\mu u=2mv^\mu\) recovers the source's \(m^2v^\mu/[2(2\pi)^3]\) current coefficient.

The self-energy Wick term in a chronological product of two interaction vertices has precisely the form (11), with \(\Gamma(z)\) containing a massive and a photon contraction. Choose offsets away from the light cone and coincidence point so that this coefficient is smooth. Unless its projected coefficient vanishes for a separate reason, its late-center behavior is \(\lambda^{-3}\), not the \(\lambda^{-6}\) one would obtain by multiplying two independent one-current estimates. The vector produced by the second vertex is moving with \(\lambda\), so the fixed-vector asymptotic theorem cannot be reused uniformly on it.

On a compact coordinate-velocity region, spatial integration of the center has volume of order \(t^3\). A \(t^{-3}\) bilinear cluster can consequently contribute order one per unit coordinate time. Removing its leading on-shell projection is a mass-normalization issue. Even after that projection is removed, a \(t^{-4}\) local remainder would give only \(t^{-1}\) after spatial integration; further cancellation is needed for an absolute Cook estimate. The soft relative-coordinate region can alter this expansion by logarithms and is not covered by the bounded-offset lemma.

This classification does not treat vacuum clusters, clusters with only massless active legs, ultraviolet coincidence extensions, or offset sets growing with the center time. Those are separate parts of a possible all-order causal induction.

## Correlated ray time

The long relative-coordinate region already has a concrete marginal example. Let \(v^2=u^2=1\), \(v^0,u^0>0\), and write \(v\cdot u=\cosh\chi=\gamma>1\). For \(T>e^\chi\), direct integration of the symmetric photon kernel gives

\[
\int_1^Tdt\int_1^Tds\,\gamma D(tv-su)
=\frac{\gamma}{4\pi\sinh\chi}(\log T-\chi).
\tag{13}
\]

Indeed, \((tv-su)^2=t^2+s^2-2\gamma ts\) has roots \(s=e^{\pm\chi}t\), each with delta-function Jacobian \(2t\sinh\chi\). The allowed intervals at the two roots each have logarithmic length \(\log T-\chi\).

The logarithmic coefficient stays positive and finite after averaging over nonnegative compact massive wave packets with separated velocities. Fixed compact profile smearing also preserves its leading dyadic-shell value: on a comparable-time shell of radius \(R\), the cone distribution is scaled by \(R^{-2}\), and the profile displacement is \(O(R^{-1})\) in the scaled variables. The cone pullback is transverse for separated velocities, so this changes each shell by \(O(R^{-1})\), a summable error.

If one ray amplitude is replaced by a remainder \(a(t)\), the corresponding contraction is proportional to

\[
\sum_{\pm}\int\frac{dt}{t}\,a(t)b(e^{\pm\chi}t).
\tag{14}
\]

A bound \(a(t)=O(t^{-\delta})\), \(\delta>0\), makes this integrable when \(b\) is bounded. Mere convergence \(a(t)\to0\) does not: \(a(t)=1/\log(2+t)\), \(b=1\), still yields a logarithmic-logarithmic divergence. This is an obstruction to inferring a Cook estimate from equality of asymptotic limits, not a counterexample to the scattering proposition. The same-side logarithm in (13) is exactly the type the Dollard Coulomb factor is designed to cancel.

## Next use

The causal route has a concrete implementation target: estimate the complete insertion defect (6) after separating bounded late clusters from correlated growing ray clusters. The bounded-cluster lemma reduces the charged marginal part to one active massive leg on each side, where mass-shell normalization and external-leg cancellation must be used. The ray calculation requires the full quadratic terms of (4), not only the linear current difference. Growing multi-cluster configurations then need bounds uniform in their relative time ratios.

No all-order estimate of (9) or (10) follows from the present derivation. Its useful content is the exact scheme-preserving deformation recursion, the stationary-phase classification of regular bounded late clusters on \(\mathcal D_2\), and the explicit reason why the source's one-current asymptote does not close a chronological-product induction.

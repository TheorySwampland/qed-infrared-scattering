# Massive averaging of a mixed photon resonance

Status: new restricted result, awaiting independent review. The complete one-absorbed/one-emitted real-photon attachment group on a single massive ray of a regular hard core has a uniform photon \(L^2\) form bound after averaging that massive anchor. No photon derivative, including an angular derivative, is needed. This closes the first mixed-sign case left outside the strict \(L^2\) theorem in [profile-ray-bound.md](profile-ray-bound.md).

The actual two-real Dirac group is reduced below, with independent switching injections retained. The estimate is not inferred from a scalar toy pole. It also allows any finite completed non-self virtual decoration whose endpoints avoid the active mixed-pair ray and whose integration leaves the stipulated smooth hard parametrization. Interlacing virtual attachments on that ray are not included.

## Graph and statement

Fix a regular charge-preserving hard core with the common fixed-anchor parametrization used in [all-order-ray-forest.md](all-order-ray-forest.md). The selected massive momenta range over compact sets, and its spinor kernel and recoil dependence are smooth with bounded derivatives. The active electron ray has on-shell momentum \(p\). This anchor is retained in the hard momentum-delta pushforward, and is then integrated against the external massive packets. That last integration is the new ingredient.

Attach two labeled, uncontracted real-photon endpoints to that ray: an emitted \(k=r(1,\omega)\) and an absorbed \(k'=r'(1,\omega')\). Include both microscopic orderings, both mixed microscopic/linear-modifier placements, and the double-modifier placement. Keep the actual independent injections \(q_i=\epsilon Q_i\). Their normalized tests are smooth with fixed compact support. The hard core may have its own independent switching injections, which stay in its smooth parameters. Use a common soft cutoff \(r,r'<R\), with \(R\) sufficiently small for the fixed compact massive support.

Profiles are arbitrary allowed Schwartz profiles. The hard core and external test factors may depend smoothly on other compact massive variables. Photon wave functions can depend on those variables arbitrarily subject to finitely many massive derivatives; no photon angular regularity beyond what is needed to define the original test vectors enters the bound.

Let \(\mathcal G_\epsilon\) be this complete attachment form. There are a finite massive derivative order \(M\) and a constant independent of \(\epsilon\) such that

\[
\boxed{
|\mathcal G_\epsilon(u,v)|
\leq C_R q_M(u)q_M(v),
}
\tag{1}
\]

where \(q_M\) is a sum of photon \(L^2\) norms of massive derivatives, integrated over the fixed compact massive sets or replaced by the stronger massive-supremum norm. Optional fixed polynomial photon-energy weights can be included. There is no photon derivative in \(q_M\).

After massive testing the photon kernel is dominated by

\[
\boxed{
\frac{C}{|\mathbf k-\mathbf k'|+\epsilon},
\qquad 0<r,r'<R.
}
\tag{2}
\]

The constant in (2) is a finite massive-test seminorm, not a photon seminorm. The kernel is understood after the massive pole has been averaged. Incoming electron rays obey the reversed-column version of the same proof. The estimate is coefficientwise; no nonperturbative operator is asserted.

For a regular Born four-electron core of order \(e^2\), this is an actual order-\(e^4\) group in the two-electron-plus-photon to two-electron-plus-photon channel. If the two real endpoints lie on different rays, the no-virtual-color case of the earlier strict \(L^2\) theorem already applies. Thus, with no virtual soft attachments outside the core, this note completes the strict \(L^2\) estimate for both possible placements of the mixed real pair.

## Averaging a simple exact massive pole

Write \(p=(E_{\mathbf p},\mathbf p)\), \(p^2=m^2\), and let \(b\) be a smooth function supported in a fixed compact massive chart. For small nonzero \(\ell\in\mathbb R^4\), consider

\[
I(\ell;b)=\int d\mu_m(p)
\frac{b(p)}{2p\cdot\ell+\ell^2+i0}.
\]

There are finite \(M\) and a uniform constant such that

\[
|I(\ell;b)|\leq \frac{C\|b\|_{C^M}}{|\ell|_{\rm E}},
\tag{3}
\]

where the denominator is a Euclidean norm of the four-vector. To prove this, put \(\ell=t e\), \(|e|_{\rm E}=1\). The normalized defining function is

\[
\phi(p;e,t)=2p\cdot e+t e^2.
\]

At \(t=0\), \(\phi\) and all its massive-coordinate first derivatives cannot vanish together. Indeed,

\[
\nabla_{\mathbf p}(p\cdot e)
=\frac{\mathbf p}{E_{\mathbf p}}e^0-\mathbf e.
\]

If this is zero, then \(\mathbf e=(\mathbf p/E)e^0\), and \(p\cdot e=(m^2/E)e^0\). Vanishing of the latter would force \(e=0\), contrary to its normalization. Compactness and small \(t\) give a uniform lower bound for \(|\phi|+|\nabla_{\mathbf p}\phi|\).

Use a finite smooth partition. On a piece where \(|\phi|\) is bounded below, the integrand is regular. On every other piece, one massive coordinate can be replaced by \(z=\phi\), with a uniformly controlled Jacobian. The resulting compact smooth density is paired with \((z+i0)^{-1}\). Subtraction of its value at \(z=0\) bounds the principal value by finitely many density derivatives; the delta part has the same bound. Restoring the extracted factor \(t^{-1}\) gives (3). No absolute value of the unaveraged principal-value denominator is taken.

For \(\ell=k-k'\), the difference of two future null momenta is spacelike or null and

\[
|k^0-k'^0|\leq|\mathbf k-\mathbf k'|.
\]

Hence its Euclidean four-norm is comparable to \(d=|\mathbf k-\mathbf k'|\). The proof of (3) also covers the small timelike directions produced by the switching injections; a separate spacelike restriction on \(\ell\) is unnecessary.

Let \(F_1,F_2\) be the fixed normalized switching tests. Integrating (3) with \(\ell=k-k'-\epsilon(Q_1+Q_2)\) gives

\[
\int dQ_1dQ_2
\frac{|F_1(Q_1)F_2(Q_2)|}
{|k-k'-\epsilon(Q_1+Q_2)|_{\rm E}}
\leq\frac{C}{d+\epsilon}.
\tag{4}
\]

For bounded \((k-k')/\epsilon\), this is integrability of \(|Q-z|^{-1}\) in four dimensions against a bounded compact density. Outside that region the denominator is bounded below by a multiple of \(|k-k'|\). The same convolution estimate holds for uniformly Schwartz densities, although the complete graph estimate below retains compact normalized injections when separating its other electron denominators.

## Actual Dirac group at comparable outer energy

The central calculation is on \(r\asymp r'\asymp s\gg\epsilon\). Write

\[
\ell_1=k-\epsilon Q_1,\qquad
\ell_2=-k'-\epsilon Q_2,\qquad
L=\ell_1+\ell_2,
\]

\[
h_i=2p\cdot\ell_i+i0,\qquad
D_i=2p\cdot\ell_i+\ell_i^2+i0,\qquad
D_L=2p\cdot L+L^2+i0.
\tag{5}
\]

Compatible positive endpoint regulators may be used before taking boundary values, so the cumulative regulator is their sum. The individual \(D_i,h_i\) are uniformly bounded away from zero by constants times \(s\) on this region. The cumulative denominator \(D_L\) is retained as its genuine boundary value and can vanish.

For an outgoing ray put \(U=\bar u(p)\), \(P=\slashed p+m\), \(A=\slashed\ell_1\), \(B=\slashed\ell_2\), and \(C=A+B\). The two ordered microscopic numerators are

\[
U\gamma_1(P+A)\gamma_2(P+C),
\qquad
U\gamma_2(P+B)\gamma_1(P+C).
\]

Writing \(p_i=p^{\mu_i}\), the first equals \(4p_1p_2U+R_{12}\), with

\[
R_{12}=2p_1U\gamma_2C
+U\gamma_1A\gamma_2P
+U\gamma_1A\gamma_2C,
\tag{6}
\]

and similarly for \(R_{21}\). Every finite massive derivative of \(R_{12},R_{21}\) is \(O(s)\). The exact scalar denominator identity

\[
D_1+D_2=D_L-2\ell_1\cdot\ell_2
\]

then puts the microscopic sum, with the smooth hard factor \(H(L)\), in the form

\[
\frac{4p_1p_2U H(L)}{D_1D_2}
+\frac{1}{D_L}
\left(
\frac{R_{12}}{D_1}+\frac{R_{21}}{D_2}
-\frac{8p_1p_2U\,\ell_1\cdot\ell_2}{D_1D_2}
\right)H(L).
\tag{7}
\]

The coefficient of the cumulative pole and all its finite massive derivatives are uniformly \(O(1)\). This is an exact decomposition before averaging that pole.

The linear modifier coefficients supply \(c_i=2p_i\widetilde\eta(\ell_i)/h_i\), with the relative signs fixed by the microscopic/modifier convention. The mixed terms have hard factors \(H(\ell_1)\) and \(H(\ell_2)\); the double modifier has \(H(0)\). Replacing the individual exact denominators by \(h_i\) in their leading scalar parts costs \(O(\epsilon/s^2)\), because \(\ell_i^2=O(\epsilon s)\). The common leading bracket becomes

\[
H(L)-\widetilde\eta(\ell_1)H(\ell_2)
-\widetilde\eta(\ell_2)H(\ell_1)
+\widetilde\eta(\ell_1)\widetilde\eta(\ell_2)H(0).
\tag{8}
\]

It vanishes when either \(\ell_i=0\), and hence is \(O(|\ell_1||\ell_2|)\), with its required massive derivatives. The remaining mixed Dirac-numerator terms are \(O(s^{-1})\). Thus the complete labeled group is

\[
\boxed{
\mathcal G_{\epsilon,\rm comp}
=\frac{N}{D_L}+B,
\qquad
\partial_p^\alpha N=O(1),\quad
\partial_p^\alpha B=O(s^{-1}).
}
\tag{9}
\]

All independent injections are retained. The two label orders cancel the \(1/2!\) in the double Weyl term. Coulomb phases and photon normal-order constants have no two-uncontracted-photon component and are not missing from this enumeration.

Apply (3)–(4) to the pole in (9). Its numerator includes the external massive test factors; their differentiated hard-delta pullbacks consume massive derivatives only, since the photon labels are held fixed. The non-pole part is also bounded by (2), because \(d+\epsilon\leq C s\). This proves (2) throughout the comparable outer region.

## Inner energy and separated hierarchy

The remaining regions do not require a new photon singular-integral estimate, but their cutoff power must still be controlled.

If \(\max(r,r')\leq C_0\epsilon\), set both real momenta equal to \(\epsilon\) times bounded parameters. The two endpoint injections remain independent. Their time-component derivatives rule out a vertical wavefront cancellation among the massive denominators, even with the real momenta held fixed and with either energy sign. The normalized two-endpoint kernel is therefore a smooth bounded family after testing the injections. Its leading Gaussian real-photon reference is zero: the microscopic, mixed, and double-modifier coefficients cancel with the same pole prescription. Hadamard division by the common scale gives a kernel bound \(C/\epsilon\). Since \(d+\epsilon\leq C\epsilon\) here, this is (2).

For the hierarchy region choose a sufficiently small fixed \(\kappa\), depending on the compact timelike gap, and assume

\[
\min(r,r')\leq\kappa\max(r,r'),
\qquad
\max(r,r')\geq C_1\epsilon.
\]

Choose \(C_1\) large relative to the normalized injection support. The harder individual denominator and the cumulative denominator are bounded below by a constant times the harder energy \(s=\max(r,r')\), even before massive averaging. The softer denominator either is nonsingular at zero switching or is controlled by its independent switching injection.

Normalize the soft endpoint by \(\sigma=\max(\min(r,r'),\epsilon)\), and the harder endpoint by \(s\). The normalized family is smooth on the relevant compact ratio parameters. There are two zeros: the softer endpoint projection vanishes at \(\sigma/s=0\), and the full two-real reference vanishes when \(s=0\). Hadamard division gives their product \((\sigma/s)s=\sigma\). Against the endpoint normalization \((\sigma s)^{-1}\), the result is \(C/s\). This is again bounded by (2). If a real energy is below \(\epsilon\), use the actual parameter set in which either its normalized energy or its switching ratio is one; no degenerate normalization with both zero is introduced.

The inner, comparable, and separated-hierarchy regions cover all soft \(r,r'\), after fixed overlaps of their cutoffs. They establish the uniform bound (2) for the actual completed group. The incoming-ray proof uses the reversed column identity and the actual \(-2p\cdot\ell+i0\) prescription; the same averaging and scale estimates apply.

## Schur and Hilbert–Schmidt control

Use \(d\mu_0(k)=d^3\mathbf k/(2r)\), suppressing the fixed \((2\pi)^{-3}\) normalization. The symmetric majorant \(1/|\mathbf k-\mathbf k'|\) has the exact row integral

\[
\int_{r'<R}\frac{d^3\mathbf k'}{2r'\,|\mathbf k-\mathbf k'|}
=2\pi(R-r/2),\qquad r<R.
\tag{10}
\]

This follows by the spherical shell integral \(\int d\Omega'/|\mathbf k-r'\omega'|=4\pi/\max(r,r')\). Schur's test therefore gives a uniform \(L^2(d\mu_0)\) operator bound \(C R\).

The same majorant is Hilbert–Schmidt on the product of the two soft shells. More generally, put \(L_R(d)=1+\log_+(R/d)\). For every finite integer \(n\),

\[
\sup_{r<R}\int_{r'<R}d\mu_0(k')\,
\frac{L_R(d)^n}{d}\leq C_nR,
\tag{11}
\]

and

\[
\int_{r'<R}d\mu_0(k')\,
\frac{L_R(d)^{2n}}{d^2}
\leq C_n L_R(r)^{2n+1}.
\tag{12}
\]

For (12), split \(r'<r/2\), \(r/2\leq r'\leq2r\), and \(r'>2r\). In the middle region the three-dimensional diagonal singularity \(d^{-2}\) is integrable; the last region gives the additional logarithm. Integrating \(r\,dr\) proves the Hilbert–Schmidt bound \(C_nR\).

For the active low-energy union \(E_\tau=\{\min(r,r')<\tau\}\),

\[
\boxed{
\|\mathbf1_{E_\tau}K_\epsilon\|_{\rm op}
\leq\|\mathbf1_{E_\tau}K_\epsilon\|_{\rm HS}
\leq C_n\tau\left(1+\log(R/\tau)\right)^{n+1/2}.
}
\tag{13}
\]

For the actual tree pair proved above, take \(n=0\). These estimates are uniform in \(\epsilon\), since the denominator \(d+\epsilon\) is no smaller than \(d\). The both-low block has the sharper Schur estimate \(C_n\tau L_R(\tau)^n\). For each fixed nonzero \(k,k'\) away from their diagonal, the ordinary switching limit exists after massive averaging. The Hilbert–Schmidt majorant therefore also yields convergence of the averaged kernel in that norm for every fixed massive test. The angular diagonal and the zero-energy boundary are controlled together.

## Photon form and unrestricted spectator correlation

For general external wave functions, the finite massive seminorm in (2) is bounded by a sum of products \(U(k')V(k)\), where \(U,V\) are massive derivative suprema of the outgoing and incoming packets. Schur's bound applies to these functions. Massive Sobolev embedding, with a finite increase of derivative order, controls their photon \(L^2\) norms by \(q_M(u),q_M(v)\). This proves (1). No angular embedding is used.

Spectator photons are exact identity factors. Retain their common momentum \(z\) as a parameter, apply the active two-photon bound, and use Cauchy–Schwarz in \(z\). The constant is independent of spectator energy and angular frequency, provided the hard core is genuinely independent of that spectator. Spectator-only polynomial energy weights commute with the identity. Thus no compact spectator-energy restriction is needed for this class.

For example, a wave function may contain packets

\[
\sum_n a_n\,f(P)\,\chi(r_{\rm hard}-n)
\,\psi(r_{\rm soft})\,Y_{L_n}(\omega_{\rm soft}),
\tag{14}
\]

with uniformly bounded angular functions, arbitrarily rapidly growing angular frequencies \(L_n\), and coefficients giving finite ordinary weighted photon \(L^2\) norms. The estimate depends on those norms and finite massive derivatives, not on \(L_n\). In particular it still applies when conormal angular norms diverge. If a non-spectator hard kernel instead grows with that energy, a polynomial bound on its constants would have to be proved and absorbed in the photon-energy weight; no such bound is silently assumed.

## Arbitrary decorations away from the active ray

There is an actual all-order extension of this two-real result. Attach any finite completed non-self virtual group, including allowed sector closures, to other selected rays, with no endpoint on the active mixed-pair ray. Retain the common smooth hard parametrization with the active anchor and every selected decorated-ray anchor available. This hypothesis may require more external massive variables than a particular four-electron process supplies.

The virtual forest can then be integrated first, weakly in the remaining smooth hard parameters. Its derivatives with respect to the active anchor and to the active total recoil act only on the smooth hard core, not on its virtual ray denominators. The all-order forest estimate therefore produces an effective hard column \(H_\epsilon(R)\) with uniform finite derivatives and a smooth limit on the recoil neighborhood. Each real-attachment branch uses the appropriate value \(H_\epsilon(L)\), \(H_\epsilon(\ell_i)\), or \(H_\epsilon(0)\); it is not replaced by a common constant.

The proof (5)–(9) applies unchanged to this \(\epsilon\)-dependent smooth family. Consequently (1)–(2) hold with a constant depending on the finite virtual group. Repeated edges and cycles among those other rays are allowed. These are genuine arbitrary-order non-self decorations; they do not establish the case in which virtual endpoints interleave the two real attachments on the active ray.

## Simple logarithmic serial criterion

The averaging lemma also proves a useful sufficient extension. A fixed positive reference scale is understood in the logarithms. If a completed mixed-real block has at most one surviving compatible causal pole of the form

\[
\frac{\log^n(-[2p\cdot\ell+\ell^2]-i0)}
{2p\cdot\ell+\ell^2+i0}
\]

with uniformly smooth massive coefficients, averaging gives

\[
\frac{C_n(1+|\log|\ell|_{\rm E}|)^n}{|\ell|_{\rm E}}.
\tag{15}
\]

After the normalized change of variables in the proof of (3), this follows by expanding \(\log t+\log(-z-i0)\). The remaining one-dimensional distributions \(\log^j(-z-i0)/(z+i0)\) are compatible causal derivatives of locally integrable logarithm powers and act on finite smooth seminorms. Switching convolution replaces \(|\ell|\) by \(d+\epsilon\) with the corresponding finite logarithmic factor. Equations (11)–(13) then give the same strict photon \(L^2\) conclusion.

This is a criterion for an already reduced block, not a proof that every mass-normalized serial chain has that form. Several correlated cumulative poles on the active ray require a joint estimate; merely calling each one simple does not prove (15). Nor do finite-order distribution bounds automatically control the constants in an untested massive restriction.

## Why the complete group matters

Massive averaging does not by itself remove the bare product of individual soft poles. Before the modifier cancellation, the leading two-real eikonal term is of order \((rr')^{-1}\) on suitable fixed angular patches. This rank-one radial behavior is unbounded on photon \(L^2(r\,dr\,d\omega)\): normalized smooth packets proportional to \(1/[r\sqrt{\log(R/\lambda)}]\) on \(\lambda<r<R\) give a form growing like \(\log(R/\lambda)\). Each packet can be chosen smooth and supported away from zero, hence is an admissible test vector.

Equation (8) is what removes that behavior from the actual modified group. The unbounded bare term is not a counterexample to the modified-scattering proposition. It identifies the cancellation required before the averaged cumulative pole can be estimated by Schur's test.

## Remaining scope

The new unconditional content is the actual mixed two-real group estimate, its massive-average lemma, the strict photon \(L^2\) and boundary bounds, and the disjoint-ray virtual-decoration extension under the stated regular hard parametrization. It removes the angular-frequency/spectator-energy obstruction for this class while preserving the earlier conormal result for more general groups.

Still unproved are arbitrary interlacing virtual endpoints on the active mixed ray, several simultaneous mixed real resonances, singular hard-core pushforwards, noncompact massive anchors, and a full graph-level extension from compact normalized switching support to arbitrary Schwartz switching. The logarithmic simple-pole criterion indicates a possible route through normalized serial chains, but its hypotheses must be derived for those chains before it can enlarge the asserted class.

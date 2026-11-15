# Radial form bound for mixed photon ray groups

Status: new all-order restricted result, awaiting independent review. The mixed-sign form bound of [profile-ray-conormal.md](profile-ray-conormal.md) needs no photon angular derivatives. Testing only the independent real-photon radii already removes their possible endpoint events. The resulting uniform norm uses finitely many massive derivatives and \(r\partial_r\) derivatives, with no rotations. It is finite for every prescribed \(\mathcal D_1\) packet localized to the stated compact massive support, including arbitrary correlations between soft angular frequency and hard spectator energy.

This strengthens the previous conormal result without changing its graph hypotheses. Microscopic self-ray groups, singular hard cores, noncompact selected massive anchors, hard active-photon complements, and unrestricted normalized switching tails remain outside the theorem. The earlier strict \(L^2\) and massive-averaging results are preserved; this result permits radial derivatives and applies to a larger mixed-sign graph class.

## Graph and norm

Use the regular fixed-anchor setup of [all-order-ray-forest.md](all-order-ray-forest.md): compact selected massive momenta with same-side separation, a common smooth hard momentum-delta parametrization retaining those anchors, a smooth hard spinor kernel on its recoil neighborhood, and independent injections \(q=\epsilon Q\) with compact normalized \(Q\) support. Each physical paired photon color joins distinct rays, and its completed group includes every ordered microscopic attachment and the actual mixed, Weyl, and Coulomb placements. Repeated edges, arbitrary cycles, and any finite number of colors are allowed.

Include any finite number of active real-photon half-edges, with arbitrary creation/annihilation signs and arbitrary ray assignments. In particular, absorption and emission may occur on the same ray, with virtual endpoints interlaced between them. Include the completed sector Wightman closures defined by the exact sector photon shift in [profile-ray-bound.md](profile-ray-bound.md). Their compact sector velocities need not be distinct from physical velocities.

The active soft photons have common smooth branch-consistent cutoffs below a sufficiently small radius \(R<1\). Profiles are Schwartz. Hard photons not participating in this soft group may be unrestricted identity spectators. All constants and derivative orders may depend on the fixed graph and compact hard region.

For a finite-particle wave function put \(D_j=r_j\partial_{r_j}\) and define

\[
\mathcal R_{\delta,M,L,B}(u)^2
=\sum_{|\alpha|\leq M,\,|\beta|\leq L}
\int d\mu_m(P)\,d\mu_0(k)
\left|
\prod_j(1+r_j^{-\delta})(1+r_j)^B
\partial_P^\alpha D^\beta u(P;r,\omega)
\right|^2,
\quad 0\leq\delta<1.
\tag{1}
\]

The massive integration is over the fixed compact support. Finite spin, species, and Fock-component sums are understood. The radial derivatives may be taken globally: unlike angular derivatives, they are among the uniformly Schwartz variables required in the definition of \(\mathcal D_1\). A stronger norm using a massive-momentum supremum of the photon norms also works.

For every admitted completed group \(G\), there are finite \(M,L,B\) and a constant independent of \(\epsilon\) such that

\[
\boxed{
|\mathcal B_{G,\epsilon}(u,v)|
\leq C_G\mathcal R_{\delta,M,L,B}(u)
\mathcal R_{\delta,M,L,B}(v).
}
\tag{2}
\]

No photon angular derivative occurs. At every fixed perturbative order, a finite sum of admitted groups has a common bound after increasing the finite indices and constant.

## Radial stationarity suffices

Write an active real momentum as \(K_j=\sigma_jr_jn_j\), with \(n_j=(1,\omega_j)\), \(\sigma_j=\pm1\). Hold all directions \(\omega_j\) fixed. Construct and test the normalized distribution in internal virtual momenta, independent switching variables, and the real radial variables only.

At a linearized zero-switching face, the cumulative ray denominators produce the usual events

\[
x_{a,i}=\tau_{a,i}v_a,
\qquad
\tau_{a,i}=\sum_{l\geq i}\beta_{a,l}\geq0,
\qquad v_a=s_ap_a.
\]

A real half-edge occurs once, on its assigned ray, and enters every later prefix on that ray. The component of a hypothetical wavefront cancellation in its independent radial variable is therefore

\[
0=2\sigma_j n_j\cdot x_{a,i}
=2\sigma_j\tau_{a,i}s_a\,p_a\cdot n_j.
\tag{3}
\]

On the compact timelike set,

\[
p_a\cdot n_j\geq p_a^0-|\mathbf p_a|\geq c>0
\]

uniformly over the full sphere. Equation (3) forces \(\tau_{a,i}=0\), independently of the sign of the real photon and the orientation of the ray. An asymptotic real endpoint has the same argument with its individual denominator. There is no angular stationarity equation in this proof.

Consequently every nonzero event is incident only on microscopic virtual Feynman edges. Wightman edges with an asymptotic endpoint and physical Coulomb edges have the zero-event property established in the many-ray lemma. The earliest-future/latest-past energy-balance contradiction excludes the remaining events. This proves the required no-cancellation condition using virtual, switching, and radial covectors alone.

The assumption that the selected ray anchors remain available in the hard-delta parametrization is essential. It prevents differentiation of the real radius from moving every other ray anchor through its denominator. Dependence of the smooth hard factor and of the test packets on that radius remains in the test function and will be controlled by radial and massive derivatives.

At a nested scale face, retain the highest class in each prefix, aggregate repeated prefixes, and omit the later prefixes by zero coefficients. In a class containing a real half-edge, its radial equation is again (3), with positive within-class scale factors. Classes without real endpoints are the original virtual problem. At a positive lowest switching ratio, independent endpoint \(Q\) variables remove the associated massive covectors. This also controls real energies smaller than \(\epsilon\), as detailed below. The same argument applies to the allowed sector Wightman closures, including coincident sector velocities.

The normalized angular variables range over a compact product of spheres. The contradiction is uniform there because of the timelike gap. Compactness therefore gives a distribution seminorm bound in the integrated virtual/switching variables and the tested radii, with a constant uniform in all angles. Finite scale and massive parameter derivatives satisfy the same type of bound. Angular derivatives of the photon test functions are not introduced by this compactness argument. Small exact recoil preserves the normalized separation as in the original many-ray theorem.

## Keep inner real photons on annuli

Use the real annular decomposition from [profile-ray-conormal.md](profile-ray-conormal.md):

\[
\rho_j=R2^{-m_j},\qquad r_j=\rho_jt_j,
\qquad t_j\in[1/2,2],
\qquad \sigma_j^{\rm sc}=\max(\rho_j,\epsilon).
\tag{4}
\]

The superscript distinguishes this positive scale from the creation/annihilation sign in (3). Decompose real energies all the way below \(\epsilon\); do not replace that region by a ball on which raw \(\partial_t\) could become uncontrolled at \(t=0\).

For a sub-\(\epsilon\) real annulus, \(u_j=\rho_j/\epsilon\in[0,1]\) multiplies its normalized radial contribution, while the independent endpoint injection has coefficient one. At \(u_j=0\), the switching block supplies the missing separation. The real test still lives on the nonzero unit annulus. Virtual inner photons retain their fixed-distribution treatment through the origin. Hence all these annuli obey the same uniform radial-test estimate.

## Forest power before radial Sobolev conversion

The actual soft-subset identity is unchanged from the preceding proofs. Ordered Dirac soft prefixes reduce to scalar endpoints with compatible prescriptions. Every active real half-edge has opposite microscopic and modifier leading coefficients, so its leading reference is zero for either sign. Sector closures have zero reference by the exact photon shift. Physical paired colors retain their unintegrated Gaussian phase references. The Möbius subtraction consequently vanishes on every nonempty soft-subset face.

Apply Hadamard division to this normalized kernel distribution before inserting its test function. The remainder gains the smallest effective scale. The paired-color measures and propagators cancel their two endpoint scale costs. A real endpoint leaves the factor \(\rho_j^2/\sigma_j^{\rm sc}\), with the actual real measure \(r_jdr_j\) included. Integrating the virtual scales first in the weak radial-distribution sense gives the cell estimate

\[
C_Ga\Lambda(a)^N
\prod_{j=1}^h\frac{\rho_j^2}{\sigma_j^{\rm sc}}
\;\mathcal P_s(\text{massive and normalized-radial test}),
\tag{5}
\]

where

\[
a=\min_j\sigma_j^{\rm sc},\qquad
\Lambda(a)=1+\log(R/a).
\]

Here \(h\) is the number of active real half-edges and \(N\) the finite number of integrated physical or sector colors. Formula (5) uses the same internal estimate \(\int\min(a,\rho_1,\ldots,\rho_N)\prod d\nu_\epsilon\leq C_Na\Lambda(a)^N\). Reconstruction integrates the independent phase references only afterward; their bounded massive derivatives do not change the powers. For \(h=0\), use the all-virtual forest bound directly.

The new seminorm \(\mathcal P_s\) differentiates normalized radii and massive test variables, not angles. It is valid for the full mixed-sign resonance, without asserting a pointwise photon kernel there.

## Sobolev at fixed angle

Fix all outgoing and incoming active directions. On a compact massive chart of dimension \(d\) and \(h\) radial annuli, apply Sobolev embedding only in \((P,t_1,\ldots,t_h)\). A finite derivative order larger than the desired supremum order plus \((d+h)/2\) suffices. On the unit annulus, \(\partial_{t_j}\) and its finite products are smooth combinations of \(t_j\partial_{t_j}\), with bounded coefficients; the latter is \(r_j\partial_{r_j}\).

The conditional shell measure is \(r_jdr_j=\rho_j^2t_jdt_j\). Thus conversion of normalized radial \(L^2\) to physical radial \(L^2\) costs exactly \(\rho_j^{-1}\) per photon. The inverse infrared weight in (1) supplies \(\rho_j^\delta\) on a soft cell. No additional inverse scale is introduced by the finite radial derivatives.

Let \(U_{\mathbf m_o}(\omega_o)\), \(V_{\mathbf m_i}(\omega_i)\) be the resulting local massive-and-radial weighted Sobolev norms of the two test vectors, with the directions held fixed. Equation (5) becomes

\[
|\mathcal B_{G,\epsilon,\mathbf m}
(u,v;\omega_o,\omega_i)|
\leq C_Gc_{\mathbf m,\delta}
U_{\mathbf m_o}(\omega_o)V_{\mathbf m_i}(\omega_i),
\tag{6}
\]

\[
c_{\mathbf m,\delta}
=a\Lambda(a)^N\prod_{j=1}^h
\frac{\rho_j^{1+\delta}}{\sigma_j^{\rm sc}}.
\]

The constant is uniform over all directions. Integrate them only now. Cauchy–Schwarz on the finite-volume products of spheres gives

\[
|\mathcal B_{G,\epsilon,\mathbf m}(u,v)|
\leq C_G(4\pi)^{h/2}c_{\mathbf m,\delta}
\|U_{\mathbf m_o}\|_{L^2(d\omega_o)}
\|V_{\mathbf m_i}\|_{L^2(d\omega_i)}.
\tag{7}
\]

This step has no angular Sobolev cost. A direction can be highly oscillatory or correlated with a large spectator energy without changing the estimate.

## Uniform sum and boundary tail

The coefficients in (7) are the same as in the conormal proof. In particular, including every sub-\(\epsilon\) annulus,

\[
\sum_{\mathbf m}c_{\mathbf m,\delta}^2
\leq C_{N,h}R^{2+2h\delta},
\tag{8}
\]

and

\[
\sum_{\min_j\rho_j\lesssim\tau}c_{\mathbf m,\delta}^2
\leq C R^{2h\delta}\tau^2
\left(1+\log(R/\tau)\right)^{2N+h-1}.
\tag{9}
\]

For clarity, the outer tuples with smallest scale \(R2^{-n}\) have multiplicity \((n+1)^h-n^h\), so their squared sum is bounded by \(R^2\sum_n4^{-n}(1+n)^{2N+h-1}\). Every inner real slot supplies the geometric factor \((\rho_j/\epsilon)^2\). If \(\lambda=\log_2(R/\epsilon)\), its summed mass is \(\sum_{m>\lfloor\lambda\rfloor}4^{\lambda-m}\in[1/3,4/3)\). The remaining inner contribution is \(O(\epsilon^2(1+|\log\epsilon|)^{2N+h-1})\). This proves (8). Restricting one real scale below \(\tau\) gives (9), also when \(\epsilon>\tau\), because \(\epsilon^2\sum_{\rho<\tau}(\rho/\epsilon)^2=O(\tau^2)\).

Sum (7) by Cauchy–Schwarz over the outgoing and incoming cell indices. The cell-norm square sums are bounded by (1), using finite overlap of the radial partition and the uniform bounds on its \(r\partial_r\) derivatives. This proves (2). Equation (9) gives a vanishing form bound for the union where at least one active real photon energy tends to zero. The bound allows mixed absorption/emission and all their relative hierarchies.

Spectator photons are identities. Keep their full common momenta, including angles, as parameters throughout (6)–(7), and then apply Cauchy–Schwarz in those variables. They are not counted as active half-edges. The weight in (1) is bounded below, so unrestricted spectator energies introduce no loss. This assumes they are genuine spectators of the selected graph; a noncompact hard active-photon kernel would require a separate uniform bound.

## Compatibility with the prescribed domain

Every finite power of \(D_j=r_j\partial_{r_j}\) is a finite linear combination of \(r_j^q\partial_{r_j}^q\). The definition of \(\mathcal D_1\) supplies Schwartz bounds in all radial and massive variables uniformly over all angles. Consequently every integrand in (1), away from the zero-energy factors, is rapidly decreasing in the complete set of radial variables. Near zero, each photon requires only

\[
\int_0^1r^{1-2\delta}dr<\infty.
\]

The angular spaces have finite volume. Thus (1) is finite for every finite-particle \(\mathcal D_1\) wave function with the fixed compact massive support. There is no extra angular-derivative or joint spectator-tail assumption.

For example, take a soft angular cutoff \(b(\theta)\) supported away from the poles, disjoint smooth spectator-energy bumps \(\chi(E-j)\), and

\[
u=f(P)h(r_{\rm soft})
\sum_{j\geq1}e^{-j^2}\chi(E_{\rm spectator}-j)
b(\theta_{\rm soft})e^{i\ell_j\phi_{\rm soft}},
\qquad \ell_j=\lceil e^{j^3}\rceil.
\tag{10}
\]

This is locally a finite smooth sum. Every massive/radial Schwartz seminorm is bounded uniformly in the angles; energy derivatives hit the fixed bump shapes and do not differentiate \(\ell_j\). Every norm (1) is finite. Even one soft angular derivative can instead have infinite \(L^2\) norm. Equation (2) applies directly to this example, so the domain obstruction of the angular-conormal estimate has been removed for the admitted graph class.

## Limit and profile continuity

The local fixed-vector limit follows as in the all-order forest proof, now on the radial norm domain. With active real energies bounded away from zero, the normalized distribution family has its ordinary switching limit after the internal forest controls the virtual soft union. Equation (9) removes the remaining real-energy cutoff uniformly. Angular integration uses (7); no angular derivatives of the wave function are needed. General prescribed photon tails can also be reached by radial-energy cutoffs converging in (1), using the uniform form bound. Each switching test contributes its integral, so the local limit is switching independent within the stated switching class.

For relative profile modes, the radial-only specialization of equation (9a) in [profile-boundary.md](profile-boundary.md), together with its rapid high-energy estimate, gives

\[
\|(1+r^{-\delta})(1+r)^B
\partial_p^\alpha D^\beta(j_\epsilon-j_0)\|_{L^2(d\mu_0)}
\leq C\epsilon^{1-\delta},
\qquad 0<\delta<1.
\tag{11}
\]

Creation is controlled by tensor products and the radial product rule. Annihilation uses Cauchy–Schwarz with the reciprocal weight; radial derivatives in surviving slots commute with that contraction. Massive derivatives distribute over the modes and the packet. The established compact derivative limits of the massive phase coefficients complete the finite-order relative-intertwiner estimate. Thus the moving vectors converge in (1) for every compact-massive prescribed photon packet, including (10).

Using (2),

\[
\begin{aligned}
|\mathcal B_{G,\epsilon}(u_\epsilon,v_\epsilon)
-\mathcal B_{G,\epsilon}(u,v)|
\leq C_G\bigl[
\mathcal R(u_\epsilon-u)\mathcal R(v_\epsilon)
+\mathcal R(u)\mathcal R(v_\epsilon-v)\bigr]
\longrightarrow0.
\end{aligned}
\tag{12}
\]

This proves the analytic passage through consistently completed colored profile identities built from the admitted non-self regular groups, without an angular regularity assumption beyond the original domain. It does not infer covariance from scalar fixed-vector convergence alone. A nonzero real-photon boundary trace would violate the same radial form bound on shrinking smooth radial packets, so that contact mechanism is excluded as well.

## Remaining scope

The angular-frequency/joint spectator-energy gap of the previous conormal norm is gone for this graph class. The remaining limitations are structural: microscopic self-ray and renormalization-overlap groups, singular hard kernels or hard momentum-delta parametrizations that move the selected anchors through their poles, noncompact massive tails, hard active-photon complements, and quantitative all-order control of arbitrary normalized switching tails. The full modified QED coefficient must still be assembled from controlled classes before these local all-order form bounds prove the global proposition.

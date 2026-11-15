# Mixed real photons in the regular-ray form bound

Status: new all-order restricted result, awaiting independent review. The energy-sign restriction in [profile-ray-bound.md](profile-ray-bound.md) can be removed if the photon norm is allowed finitely many derivatives tangent to the zero-energy boundary. The resulting bound covers arbitrary absorption and emission assignments on an arbitrary finite non-self regular-hard-core attachment group. It has enough continuity to pass relative-profile moving vectors through the corresponding forms. Raw radial derivatives and zero-energy traces are not required.

The strict photon \(L^2\) result in the preceding note remains useful and unchanged. This extension uses a weaker continuity topology for the form: finite conormal Sobolev regularity is allowed in addition to the inverse infrared weight. The [profile boundary calculation](profile-boundary.md), equation (9a), proves that relative modes converge in precisely this enlarged topology.

## Scope and form norm

Keep the regular-hard-core assumptions of [all-order-ray-forest.md](all-order-ray-forest.md): compact selected massive momenta, same-side velocity separation, a common regular momentum-delta pushforward retaining the selected ray anchors, a smooth hard spinor kernel on its recoil neighborhood, and independent endpoint injections \(q=\epsilon Q\) with compact normalized \(Q\) support. Include all ordered microscopic attachments and the actual mixed, Weyl, and Coulomb branch placements of each physical color. Every physical paired color joins distinct massive rays. Repeated edges, cycles, and any finite number of colors are allowed.

Add any finite number \(h\) of uncontracted real-photon half-edges, with arbitrary creation or annihilation signs and arbitrary assignments to the selected rays. Each includes its microscopic and matching linear-modifier placement. In particular, absorption and emission on the same ray or the same connected component are now allowed. Optional sector Wightman closures are included as in the exact photon-shift construction of the preceding note. Coincident sector and physical velocities are allowed there. Microscopic self-ray colors remain excluded.

All active soft colors use common smooth cutoffs of sufficiently small radius \(R\), the same in all their branches. Profiles are Schwartz. The constants and the soft radius may depend on the fixed graph and perturbative order. There is no order-uniform claim and no extension here to arbitrary normalized switching tails.

Choose a smooth radial cutoff equal to one on \([0,2R]\) and zero beyond a slightly larger fixed interval. On each photon slot define the localized tangent vector fields

\[
Z_0=\chi_{\rm soft}(r)r\partial_r,
\qquad Z_a=\chi_{\rm soft}(r)\Omega_a,
\tag{1}
\]

where the rotation fields \(\Omega_a\) span the tangent space of \(S^2\). For \(0\leq\delta<1\), let

\[
Y_{\delta,M,L,P}(u)^2
=\sum_{|\alpha|\leq M,\,|\beta|\leq L}
\int d\mu_m(P)\,d\mu_0(k)
\left|\prod_j r_j^{-\delta}(1+r_j)^P
\partial_P^\alpha Z^\beta u(P;k)\right|^2.
\tag{2}
\]

The massive integration is over the fixed compact packet support and denotes the appropriate finite product of shell measures. The sum includes a finite set of words in the photon vector fields, over all relevant slots, and finite spin/species sums. Replacing the massive integral by the stronger supremum-over-massive-momentum norm of [profile-boundary.md](profile-boundary.md) is also permitted. A finite increase of \(M\) handles the usual massive Sobolev embedding. Choose \(P\geq1\) if unrestricted spectator photon energies are retained.

The assertion is that each admitted completed group \(G\) has finite \(M,L,P\) and a constant independent of \(\epsilon\) such that

\[
\boxed{
|\mathcal B_{G,\epsilon}(u,v)|
\leq C_GY_{\delta,M,L,P}(u)Y_{\delta,M,L,P}(v).
}
\tag{3}
\]

This is a statement on the displayed norm domain. Smooth compact massive and photon packets belong to it. Their finite relative-intertwiner images also belong to it by the mode estimates and product/contraction bounds. For general \(\mathcal D_1\) data with unrestricted joint hard-photon tails, finiteness of (2) is not asserted automatically: the definition of \(\mathcal D_1\) does not impose global Schwartz estimates on angular derivatives. Hard and spectator photon data may instead be fixed smooth compact packets. The soft angular localization in (1) avoids adding a global angular-derivative requirement, but does not itself prove a joint tail estimate in other unbounded variables.

## Tested real-half-edge distribution family

The mixed-sign obstruction to a pointwise real-momentum bound is bypassed by testing the real shell variables. At a nonzero real photon momentum, the wavefront relation in its momentum block is

\[
x_{a,i}=\alpha_jK_j,
\qquad K_j=\sigma_jk_j,
\tag{4}
\]

up to orientation, where \(x_{a,i}=\tau_{a,i}v_a\), \(\tau_{a,i}\geq0\), is its endpoint event and \(\alpha_j\) may have either sign. Equivalently, stationarity in three shell coordinates says that the event covector is normal to the null shell. A timelike event proportional to a nonzero null vector must be zero. Thus every event incident on a tested real half-edge is zero, independently of the sign \(\sigma_j\).

The argument applies separately to every real half-edge. Any remaining nonzero event is incident only on the microscopic virtual Feynman edges already handled by the earliest-future/latest-past argument. Actual Wightman and Coulomb branches have the same zero-event property as in the existing many-ray lemma. The conclusion therefore holds with arbitrary real absorption/emission assignments. It is a bound for a distribution tested in real photon variables, not a pointwise kernel estimate on a mixed-sign resonance surface.

At a nested scale boundary, retain only the highest surviving scale class in each prefix, aggregate repeated prefixes, and omit later prefixes by zero coefficients. In a class containing a real half-edge, (4) removes its event. The residual virtual graph is the original class-only no-pinch problem. Classes with no real endpoint are directly that problem. Independent endpoint injection blocks handle classes at the switching scale. Uniform compactness and small exact recoil then give the same finite distribution-seminorm bounds and finite parameter-derivative bounds as in [brst-ray-power.md](brst-ray-power.md), now with all the real half-edges present.

## Annulus below the switching scale

A raw derivative in a normalized inner ball \(k=\epsilon K\) cannot be estimated by \(r\partial_r\) uniformly down to \(K=0\). The proof does not make that replacement. Instead, decompose every real photon into dyadic annuli all the way to zero, even below \(\epsilon\):

\[
\rho_j=R2^{-m_j},\quad m_j\in\mathbb N_0,
\qquad k_j=\rho_j K_j,
\tag{5}
\]

where each \(K_j\) lies on a fixed positive massless annulus. Use a smooth finite-overlap partition. Put

\[
\sigma_j=\max(\rho_j,\epsilon).
\tag{6}
\]

The denominator scale of an endpoint is controlled by \(\sigma_j\), whereas the real shell measure scales with the actual \(\rho_j\). For \(\rho_j<\epsilon\), the extra parameter \(u_j=\rho_j/\epsilon\) lies in \([0,1]\). Its contribution to a lowest normalized massive denominator is \(u_jK_j\), while its independent switching variable has coefficient one. The independent-injection argument controls the massive factors uniformly at \(u_j=0\). The real shell factor remains on a fixed nonzero annulus throughout. Virtual photons below \(\epsilon\) are still treated by the fixed-distribution inner-ball construction of the original forest theorem.

This gives a uniform normalized family for infinitely many sub-\(\epsilon\) real annuli. No extra forest zero at \(u_j=0\) is claimed or needed. The summable factor \(\rho_j/\epsilon\) will come from the measure and the test norm.

## Dressed projection and forest gain

The ordered Dirac soft-prefix identity is independent of the real photon signs. At a real half-edge, the microscopic and modifier leading eikonal factors have opposite coefficients and the identical boundary prescription. Their normalized leading projection is zero, including finite switching ratios and pole delta terms. The exact profile differs from its value one only at positive soft order. This is the real-half-edge cancellation established in the preceding note; testing the shell variables rather than holding them fixed changes the analytic topology, not that algebraic identity.

A physical paired color has its unintegrated Gaussian reference \(\mathfrak B_e\). A real half-edge or sector Wightman closure has zero leading reference. With \(E_v\) the physical paired colors and \(E_s\) the sector closures, define

\[
\mathfrak F_{E,J}
=\sum_{A\subseteq E_v}(-1)^{|A|}
\mathfrak B_A\mathfrak M_{E\setminus A,J}.
\tag{7}
\]

At a soft face containing a real half-edge or sector closure, the projection vanishes by the zero-reference factor. At a face containing only physical paired colors, the binomial cancellation applies. Hence the normalized remainder vanishes on every nonempty soft-subset face. The exact reconstruction is the same Möbius identity as before. Integrated reference factors are used only after this unintegrated subtraction, and have their already established bounded smooth limits.

In an ordering of the effective scales of all internal colors and real half-edges, Hadamard division supplies the smallest effective scale as a factor. The distribution-family estimate just proved controls its quotient in finitely many normalized test derivatives. Prefix endpoint counting gives one inverse scale per real endpoint and two per paired color; any mismatch between a prefix scale and its assigned endpoint scale is a nonnegative ratio power. Thus, before converting the real test seminorm, a cell has bound

\[
C\min(\{\rho_e\}_{\rm internal},\{\sigma_j\}_{\rm real})
\prod_{j=1}^h\frac{\rho_j^2}{\sigma_j}
\prod_{e=1}^N\frac{d\rho_e}{\rho_e}
\;\mathcal P_M(\text{normalized real and massive test}).
\tag{8}
\]

Internal inner cells again carry a bounded atom at scale \(\epsilon\). Their measure/propagator powers have already been included in (8). The real measure contributes \(\rho_j^2\), not \(\sigma_j^2\).

All scale divisions in (7)–(8) are performed on the kernel as a distribution acting on fixed normalized test functions. Only afterward is the actual rescaled wave function inserted into its finite seminorm. Differentiating the physical photon wave function in the Hadamard scale parameter would be an unnecessary and inappropriate replacement for this distribution-valued argument.

## Conormal Sobolev conversion

On the fixed annulus, ordinary normalized shell-coordinate derivatives are smooth combinations of \(t\partial_t\) and angular rotations, with uniformly bounded coefficients. Under \(r=\rho t\), these become exactly \(r\partial_r\) and rotations on the physical test. Thus the finite normalized derivatives in \(\mathcal P_M\) are controlled by finitely many fields (1), together with massive derivatives arising from the regular recoil chart.

Apply Sobolev embedding on the product of the compact massive chart and the fixed real annuli. Its derivative order is finite and graph dependent. Since

\[
d\mu_0(\rho K)=\rho^2d\mu_0(K),
\]

converting an unweighted normalized \(L^2\) norm costs precisely \(\rho^{-1}\) per real photon. With the inverse weight in (2), a cell test gains the corresponding factor \(\rho^\delta\). Derivatives of the dyadic cutoff are uniformly bounded in the fields (1). For a multi-index of real annuli \(\mathbf m\), the result is a bound by the outgoing and incoming local conormal Sobolev norms times

\[
\prod_{j=1}^h\rho_j^{\delta-1}.
\tag{9}
\]

There is no \(\rho^{-L}\) cost for the \(L\) conormal derivatives: their normalization is exactly what prevents it. The only inverse power in (9) is the shell \(L^2\) normalization.

These Sobolev norms may be taken with massive variables integrated. They control the massive supremum seminorm required in (8) after increasing the derivative order. Summing their squares over dyadic cells is bounded by (2) by finite overlap. If the stronger massive-supremum version of (2) is used, first integrate over the fixed compact massive set to obtain the same conclusion; no exchange of a dyadic sum with a massive supremum is assumed.

## Integrate virtual scales

Let \(a=\min_j\sigma_j\) and \(L(a)=1+\log(R/a)\). The internal-scale integral in (8) is bounded by

\[
\int\min(a,\rho_1,\ldots,\rho_N)
\prod_e d\nu_\epsilon(\rho_e)
\leq C_NaL(a)^N,
\tag{10}
\]

as in the preceding note. Here \(N\) counts physical internal colors and sector closures, and \(d\nu_\epsilon\) is logarithmic measure above \(\epsilon\) plus its inner atom. This integration is in the weak distribution sense on the real annuli; it does not assert a pointwise mixed-sign photon kernel.

Combining (8)–(10), the complete reconstructed group cell obeys

\[
\boxed{
|\mathcal B_{G,\epsilon,\mathbf m}(u,v)|
\leq C_Gc_{\mathbf m,\delta}\,
U_{\mathbf m_o}(u)V_{\mathbf m_i}(v),
\qquad
c_{\mathbf m,\delta}
=aL(a)^N\prod_{j=1}^h
\left(\frac{\rho_j}{\sigma_j}\rho_j^\delta\right).
}
\tag{11}
\]

The symbols \(U,V\) denote the local weighted conormal Sobolev norms on outgoing and incoming active photon cells, with enough massive derivatives included. The reconstruction reference factors have bounded massive derivatives and do not change this power count. When \(h=0\), use the existing all-virtual forest estimate directly.

The factor for an outer real annulus is one before its infrared weight. For an annulus below switching it is \(\rho_j/\epsilon\). This factor is why infinitely many sub-\(\epsilon\) photon annuli are harmless even though no raw derivative bound at the inner cone tip was used.

## Sum every real hierarchy

The scalar cell coefficients in (11) are uniformly square summable. An explicit unweighted calculation makes the inner region transparent. Put

\[
\lambda=\log_2(R/\epsilon),\qquad
J_\epsilon=\lfloor\lambda\rfloor,
\qquad
b_\lambda=\sum_{m>J_\epsilon}4^{\lambda-m}
=\frac13\,4^{\lambda-J_\epsilon}\in[1/3,4/3).
\]

For the ideal dyadic representatives in (5),

\[
\begin{aligned}
\sum_{\mathbf m}c_{\mathbf m,0}^2
={}&R^2\sum_{n=0}^{J_\epsilon}
4^{-n}(1+n\log2)^{2N}
\bigl[(n+1)^h-n^h\bigr]\\
&+\epsilon^2(1+\lambda\log2)^{2N}
\bigl[(J_\epsilon+1+b_\lambda)^h
-(J_\epsilon+1)^h\bigr]
\leq C_{N,h}R^2.
\end{aligned}
\tag{12}
\]

The first sum groups outer tuples by their smallest photon scale. The second contains every tuple with at least one sub-\(\epsilon\) real annulus; its geometric sum is \(b_\lambda\). Smooth annular overlap changes only constants. For \(\delta\geq0\),

\[
\sum_{\mathbf m}c_{\mathbf m,\delta}^2
\leq C_{N,h}R^{2+2h\delta}.
\tag{13}
\]

There is a uniform real-boundary tail as well. For \(0<\tau<R\),

\[
\boxed{
\sum_{\min_j\rho_j\lesssim\tau}c_{\mathbf m,\delta}^2
\leq C R^{2h\delta}\tau^2
\left(1+\log(R/\tau)\right)^{2N+h-1}.
}
\tag{14}
\]

If \(\epsilon\leq\tau\), truncate the first sum in (12) and bound its inner term in the same way. If \(\epsilon>\tau\), use a union bound over the small real slots. For \(T=\lceil\log_2(R/\tau)\rceil\), the relevant geometric factor satisfies

\[
\epsilon^2\sum_{m\geq T}4^{\lambda-m}
=\frac43R^24^{-T}\leq C\tau^2.
\]

The remaining slots give only the logarithmic multiplicity in (14). Thus the estimate is uniform on both sides of \(\epsilon=\tau\). For \(\delta>0\), summing the extra geometric weights sharpens the right side to \(C_{\delta,N,h}R^{2\delta(h-1)}\tau^{2+2\delta}L(\tau)^{2N}\), but the displayed form is sufficient.

Finally sum (11) by Cauchy–Schwarz over all outgoing and incoming real-cell indices:

\[
\begin{aligned}
\sum_{\mathbf m_o,\mathbf m_i}
c_{\mathbf m,\delta}U_{\mathbf m_o}V_{\mathbf m_i}
&\leq\left(\sum_{\mathbf m}c_{\mathbf m,\delta}^2\right)^{1/2}
\left(\sum_{\mathbf m_o}U_{\mathbf m_o}^2\right)^{1/2}
\left(\sum_{\mathbf m_i}V_{\mathbf m_i}^2\right)^{1/2}.
\end{aligned}
\tag{15}
\]

Finite-overlap bounds for the local norms now prove (3). Equation (14) gives a vanishing operator-form bound for the union in which at least one active photon energy tends to zero. This proves absence of an active zero-energy contact in the admitted group, even at a mixed absorption/emission resonance.

Spectator photons are handled as identity kernels: keep their common momenta as parameters in (15), then use Cauchy–Schwarz in them. They are not inserted as active half-edges into (12). Finite spin sums, photon permutations, and finite particle sectors change only constants and derivative orders.

## Fixed-vector limit and profile passage

The same estimates also extend the local fixed-vector limit to these mixed-sign real-photon sectors. With all active real energies bounded away from zero, the internal forest controls its virtual soft union uniformly. On the remaining compact normalized variables, the full tested distribution family has the ordinary switching limit. Each switching factor contributes its normalized integral. Equation (14) then removes the real-energy cutoff uniformly. Thus the group has a switching-independent local form limit on the stated norm domain.

For the moving relative-profile vectors, the new equation (9a) of [profile-boundary.md](profile-boundary.md) gives, for every required finite word in (1),

\[
\|r^{-\delta}\partial_p^\alpha Z^\beta
(j_\epsilon-j_0)\|_{L^2(d\mu_0)}
\leq C\epsilon^{1-\delta},
\qquad 0<\delta<1.
\tag{16}
\]

Creators are controlled by tensor-product estimates and the product rule. Annihilators use Cauchy–Schwarz with the reciprocal weight; tangent derivatives in surviving slots commute with the contracted integral. Massive derivatives distribute over the relative mode and the state. Smooth massive phase coefficients have their compact finite-derivative limits. Therefore every fixed relative-intertwiner coefficient maps the indicated finite-particle norm domain continuously, and its cutoff counterpart converges there.

Apply (3) to the difference of the moving and limiting vectors:

\[
\begin{aligned}
|\mathcal B_{G,\epsilon}(u_\epsilon,v_\epsilon)
-\mathcal B_{G,\epsilon}(u,v)|
\leq C_G\bigl[
Y(u_\epsilon-u)Y(v_\epsilon)
+Y(u)Y(v_\epsilon-v)\bigr]\longrightarrow0.
\end{aligned}
\tag{17}
\]

This supplies the required analytic passage for the real-photon terms of a consistently completed colored profile identity within this class. Both absorption and emission are allowed; the coherent-sign limitation of the strict \(L^2\) theorem is gone. No inference from pointwise fixed-vector convergence alone has been made.

The bound also distinguishes tangent derivatives from a zero-energy trace. A smooth radial cutoff of radius \(\tau\) with fixed nonzero angular boundary value has uniformly bounded rescaled tangent derivatives and norm \(O(\tau^{1-\delta})\). A nonzero trace functional would violate (3) on that family. Raw \(\partial_r\) derivatives would instead resolve the shrinking layer and are deliberately absent.

## Remaining QED scope

This result is an all-order finite-conormal-Sobolev estimate for completed non-self external-ray groups on a smooth hard core, including arbitrary real-photon signs and the specified sector closures. It removes the profile boundary-layer continuity obstacle for those groups. It is not an estimate for every coefficient of the full modified QED series.

The unresolved extensions include microscopic self-ray renormalization and overlaps, singular hard kernels and nonregular on-shell pushforwards, unrestricted massive and joint photon tails, and quantitative all-order control of arbitrary normalized switching tails. Hard photon complements outside the local soft cutoffs require their own regular-kernel estimates. The full expansion must still be assembled into controlled classes before this group bound can establish the proposition's global profile-covariance clause or its all-order scheme assertion.

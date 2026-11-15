# Second-order weighted form estimate and fourth-order sandwich

Status: derived compact spectral result, 2026-11-15; not independently reviewed. This note closes the two-sided moving-vector term \(L_\epsilon^1 A_\epsilon^2 R_\epsilon^1\) in the fourth-order profile expansion. It does not prove the existence of fourth-order scattering forms or full fourth-order profile covariance. The one-sided terms involving \(A_\epsilon^3\) remain.

## Setup

Use the notation of [the profile and sector note](profile-sector.md):

\[
A_\epsilon=S^T_{\rm mod}(\eta,g_\epsilon),\qquad
S^T_{\rm mod}(\eta',g_\epsilon)=L_\epsilon A_\epsilon R_\epsilon.
\]

Choose a scheme satisfying the source's three second-order normalization conditions. Assume \(\widetilde g,\widetilde\eta,\widetilde\eta'\) have compact support. Fix finitely many particle-content components and compact supports for their massive and photon momenta. The massive supports on each side are separated from all same-side coincidence sets. The sector input is any of the compact finite signed measures allowed by the proposition. Constants below may depend on these choices. They are uniform for sufficiently small \(\epsilon>0\).

For \(0<\delta<1\), define

\[
P_{\delta,M}(h)=
\max_{|\alpha|\leq M}\sup_{p,k}
\left(\prod_{j\text{ massless}}r_j^\delta\right)
|\partial_{\vec p}^\alpha h(p,k)|,
\qquad r_j=|\vec k_j|.
\]

Take a finite sum of these seminorms for a finite Fock vector. There are no photon-energy or photon-angle derivatives in this seminorm. Ghost momenta, when present, are spectators and receive the same weight. On a compact support, \(P_{\delta,0}\) controls the positive Fock norm because \(\int_0^K r^{1-2\delta}dr<\infty\).

The claim is that for every \(\delta\in(1/2,1)\) there are a finite \(M\) and a constant \(C\) such that

\[
\boxed{
\bigl|(\Phi\mid A_\epsilon^2\Psi)\bigr|
\leq C P_{\delta,M}(\Phi)P_{\delta,M}(\Psi).
}
\tag{1}
\]

This is a local bilinear estimate. It asserts no global bound for \(A_\epsilon^2\) as an operator between the corresponding weighted spaces.

## Reduction to connected kernel

The [local source](../input/arxiv-1906.00940v3/source/ir_problem.tex), label `eq:second_order_general`, reduces the second-order coefficient to the connected kernels by discarding terms containing one microscopic-minus-asymptotic first-order vertex. Its preceding lemma `lem:first_order_bounds` states, in the present compact setting,

\[
P_{\delta,M}(D_\epsilon\chi)
\leq C\epsilon^\delta P_{\delta,M+1}(\chi),\qquad
P_{\delta,M}(H_\epsilon\chi)
\leq C\epsilon^{\delta-1}P_{\delta,M}(\chi),
\]

where \(D_\epsilon=\mathcal L(g_\epsilon)-\mathcal L_{\rm as}(\eta,g_\epsilon)\), and \(H_\epsilon\) can be the microscopic, either asymptotic, or sector first-order vertex. Every discarded product therefore has a bilinear bound of order \(\epsilon^{2\delta-1}\), or better. The compact supports of intermediate vectors can be chosen uniformly: the switching momentum transfers are \(O(\epsilon)\), microscopic vertices satisfy approximate total energy conservation, and asymptotic photons have compact momentum support. Fock norm embedding then converts the displayed seminorm bounds to bilinear bounds.

Because \(\delta>1/2\), the remainder tends to zero uniformly on sets bounded in the indicated seminorms. In particular, this reduction is valid for the moving relative-dressing vectors, not only for fixed vectors.

The reduced coefficient contains the vacuum scalar, vacuum polarization, electron self-energy, the two-fermion/two-photon tree kernel, and the four-fermion photon-exchange kernel with its compensating asymptotic density terms. Spin and polarization factors are smooth and bounded on the fixed compact supports.

## Compton kernel

Let \(p,k\) and \(p',k'\) denote the incoming and outgoing electron–photon momenta, and set \(r=|\vec k|\), \(r'=|\vec k'|\), \(P=p+k-p'-k'\). After integrating one of the two switching momenta, either tree contribution has the form

\[
K_\epsilon=
\epsilon^{-4}\int d^4q\,
\widetilde g(q)\widetilde g(-q-P/\epsilon)
\frac{N(p,p',k,k',\epsilon q)}
{(p+k+\epsilon q)^2-m^2+i0},
\tag{2}
\]

or the corresponding crossed denominator. The reduced kernel can have a principal value instead of the displayed Feynman boundary value; the same bounds apply. Normalization constants and finite spin sums have been absorbed in \(N\).

The support is contained in \(|P|\leq C\epsilon\). On compact massive momentum sets, \(p\cdot k\geq c r\). If \(r\geq C_0\epsilon\) with sufficiently large fixed \(C_0\), the direct denominator is bounded below by a constant times \(r\). For \(r\leq C_0\epsilon\), put \(k=\epsilon\kappa\). The denominator equals

\[
\epsilon\bigl[2p\cdot(\kappa+q)+\epsilon(\kappa+q)^2+i0\bigr].
\]

Its derivative with respect to \(q^0\) is bounded away from zero after removing the factor \(\epsilon\). A change of the \(q^0\) variable turns the integral into a principal-value integral of a uniformly bounded smooth compact function, plus its delta term. Thus this region contributes at most \(C/\epsilon\) inside (2). The crossed denominator is controlled in the same way using \(r'\). On the approximate conservation support, \(r'+\epsilon\) and \(r+\epsilon\) are comparable. Consequently,

\[
|K_\epsilon|
\leq \frac{C\epsilon^{-4}}{r+\epsilon}
\mathbf1_{\{|P|\leq C\epsilon\}}.
\tag{3}
\]

The comparison of \(r\) and \(r'\) follows directly from the massive dispersion relation. With \(z=\vec p'+\vec k'-\vec p-\vec k\), \(|z|=O(\epsilon)\), the time component of approximate conservation reads

\[
r-r'-\bigl[E(\vec p+\vec k-\vec k'+z)-E(\vec p)\bigr]=O(\epsilon).
\]

The mean-value velocity has norm at most a fixed \(\beta_*<1\). Therefore \(r'\leq C(r+\epsilon)\) and \(r\leq C(r'+\epsilon)\). At fixed \(p,z,\hat k,\hat k'\), the derivative of the time mismatch with respect to \(r'\) has magnitude at least \(1-\beta_*\). Its allowed interval has length \(O(\epsilon)\).

For \(r\geq C_0\epsilon\), integrating \(p'\) spatially supplies \(O(\epsilon^3)\); the allowed \(r'\) interval supplies \(O(\epsilon r)\) in the measure \(r'dr'\). Formula (3), the remaining photon measure, and the two photon weights give

\[
C\int_{C_0\epsilon}^{K}r^{1-2\delta}\,dr.
\tag{4}
\]

For \(r=O(\epsilon)\), also \(r'=O(\epsilon)\). The two weighted photon measures contribute \(O(\epsilon^{4-2\delta})\), the spatial massive integral contributes \(O(\epsilon^3)\), and (3) is \(O(\epsilon^{-5})\). The resulting bound is

\[
O(\epsilon^{2-2\delta}).
\tag{5}
\]

Both bounds are uniform for \(\delta<1\). They do not rely on cancellation between the two electron-pole diagrams.

For the crossed process with two photons emitted from one electron, approximate conservation forces both photons to have energy \(O(\epsilon)\). Bound (5) applies, so this contribution vanishes in the weighted bilinear estimate. Double absorption is identical. Pair creation or annihilation from two photons has a positive threshold: with photon energies bounded above by \(K\), \((k+k')^2\geq4m^2+O(\epsilon)\) forces both energies to stay uniformly away from zero. The internal electron denominators are then bounded away from zero, and the conservation map is a submersion; for example its radial derivative after eliminating one massive spatial momentum is \(1-\vec v\cdot\hat k\geq1-\beta_*\). This gives the required uniform bound in that channel. The remaining crossed pair processes are kinematically excluded for sufficiently small \(\epsilon\).

## Vacuum polarization

The Ward identity and the chosen normalization give

\[
\widetilde\Pi_{\mu\nu}(q)
=(q^2g_{\mu\nu}-q_\mu q_\nu)\Pi(q^2),
\qquad \Pi(0)=0.
\]

The scalar \(\Pi\) is analytic near \(q^2=0\), since the charged particles are massive. For \(q=k+O(\epsilon)\) on a fixed compact photon momentum set,

\[
|\widetilde\Pi_{\mu\nu}(q)|
\leq C\epsilon(r+\epsilon)^3.
\]

After one switching integration, the same-side photon kernel thus satisfies

\[
|K^{\rm vp}_\epsilon(k,k')|
\leq C\epsilon^{-3}(r+\epsilon)^3
\mathbf1_{\{|k-k'|\leq C\epsilon\}}.
\tag{6}
\]

For \(r\gg\epsilon\), the \(d\mu_0(k')\) measure of the spatial \(\epsilon\)-ball is \(O(\epsilon^3/r)\). The remaining weighted integral is bounded by \(C\int_0^K r^{3-2\delta}dr\). For \(r=O(\epsilon)\), both photon momenta are soft, the numerical polarization is \(O(\epsilon^4)\), and the two weighted photon measures give \(O(\epsilon^{4-2\delta})\) after the \(\epsilon^{-4}\) switching factor. Two-photon creation or annihilation is confined entirely to this latter region. These estimates prove uniform boundedness; the known fixed-vector limit is zero and is used only after moving-vector errors have been controlled.

## Massive kernel and spectator

The self-energy and compensated Møller/Bhabha kernels contain no active photon. Their convergence as forms on compact smooth massive test functions is part of the source's established second-order result. This fact already yields the precise uniformity needed here.

Fix compact incoming and outgoing massive supports away from coincidences. Each cutoff kernel is a continuous bilinear form on the corresponding Fréchet spaces of smooth functions with these fixed supports. The family is pointwise bounded because it converges on every pair. The bilinear uniform-boundedness principle therefore supplies a common finite derivative order \(M\) and a constant \(C\):

\[
|b_\epsilon(f,h)|
\leq C\max_{|\alpha|\leq M}\|\partial^\alpha f\|_\infty
\max_{|\beta|\leq M}\|\partial^\beta h\|_\infty.
\tag{7}
\]

For completeness, one can first apply Banach–Steinhaus on the second Fréchet space with the first argument fixed. The closed sets on which the resulting derivative order and constant can be chosen uniformly cover the first Fréchet space. Baire's theorem gives one set with interior; bilinearity then gives (7) on the whole product. No assertion about a complete infrared-weighted photon space is needed.

Photon and ghost spectators are parameters in (7). Integrating their common momenta gives products of \(\int_0^K r^{1-2\delta}dr\), which are finite. Massive spectators range over compact sets and cause no further issue. The vacuum scalar times the identity is handled in the same way. This proves their contributions to (1). Combined with (4)–(6) and the uniformly vanishing reduction remainder, it proves (1) for the full second-order coefficient on the stated compact spectral pieces.

## Relative-dressing convergence in the weighted seminorm

For \(f=\eta'-\eta\), \(\widetilde f(0)=0\). Let \(F_\epsilon(p,k)\) denote a first-order cutoff half-line relative-dressing coefficient and \(F_0(p,k)\) its on-shell limit. The same convolution representation used in the preceding profile note gives, on compact massive momentum sets,

\[
\sup_p|\partial_p^\alpha(F_\epsilon(p,rn)-F_0(p,rn))|
\leq C_\alpha\min(1,\epsilon/r),
\tag{8}
\]

with a common compact photon support. In the soft region both terms are uniformly bounded, by scaling the zero-integral numerator. For \(r\geq C_0\epsilon\), expand the smooth quotient under the switching convolution; its first momentum derivative is \(O(1/r)\), and \(g(0)=1\) gives the leading term. The same argument applies to massive derivatives. Integrating compact signed sector measures preserves the estimate.

It follows that \(\sup r^\delta|\partial_p^\alpha(F_\epsilon-F_0)|=O(\epsilon^\delta)\). The annihilation part is also small: against an allowed \(r^{-\delta}\) weight its radial integral is bounded by

\[
C\int_0^K r^{1-\delta}\min(1,\epsilon/r)dr=O(\epsilon),
\qquad 0<\delta<1.
\]

Thus, for every finite \(M\) and the fixed compact test vectors,

\[
P_{\delta,M}((L_\epsilon^1-L^1)\Phi)\to0,
\qquad
P_{\delta,M}((R_\epsilon^1-R^1)\Psi)\to0.
\tag{9}
\]

The adjoint statement follows as well, since the first coefficients are Krein anti-self-adjoint.

## Sandwich limit and remaining term

Apply (1) to the difference between the moving pair \(((L_\epsilon^1)^*\Phi,R_\epsilon^1\Psi)\) and the fixed pair \(((L^1)^*\Phi,R^1\Psi)\). Equation (9) makes that difference vanish. The fixed pair consists of vectors in \(\mathcal D_2\), so the established second-order limit applies. Therefore

\[
\boxed{
\lim_{\epsilon\downarrow0}
(\Phi\mid L_\epsilon^1 A_\epsilon^2R_\epsilon^1\Psi)
=B_\eta^{[2]}((L^1)^*\Phi,R^1\Psi).
}
\tag{10}
\]

This resolves the two-sided moving-vector term on compact spectral pieces. It does not resolve \(L_\epsilon^1A_\epsilon^3\) or \(A_\epsilon^3R_\epsilon^1\). A full fourth-order profile-difference theorem still needs a one-sided third-order soft-boundary estimate, or stronger third-order convergence. Extension of (1) and (10) to unrestricted Schwartz momentum tails is also not supplied here.

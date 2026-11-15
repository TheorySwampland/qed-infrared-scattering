# Independent referee review of Physics Atlas #109

Referee: Lacia, for Owner. Date: 2026-11-15. Scope: the literal fixed scattering proposition and the proposed sign obstruction; no attempt to prove the corrected proposition or determine its open status.

## Verdict

**Confirmed. Classification (a): a source sign slip inherited by the Atlas through its normative reference to v3.** The neutral electron–positron counterexample in `result.md` and `obstruction.md` is valid. The modifier (5.57) and cutoff product (5.66) force the opposite Coulomb profile change to Definition 5.9, (5.74). Argument reversal, adjoints, the Krein pairing, charge conventions, and pullback of forms do not remove the contradiction. It occurs at the coefficient of \(e^2\), independently of the allowed renormalization scheme.

The Atlas reproduces the source's argument order correctly; this is not an Atlas-specific reversal error, category (b). The calculation does not establish category (c), a failure of the intended construction that survives convention repair.

**There is an additional material correction.** Replacing \(\mp\) by \(\pm\) in (5.74) removes the exhibited obstruction, exactly as the research notes claim. However, it is not the complete correction needed to make Definition 5.9 agree with the intended modifier ratios for arbitrary profiles: the scalar Weyl phase in (5.75) also needs its prefactor changed from \(-e^2/2\) to \(+e^2/2\), with (5.76) unchanged. The notes' real-even profiles make this phase zero and therefore do not detect this second error. The incoming sector factors in (5.78) also require correction when that explanatory limit is quoted.

## Independent sign derivation

The source-only derivation was recorded in [independent-sign.md](independent-sign.md) before opening either research-claim file. The additional generic-profile Weyl check below was made during the subsequent referee audit.

References marked **D** refer to the supplied [Duch v3 TeX](../../input/arxiv-1906.00940v3/source/ir_problem.tex), with physical TeX line numbers, including comments. **A** refers to the [Atlas statement](../../input/109-qed-modified-scattering-adiabatic-limit.md). All perturbative coefficients below mean \([e^n]\), including any factors of \(i\).

**Convention and modifier.** The Fourier transform uses \(e^{+iqx}\) (D:283); the metric is \((+,-,-,-)\), photon commutators use \(-g_{\mu\nu}\), and \(*\) is Krein conjugation (D:594–610). The charge density is

\[
\rho(p)=\sum_\sigma\bigl(b^*(\sigma,p)b(\sigma,p)-d^*(\sigma,p)d(\sigma,p)\bigr),
\qquad Q=N_e-N_{\bar e}.
\]

The physical charge is \(-eQ\) (D:625–628); this does not reverse a quadratic charge product. Set

\[
C_s(\eta,g)=\int_{H_m^2}:d\rho(p_1)d\rho(p_2):\,
\frac{p_1\cdot p_2}{m^2}\,
\Phi_s(\eta,\eta,g,p_1,p_2),\qquad s\in\{\mathrm{out},\mathrm{in}\}.
\]

Definition 5.4, (5.57), is unambiguously

\[
D_s(\eta,g):=S_s^{\mathrm{as}}(\eta,g)
=\exp\!\left(-ie\int g\mathcal L_s(\eta)\right)
\exp\!\left(+\frac{ie^2}{2}C_s(\eta,g)\right).
\tag{R1}
\]

Both QED Coulomb signs are positive (D:1422–1430). The scalar model has a negative sign because the source explicitly replaces the metric contraction by \(-1\); the scalar specialization must not be imported into QED without that replacement.

**Exact ratio and argument order.** Write \(R_\eta=R(\eta,g_\epsilon)\), \(D_{s,\eta}=D_s(\eta,g_\epsilon)\), and \(M_\eta=S_{\mathrm{mod}}(\eta,g_\epsilon)\). Equation (5.66), D:1489–1493, gives the exact formal identity

\[
M_{\eta'}=L_\epsilon M_\eta H_\epsilon,
\]
\[
L_\epsilon=R_{\eta'}D_{\mathrm{out},\eta'}D_{\mathrm{out},\eta}^{-1}R_\eta^{-1},
\qquad
H_\epsilon=R_\eta D_{\mathrm{in},\eta}^{-1}D_{\mathrm{in},\eta'}R_{\eta'}^{-1}.
\tag{R2}
\]

The density phases commute with the Weyl and sector factors. Their differences have finite limits

\[
\Delta C_s(\eta',\eta)
=\int_{H_m^2}:d\rho(p_1)d\rho(p_2):\,
\frac{p_1\cdot p_2}{m^2}\,
\Phi_s(\eta'-\eta,\eta'+\eta,p_1,p_2).
\tag{R3}
\]

This uses bilinearity and
\(\Phi_s(a,b,g,p_1,p_2)=\Phi_s(b,a,g,p_2,p_1)\), following from the even Dirac propagator. The mixed terms cancel under the symmetric density integral; no pointwise symmetry under exchanging only the profile arguments is required. Existence of the finite difference is Theorem 5.3(A), (5.38), D:1239–1254.

The Coulomb factors in both \(L_\epsilon\) and \(H_\epsilon\) consequently tend to \(\exp(+ie^2\Delta C_s/2)\). In the source's argument convention the right factor is \(V_{\mathrm{in}}(\eta,\eta')\). Thus the intended \(V_{\mathrm{out}}(\eta',\eta)\) has sign \(+i\), whereas the intended \(V_{\mathrm{in}}(\eta',\eta)\) has sign \(-i\). Printed (5.74), D:1567–1577, has exactly the reverse signs. Reversing the incoming arguments in (5.94) changes its printed \(+i\) into a second \(-i\); the two printed phases add rather than cancel.

**Propagator, logarithm, and dilation.** Definition 5.2, (5.37), D:1228–1236, uses the scalar half-line currents, with no hidden factor of \(i\), and

\[
D_0^D(x)=\frac{1}{4\pi}\delta(x^2)
\]

is explicitly fixed in Appendix E, D:3794–3800. For \(p_i=mv_i\), the coefficient of \(\log(1/\epsilon)\) in Theorem 5.3(B) is positive:

\[
c_m(p_1,p_2)=\frac{1}{4\pi\sqrt{(v_1\cdot v_2)^2-1}}
=\frac{1}{4\pi\sqrt{(p_1\cdot p_2)^2/m^4-1}}.
\tag{R4}
\]

The velocity calculation in the proof, D:1354–1363, independently fixes the sign. In the rest frame of \(v_2\), the two positive light-cone roots are \(\tau_2=(v_1^0\pm|\vec v_1|)\tau_1\). Their delta-function Jacobians sum to \(1/(|\vec v_1|\tau_1)\), giving \(+\log(1/\epsilon)/(4\pi|\vec v_1|)\). This is true for either half-line.

There is a dimensional typo in printed (5.41), D:1259: its denominator inside the square root is \(m^2\), whereas the defining current and the velocity proof require \(m^4\). The proposed counterexample uses \(m=1\), so it does not rely on correcting this typo.

For \(\eta_\lambda(x)=\lambda^{-4}\eta(x/\lambda)\), \(\lambda>1\), direct rescaling gives

\[
j_s(\eta_\lambda,p;x)=\lambda^{-3}j_s(\eta,p;x/\lambda),
\qquad
\Phi_s(\eta_\lambda,\eta_\lambda,g_\epsilon,p,q)
=\Phi_s(\eta,\eta,g_{\lambda\epsilon},p,q).
\tag{R5}
\]

The powers are \(\lambda^8\lambda^{-6}\lambda^{-2}=1\). Consequently the self-phase difference is \(-c_m(p,q)\log\lambda\), not plus. The finite remainder depending on \(g\) cancels because the same remainder is evaluated at \(\epsilon\) and \(\lambda\epsilon\). Compact massive momentum support separated from the diagonal permits smearing this limit using the phase estimates in Theorem 5.3's proof.

**Adjoint and pullback.** The Atlas's (A:41–48) convention has the standard form meaning

\[
(\Psi\mid A S B\Psi')=B_S(A^*\Psi,B\Psi').
\tag{R6}
\]

Although the adjoint conjugates a phase on the left test vector, the antilinearity of the first slot conjugates it again. There is no additional reversal of the left operator's phase. For example \(\exp(+ie^2C)\) still contributes \(+i(\Psi\mid C\Psi')\). Profile reversal gives the inverse/adjoint of the same intertwiner; it reverses both its displacement and its phase, and is already accounted for in (R2). The source's inverse identity (5.77), D:1604–1609, therefore cannot rescue (5.74).

**What the source proof actually calculates.** Theorem 5.10 is proved explicitly only for the scalar model with zero sector measure. The last exponential of (5.84), D:1682–1684, is

\[
\exp\!\left(+\frac{ie^2}{2}\int ggD_0^D:
J_{\mathrm{out}}(\eta-\eta')J_{\mathrm{out}}(\eta+\eta'):
\right).
\]

Relative to \(\eta'-\eta\), this has a minus sign. It is consistent with the scalar specialization of (5.57), and inconsistent with the scalar specialization of printed (5.74), which has a plus sign. The identification in the very next sentence, D:1686, is therefore wrong. The displayed calculation supports the proposed Coulomb correction; the assertion that it reproduces (5.74) does not.

Theorem 5.10 asserts its identities as both operator identities and identities of entire formal power series (D:1623), not merely to first order. Conjecture 5.12 states the scattering identity (5.94) to all orders (D:1798–1805). Comment (1), D:1814, explicitly says the scattering statements hold at orders one and two. Theorem 6.1 itself, D:1937–1963, states first-order vanishing, second-order convergence under specified normalization, and BRST remainder limits; it does not separately display or prove the erroneous profile formula. The obstruction contradicts the literal profile assertion, without contradicting those convergence statements.

**Additional Weyl sign check for general profiles.** This is material to the requested full correction. Put \(d\sigma=d\rho-d\widehat\varrho\) and define the phase without its prefactor by

\[
\mathcal B(\alpha,\beta)
=\int_{H_m^2}d\sigma(p_1)d\sigma(p_2)\,
v(\alpha,\beta,p_1,p_2),
\tag{R7}
\]

where \(v\) is exactly (5.76), D:1593–1597. Temporarily write

\[
F_\alpha^\mu(k)=\widetilde\alpha(k)
\int d\sigma(p)\frac{p^\mu}{p\cdot k},\qquad
K_\alpha=\int d\mu_0(k)
\bigl(F_\alpha^\mu(k)a_\mu^*(k)-\overline{F_\alpha^\mu(k)}a_\mu(k)\bigr).
\]

Individual normalized-profile \(K_\alpha\) need an infrared regulator; this computation can be made with a common regulator, or entirely with zero-mean profile differences. Its finite commutator follows from the source's \([a_\mu,a_\nu^*]=-g_{\mu\nu}\):

\[
[K_\alpha,K_\beta]=-\mathcal B(\alpha,\beta).
\tag{R8}
\]

The on-shell half-line transforms in D:1089–1097, together with the \(-i\) in (5.57), give outgoing displacement \(+eK_\eta\) and incoming displacement \(-eK_\eta\). Already at zero sector measure, the outgoing ratio therefore has Weyl part

\[
e^{eK_{\eta'}}e^{-eK_\eta}
=e^{e(K_{\eta'}-K_\eta)}
e^{+e^2\mathcal B(\eta',\eta)/2}.
\tag{R9}
\]

Printed (5.75), D:1586, has the negative sign. This is independently checked by the composition law. With the printed Weyl factor, BCH gives

\[
V(\alpha,\beta)V(\beta,\gamma)
=V(\alpha,\gamma)
\exp\!\left[-e^2\{
\mathcal B(\alpha,\beta)+\mathcal B(\beta,\gamma)-\mathcal B(\alpha,\gamma)
\}\right].
\tag{R10}
\]

The extra exponent need not vanish. It is the symplectic pairing of the two zero-mean differences \(\alpha-\gamma\) and \(\beta-\gamma\). For example, choose their Fourier restrictions on a positive-energy photon patch away from zero proportional to a real bump and to \(i\) times that bump, with conjugate reflected extensions on negative energy. These are admissible real Schwartz differences of integral zero. In a neutral electron–positron component with unequal velocities, the transverse current is nonzero on such a patch, so the pairing can be nonzero. The Coulomb contributions are differences of self-phases and telescope; they cannot cancel (R10). The positive sign in (R9) restores the stated composition algebra.

There is a second evaluation error in the scalar proof as well: its displayed commutator exponential in (5.84), D:1678–1680, evaluates to minus the scalar symplectic phase defined in (5.86), whereas inserting the printed \(w_\epsilon\) of D:1720–1724 into the positive quadratic factors of Lemma 5.11, D:1657–1662, gives plus. This is separate from the Coulomb identification error. The vector convergence estimates for the profile differences are unaffected by multiplying this scalar phase by \(-1\).

## Check of the claimed counterexample

Both [result.md](../../output/result.md) and [obstruction.md](../../work/obstruction.md) were read in full after the independent checkpoint. The derivation passes the following checks.

1. **Admissibility** (`obstruction.md`:20–39). Setting \(m=1\), \(\varrho_0=0\), and \(\varrho_1=\delta_{(1,0,0,0)}\) satisfies the source's sector conditions. The neutral subspace has \(\widehat\varrho=0\), hence \(R=1\), exactly. Choose a real even \(\widetilde\eta\in C_c^\infty\) with \(\widetilde\eta(0)=1\), its dilation, and a real even switching function with \(g(0)=1\). A smooth electron–positron packet in disjoint compact momentum neighborhoods belongs to \(\mathcal D_2\) (D:1384–1406). Distinct particle species introduce no Pauli restriction invalidating this state. With no photons or ghosts its Krein norm is positive, and it represents a nonzero BRST class.

2. **Dilation and charge pairs** (`obstruction.md`:41–103). Equation (R5) verifies the dilation identity including its direction. Let

   \[
   c(p,q)=\frac{1}{4\pi\sqrt{(p\cdot q)^2-1}},\qquad
   d_\lambda(p,q)=2(p\cdot q)c(p,q)\log\lambda.
   \]

   Normal ordering removes the two self-pairs. The remaining ordered pairs are electron–positron and positron–electron, each with charge product \(-1\). The fermionic reordering does not introduce another physical charge sign. Thus \(\Delta C_{\mathrm{out}}=\Delta C_{\mathrm{in}}=D_\lambda\), where \(D_\lambda\) multiplies the packet by \(d_\lambda>0\). This agrees exactly with `result.md`:21–27. On the chosen support \(0<(\Psi\mid D_\lambda\Psi)<\infty\).

3. **Finite-cutoff identity and ratio limits** (`obstruction.md`:105–137). The stated \(U_\epsilon\) and \(W_\epsilon\) are precisely (R2) with \(R=1\). The limiting displacement generators are \(K\) and \(-K\). The zero-mean profile difference removes the \(1/|k|\) infrared singularity: \(\widetilde\eta_\lambda-\widetilde\eta=O(|k|)\), and \(p\cdot k\geq c|k|\) uniformly on the compact massive support. The needed displacement and commutator limits are the estimates in D:1707–1779, separated from the erroneous phase identifications. For these even profiles \(v(\eta_\lambda,\eta,p,q)=0\) exactly. The finite-cutoff commutator phases need not be zero, but their limits are zero. Thus the additional sign error in (5.75) does not enter this test.

4. **Mixed term and Weyl cancellation** (`obstruction.md`:139–157). Through order two the limiting ratios are

   \[
   U=1+eK+e^2\left(\frac{K^2}{2}+\frac{iD_\lambda}{2}\right),\qquad
   W=1-eK+e^2\left(\frac{K^2}{2}+\frac{iD_\lambda}{2}\right).
   \]

   At finite cutoff,

   \[
   M_{\eta_\lambda,2}-M_{\eta,2}
   =U_2+W_2+U_1W_1+U_1M_{\eta,1}+M_{\eta,1}W_1.
   \tag{R11}
   \]

   Theorem 6.1(A), D:1940–1943, gives \(M_{\eta,1}\Psi\to0\) in Hilbert norm. In the first mixed term, move \(U_1\) to the bra, whose norm stays bounded. In the second, move \(M_{\eta,1}\) to the fixed bra and use \(M_{\eta,1}^*=-M_{\eta,1}\); this also follows directly from D:2000–2003. The Krein fundamental symmetry is bounded, so these are valid Hilbert-norm bounds. The product \(U_1W_1\) is handled by pairing convergent vectors, not by asserting uniform boundedness of these operators. Finally,

   \[
   \frac{K^2}{2}+\frac{K^2}{2}-K^2=0.
   \]

   The two Coulomb terms add to \(+iD_\lambda\). There is no unjustified passage of a varying vector through an all-order limiting form.

5. **Scheme independence** (`obstruction.md`:165; `result.md`:111). The microscopic \([e^2]S^T(g_\epsilon)\) occurs with coefficient one in each modified second-order coefficient. It cancels at finite cutoff between profiles, before any limit; (R11) is an equivalent way to see the cancellation. The first-order term is fixed by A.1 (D:333), so the first-order estimate and both mixed-term bounds are independent of second-order normalization. The source's second-order on-shell normalization is not assumed here. Thus, for every allowed fixed scheme,

   \[
   \lim_{\epsilon\downarrow0}
   (\Psi\mid[e^2](M_{\eta_\lambda}-M_\eta)\Psi)
   =+i(\Psi\mid D_\lambda\Psi).
   \tag{R12}
   \]

6. **Opposite prediction and quantifier** (`obstruction.md`:167–187). Printed Definition 5.9 gives

   \[
   V_{\mathrm{out}}(\eta_\lambda,\eta)
   =e^{eK}e^{-ie^2D_\lambda/2},\qquad
   V_{\mathrm{in}}(\eta,\eta_\lambda)
   =e^{-eK}e^{-ie^2D_\lambda/2}.
   \]

   Since \(B_\eta^{[0]}\) is the original pairing and \(B_\eta^{[1]}=0\), the required form identity yields

   \[
   B_{\eta_\lambda}^{[2]}(\Psi,\Psi)-B_\eta^{[2]}(\Psi,\Psi)
   =-i(\Psi\mid D_\lambda\Psi),
   \tag{R13}
   \]

   contradicting (R12). A scheme with a missing individual limit already fails the Atlas's existence clause. Every scheme with those limits fails its profile clause. One admissible mass and sector suffice to negate the Atlas's universal statement. The nonzero neutral physical matrix element cannot be dismissed as BRST exact.

No substantive defect was found in this counterexample. Its final statement that changing (5.74) removes **this specific contradiction** is correct. It should not be strengthened to say that (5.74) is the only correction required by the generic-profile construction.

## Classification evidence

**Source versus Atlas.** The Atlas makes Definition 5.9 normative at A:17–27 and reproduces the source's (5.94) at A:43–48. Those are faithful transcriptions. The conflicting modifier signs and the incorrect identification in the source's own proof locate the fault in the source. The Atlas's formulation issue is inheriting the inconsistent definition without an explicit correction, not inventing a wrong argument order. The common Weyl phase and the incoming sector-factor error provide further internal consistency checks pointing to transcription/evaluation slips rather than a no-go mechanism for the intended scattering construction.

**Order of the claim.** The literal profile formula fails already where Comment (1) claims low-order control. It is inaccurate to describe this as an obstruction first appearing at higher perturbative order or as a disproof of all-order adiabatic convergence itself. It disproves the conjunction fixed by the Atlas, specifically its prescribed profile clause.

**Later version and erratum check.** On 2026-11-15 the [arXiv record for 1906.00940](https://arxiv.org/abs/1906.00940) lists v3, submitted 20 July 2021, as its latest version and describes it as the published version. No later arXiv version is listed. Searches for the identifier, article title, and DOI with “erratum”, “corrigendum”, “correction”, and sign/intertwiner terms did not locate an erratum correcting these formulas. The publisher DOI landing page was inaccessible through the browsing tool, so this is a bounded negative search, not a claim that no unpublished or unindexed correction exists.

**Duch–Dybalski review.** The [review's arXiv record](https://arxiv.org/abs/2307.06114) still lists only v1. Its supplied [TeX](../../input/arxiv-2307.06114v1/source/infra-duch-dybalski9.tex), lines 1037–1069, and [Section 4.3.4](https://arxiv.org/html/2307.06114v1#S4.SS3.SSS4), equations (4.7)–(4.9), reproduce the cutoff product and the positive \(+ie^2/2\) quadratic modifier prefactor. They do **not** state a profile intertwiner or a corrected version of (5.74)–(5.76). Therefore the review is not evidence for a published intertwiner-sign correction. Its incoming-current formula (4.8) also has an extra overall minus relative to v3; this changes the linear current convention but not the quadratic sign, and supplies no consistent replacement profile identity. No inference about the corrected proposition's truth is made from the review's general discussion.

## Minimal correction

There are two distinct meanings of “minimal” here. To remove the reported real-even-profile counterexample, the single change \(\mp\mapsto\pm\) in (5.74) suffices. To state Definition 5.9 consistently with the modifier ratios for **all** admissible profiles, correct both phase prefactors below. Retain (5.57), (5.66), the argument order of (5.94), and the BRST requirement (5.95).

The Atlas can replace its normative Definition 5.9 reference by the following explicit definition, using the source's notation. Write \(V^{\mathrm{corr}}\) to make the departure from v3 visible:

\[
\begin{aligned}
V^{\mathrm{corr}}_{\mathrm{out}/\mathrm{in}}(\eta',\eta)
&:=V^{\mathrm{corr}}(\eta',\eta)\\
&\quad\times\exp\!\left(
\boxed{\ \pm\ }\,\frac{ie^2}{2}
\int_{H_m\times H_m}:d\rho(p_1)d\rho(p_2):\,
\frac{p_1\cdot p_2}{m^2}
\Phi_{\mathrm{out}/\mathrm{in}}(\eta'-\eta,\eta'+\eta,p_1,p_2)
\right),
\end{aligned}
\tag{C74}
\]

with upper sign for out and lower sign for in, and

\[
\begin{aligned}
V^{\mathrm{corr}}(\eta',\eta)
&:=\exp\!\left(
e\int_{H_m}\!(d\rho-d\widehat\varrho)(p)\int_{H_0}\!d\mu_0(k)
\bigl(v^\mu(\eta',\eta,p,k)a_\mu^*(k)-\mathrm{h.c.}\bigr)
\right)\\
&\quad\times\exp\!\left(
\boxed{\ +\ }\,\frac{e^2}{2}
\int_{H_m\times H_m}(d\rho-d\widehat\varrho)(p_1)
(d\rho-d\widehat\varrho)(p_2)
v(\eta',\eta,p_1,p_2)
\right).
\end{aligned}
\tag{C75}
\]

Keep the kernels (5.76) exactly as printed:

\[
v^\mu(\eta',\eta,p,k)
=(\widetilde\eta'(k)-\widetilde\eta(k))\frac{p^\mu}{p\cdot k},
\]
\[
v(\eta',\eta,p_1,p_2)
=\int_{H_0}d\mu_0(k)
\bigl(\widetilde\eta'(k)\widetilde\eta(-k)
-\widetilde\eta'(-k)\widetilde\eta(k)\bigr)
g_{\mu\nu}\frac{p_1^\mu}{p_1\cdot k}\frac{p_2^\nu}{p_2\cdot k}.
\tag{C76}
\]

In (C75) the quadratic density product is the **ordinary**, non-normal-ordered product from (5.75). In (C74) it remains **normal ordered**, as in (5.74). Neither ordering should be changed.

The scattering form clause becomes

\[
S_{\mathrm{mod}}(\eta')
=V^{\mathrm{corr}}_{\mathrm{out}}(\eta',\eta)
S_{\mathrm{mod}}(\eta)
V^{\mathrm{corr}}_{\mathrm{in}}(\eta,\eta'),
\tag{C94}
\]

with the explicit pullback convention (R6). The modifications above are finite profile-transport corrections, not alterations of the microscopic interaction or of the cutoff scattering series.

**Incoming sector limit.** If the Atlas mentions the limiting interpretation, use

\[
\begin{aligned}
V^{\mathrm{corr}}_{\mathrm{out}}(\eta',\eta)\Psi
&=\lim_{\epsilon\downarrow0}
R(\eta',g_\epsilon)
S^{\mathrm{as}}_{\mathrm{out}}(\eta',g_\epsilon)
S^{\mathrm{as}}_{\mathrm{out}}(\eta,g_\epsilon)^{-1}
R(\eta,g_\epsilon)^{-1}\Psi,\\
V^{\mathrm{corr}}_{\mathrm{in}}(\eta',\eta)\Psi
&=\lim_{\epsilon\downarrow0}
R(\eta',g_\epsilon)
S^{\mathrm{as}}_{\mathrm{in}}(\eta',g_\epsilon)^{-1}
S^{\mathrm{as}}_{\mathrm{in}}(\eta,g_\epsilon)
R(\eta,g_\epsilon)^{-1}\Psi.
\end{aligned}
\tag{C78}
\]

The second line has \(R(\eta')\) at the left and \(R(\eta)^{-1}\) at the right, instead of the inverses printed in D:1620. This arrangement is forced by (R2). Already at first order the printed arrangement gives a profile displacement proportional to \(d\rho+d\widehat\varrho\), whereas the intended arrangement gives \(d\rho-d\widehat\varrho\). It is therefore a real error for nontrivial sectors, not a harmless commuting-factor rearrangement. It disappears in the neutral test used above. Equations (C78) specify the intended ratios; this review does not assert a new all-order scattering-limit theorem from them.

The Atlas currently makes Definition 5.9 normative, **not** Theorem 5.10 or (5.78), and its scattering clauses (5.94)–(5.95) contain no \(R\) factors. Consequently correcting (5.78) requires no change to their argument order or BRST content. It does matter if a corrected statement cites the source's ratio theorem as an explanation or justification of its intertwiners.

**Comparison of repair candidates.**

| Candidate | Referee assessment |
| --- | --- |
| Reverse the Coulomb signs in (5.74), retaining (5.57) | Necessary and sufficient for the exhibited counterexample. Include (C75) as well for the intended generic-profile transport. |
| Replace \(\eta'-\eta\) by \(\eta-\eta'\) only inside the Coulomb phase | Algebraically equivalent to (C74). It does not correct the separate Weyl phase. |
| Swap both arguments of the complete \(V_{\mathrm{out}/\mathrm{in}}\) | Also reverses its order-\(e\) displacement, whose direction is already correct in (5.75). It does not reproduce the modifier ratios. |
| Reverse only the scalar kernel \(v\) in the second line of (5.76) | Equivalent to (C75) if the first-line displacement kernel \(v^\mu\) is left unchanged. Changing the prefactor makes the correction easier to audit. |
| Change the Coulomb sign in (5.57) | Changes the cutoff dynamics and the cancellation of the original Coulomb divergence. It is not a convention repair of the same proposal. The opposite microscopic/asymptotic terms used in the source's Møller/Bhabha calculation appear at D:2790–2809 and their cancellation at D:2832. |
| Replace \(\Phi\) everywhere by \(-\Phi\) | Changes the source's fixed Dirac-propagator definition; doing it consistently does not cure a relative sign error between two formulas. |
| Change pullback direction or use the inverse scattering matrix | Changes the stated construction and its argument conventions. The standard pullback already preserves the operator signs, as (R6) shows. |

**Other material Atlas edit.** Its unqualified “v3 fixed throughout” and normative-definition table should explicitly except (C74)–(C75). Otherwise the original contradiction remains normative alongside the correction. The well-posedness and status text should identify the literal inherited formula as inconsistent and distinguish the revised target; it should not present this calculation as a resolution of the intended all-order problem. The Weyl-phase correction is the additional material mathematical defect found in the Atlas's normative input. The mass-power typo in (5.41) is worth annotating when displaying the asymptotic, but it does not independently alter the Atlas's definition of \(\Phi\) through (5.37)–(5.38). No other material defect of the fixed scattering clauses was identified in this review.

## Residual uncertainty

The Coulomb verdict and the additional Weyl-sign calculation are algebraic conclusions with explicit source checks. Their classification as slips in the intended construction is supported by the exact cutoff ratios, the source's displayed proof, and its stated composition law; it is not an author-confirmed erratum.

The search located no later arXiv correction or relevant published erratum, but publisher access was incomplete. The Duch–Dybalski review does not supply a corrected intertwiner. An author clarification could choose an equivalent redistribution of finite profile phases, provided the microscopic-to-asymptotic identification is adjusted consistently.

The proposed formulas restore the sign and composition consistency checked here. This review does not prove that the corrected scattering forms exist to all orders, does not establish the all-order BRST estimates, and does not determine the corrected proposition's open status. The additional (5.75) finding is not being represented as a second order-\(e^2\) scattering counterexample for the same even profiles: its phase vanishes there. It is a separate obstruction to identifying the uncorrected generic-profile intertwiners with the intended ratio and composition structure.

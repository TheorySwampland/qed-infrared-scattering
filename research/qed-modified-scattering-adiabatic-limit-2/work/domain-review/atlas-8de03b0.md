# 109. All-order modified scattering forms in massive-electron QED

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/hep-th-open-problems-significance-2026-09-28.md#problem-109) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/evaluation-criteria-v2-2026-09-28.md) · [Admission audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/broad-expansion-third-admission-audit-2026-10-26.md) · [Initial screening, S03](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/hep-th-broad-expansion-screening-2026-10-23.md) · [Revision and review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/109-qed-modified-scattering-adiabatic-limit-review-2026-11-15.md)

Stable problem ID: 109. Admitted 2026-10-26; revised 2026-11-15. **Well-posedness: Pass for the specified revised version. Precision: A. Open status: Supported open.**

The question is whether perturbative QED has an infrared-finite scattering series once the adiabatically switched Bogoliubov series is dressed with Dollard modifiers. At every order the modified scattering forms must have a limit as the switching is removed, independent of the switching function. The limits for different photon-cloud profiles must be related by explicit intertwiners, and they must be compatible with the BRST quotient. One renormalization scheme has to achieve all of this.

## Specified proposition

The construction is the QED scattering part of [Duch, 1906.00940v3, Section 5](https://arxiv.org/html/1906.00940v3#S5). Every object is defined below.

### Convention

Minkowski space is \(\mathbb R^4\) with \(x\cdot y=x^0y^0-\vec x\cdot\vec y\) and \(g_{\mu\nu}=\operatorname{diag}(1,-1,-1,-1)\). The electron mass \(m>0\) is fixed and the photon is massless. For \(M\in\{0,m\}\) set

\[
H_M=\{p\in\mathbb R^4:\ p^2=M^2,\ p^0\geq0\},
\qquad
d\mu_M(p)=\frac{d^4p}{(2\pi)^3}\,\theta(p^0)\,\delta(p^2-M^2),
\]

and let \(\delta_M(p,p')=(2\pi)^3\,2p^0\,\delta^3(\vec p-\vec p')\) be the delta function for \(d\mu_M\). The Fourier transform is \(\widetilde f(q)=\int d^4x\,e^{iq\cdot x}f(x)\). The coupling \(e\) is a formal variable: every exponential and time-ordered exponential below is a formal power series in \(e\), and \([e^n]X\) denotes the coefficient of \(e^n\) in \(X\).

### Free Krein–Fock space

The state space is the tensor product of a symmetric and two antisymmetric Fock spaces,

\[
\mathcal H=\Gamma_s(\mathfrak h_{\rm ph})\otimes\Gamma_a(\mathfrak h_{\rm el})\otimes\Gamma_a(\mathfrak h_{\rm gh}),
\]

with \(\mathfrak h_{\rm ph}=L^2(H_0,d\mu_0;\mathbb C^4)\), \(\mathfrak h_{\rm el}=L^2(H_m,d\mu_m;\mathbb C^4)\) and \(\mathfrak h_{\rm gh}=L^2(H_0,d\mu_0;\mathbb C^2)\). These describe four photon polarizations, two spin states each of electrons and positrons, and two ghost species. The vacuum \(\Omega\) is annihilated by \(a_\mu(k)\), \(b(\sigma,p)\), \(d(\sigma,p)\) and \(c_a(k)\), where \(\mu=0,\ldots,3\), \(\sigma=1,2\) and \(a=1,2\). Together with the starred operators they satisfy

\[
[a_\mu(k),a_\nu^*(k')]=-g_{\mu\nu}\,\delta_0(k,k'),
\qquad
\{c_a(k),c_b^*(k')\}=i\epsilon_{ab}\,\delta_0(k,k'),
\]

\[
\{b(\sigma,p),b^*(\sigma',p')\}=\{d(\sigma,p),d^*(\sigma',p')\}=\delta_{\sigma\sigma'}\,\delta_m(p,p'),
\]

where \(\epsilon_{12}=-\epsilon_{21}=1\) and \(\epsilon_{11}=\epsilon_{22}=0\). Photon operators commute with all others, and all remaining anticommutators among \(b\), \(d\), \(c_a\) and their starred partners vanish.

The **Krein pairing** \((\cdot\mid\cdot)\) is the Hermitian form, antilinear in its first argument, fixed by \((\Omega\mid\Omega)=1\) and by the rule that \(X^*\) is the adjoint of \(X\) for each operator above. It is nondegenerate and indefinite. Throughout, \(X^*\) denotes the adjoint for this pairing. The positive-definite Fock inner product, whose adjoint satisfies \(a_j^\dagger=a_j^*\) for \(j=1,2,3\), \(a_0^\dagger=-a_0^*\), \(c_a^\dagger=-i\epsilon_{ab}c_b^*\), \(b^\dagger=b^*\) and \(d^\dagger=d^*\), does not enter the statement.

The free fields are

\[
A_\mu(x)=\int d\mu_0(k)\,\bigl(a_\mu^*(k)\,e^{ik\cdot x}+a_\mu(k)\,e^{-ik\cdot x}\bigr),
\]

\[
\psi(x)=\sum_{\sigma=1,2}\int d\mu_m(p)\,\bigl(b(\sigma,p)\,u(\sigma,p)\,e^{-ip\cdot x}+d^*(\sigma,p)\,v(\sigma,p)\,e^{ip\cdot x}\bigr),
\qquad
\overline\psi=\psi^*\gamma^0,
\]

\[
c(x)=\int d\mu_0(k)\,\bigl(c_1^*(k)\,e^{ik\cdot x}+c_1(k)\,e^{-ik\cdot x}\bigr),
\qquad
\bar c(x)=\int d\mu_0(k)\,\bigl(c_2^*(k)\,e^{ik\cdot x}+c_2(k)\,e^{-ik\cdot x}\bigr).
\]

Here \(\{\gamma^\mu,\gamma^\nu\}=2g^{\mu\nu}\), \((\gamma^\mu)^\dagger=\gamma^0\gamma^\mu\gamma^0\), and \(\psi^*\) is the row of adjoints of the components of \(\psi\). With \(\overline u=u^\dagger\gamma^0\), the spinors satisfy

\[
(\gamma^\mu p_\mu-m)\,u(\sigma,p)=0,
\qquad
(\gamma^\mu p_\mu+m)\,v(\sigma,p)=0,
\qquad
\overline u(\sigma,p)\,u(\sigma',p)=-\overline v(\sigma,p)\,v(\sigma',p)=2m\,\delta_{\sigma\sigma'}.
\]

For definiteness, \(u(\sigma,p)=(\gamma^\mu p_\mu+m)\,u(\sigma,p_0)/\sqrt{2m(p^0+m)}\) and \(v(\sigma,p)=(m-\gamma^\mu p_\mu)\,v(\sigma,p_0)/\sqrt{2m(p^0+m)}\), where \(p_0=(m,\vec 0)\) and \(u(\sigma,p_0)\), \(v(\sigma,p_0)\) are orthogonal bases of the \(+1\) and \(-1\) eigenspaces of \(\gamma^0\) with \(u^\dagger u=v^\dagger v=2m\). Then \((i\gamma^\mu\partial_\mu-m)\psi=0\), and at equal times \(\{\psi_a(x),\psi_b^*(y)\}=\delta_{ab}\,\delta^3(\vec x-\vec y)\).

The spinor current and the interaction vertex are

\[
J^\mu=\overline\psi\gamma^\mu\psi,
\qquad
\mathcal L=J^\mu A_\mu,
\]

Wick ordered whenever they stand as operators. The charge density on the mass shell and the charge are

\[
\rho(p)=\sum_{\sigma=1,2}\bigl(b^*(\sigma,p)\,b(\sigma,p)-d^*(\sigma,p)\,d(\sigma,p)\bigr),
\qquad
d\rho(p)=\rho(p)\,d\mu_m(p),
\qquad
Q=\int_{H_m}d\rho(p).
\]

Thus \(Q\) is the number of electrons minus the number of positrons, and \(Q=\int d^3\vec x\,{:}J^0(x){:}\). The electric charge is \(-eQ\).

### BRST charge and physical quotient

The free BRST charge and the ghost number are

\[
Q_{\rm BRST}=\int d\mu_0(k)\,k^\mu\bigl(a_\mu^*(k)\,c_1(k)+a_\mu(k)\,c_1^*(k)\bigr),
\qquad
Q_{\rm gh}=i\int d\mu_0(k)\,\bigl(c_1^*(k)\,c_2(k)+c_2^*(k)\,c_1(k)\bigr).
\]

The BRST charge satisfies \(Q_{\rm BRST}^*=Q_{\rm BRST}\) and \(Q_{\rm BRST}^2=0\). The ghost number is \(+1\) for \(c_1,c_1^*\) and \(-1\) for \(c_2,c_2^*\), so \(Q_{\rm BRST}\) raises it by one. For a subspace \(\mathcal D\) invariant under both operators, the physical quotient is

\[
\mathcal D^{\rm phys}
=\frac{\mathcal D\cap\operatorname{Ker}Q_{\rm BRST}\cap\operatorname{Ker}Q_{\rm gh}}
{Q_{\rm BRST}\mathcal D\cap\operatorname{Ker}Q_{\rm gh}}.
\]

The Krein pairing is positive semidefinite on \(\operatorname{Ker}Q_{\rm BRST}\) and vanishes between a closed and an exact vector, so it descends to the quotient.

### Test domain

A vector has **definite particle content** if

\[
\Psi=\int\prod_{i=1}^n d\mu_m(p_i)\prod_{j=1}^l d\mu_0(k_j)\;
h(p_1,\ldots,p_n,k_1,\ldots,k_l)\;
X_1^*(p_1)\cdots X_n^*(p_n)\,Y_1^*(k_1)\cdots Y_l^*(k_l)\,\Omega,
\]

where each \(X_i^*\) is one of \(b^*(\sigma,\cdot)\), \(d^*(\sigma,\cdot)\) and each \(Y_j^*\) is one of \(a_\mu^*\), \(c_a^*\). The domain \(\mathcal D_1\) is the linear span of such vectors, over all \(n,l\geq0\) and all species, whose wave functions have the form

\[
h(p_1,\ldots,p_n,k_1,\ldots,k_l)=F(\vec p_1,\ldots,\vec p_n,k_1^0,\hat k_1,\ldots,k_l^0,\hat k_l),
\qquad
\hat k=\vec k/|\vec k|.
\]

Here \(F\) is a smooth function on \(\mathbb R^{3n}\times(\mathbb R\times S^2)^l\) whose Schwartz seminorms in \((\vec p_1,\ldots,\vec p_n,k_1^0,\ldots,k_l^0)\) are bounded uniformly in \((\hat k_1,\ldots,\hat k_l)\). The **test domain** \(\mathcal D_2\subset\mathcal D_1\) is the span of those vectors whose wave function vanishes on a neighbourhood of the coincidence set

\[
\{(p_1,\ldots,p_n,k_1,\ldots,k_l):\ p_i=p_j\text{ for some }i\neq j\}.
\]

The condition applies to every pair of massive particles: two electrons, two positrons, or one of each. Photon and ghost momenta are unrestricted; a wave function need not vanish at \(k=0\) and may depend on the direction \(\hat k\) there. Both domains are invariant under \(Q_{\rm BRST}\) and \(Q_{\rm gh}\), so \(\mathcal D_2^{\rm phys}\) is defined.

### Renormalization scheme and Bogoliubov series

Let \(\mathcal F\) be the graded-commutative algebra of polynomials in the field symbols \(A_\mu\), \(\psi_a\), \(\overline\psi_a\) and their derivatives. Let \(\mathcal D_0\) be the span of the vectors \(\int d^4x_1\cdots d^4x_n\,f(x_1,\ldots,x_n)\,\phi_1(x_1)\cdots\phi_n(x_n)\,\Omega\), where \(f\in\mathcal S(\mathbb R^{4n})\) and each \(\phi_i\) is a component of a free field. A **scheme** \(T\) is a family of multilinear maps, one for each \(n\geq0\),

\[
(B_1,\ldots,B_n)\longmapsto T(B_1(x_1),\ldots,B_n(x_n)),
\qquad B_i\in\mathcal F,
\]

into operator-valued tempered distributions on \(\mathcal D_0\). It must satisfy the ten Epstein–Glaser axioms of [the source, Section 2.2](https://arxiv.org/html/1906.00940v3#S2.SS2), with the sign rules for fermionic arguments of [Duch, 1801.10147v2, Section 2](https://arxiv.org/abs/1801.10147v2). Numbers in parentheses are the source's equation numbers.

- **A.1, initial value.** \(T(\emptyset)=1\) and \(T(B(x))={:}B(x){:}\); an argument equal to the unit of \(\mathcal F\) may be dropped.
- **A.2, Poincaré covariance.** \(T\) is covariant under the Fock representation of the covering of the Poincaré group, the field symbols transforming in their finite-dimensional representations (2.7).
- **A.3, symmetry.** \(T\) is graded symmetric under permutations of its arguments (2.8).
- **A.4, causality.** \(T(B_1(x_1),\ldots,B_n(x_n))=T(B_1(x_1),\ldots,B_k(x_k))\,T(B_{k+1}(x_{k+1}),\ldots,B_n(x_n))\) whenever none of \(x_1,\ldots,x_k\) lies in the causal past of any of \(x_{k+1},\ldots,x_n\) (2.9).
- **A.5, Wick expansion.** \(T(B_1(x_1),\ldots,B_n(x_n))\) is the sum, over the sub-polynomials \(B_i^{(s_i)}\) of its arguments, of the vacuum expectation values \((\Omega\mid T(B_1^{(s_1)}(x_1),\ldots,B_n^{(s_n)}(x_n))\Omega)\) multiplied by the complementary Wick monomials \({:}A^{s_1}(x_1)\cdots A^{s_n}(x_n){:}/(s_1!\cdots s_n!)\) (2.10).
- **A.6, scaling.** The Steinmann scaling degree of \((\Omega\mid T(B_1(x_1),\ldots,B_n(x_n),B_{n+1}(0))\Omega)\) is at most \(\sum_j\dim B_j\), with \(\dim A_\mu=1\), \(\dim\psi=\dim\overline\psi=3/2\) and one unit for each derivative (2.11).
- **A.7, unitarity.** \(T(B_1(x_1),\ldots,B_n(x_n))^*=\overline T(B_n^*(x_n),\ldots,B_1^*(x_1))\), where \(\overline T\) is the anti-time-ordered product, defined from \(T\) by inverting the time-ordered exponential (2.12).
- **A.8, discrete symmetry.** \(T\) is covariant under charge conjugation, space inversion and time reversal.
- **A.9, field equation.** A product with a basic field among its arguments is determined, through the free propagators, by products with one argument fewer: condition N.FE of [1801.10147v2, Section 4.3](https://arxiv.org/abs/1801.10147v2).
- **A.10, Ward identity.** \(\partial^x_\mu T(J^\mu(x),B_1(x_1),\ldots,B_k(x_k))=\sum_{j=1}^k\mathbf q(B_j)\,\delta(x-x_j)\,T(B_1(x_1),\ldots,B_k(x_k))\) for all sub-polynomials \(B_1,\ldots,B_k\) of \(\mathcal L\), namely \(1\), \(A_\mu\), \(\psi_a\), \(\overline\psi_a\), \(J^\mu\), \((\gamma^\mu A_\mu\psi)_a\), \((\overline\psi\gamma^\mu A_\mu)_a\) and \(\mathcal L\). The charge number \(\mathbf q\) is additive, with \(\mathbf q(A_\mu)=0\), \(\mathbf q(\psi_a)=-1\) and \(\mathbf q(\overline\psi_a)=1\) (2.14).

Schemes exist and are not unique. Once the products with at most \(n\) arguments are fixed, each vacuum expectation value with \(n+1\) arguments is determined up to a term

\[
\sum_{|\gamma|\leq\omega}c_\gamma\,\partial^\gamma\delta(x_1-x_{n+1})\cdots\delta(x_n-x_{n+1}),
\qquad
\omega=4-\sum_{j=1}^{n+1}(4-\dim B_j),
\]

whose constants \(c_\gamma\) are restricted by the axioms. A scheme is one consistent choice of all these constants at all orders. No normalization condition beyond A.1–A.10 belongs to the definition.

For a real \(g\in\mathcal S(\mathbb R^4)\), the **Bogoliubov series** of the scheme is

\[
S^T(g)=\sum_{n=0}^\infty\frac{(ie)^n}{n!}\int d^4x_1\cdots d^4x_n\;g(x_1)\cdots g(x_n)\,T(\mathcal L(x_1),\ldots,\mathcal L(x_n)).
\]

By A.2 and A.5 each coefficient is a finite sum of translation-invariant numerical distributions multiplied by Wick monomials. Smeared with \(g\otimes\cdots\otimes g\), it is an operator on \(\mathcal D_0\) and, by the same formula, on \(\mathcal D_1\) (source Theorem 5.8).

### Profile, switching function and sector

- A **profile** is a real \(\eta\in\mathcal S(\mathbb R^4)\) with \(\int d^4x\,\eta(x)=1\).
- A **switching function** is a real \(g\in\mathcal S(\mathbb R^4)\) with \(g(0)=1\). Its dilations are \(g_\epsilon(x)=g(\epsilon x)\) for \(0<\epsilon<1\).
- A **sector input** is a pair \((\varrho_0,\varrho_1)\) of compactly supported signed measures on \(H_m\) with finite total variation, \(\varrho_0(H_m)=0\) and \(\varrho_1(H_m)=1\). It defines the operator-valued measure \(\widehat\varrho=\varrho_0+Q\varrho_1\). Write \((d\rho-d\widehat\varrho)(p)=d\rho(p)-d\varrho_0(p)-Q\,d\varrho_1(p)\); its total mass is zero.

### Asymptotic current, Dollard modifier and cutoff series

For a real \(f\in\mathcal S(\mathbb R^4)\) and \(p=mv\in H_m\), the outgoing and incoming half-line currents are

\[
j_{\rm out/in}(f,p;x)=\int_{\mathbb R}d\tau\,\theta(\pm\tau)\,f(x-\tau v),
\qquad
j^\mu_{\rm out/in}(f,p;x)=v^\mu\,j_{\rm out/in}(f,p;x),
\]

with the upper sign for out. For a profile \(\eta\) they smear the current of a point charge of velocity \(v\) over the future, respectively the past, half of its world line. The asymptotic currents and the sector current are

\[
J^\mu_{\rm out/in}(\eta;x)=\int_{H_m}d\rho(p)\,j^\mu_{\rm out/in}(\eta,p;x),
\qquad
\underline J^\mu(\eta;x)=\int_{H_m}d\widehat\varrho(p)\,j^\mu_{\rm in}(\eta,p;x).
\]

For real \(f,f',g\in\mathcal S(\mathbb R^4)\) and \(p_1,p_2\in H_m\), the **Coulomb phase with cutoff** is

\[
\Phi_{\rm out/in}(f,f',g,p_1,p_2)
=\int d^4x\,d^4y\;g(x)\,g(y)\,D(x-y)\,j_{\rm out/in}(f,p_1;x)\,j_{\rm out/in}(f',p_2;y),
\qquad
D(x)=\frac{\delta(x^2)}{4\pi}.
\]

The distribution \(D\) is half the sum of the retarded and advanced fundamental solutions of the wave operator. The **Dollard modifiers** and the **sector operator** are

\[
S^{\rm as}_{\rm out/in}(\eta,g)
=\exp\!\Bigl(-ie\int d^4x\,g(x)\,J^\mu_{\rm out/in}(\eta;x)\,A_\mu(x)\Bigr)\,
\exp\!\Bigl(\frac{ie^2}{2}\int_{H_m\times H_m}{:}d\rho(p_1)\,d\rho(p_2){:}\;\frac{p_1\cdot p_2}{m^2}\,\Phi_{\rm out/in}(\eta,\eta,g,p_1,p_2)\Bigr),
\]

\[
R(\eta,g)=\exp\!\Bigl(-ie\int d^4x\,g(x)\,\underline J^\mu(\eta;x)\,A_\mu(x)\Bigr).
\]

The colons denote Wick ordering of the electron and positron operators. It removes the self-pairing of each particle: on a vector with massive momenta \(p_1,\ldots,p_n\) and charges \(q_i=\pm1\), the density integral acts as \(\sum_{i\neq j}q_iq_j\,(p_i\cdot p_j/m^2)\,\Phi_{\rm out/in}(\eta,\eta,g,p_i,p_j)\). Since \(j^\mu=v^\mu j\), the second exponent equals \(\tfrac{ie^2}{2}\int d^4x\,d^4y\,g(x)g(y)\,g_{\mu\nu}D(x-y)\,{:}J^\mu_{\rm out/in}(\eta;x)J^\nu_{\rm out/in}(\eta;y){:}\). Its sign is the same for out and in.

The **modified scattering series with cutoff** is

\[
S^T_{\rm mod}(\eta,g)
=R(\eta,g)\,S^{\rm as}_{\rm out}(\eta,g)\,S^T(g)\,S^{\rm as}_{\rm in}(\eta,g)\,R(\eta,g)^{-1}.
\]

Each coefficient \([e^n]S^T_{\rm mod}(\eta,g)\) is an operator on \(\mathcal D_1\supset\mathcal D_2\) (source Theorem 5.8). Its matrix elements between test vectors are therefore defined before any limit is taken.

### Profile intertwiner

Let \(f,f'\in\mathcal S(\mathbb R^4)\) be real with \(\int f=0\) or \(\int f'=0\), and let \(p_1\neq p_2\). Then the Coulomb phase has a limit

\[
\Phi_{\rm out/in}(f,f',p_1,p_2)=\lim_{\epsilon\downarrow0}\Phi_{\rm out/in}(f,f',g_\epsilon,p_1,p_2),
\]

which is the same for every switching function \(g\) (source Theorem 5.3(A) and its proof). For profiles \(\eta,\eta'\) define the kernels

\[
v^\mu(\eta',\eta,p,k)=\bigl(\widetilde\eta'(k)-\widetilde\eta(k)\bigr)\frac{p^\mu}{p\cdot k},
\qquad
v(\eta',\eta,p_1,p_2)=\int_{H_0}d\mu_0(k)\,
\bigl(\widetilde\eta'(k)\,\widetilde\eta(-k)-\widetilde\eta'(-k)\,\widetilde\eta(k)\bigr)
\frac{p_1\cdot p_2}{(p_1\cdot k)(p_2\cdot k)},
\]

the Weyl factor

\[
\begin{aligned}
V(\eta',\eta)
&=\exp\!\Bigl(e\int_{H_m}(d\rho-d\widehat\varrho)(p)\int_{H_0}d\mu_0(k)\,
\bigl(v^\mu(\eta',\eta,p,k)\,a_\mu^*(k)-\overline{v^\mu(\eta',\eta,p,k)}\,a_\mu(k)\bigr)\Bigr)\\
&\quad\times
\exp\!\Bigl(\frac{e^2}{2}\int_{H_m\times H_m}(d\rho-d\widehat\varrho)(p_1)\,(d\rho-d\widehat\varrho)(p_2)\;v(\eta',\eta,p_1,p_2)\Bigr),
\end{aligned}
\]

and the **profile intertwiners**

\[
V_{\rm out/in}(\eta',\eta)
=V(\eta',\eta)\,
\exp\!\Bigl(\pm\frac{ie^2}{2}\int_{H_m\times H_m}{:}d\rho(p_1)\,d\rho(p_2){:}\;
\frac{p_1\cdot p_2}{m^2}\,
\Phi_{\rm out/in}(\eta'-\eta,\eta'+\eta,p_1,p_2)\Bigr),
\]

with the upper sign for out and the lower sign for in. The density product is Wick ordered in the Coulomb factor and is the ordinary operator product in \(V\). Both kernels are finite, because \(\widetilde\eta'(k)-\widetilde\eta(k)\) and \(\widetilde\eta'(k)\,\widetilde\eta(-k)-\widetilde\eta'(-k)\,\widetilde\eta(k)\) vanish at \(k=0\). Each intertwiner is a formal power series in \(e\) whose coefficients map \(\mathcal D_2\) into itself. For \(s\) either out or in,

\[
V_s(\eta,\eta)=1,
\qquad
V_s(\eta,\eta')\,V_s(\eta',\eta'')=V_s(\eta,\eta''),
\qquad
V_s(\eta',\eta)^*=V_s(\eta,\eta')=V_s(\eta',\eta)^{-1}.
\]

These follow from the Baker–Campbell–Hausdorff formula, the antisymmetry \(v(\eta',\eta,p_1,p_2)=-v(\eta,\eta',p_1,p_2)\) and the symmetry \(\Phi_s(f,f',g,p_1,p_2)=\Phi_s(f',f,g,p_2,p_1)\).

The intertwiners compare the dressings of two profiles. At finite cutoff the definitions give the exact identity

\[
S^T_{\rm mod}(\eta',g)
=\bigl[R(\eta',g)\,S^{\rm as}_{\rm out}(\eta',g)\,S^{\rm as}_{\rm out}(\eta,g)^{-1}R(\eta,g)^{-1}\bigr]\;
S^T_{\rm mod}(\eta,g)\;
\bigl[R(\eta,g)\,S^{\rm as}_{\rm in}(\eta,g)^{-1}S^{\rm as}_{\rm in}(\eta',g)\,R(\eta',g)^{-1}\bigr].
\]

For \(g=g_\epsilon\), the two brackets tend to \(V_{\rm out}(\eta',\eta)\) and \(V_{\rm in}(\eta,\eta')\) coefficient by coefficient on \(\mathcal D_2\) as \(\epsilon\downarrow0\). The convergence is the content of the source's Theorem 5.10, proved there for the scalar model without sector measure; the [dated record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/109-qed-modified-scattering-adiabatic-limit-review-2026-11-15.md#source-inconsistency) explains the phases. The conjecture uses only the explicit formulas above.

### Conjecture

For every \(m>0\) and every sector input \((\varrho_0,\varrho_1)\), there exists a scheme \(T\) with the following three properties.

**(1) Adiabatic limit.** For every profile \(\eta\), every switching function \(g\), every integer \(n\geq0\) and all \(\Psi,\Psi'\in\mathcal D_2\), the limit

\[
B^{[n]}_\eta(\Psi,\Psi')
=\lim_{\epsilon\downarrow0}\,(\Psi\mid[e^n]S^T_{\rm mod}(\eta,g_\epsilon)\,\Psi')
\]

exists in \(\mathbb C\) and does not depend on \(g\).

**(2) Profile covariance.** For all profiles \(\eta,\eta'\), every \(n\geq0\) and all \(\Psi,\Psi'\in\mathcal D_2\),

\[
B^{[n]}_{\eta'}(\Psi,\Psi')
=\sum_{i+j+l=n}B^{[j]}_\eta\bigl([e^i]V_{\rm out}(\eta,\eta')\Psi,\;[e^l]V_{\rm in}(\eta,\eta')\Psi'\bigr).
\]

**(3) BRST compatibility.** For every profile \(\eta\), every \(n\geq0\) and all \(\Psi,\Psi'\in\mathcal D_2\),

\[
B^{[n]}_\eta(Q_{\rm BRST}\Psi,\Psi')=B^{[n]}_\eta(\Psi,Q_{\rm BRST}\Psi').
\]

Each \(B^{[n]}_\eta\) is a sesquilinear form on \(\mathcal D_2\), and \(S_{\rm mod}(\eta)=\sum_ne^nB^{[n]}_\eta\) is a formal power series of such forms. For operators \(A,B\) on \(\mathcal D_2\), the product \(A\,S\,B\) of a form \(S\) with operators denotes the form \((\Psi,\Psi')\mapsto S(A^*\Psi,B\Psi')\). Since \(V_{\rm out}(\eta',\eta)^*=V_{\rm out}(\eta,\eta')\), property (2) reads

\[
S_{\rm mod}(\eta')=V_{\rm out}(\eta',\eta)\,S_{\rm mod}(\eta)\,V_{\rm in}(\eta,\eta').
\]

Property (3) says that \(S_{\rm mod}(\eta)\) commutes with \(Q_{\rm BRST}\) as a form. It implies BRST descent: on \(\mathcal D_2\cap\operatorname{Ker}Q_{\rm BRST}\cap\operatorname{Ker}Q_{\rm gh}\), the value \(B^{[n]}_\eta(\Psi,\Psi')\) depends only on the classes of \(\Psi\) and \(\Psi'\) in \(\mathcal D_2^{\rm phys}\).

The scheme is chosen **before** the profile, the switching function, the order and the test vectors. It is one consistent family of time-ordered products at all orders. It may depend on \(m\) and on the sector input, but it cannot be adjusted for each cutoff or matrix element. No scheme common to all sector inputs is asserted. The limit is taken separately for each coefficient and each pair of test vectors, after the modified series has been formed. All three properties are conclusions; none is assumed in order to prove another.

**Precision A.** The state space, pairing, test domain, class of schemes, cutoff series, limit, intertwiners and order of quantifiers are fixed. Existence of the limits, their independence of the switching function, profile covariance and BRST compatibility are conclusions to prove.

**Scope: scattering clauses of an original conjecture.** The proposition is the QED scattering part of [Duch, 1906.00940v3, Conjecture 5.12](https://arxiv.org/html/1906.00940v3#S5.SS5), with the intertwiners fixed by the formulas above. The interacting-field clauses of that conjecture and its scalar model are excluded. The statement concerns formal perturbation theory in Feynman gauge.

## Existing baseline and remaining advance

[Theorem 6.1 of the source](https://arxiv.org/html/1906.00940v3#S6) treats the first two orders. For \(\Psi\in\mathcal D_1\), the first-order coefficient \([e^1]S^T_{\rm mod}(\eta,g_\epsilon)\Psi\) tends to zero in norm for every scheme. The second-order coefficient converges in norm when the scheme satisfies three normalization conditions (6.2) on the vacuum bubble, the vacuum polarization and the electron self-energy. The first- and second-order BRST remainders (6.4) also have limits, which gives BRST compatibility at these orders. The proofs are written for a companion scalar model and adapted to QED. They treat each first- and second-order process separately and contain no all-order argument. At second order, the [reviewed calculation](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/109-qed-modified-scattering-adiabatic-limit-review-2026-11-15.md#reviewed-result) agrees with profile covariance as stated here for one family of profiles and test vectors. It is a consistency check, not a proof of that clause.

The [Duch–Dybalski review, 2307.06114v1, Sections 4.3 and 5](https://arxiv.org/html/2307.06114v1) distinguishes the controlled first two orders from the all-order task and leaves the latter for future work. The nearest results have different conclusions:

- [Duch, 1801.10147v2](https://arxiv.org/abs/1801.10147v2) establishes weak adiabatic limits for Wightman and Green functions, including QED. Vacuum-correlator limits do not supply the charged scattering-form limits above.
- [Prabhu–Satishchandran, 2402.18637v2](https://arxiv.org/html/2402.18637v2) constructs an algebraic infrared-finite scattering framework from asymptotic algebras and their evolution, with generalized completeness conditions. It does not establish this Epstein–Glaser cutoff-removal statement or identify its all-order coefficients with the algebraic amplitudes.
- [Wawrzycki's Hida-operator interacting-field result](https://doi.org/10.4213/tmf10176) addresses a different field and domain formulation. It does not assert convergence of these Dollard-modified scattering forms on \(\mathcal D_2\), and no equivalence theorem supplying the missing implication was located.
- The restrictions on Faddeev–Kulish constructions in [Prabhu–Satishchandran–Wald, 2203.14334](https://arxiv.org/abs/2203.14334) concern, in particular, massless charged matter and gravity. They do not directly refute the massive-electron statement above.

The remaining advance is the all-order statement: one scheme for which every coefficient has a switching-independent limit on \(\mathcal D_2\), with profile covariance and BRST compatibility at every order. The normalization conditions proposed in the source's comments, equations (5.102)–(5.106), may supply a proof strategy. They are not added here as a uniqueness conjecture or as a stronger fixed prescription.

## Current significance

**Pure theoretical physics: Tier 2, lower.** Range: Tier 2 lower–upper; medium confidence. The remaining advance is a controlled perturbative scattering construction in a central gauge theory with long-range interactions, including a coherent charged-sector and gauge-invariance prescription. It would establish that this concrete replacement for free asymptotic scattering works beyond the low-order baseline. The rating does not credit first discovery of soft factorization, the practical success of inclusive cross sections, or an all-purpose solution of the infrared problem. Those facts and neighboring algebraic frameworks already belong to the baseline.

**Mathematics: Tier 2, upper.** Range: Tier 2 lower–upper; medium confidence. The result would give an all-order existence theorem for a fixed family of renormalized scattering forms and compatible gauge quotients, linking distributional renormalization with long-range scattering. Its mathematical contribution is construction of the specified object beyond existing finite-order and vacuum-correlator results. It is not a construction of nonperturbative four-dimensional QED or a complete scattering theory on Hilbert space.

These assess affirmative completion of the present proposition. A negative answer should be assessed by the obstructed clause and mechanism: failure of this scheme class or modifier need not invalidate other dressed-scattering constructions, QED, or infrared-safe observables. The reviewed refutation of the earlier statement of this entry is not assigned these ratings.

## Well-posedness and open-status check

The cutoff series is built from the free fields, an arbitrary allowed scheme and explicit operators, and it is defined before the limit. No infrared-finite answer is inserted into its definition. Each property in the conjecture can be tested without choosing a further dynamics, dressing prescription or asymptotic identification.

The order of quantifiers closes a loophole. Repairing each finite list of tests with a different normalization does not produce a single scheme that works for all tests. Conversely, divergence in one poorly normalized scheme is not a counterexample. A disproof must exhibit one mass and one sector input for which **every** scheme fails at least one of the three properties.

The limit is taken coefficient by coefficient. It is not a sum over perturbative orders, and it is not a strong or weak operator limit on Hilbert space: the proposition asks for the displayed values on pairs of test vectors and for their identities. No continuity topology on \(\mathcal D_2\) is imposed. The test domain excludes neighbourhoods of coincident massive momenta, where the Coulomb phase is singular. Replacing it by arbitrary Fock vectors would change the assertion.

Profile covariance differs from independence of the switching function. Two profiles label different realizations related by the intertwiners, and their forms need not be equal; the switching function must disappear from the limit at fixed profile and sector. The asymptotic states keep the charged-sector interpretation of the construction, so the auxiliary Fock space does not impose a Wigner mass-shell interpretation of the electron.

BRST compatibility is a separate requirement. Existence of the scalar limits does not justify moving the unbounded BRST charge through them. Comment (8) after the source's conjecture identifies the estimates on derivative switching terms that would control the BRST remainder; they are proved only through second order.

An affirmative result would not establish summability in \(e\), a nonperturbative unitary scattering operator, asymptotic completeness, or the interacting-field part of the source's conjecture. Equality with a particular prescription for inclusive cross sections is also a distinct comparison.

**Supported open.** The source states the scattering assertion as a conjecture, and the Duch–Dybalski review leaves the all-order task for future work. The literature check of 2026-10-26 covered the source identifier and title, the author, Dollard and modified-scattering terms, all-order QED adiabatic limits and recent infrared-finite scattering claims. It located no matching all-order proof or counterexample. The check compares statement scope and does not verify the complete proofs of the alternatives listed above. On 2026-11-15 arXiv still listed 1906.00940v3 and 2307.06114v1 as the latest versions, and a bounded search located no erratum. Supported open is a literature assessment through these dates, not a guarantee against unpublished work. The November 15 review was not a new exhaustive literature search.

The definitions above are self-contained. The corresponding passages of the source are Section 2.2 for the scheme, Section 3.2 for the free fields and the BRST charge, Section 5.4 for the domains, Definitions 5.1–5.7 for the profile, Coulomb phase, modifiers, sector and cutoff series, Definition 5.9 for the intertwiners, and Conjecture 5.12. The earlier statement of this entry fixed these objects by reference to the printed source. That statement, its reviewed order-\(e^2\) refutation and the printed formulas that the definitions above do not follow are retained in the [dated record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/109-qed-modified-scattering-adiabatic-limit-review-2026-11-15.md).

## Relation to existing targets

This target fixes an actual perturbative gauge-theory construction and its infrared limit. It differs from [#61's high-energy S-matrix axioms](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/problems/61-froissart-growth-elastic-unitarity.md) and from bootstrap amplitude classification. No additional stable subproblem is assigned to the source's interacting-field clause or the inclusive-cross-section comparison.

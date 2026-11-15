# Exact source comparison

Date: 2026-11-15. Prepared by Lacia for Owner. Line numbers refer to the pinned files, not rendered HTML.

## Source domain

```text
1384: The domain $\cD_1$ consists of linear combinations of states $\Psi$ given by~\eqref{eq:state_psi} such that
1385: \begin{equation}
1386:  h(p_1,\ldots,p_n,k_1,\ldots,k_m) =H(\vec{p}_1,\ldots,\vec{p}_n,k_1^0,\hat{k}_1,\ldots,k_m^0,\hat{k}_m) 
1387: \end{equation}
1388: for some $H\in \cS(\R^{3n}\times(\R\times S^2)^m)$, where $\hat{k}=\vec{k}/|\vec{k}|$. By definition, the space $\cS(\R^{3n}\times(\R\times S^2)^m)$ consists of smooth functions $H\in C^\infty(\R^{3n}\times(\R\times S^2)^m)$ such that the Schwartz seminorms of the functions $$\R^{3n}\times\R^m\ni (\vec{p}_1,\ldots,\vec{p}_n,k^0_1,\ldots,k_m^0)\mapsto H(\vec{p}_1,\ldots,\vec{p}_n,k^0_1,\hat{k}_1,\ldots,k_m^0,\hat{k}_m)$$ are uniformly bounded for $\hat{k}_1,\ldots,\hat{k}_m\in(S^2)^m$. We have $\cD_1\supsetneq \cD_0$. An example of $\Psi\in\cD_1$, $\Psi\notin \cD_0$ is $\Psi = \int\mHO{k} \frac{\F{\eta}(k)}{p\cdot k} |k)$, where $\F{\eta}\in\cS(\R^4)$, $\F{\eta}(0)=0$ and $p\in\Hm$ is fixed. 
1389: 
1390: We will also need the domain $\cD_2$ which consists of those states belonging to $\cD_1$ whose wave functions vanish when the momenta of any pair of massive particles are sufficiently close to each other. More precisely, the domain $\cD_2$ consists of the states from $\cD_1$ whose wave functions $h$ are supported away from
1391: % is  given by 
1392: % \begin{multline}\label{eq:dom_2}
1393: %  \cD_2:=\Span_\C\bigg\{\! \int\mHm{p_1}\ldots\mHm{p_n}\mHO{k_1}\ldots\mHO{k_m}\,
1394: %  h(\vec{p}_1,\ldots,\vec{p}_n,k^0_1,\hat{k}_1,\ldots,k_m^0,\hat{k}_m)
1395: %  \\
1396: %  \times
1397: %  \,|p_1,\ldots,p_n,k_1,\ldots,k_m)\,:
1398: %  \\
1399: %  ~n,m\in\N_0,~h\in \cS(\R^{3n}\times(\R\times S^2)^m),~\supp\,h\cap \left(\Xi_n \times (\R\times S^2)^m\right) = \emptyset \bigg\}.
1400: % \end{multline}
1401: \begin{equation}
1402:  \{ (p_1,\ldots,p_n,k_1,\ldots,k_m)\,:\, \exists_{i\neq j} p_i=p_j \}.
1403: \end{equation}
1404: It holds $\cD_1 \supsetneq \cD_2$. The domains $\cD_2$ and $\cD_0$ are not comparable.
1405: 
1406: The above definitions of the domains $\cD_1$, $\cD_2$ can be adapted in a natural way to the case of QED. The distinction between massive and massless particles in the definitions above remains the same. However, one has to keep in mind the fact that in QED there are more types of massless particles (four polarizations of photons and two types of ghosts) as well as massive particles (two spin polarizations of electrons and positrons). Moreover, since ghosts as well as electrons and positrons are fermions the wave functions are assumed to be antisymmetric under permutations of the momenta of these particles. 
1407: 
1408: Finally, let us note that the domains $\cD_0$, $\cD_1$, $\cD_2$ are invariant under the action of the standard Fock representation of the Poincar{\'e} group $U(a,\Lambda)$ as well as the free BRST charge $Q_\mathrm{BRST}$ and the free ghost charge $Q_{\mathrm{gh}}$.
```

## Source intertwiner and analytic statement

```text
1242: (A) Let $\eta,\eta'\in\cS(\R^4)$. If $\int\rd^4x\,\eta(x)=0$ or $\int\rd^4x\,\eta'(x)=0$, then for $p_1,p_2\in\Hm$, $p_1\neq p_2$, the pointwise limit
1243: \begin{equation}\label{eq:phi_finite}
1244:  \Phi_{\rout/\rin}(\eta,\eta',p_1,p_2) :=\lim_{\epsilon\searrow0}\,\Phi_{\rout/\rin}(\eta,\eta',g_\epsilon,p_1,p_2)
1245: \end{equation}
1246: exists. For any $\eta\in\cS(\R^4)$ it holds
1247: \begin{equation}\label{eq:phi_finite_trans}
1248:  \Phi_{\rout/\rin}(\eta-\eta_a,\eta+\eta_a,p_1,p_2) =0,
1249: \end{equation}
1250: where $\eta_a(x)=\eta(x-a)$, $a\in\R^4$. Let $h\in\cS(\Hm\times\Hm)$ with support outside the diagonal. The functions 
1251: \begin{equation}
1252:  \Hm\times\Hm\ni(p_1,p_2)\mapsto h(p_1,p_2)\Phi_{\rout/\rin}(\eta,\eta',p_1,p_2) \in\C
1253: \end{equation}
1254: belong to the Schwartz class. 
1578: \begin{multline}\label{eq:dfn_intertwiner_V}
1579:  V(\eta',\eta) 
1580:  := 
1581:  \exp\left(e \int_{H_0\times\Hm} (\rd\rho-\rd\hat\varrho)(p)\,\mHO{k}
1582:  \left( v^\mu(\eta',\eta,p,k)\, a_\mu^*(k) - \mathrm{h.c.}\right)
1583:   \right)
1584:  \\
1585:  \times 
1586:  \exp\left(-\frac{e^2}{2}\int_{\Hm\times\Hm}(\rd\rho-\rd\hat\varrho)(p_1)\,(\rd\rho-\rd\hat\varrho)(p_2)\,v(\eta',\eta,p_1,p_2)\right) 
1587: \end{multline}
1588: and
1589: \begin{equation}
1590: \begin{gathered}
1591:  v^\mu(\eta',\eta,p,k) := (\F{\eta}'(k)-\F{\eta}(k)) \frac{p^\mu}{p\cdot k},
1592:  \\
1593:  v(\eta',\eta,p_1,p_2) :=\int\mHO{k}
1594:  \left(\F{\eta}'(k)\F{\eta}(-k)-\F{\eta}'(-k)\F{\eta}(k)\right)
1595:  g_{\mu\nu}
1596:  \frac{p_1^\mu}{p_1\cdot k} 
1597:  \frac{p_2^\nu}{p_2\cdot k}.
1598: \end{gathered}
1599: \end{equation} 
1600: In the case of the scalar model the intertwining operators are defined by the same formulas with $a^\#_\mu(k)$ replaced by $a^\#(k)$, $g_{\mu\nu}$ with $-1$, $p_1\cdot p_2/\mass^2$ with $-1$, $p^\mu/p\cdot k$ with $\mass/p\cdot k$ and $\rho(p)=1/(2\mass)\,b^*(p)b(p)\,\mHm{p}$.
1601: \end{dfn}
1602: \begin{thm}\label{thm:intertwiners}
1603: The expression~\eqref{eq:dfn_intertwiner} defines the intertwining operator as a unitary operator $V_{\rout/\rin}(\eta',\eta)\in B(\cH)$ and as a formal power series $V_{\rout/\rin}(\eta',\eta) \in L(\cD_2)\llbracket e\rrbracket$. For every profiles $\eta,\eta',\eta''$ it holds
1604: \begin{equation}\label{eq:intertwiners_properties}
1605: \begin{gathered}
1606:  V_{\rout/\rin}(\eta,\eta)=\id,~~~V_{\rout/\rin}(\eta,\eta')V_{\rout/\rin}(\eta',\eta'')=V_{\rout/\rin}(\eta,\eta''),
1607:  \\
1608:  V_{\rout/\rin}(\eta,\eta')^*=V_{\rout/\rin}(\eta,\eta')^{-1}=V_{\rout/\rin}(\eta',\eta)
1623: Moreover, in the case of QED $V_{\rout/\rin}(\eta',\eta)$ commutes with the electric charge and BSRT operator. The above identities hold true if the intertwining operators $V_{\rout/\rin}(\eta',\eta)$ are understood as elements of $B(\cH)$ or $L(\cD_2)\llbracket e\rrbracket$.
1624: \end{thm}
1625: Note that generically $V_{\rout/\rin}(\eta,\eta')\Psi\notin \cD\llbracket e\rrbracket$ with $\cD\in\{\cD_0,\cD_1\}$ even for very regular states $\Psi$. 
1636: be families of functions parametrized by $\epsilon\in[0,1]$. Suppose that for all $\epsilon\in[0,1]$ and all $f\in\cS(\Hm)$, $h\in\cS(\Hm\times\Hm)$ such that $h$ is supported outside the diagonal the functions
1637: \begin{equation}\label{eq:lem_intertwiners_assumptions1}
1638: \begin{gathered}
1639:  \Hm\times(\R\times S^2)\ni(p,k^0,\hat k)\mapsto f(p) v_\epsilon(p,k^0,\hat k)\in\C,
1640:  \\
1641:  \Hm\ni p \mapsto f(p) u_\epsilon(p) \in \R,
1642:  \\
1643:  \Hm\times\Hm\ni(p_1,p_2)\mapsto h(p_1,p_2) w_\epsilon(p_1,p_2) \in \R
1644: \end{gathered}
1645: \end{equation}
1646: belong to the Schwartz class and their absolute values are bounded by some Schwartz functions independent of $\epsilon$. Moreover, assume that
1664: For each $\epsilon\in[0,1]$ the above expression defines a unitary operators in $B(\cH)$ and a formal power series in $L(\cD_2)\llbracket e\rrbracket$. It holds
1665: \begin{equation}
1666:  \lim_{\epsilon\searrow0}\,V_\epsilon \Psi=V_0\Psi
1667: \end{equation}
1668: for arbitrary $\Psi\in\cH$ when the above limit is considered in the sense of $B(\cH)$ and for arbitrary $\Psi\in\cD_2$ when the above limit is considered in the sense of $L(\cD_2)\llbracket e\rrbracket$.
```

## Atlas before rewrite

```text
9: **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**
10: 
11: [Admission audit](../records/broad-expansion-third-admission-audit-2026-10-26.md) · [Initial screening, S03](../records/hep-th-broad-expansion-screening-2026-10-23.md) · [Evaluation criteria](../evaluation-criteria-v2-2026-09-28.md)
12: 
13: ## Fixed proposition
14: 
15: Scope: the **scattering subproblem of an original conjecture**, specifically the QED scattering clauses of [Duch, 1906.00940v3, Conjecture 5.12](https://arxiv.org/html/1906.00940v3#S5.SS5). The interacting-field clauses are excluded. The model is four-dimensional Minkowski QED with electron mass \(m>0\) and massless photons, in the source's Feynman-gauge BRST formulation. The coupling is a formal variable.
16: 
17: The following source definitions are normative, with v3 fixed throughout:
18: 
19: | Object | Exact definition |
20: | --- | --- |
21: | Allowed renormalization scheme \(T\) | Section 2.2, axioms A.1–A.10, with the stated fermionic conventions |
22: | Switching and cutoff independence | Section 2.4, equation (2.23) and its definition of the adiabatic limit |
23: | Free space, pairing and BRST quotient | Section 3.2 |
24: | Test-state domain \(\mathcal D_2\) | Section 5.4, equations (5.53)–(5.55), including the QED particle species and statistics |
25: | Profiles \(\eta\) and sector data \(\widehat\varrho\) | Definitions 5.1 and 5.5–5.6 |
26: | Modified cutoff scattering series \(S^T_{\rm mod}\) | Definitions 5.4, 5.6–5.7, especially (5.66) |
27: | Profile intertwiners \(V_{\rm out/in}\) | Definition 5.9 |
28: 
29: In particular, the sector input comprises two compactly supported finite signed measures on the positive mass hyperboloid, with \(\varrho_0(H_m)=0\), \(\varrho_1(H_m)=1\), and \(\widehat\varrho=\varrho_0+Q\varrho_1\); \(Q\) is the electric-charge operator. A profile is real Schwartz with integral one. A switching function is real Schwartz with \(g(0)=1\), and \(g_\epsilon(x)=g(\epsilon x)\).
30: 
31: **Conjecture.** For each \(m>0\) and each admissible sector input, there exists one complete scheme \(T\) such that, for all profiles \(\eta\), all switching functions \(g\), every integer \(n\geq0\), and every \(\Psi,\Psi'\in\mathcal D_2\), the finite limit
32: 
33: \[
34:  B^{[n]}_{\eta}(\Psi,\Psi')
35:  =\lim_{\epsilon\downarrow0}
36:  (\Psi\mid [e^n]S^T_{\rm mod}(\eta,g_\epsilon)\Psi')
37: \]
38: 
39: exists and is independent of \(g\). The resulting formal sesquilinear forms obey the scattering identity (5.94) and the BRST descent assertion (5.95), restricted to \(S_{\rm mod}\).
40: 
41: For explicit interpretation, the profile identity is
42: 
43: \[
44: S_{\rm mod}(\eta')
45: =V_{\rm out}(\eta',\eta)S_{\rm mod}(\eta)V_{\rm in}(\eta,\eta'),
46: \]
47: 
48: as an identity of formal forms, where the factors act by pullback on test vectors. BRST descent means that the form on BRST-closed test states depends only on their physical equivalence classes in the specified quotient. The source's form-commutation clause is also retained. These are requirements of the conjecture, not extra assumptions used to prove convergence.
49: 
50: The existential scheme is fixed **before** choosing the profile, cutoff shape, order or states. It is one compatible sequence of time-ordered products through all orders. Its coefficients may depend on the fixed theory and sector input; they cannot be adjusted anew for each cutoff or matrix element. No scheme common to every sector is asserted.
51: 
52: ## Well-posedness audit
53: 
```

## Fable revision and authoritative input

```text
119: ### Test domain
120: 
121: A vector has **definite particle content** if
122: 
123: \[
124: \Psi=\int\prod_{i=1}^n d\mu_m(p_i)\prod_{j=1}^l d\mu_0(k_j)\;
125: h(p_1,\ldots,p_n,k_1,\ldots,k_l)\;
126: X_1^*(p_1)\cdots X_n^*(p_n)\,Y_1^*(k_1)\cdots Y_l^*(k_l)\,\Omega,
127: \]
128: 
129: where each \(X_i^*\) is one of \(b^*(\sigma,\cdot)\), \(d^*(\sigma,\cdot)\) and each \(Y_j^*\) is one of \(a_\mu^*\), \(c_a^*\). The domain \(\mathcal D_1\) is the linear span of such vectors, over all \(n,l\geq0\) and all species, whose wave functions have the form
130: 
131: \[
132: h(p_1,\ldots,p_n,k_1,\ldots,k_l)=F(\vec p_1,\ldots,\vec p_n,k_1^0,\hat k_1,\ldots,k_l^0,\hat k_l),
133: \qquad
134: \hat k=\vec k/|\vec k|.
135: \]
136: 
137: Here \(F\) is a smooth function on \(\mathbb R^{3n}\times(\mathbb R\times S^2)^l\) whose Schwartz seminorms in \((\vec p_1,\ldots,\vec p_n,k_1^0,\ldots,k_l^0)\) are bounded uniformly in \((\hat k_1,\ldots,\hat k_l)\). The **test domain** \(\mathcal D_2\subset\mathcal D_1\) is the span of those vectors whose wave function vanishes on a neighbourhood of the coincidence set
138: 
139: \[
140: \{(p_1,\ldots,p_n,k_1,\ldots,k_l):\ p_i=p_j\text{ for some }i\neq j\}.
141: \]
142: 
143: The condition applies to every pair of massive particles: two electrons, two positrons, or one of each. Photon and ghost momenta are unrestricted; a wave function need not vanish at \(k=0\) and may depend on the direction \(\hat k\) there. Both domains are invariant under \(Q_{\rm BRST}\) and \(Q_{\rm gh}\), so \(\mathcal D_2^{\rm phys}\) is defined.
281: with the upper sign for out and the lower sign for in. The density product is Wick ordered in the Coulomb factor and is the ordinary operator product in \(V\). Both kernels are finite, because \(\widetilde\eta'(k)-\widetilde\eta(k)\) and \(\widetilde\eta'(k)\,\widetilde\eta(-k)-\widetilde\eta'(-k)\,\widetilde\eta(k)\) vanish at \(k=0\). Each intertwiner is a formal power series in \(e\) whose coefficients map \(\mathcal D_2\) into itself. For \(s\) either out or in,
282: 
283: \[
284: V_s(\eta,\eta)=1,
285: \qquad
286: V_s(\eta,\eta')\,V_s(\eta',\eta'')=V_s(\eta,\eta''),
287: \qquad
288: V_s(\eta',\eta)^*=V_s(\eta,\eta')=V_s(\eta',\eta)^{-1}.
289: \]
290: 
291: These follow from the Baker–Campbell–Hausdorff formula, the antisymmetry \(v(\eta',\eta,p_1,p_2)=-v(\eta,\eta',p_1,p_2)\) and the symmetry \(\Phi_s(f,f',g,p_1,p_2)=\Phi_s(f',f,g,p_2,p_1)\).
306: For every \(m>0\) and every sector input \((\varrho_0,\varrho_1)\), there exists a scheme \(T\) with the following three properties.
307: 
308: **(1) Adiabatic limit.** For every profile \(\eta\), every switching function \(g\), every integer \(n\geq0\) and all \(\Psi,\Psi'\in\mathcal D_2\), the limit
309: 
310: \[
311: B^{[n]}_\eta(\Psi,\Psi')
312: =\lim_{\epsilon\downarrow0}\,(\Psi\mid[e^n]S^T_{\rm mod}(\eta,g_\epsilon)\,\Psi')
313: \]
314: 
315: exists in \(\mathbb C\) and does not depend on \(g\).
316: 
317: **(2) Profile covariance.** For all profiles \(\eta,\eta'\), every \(n\geq0\) and all \(\Psi,\Psi'\in\mathcal D_2\),
318: 
319: \[
320: B^{[n]}_{\eta'}(\Psi,\Psi')
321: =\sum_{i+j+l=n}B^{[j]}_\eta\bigl([e^i]V_{\rm out}(\eta,\eta')\Psi,\;[e^l]V_{\rm in}(\eta,\eta')\Psi'\bigr).
322: \]
323: 
324: **(3) BRST compatibility.** For every profile \(\eta\), every \(n\geq0\) and all \(\Psi,\Psi'\in\mathcal D_2\),
325: 
326: \[
327: B^{[n]}_\eta(Q_{\rm BRST}\Psi,\Psi')=B^{[n]}_\eta(\Psi,Q_{\rm BRST}\Psi').
328: \]
329: 
330: Each \(B^{[n]}_\eta\) is a sesquilinear form on \(\mathcal D_2\), and \(S_{\rm mod}(\eta)=\sum_ne^nB^{[n]}_\eta\) is a formal power series of such forms. For operators \(A,B\) on \(\mathcal D_2\), the product \(A\,S\,B\) of a form \(S\) with operators denotes the form \((\Psi,\Psi')\mapsto S(A^*\Psi,B\Psi')\). Since \(V_{\rm out}(\eta',\eta)^*=V_{\rm out}(\eta,\eta')\), property (2) reads
331: 
332: \[
333: S_{\rm mod}(\eta')=V_{\rm out}(\eta',\eta)\,S_{\rm mod}(\eta)\,V_{\rm in}(\eta,\eta').
334: \]
335: 
336: Property (3) says that \(S_{\rm mod}(\eta)\) commutes with \(Q_{\rm BRST}\) as a form. It implies BRST descent: on \(\mathcal D_2\cap\operatorname{Ker}Q_{\rm BRST}\cap\operatorname{Ker}Q_{\rm gh}\), the value \(B^{[n]}_\eta(\Psi,\Psi')\) depends only on the classes of \(\Psi\) and \(\Psi'\) in \(\mathcal D_2^{\rm phys}\).
337: 
338: The scheme is chosen **before** the profile, the switching function, the order and the test vectors. It is one consistent family of time-ordered products at all orders. It may depend on \(m\) and on the sector input, but it cannot be adjusted for each cutoff or matrix element. No scheme common to all sector inputs is asserted. The limit is taken separately for each coefficient and each pair of test vectors, after the modified series has been formed. All three properties are conclusions; none is assumed in order to prove another.
```

## Rewrite provenance

```text
38: | D_1, D_2 | (5.53)–(5.55), TeX 1384–1406 | As printed; "supported away from" read as vanishing on a neighbourhood |
```


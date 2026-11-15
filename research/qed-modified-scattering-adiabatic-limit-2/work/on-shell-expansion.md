# On-shell expansion and the independently switched kernel

This is a new primary-literature route to the self-ray and hard-kernel problem. The applicability analysis and deductions below are **awaiting independent review**. None of the sources inspected supplies the required independently switched QED remainder theorem. There is useful structure to import, especially the injection-preserving heavy-line expansion and the organization by hard subgraphs, but the needed boundary-value estimate remains a separate task.

## Required statement

At a fixed perturbative order, the relevant proper electron coefficient is a joint distribution of the form

\[
U_\epsilon(p;A)=t_n(p+\epsilon A_1,\epsilon A_2,\ldots,\epsilon A_{n-1}),
\qquad p^2=m^2,\quad p^0>0.
\]

The total injection \(B\) of an attached serial electron propagator is an additional independent coordinate after a linear change of the vertex momenta. Its leading factor is \(\epsilon^{-1}(2p\cdot B+i0)^{-1}\). The sought comparison must therefore retain all \(A_j\), together with the same causal prescriptions, before attaching the serial propagator. An ordinary translation-invariant self-energy is only a restriction of this problem.

A sufficient local form of the missing comparison would be

\[
U_\epsilon-U^{\rm ray}_\epsilon-J_\epsilon
=O_{\mathcal D'(A)}\!\left(\epsilon^{1+\alpha}(1+|\log\epsilon|)^N\right),
\qquad \alpha>0,
\tag{1}
\]

after the relevant mass subtraction, where \(J_\epsilon\) is the explicitly matched local jet. On each compact test support, the \(O\)-constant must be controlled by finitely many test seminorms, locally uniformly in the massive momentum and in the remaining graph parameters. Tensoring with an independent serial denominator then leaves a positive power of \(\epsilon\). For an insertion into another singular graph, one additionally needs the corresponding joint or differentiated estimate in the parameters shared with that graph. A fixed-\(A\) asymptotic formula does not imply (1).

For the full Schwartz problem, a polynomially weighted version of the seminorm bound is needed. A theorem merely identifying powers and logarithms in a dimensionally regularized integral neither gives this bound nor identifies the finite switching-dependent coefficient.

## Primary source

### Massive on-shell expansion

[Smirnov, hep-th/9608151v2](https://arxiv.org/abs/hep-th/9608151), §§2–3, equations (1)–(7), considers large masses and large external on-shell momenta, with other momenta and masses small. The stated kinematics are nonexceptional and exclude additional heavy partial-sum shells. The text's unrestricted subset wording must be read with its immediately specified external shells excepted; it is not a usable hypothesis for arbitrary threshold intersections.

Its asymptotically irreducible subgraph contains every heavy line, connects the large external vertices, and becomes 1PI with respect to light lines after those vertices are identified. The subtraction factorizes over 1PI components and heavy cut lines. For a cut line with momentum \(Q_i+k_l\), equation (5) expands \(k_l^2\) while retaining \(2Q_i\cdot k_l+i0\); \(k_l\) explicitly includes small external momenta as well as loop momenta. Equation (7) follows from the proposed remainder operation and a Zimmermann identity. The paper supplies no joint real-small-momentum distribution-seminorm remainder estimate.

[Smirnov, hep-ph/9708423](https://arxiv.org/abs/hep-ph/9708423), pp. 1–3, restates this formula and evaluates a two-loop on-shell example. It adds no such remainder theorem. The Sudakov material concerns a different, massless-shell limit; the earlier paper's footnote 2 explicitly limits its stated Sudakov prescription's established applicability to two loops.

### The older rigorous remainder theorem

[Smirnov, Commun. Math. Phys. 134 (1990) 109–137](https://doi.org/10.1007/BF02102092), §3 pp. 114–118 and §5, really proves a remainder estimate. The [author-associated full-text copy](https://www.academia.edu/25050131/Asymptotic_expansions_in_limits_of_large_momenta_and_masses) makes a critical distinction explicit: analytically regularized amplitudes may be tempered distributions in the **large** momenta, whereas the **small** momenta remain nonexceptional Euclidean parameters. In the dimensional-regularization formulation both momentum classes are treated in the nonexceptional Euclidean domain. The theorem on p. 117 controls a short-distance remainder in the variables Fourier-dual to the large momenta, with arbitrarily improved power after oversubtraction; §§4–5 handle regulator poles and their cancellation.

This theorem is stronger than a fixed-point formal Taylor formula but has the wrong distribution variables for (1). It does not authorize restriction of the large momentum to a massive shell or continuation of the small-momentum estimate across arbitrary real threshold configurations. No such transfer is inferred here.

### Pair-threshold expansion

[Beneke–Smirnov, hep-ph/9711391](https://arxiv.org/abs/hep-ph/9711391), §§2–3, treats a massive pair near \(q^2=4m^2\), organizing hard, soft, potential, and ultrasoft regions. Dimensional or analytic regularization is essential to the prescription's integration over complete momentum domains. The authors expressly say on p. 14 that they do not give a mathematical proof of the general construction. The forest and remainder formulas (42)–(46), and matching formulas (56)–(57), must be read with that qualification. They provide a useful construction strategy, not a proved version of (1). Its threshold geometry also differs from a single massive ray carrying arbitrary vertex injections.

### Wide-angle region classification

Two distinct references were conflated in the initial lead:

* [Gardi, Herzog, Jones, Ma, and Schlenk, JHEP07(2023)197, arXiv:2211.14845](https://arxiv.org/abs/2211.14845), is titled *The on-shell expansion: from Landau equations to the Newton polytope*. It treats massless propagators and generic wide-angle kinematics as selected external virtualities approach zero. Theorem 4 and equation (5.8) establish virtuality factorization for jet-pairing soft regions. The conclusion, pp. 56–57, separately leaves a general proof of completeness and convergence of the expansion open.
* [Yao Ma, JHEP09(2024)197, arXiv:2312.14012](https://arxiv.org/abs/2312.14012), is titled *Identifying regions in wide-angle scattering via graph-theoretical approaches*. The theorem in §3.5, p. 81, classifies endpoint region vectors. Soft-expansion completeness in §4.5 remains a conjecture. Its soft external legs are lightlike; the combined extension in §4.6 is still restricted to massless graphs. The heavy-to-light expansion of §5 instead scales a small mass relative to a hard mass. Section 6, p. 132, distinguishes region identification from a proof of the integral expansion.

Neither theorem applies to a fixed positive electron mass with arbitrary timelike, spacelike, and exceptional source injections. More fundamentally, classifying candidate regions supplies no estimate for their summed distributional remainder.

### Conditional overlap identity

[Jantzen, arXiv:1111.2589](https://arxiv.org/abs/1111.2589), §3, gives a useful inclusion–exclusion expression retaining overlap contributions, equation (3.22). Its hypotheses include a covering by expansion domains, local absolute convergence, commuting expansions, existence of the regularized integrals, and convergence of the integrated expansions; the summation-interchange issue is discussed on pp. 17–18. This framework can guide the overlap accounting in a local self-ray forest. It does not verify those assumptions for the Minkowski boundary values in (1), so it cannot replace the missing estimate.

### Heavy-field matching construction

[Kilian–Mannel, hep-ph/9307307](https://arxiv.org/abs/hep-ph/9307307), §3 pp. 7–9, gives an especially relevant construction. Equation (23) writes the full-minus-effective-theory defect as a local Taylor polynomial and a suppressed remainder. Equations (24)–(25) factor identical soft massless propagators and inductively improve the defect's infrared degree. The modified Taylor operator \(\widetilde T=(1-J_\rho)T_{\delta+k}\), equation (26), and forest equations (27)–(28) define matching subtractions.

The stated scaling is \(P_i=mv+\lambda x_i,\ p_i=\lambda y_i\) for ordinary external legs, equation (19); equation (22) expresses the expected power and logarithmic bound. No distribution topology, test seminorm, or uniform domain crossing exceptional residual configurations is specified. The conclusion, p. 14, describes the earlier §2 arguments as heuristic. Its linear heavy-field sources are not independent coupling-source insertions at every interaction vertex.

This is a concrete source for the defect-jet strategy. Extending it to the switched coefficient still requires proving the estimates with those extra source legs, including their local jets and real boundary values. An algebraic replacement \(A\mapsto gA\) in the tree-level heavy-field Schur complement does not establish that loop-level extension.

## Injection-preserving projection

The following is an algebraic observation for our problem, not an extension of a cited theorem. Let a heavy electron segment have momentum

\[
p+\epsilon R_j,\qquad
R_j=\sum_{e\in O_j}\sigma_{je}K_e+\sum_a c_{ja}A_a,
\]

where \(O_j\) is the set of photons open across that segment and the second sum contains its cumulative vertex injections. On \(p^2=m^2\),

\[
\frac{1}{(p+\epsilon R_j)^2-m^2+i0}
=\epsilon^{-1}
\frac{1}{2p\cdot R_j+\epsilon R_j^2+i0}.
\tag{2}
\]

For \(x=2p\cdot R_j\) and \(y=R_j^2\), the finite algebraic expansion is

\[
\frac1{x+\epsilon y+i0}
=\sum_{a=0}^{N}\frac{(-\epsilon y)^a}{(x+i0)^{a+1}}
+\frac{(-\epsilon y)^{N+1}}
{(x+i0)^{N+1}(x+\epsilon y+i0)}.
\tag{3}
\]

Equation (3) is initially an identity with a common positive regulator; taking its boundary value as a product requires the appropriate distributional argument. This is precisely why the identity alone is insufficient at a pinch. Its leading projection retains every \(A_a\) in \(x\). It sets the quadratic recoil term to zero, not the independent injections. The heavy-line operator in Smirnov's equation (5) has this useful structure.

A switched vertex can formally be represented as a composite-operator insertion carrying an extra external source momentum. This keeps ordinary graph momentum conservation once the external electron residual momentum includes the total source injection. Consequently, the mere presence of many \(A_a\) is not an algebraic obstruction to organizing a hard-subgraph expansion. The unresolved issue is the **uniform boundary-value estimate** for all these real variables and their exceptional partial sums.

The appropriate use of the literature is therefore to organize subgraphs and subtraction operators while proving the remainder directly. The block decomposition suggests heavy bridges with (2), hard self blocks with a mass and kinetic jet, and hard vertex blocks with the associated current jet. A consistent proof must include overlaps and preserve the Ward relation between the latter jets. It must also match the specified ray reference and renormalization scheme; generic effective-theory matching coefficients cannot be silently substituted for those data.

## Why the ordinary self-energy slice is insufficient

Here is an elementary functional example, not a proposed QED contribution. For real \(a,b\), define the tempered boundary-value distribution

\[
F(a,b)=b\bigl[\log(-a-b-i0)-\log(-a-i0)\bigr].
\]

It has degree one under simultaneous positive rescaling:

\[
F(\epsilon a,\epsilon b)=\epsilon F(a,b),
\]

and its restriction at \(b=0\) vanishes. Thus knowledge of the full ordinary slice, including every logarithmic coefficient there, cannot exclude a nonzero degree-one term depending on injection ratios. Multiplication by a separate serial denominator of order \(\epsilon^{-1}\) would retain a finite contribution. This is the precise logical gap between plane-wave threshold agreement and switching-independent matching.

Nor is a remainder in the large external momentum automatically restrictable to its mass shell. Such a pullback needs its own existence and continuity estimate; testing first in a smooth off-shell ambient momentum variable does not perform the on-shell restriction required here.

## Constructive consequence

The present literature route supports the explicit defect-forest approach rather than completing it. At two loops, the useful target is a uniform comparison for the sum of the soft/soft, soft/hard, and hard/hard pieces, with the small injections retained in every heavy denominator. The hard object to expand is the microscopic-minus-ray defect, and the local self/vertex jets must be added back together. This is narrower and more concrete than claiming a general HQET or method-of-regions theorem.

For attachment to a singular hard kernel, the missing estimate must additionally control the hard kernel's own threshold variables. Generic fixed-invariant wide-angle expansions do not establish this. The independent hard-threshold transport argument in this unit addresses a different, explicitly stated case; this note does not enlarge its hypotheses.

The all-order proposition is unchanged by this investigation. The new usable result is the source-level separation of an appropriate injection-preserving algebraic expansion from the distributional remainder theorem that still has to be proved.

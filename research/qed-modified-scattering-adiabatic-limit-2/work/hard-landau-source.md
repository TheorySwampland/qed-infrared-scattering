# Landau wavefront source for a massive hard kernel

There is a primary microlocal theorem substantially stronger than the usual statement that singularities can occur only on a Landau surface. Sato–Miwa–Jimbo–Oshima bound the analytic singularity spectrum of generalized Feynman amplitudes by positive-parameter Landau relations of contracted and soft-deleted graphs, with momentum infinity included in their construction. Schultka gives a modern distributional formulation with an explicit all-vertex external-momentum setup.

These results provide the appropriate source for [the massive shell geometry](hard-shell-geometry.md). They do not, without the qualifications below, establish the required bound for every Epstein–Glaser coefficient or its complete soft forest. The source identification, hard-cutoff deduction, and application described here are **awaiting independent review**.

## The primary microlocal theorem

Let \(I_0\) be the internal edge set, \(I_M\) its positive-mass subset, and \(\sigma\) the assignment of external momenta to vertices. In [Sato, Miwa, Jimbo, and Oshima, *Holonomy Structure of Landau Singularities and Feynman Integrals*, Publ. RIMS 12, supplement, DOI 10.2977/PRIMS/1195196618](https://ems.press/journals/prims/articles/4018), Theorem 6.2, p. 426, equation (6.4), states

\[
SS\,F_{G,\sigma}(p;\lambda)
\subseteq
\bigcup_{\substack{I'\subseteq I_0\setminus I_M\\
                   I\subseteq I_0\setminus I'}}
\Lambda^+_{(G-I')/I,\,\tau_I\sigma}.
\tag{1}
\]

Here \(SS\) is the analytic singularity spectrum; the ordinary smooth wavefront set is contained in it. The set \(I'\) deletes massless soft edges, while \(I\) contracts edges. Sections 1 and 6 allow general external-momentum assignments and nonnegative internal masses. The positive relation is closed, includes vertex conservation and
\[
x_{t(e)}-x_{s(e)}=\alpha_e k_e,\qquad
k_e^2=m_e^2,\qquad \alpha_e>0,
\tag{2}
\]
and can be expressed using future internal momenta after reversing edge orientations.

The proof, pp. 427–428, uses projective compactification of line momenta and blowups before pushforward. Thus (1) already includes ultraviolet boundary strata through contractions. The evaluator paragraph on p. 428 preserves (1) for the paper's analytically renormalized amplitudes, including its massless construction. The subsequent equivalence to the Speer/BPH amplitude, Theorem 6.4, is proved **for massive graphs**. That distinction matters for the QED scheme comparison.

The printed article has a 1977 supplement heading and an appended correction on pp. 438–439; the publisher metadata lists the volume under 1976. The DOI and theorem locator avoid this bibliographic ambiguity.

## Modern distributional formulation

[Konrad Schultka, *Microlocal analyticity of Feynman integrals*, dissertation, 2019](https://doi.org/10.18452/20161), Theorem 6.4.4, pp. 122–123, proves the corresponding analytic wavefront bound for analytically regularized Minkowski amplitudes:

\[
SS\,I_G(\lambda)
\subseteq
\bigcup_{\substack{\gamma\subseteq G,\ \eta\subseteq G_0\\
                   E_\gamma\cap E_\eta=\varnothing}}
\mathcal L^+_{G\setminus\eta/\gamma}.
\tag{3}
\]

Here \(G_0\) is the massless-edge subgraph. The contractions are ultraviolet compactification strata; the deletions are zero-momentum massless strata. Remark 6.4.2, p. 120, explicitly permits declaring every vertex external. The theorem is not limited to generic external momentum configurations. The scalar setup allows multiple edges and loops; polynomial numerators require the usual finite componentwise extension rather than a new geometric relation.

The thesis expressly leaves renormalized amplitudes outside its scope, p. 2. Its pullback theorem is Proposition 5.4.1, pp. 79–80; its proper-pushforward estimate is Corollary 5.4.10, p. 83, with the distributional projection example on p. 84. These supply precise operations for the packet application, while (1) supplies the older explicit evaluator statement.

## Independent source injection

Independent switching momenta are compatible with these formulations. This is an application of the all-vertex setup, not an assumption of translation invariance at each switched vertex.

Let \(q_v\in\mathbb R^4\) be the independent source momentum at vertex \(v\). Parameterize each external massive shell by local coordinates \(r_i\), with future momentum \(p_i(r_i)\), and let \(\sigma_i=\pm1\) be its incoming/outgoing momentum-conservation sign. Define

\[
\mathcal F(r,q)_v
=q_v+\sum_{i:\,v_i=v}\sigma_i p_i(r_i).
\tag{4}
\]

The full kernel in vertex momenta retains the overall conservation delta. Equivalently one can use a reduced kernel and reinsert that delta. Its translation conormal must not be discarded as though it were the zero covector in the full ambient space.

Because \(d_q\mathcal F\) is the identity, \(\mathcal F\) is a submersion. Consequently \(\mathcal F^*U_G\) is defined for every distribution \(U_G\). This avoids attempting a potentially forbidden mass-shell pullback before retaining the independent injections.

Let \(\phi(r)\) be the compact smooth massive wave-packet factor, including the smooth spinor and measure factors, and set

\[
V_G(q)=\int dr\,\phi(r)\,\mathcal F^*U_G(r,q).
\tag{5}
\]

The proper-pushforward bound gives

\[
WF(V_G)\subseteq
\left\{
(q;x):
\begin{array}{l}
\exists r\in\operatorname{supp}\phi,\quad
(\mathcal F(r,q);x)\in WF(U_G),\\
(dp_i(r_i))^T x_{v_i}=0\quad\text{for every }i
\end{array}
\right\}.
\tag{6}
\]

The last condition is precisely
\[
x_{v_i}=\tau_i p_i,\qquad \tau_i\in\mathbb R,
\tag{7}
\]
with harmless sign changes absorbed into \(\tau_i\). It is the geometric condition analyzed in [hard-shell-geometry.md](hard-shell-geometry.md).

Thus a bound of the form (1) or (3), together with exclusion of all nonzero covectors satisfying (7) on every surviving reduced graph, implies \(V_G\in C^\infty\) near \(q=0\). Compact packet support and closedness of the wavefront relation provide a common neighborhood. This concerns the fully indicated massive testing; it does not assert pointwise smoothness of an amplitude at an ordinary physical threshold.

Before the integration in (5), the same exclusion says that \(\mathcal F^*U_G\) has no pure-source wavefront covector \((\eta_r=0,\eta_q\ne0)\) near the compact set. It therefore supplies the local conic premise for a smooth source-parameter family valued in distributions of the massive variables. The detailed small-recoil product estimate requires its own soft-cone bound and is treated in the companion hard-kernel application; it is not part of the cited Landau theorem.

## Removing the soft-deletion strata

The coarse unions (1) and (3) contain massless deletions. They cannot be replaced by contraction-only unions merely because the intended calculation is called hard.

There is, however, a support-sensitive version available from the compactified pushforward proof. Choose fixed smooth functions \(\chi_e\) equal to one near \(k_e=0\), with compact momentum support, and insert

\[
h_\delta(k)=\prod_{e:\,m_e=0}\bigl(1-\chi_e(k_e/\delta)\bigr)
\tag{8}
\]

**before** internal integration and renormalization/evaluation. For each line, \(1-\chi_e(k_e/\delta)\) extends smoothly to its projective momentum compactification: it is identically zero near the finite soft point and identically one near the infinity face. Its pullback through the subsequent blowups is smooth. The product therefore has the same property, including intersecting soft/ultraviolet boundary faces.

Multiplication by this smooth factor cannot enlarge the smooth wavefront set. Retaining its support in the proper-pushforward estimate removes every stratum containing a deleted zero-momentum edge. Ultraviolet contraction strata remain. This is a deduction from the source construction, not a separately stated cutoff theorem in either reference. The argument uses smooth \(WF\), because an arbitrary smooth cutoff need not preserve analytic \(SS\).

At generic regularization parameter the compactified local expressions are products of boundary-value powers, radial complex powers, and linear conservation deltas with parameter-independent conormal geometry. The regularized distribution construction and the evaluator must be carried through these expressions before the support-refined claim is used. Multiplying the already integrated external-momentum amplitude by an alleged hard cutoff is not equivalent to (8).

All resulting constants depend on the fixed radius \(\delta>0\). Neither (1) nor the absence of normal covectors bounds their growth as \(\delta\downarrow0\). That quantitative issue belongs to the soft forest and cannot be obtained from wavefront exclusion alone.

## Renormalization-scheme bridge

The positive relation is stable under ultraviolet local insertions: a local counterterm contracts its subgraph and inserts a polynomial in the incident momenta. Polynomial multiplication or differentiation does not create a new wavefront direction, and a subsequent contracted graph is already included in the contraction closure of (1).

This observation gives a sufficient route to the target Epstein–Glaser scheme, but it does not by itself prove that an arbitrary analytic evaluator is an admissible causal scheme. One must establish, for the hard kernels in question, that both constructions extend the same unrenormalized graph distributions and differ only by the complete ultraviolet local insertion forest. In particular, an analytic subtraction addressing a massless infrared pole cannot silently be treated as a local ultraviolet counterterm. The insertion (8), applied before evaluation, is intended to remove that infrared issue.

The precise general finite-renormalization theorem is [Brunetti, Dütsch, and Fredenhagen, arXiv:0901.2038](https://arxiv.org/abs/0901.2038), Theorem 4.1, p. 20, equation (57). It assumes that both local \(S\)-matrices satisfy causality, the starting-element condition, field locality, and field independence. It then gives a unique local map \(Z\) with \(\widehat S=S\circ Z\). The induction on p. 21 constructs the next local coefficient from prescriptions agreeing at lower orders. This theorem transports the cone bound once both schemes meet its hypotheses; it does not certify those hypotheses for the analytic construction.

Its chain-rule expansion has the insertion form
\[
\widehat T_n(V_1,\ldots,V_n)
=\sum_{\pi\in\operatorname{Part}(n)}
T_{|\pi|}\!\left(
\bigotimes_{B\in\pi}Z_{|B|}\!\left(\bigotimes_{i\in B}V_i\right)
\right).
\tag{9}
\]
Each local block is a contracted vertex, and recursive insertions give the required contraction forest. The theorem cannot be invoked directly for isolated hard fragments, which are not themselves local causal \(S\)-matrices. Either establish the full admissible-scheme identity before applying a compatible partition, or prove the graphwise extension-locality statement separately. The cited presentation also does not supply the QED Ward/BRST normalization constraints.

At a fixed hard cutoff, the removed low-momentum part of each propagator has a smooth configuration-space Fourier transform. Thus the cutoff does not alter the local propagator singularity responsible for ultraviolet extensions. This supports a direct extension-locality proof of the required comparison. The remaining task is to carry that proof through the complete insertion forest, with the same endpoint/source variables and the same hard partition. Until that is done, the general QED scheme transfer is conditional.

## Earlier source and its limitation

[Colston Chandler, *Some physical region mass shell properties of renormalized Feynman integrals*, Commun. Math. Phys. 19 (1970) 169–188](https://doi.org/10.1007/BF01646820), is a relevant precursor. Theorem 2, p. 179, proves renormalized holomorphy away from the positive-parameter Landau set. Theorem 4, pp. 185–186, constructs mass-shell boundary values under the additional requirement that every relevant reduced graph is a stable-particle graph, with at least two incoming and two outgoing lines at every vertex. Its argument uses the same-side nonparallel external momenta and a convex separation of Landau normals. The paper explicitly discusses unresolved exceptional configurations and its independence property. It should not replace the stronger cotangent relation (1).

[John Collins, arXiv:2007.04085](https://arxiv.org/abs/2007.04085), Theorems 1–3, p. 9, proves the local physical-region contour-pinch criterion for the stated real analytic, at-most-quadratic denominator class. It covers ordinary massive and massless propagators and independent real external parameters. It does not provide an external wavefront pushforward theorem or a general ultraviolet-renormalized family bound; infinity and global patching are treated separately. Its finite-loop cone criterion is useful, but it cannot alone justify (6), especially after merely smooth wave packets are introduced.

## Scope that must survive the application

* A one-in/one-out massive component can carry a nonzero translation conormal at \(x=\tau p\). Vacuum components have their own source-only conservation singularity. The corresponding normalization and self/identity analysis remain necessary.
* Trimming a one-particle continuation in the geometric picture does not remove its actual propagator pole. The hard-kernel application must use a legitimately amputated or mass-forest-subtracted group; serial charged propagators are then restored by their separate estimates.
* Every ultraviolet contraction in the source relation must satisfy the appropriate charge-conservation and geometric hypotheses. Soft deletion can disconnect a multi-particle graph into exceptional one-particle components, which is why the deletion strata must be retained or explicitly excluded by (8).
* External real photons introduce collinear null networks not removed by massive same-side separation.
* Fixed-cutoff smooth injection dependence is not uniform control as the soft boundary shrinks, nor an all-order summability theorem.

The new result of this route is a precise primary microlocal source, a source-compatible treatment of independent injections, and the explicit packet pushforward criterion (6). Together with the massive network geometry, they reduce a fixed-hard-region regularity problem to the ultraviolet-local scheme comparison and the legitimate treatment of the stated exceptional components. They do not yet remove the quantitative soft-boundary or complete-assembly requirements of the all-order proposition.

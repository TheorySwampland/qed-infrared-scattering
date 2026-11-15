# BRST defect and zero-energy contact

Date: 2026-11-15. Status: conditional distribution theorem and a precise gap in the proposed implication from clause (1) to clause (3). Neither an all-order QED proof nor a QED counterexample is claimed. The [exact cutoff identity](brst.md) and the [switching point-value equivalence](soft-factor.md) are used as previously established results.

## Defect distribution

Assume clause (1) for a fixed scheme, profile, sector, and every pair of test vectors at order \(n\). Then

\[
\mathfrak D^{[n]}(\Psi,\Psi')
=B^{[n]}(Q_B\Psi,\Psi')-B^{[n]}(\Psi,Q_B\Psi')
\]

exists and is switching independent. This definition involves only fixed vectors: \(Q_B\) preserves \(\mathcal D_2\).

The defect is locally a distribution in external momentum variables. One way to justify the statement without imposing a new global topology on \(\mathcal D_2\) is to restrict massive momenta to fixed compact patches separated from the coincidence set and all other variables to fixed compact patches in their radial-angular coordinates. Finite-cutoff matrix elements are continuous on these smooth test spaces. Pointwise boundedness and the uniform-boundedness principle give continuity of the limiting functionals. For joint bra/ket variables, the multilinear Baire argument and kernel completion used in the switching point-value note give the same conclusion. These local spaces suffice for the support and contact statements below.

The complete cutoff commutator contains one free ghost insertion. Existing external ghosts only contract as spectators. After such spectator contractions, isolate a distinguished ghost momentum

\[
k=r n(\omega),\qquad n(\omega)=(1,\omega),\qquad r\geq0.
\]

All other external variables are denoted by \(z\). The oscillator commutator contributes a factor \(k_\mu\). Hence the corresponding defect distribution has the form

\[
D(r,\omega,z)=r L(r,\omega,z),
\qquad L=n_\mu(\omega)K^\mu,
\]

with finite sums and conventional signs absorbed into \(K^\mu\). Here \(K^\mu\) is the limiting distribution associated with the appropriate external photon slot. It is a functional including the on-shell measure: if the amplitude is an ordinary function \(A^\mu\), then

\[
K^\mu(f)=\frac1{2(2\pi)^3}
\int r\,dr\,d\omega\,dz\; A^\mu(r,\omega,z)f(r,\omega,z).
\]

Multiplication by \(r\) and smooth angular functions is continuous in the local test space. Thus the displayed identity is a distribution identity following from fixed-test convergence, rather than a passage of an unbounded operator through a limit.

## Missing hard-ghost implication

The natural next statement would be

\[
\tag{H}
D(f)=0\quad\text{whenever }\operatorname{supp}f\subset\{r\geq\kappa\}
\text{ for some }\kappa>0.
\]

Condition (H) must allow arbitrary admissible tests in the other photon variables, including their zero-energy boundary. Proving a Ward identity only when every external photon is hard would not establish (H).

Clause (1) and the Ward identity do not supply a direct argument for (H). To locate the missing information, consider a distinguished external photon and resolve its attachment to the switching slots. Schematically, after all other external tests have been applied, write

\[
F^\mu(q_1,\ldots,q_n;k)=\sum_j M_j^\mu(q_1,\ldots,q_n;k).
\]

The \(M_j\) are marked-current contributions, with the signs and dressing contributions included. Conservation at the marked current gives the Ward structure

\[
(k+q_j)_\mu M_j^\mu=0,
\qquad
k_\mu F^\mu=-\sum_j q_{j\mu}M_j^\mu.
\]

The switching point-value theorem controls the full symmetrized sum \(F\). It does not control its individual marked terms. Polarization of switching functions preserves this distinction: it produces the complete symmetric coefficient with different switching tests, not a separately selected attachment.

The following exact toy system shows why cancellation in the sum is insufficient even at a fixed nonzero null momentum \(k\). Choose vectors \(w,A\) such that

\[
w^2=-1,\qquad k\cdot w=0,\qquad
k\cdot A=1,\qquad w\cdot A=0,
\]

and set \(q_j=t_jw\). With \(P=\operatorname{PV}(1/(t_1-t_2))\), let

\[
M_1=(t_1A+w)P,\qquad M_2=(-t_2A-w)P.
\]

Then, as distributions,

\[
M_1+M_2=A,\qquad
(k+q_j)\cdot M_j=0,
\qquad M_2(t_1,t_2)=M_1(t_2,t_1),
\]

but

\[
\sum_jq_j\cdot M_j=-1,
\qquad k\cdot(M_1+M_2)=1.
\]

Under switching scaling, the singular terms are

\[
M_1(\epsilon t_1,\epsilon t_2)
=t_1AP+\epsilon^{-1}wP,
\qquad
M_2(\epsilon t_1,\epsilon t_2)
=-t_2AP-\epsilon^{-1}wP.
\]

Their \(\epsilon^{-1}\) terms cancel in the full photon amplitude and survive after multiplication by their different switching momenta. Thus a perfect switching point value and the displayed current-conservation identities are algebraically compatible with a nonzero hard longitudinal limit.

This toy is a reduced Ward system, not a distribution derived from the QED time-ordered products. It does not satisfy or test the complete Epstein–Glaser construction. Its purpose is to identify the estimate that cannot be omitted from a proposed proof.

There is a more specific conditional residue formulation. Suppose, on a hard-ghost patch, the separate limits

\[
R_j(q;k)=\lim_{\epsilon\downarrow0}
\epsilon M_j(\epsilon q;k)
\]

exist in the local distribution space. Each \(R_j\) is homogeneous of degree \(-1\) in the switching variables. Clause (1) and marked-current conservation imply

\[
\sum_jR_j=0,\qquad k_\mu R_j^\mu=0.
\]

The hard BRST defect is then exactly

\[
D_{\rm hard}=-\sum_jq_{j\mu}R_j^\mu.
\]

The right-hand side must be independent of the scaled switching variables, because the complete coefficient has a switching-independent point value. The toy realizes a nonzero residue of precisely this type. Proving that QED has no such marked-current residue would establish (H), without requiring an estimate for the entire ghost-source series at once. Existence of the separate residue limits is an extra assumption; clause (1) only gives the limit of their contracted sum.

Massive pole geometry is a plausible route to excluding these residues. On a compact massive momentum set, \(p\cdot k\geq c_\kappa>0\) for a ghost momentum with \(r\geq\kappa\), so a hard null insertion cannot leave an adjacent future massive line on the same mass shell. This rules out one elementary soft pole at that attachment. It does not control distant self-energy subgraphs, other soft photon regions, or cancellations between attachments. A proof still needs the corresponding marked-current factorization with the chosen mass normalization.

## Boundary contact theorem

Assume (H) in addition to clause (1). Let \(Y=S^2\times Z\), with \(Z\) a compact spectator patch. Since \(D\) is supported at \(r=0\), the structure of a distribution supported on a boundary gives locally

\[
\tag{C}
D=\sum_{j=0}^{N}\delta_B^{(j)}(r)\otimes C_j(\omega,z),
\qquad C_j\in\mathcal D'(Y),
\]

where \(\delta_B^{(j)}(f)=(-1)^j\partial_r^jf(0)\). The finite order \(N\) may depend on the compact patch.

A short proof makes the role of the domain explicit. Choose a finite distribution-order bound \(N\). A cutoff shrinking toward \(r=0\) shows that \(D\) annihilates \(r^{N+1}H\), because every seminorm through order \(N\) of the cut-off expression tends to zero. Taylor expansion in \(r\) therefore reduces \(D(f)\) to the finitely many boundary jets \(\partial_r^jf(0,\omega,z)\). Arbitrary smooth boundary jets give the unique coefficient distributions in (C).

This is the real blow-up of the null-cone vertex: direction \(\omega\) remains an independent variable at \(r=0\). Therefore the \(C_j\) may be arbitrary angular distributions. Replacing the test space by smooth Cartesian photon wave functions would discard some of these tests and would change the target.

All radially flat tests are annihilated. Merely requiring \(f(0)=0\) does not suffice, because \(\delta'_B\) detects \(\partial_rf(0)\).

Since \(D=rL\), (H) also implies that \(L\) has boundary support: multiplication by \(r\) is invertible in the interior. The elementary identity

\[
r\delta_B^{(j)}=-j\delta_B^{(j-1)}
\]

then shows that every defect in (C) has a possible photon precursor

\[
L=-\sum_{j=0}^{N}\frac{\delta_B^{(j+1)}}{j+1}\otimes C_j
+\delta_B\otimes C_*.
\]

Consequently the BRST momentum factor alone excludes no zero-energy contact. It raises the normal derivative order that its photon precursor must have.

## Sharp soft exclusion criterion

Define radial scaling degree using the ordinary \(dr\) normalization of the distribution functional,

\[
L_\lambda(f)=\lambda^{-1}L\bigl(f(r/\lambda,\omega,z)\bigr).
\]

Then \(\operatorname{sd}_r\delta_B^{(j)}=j+1\). It follows from the boundary expansion that

\[
\boxed{\text{(H) and }\operatorname{sd}_rL<2\quad\Longrightarrow\quad D=0.}
\]

Indeed, the only allowed contact in \(L\) would be a multiple of \(\delta_B\), which multiplication by \(r\) kills. Alternatively, local order zero in the normal variable is sufficient: a normal measure cannot contain \(\delta'_B\) or higher normal derivatives.

For comparison with amplitudes, the natural mass-shell normalization uses \(\lambda^{-2}\) in place of \(\lambda^{-1}\), reflecting \(r\,dr\). Its scaling degree is larger by one. Thus the same sufficient condition is

\[
\operatorname{sd}_{\mu_0}L<3.
\]

An ordinary amplitude \(A(r)\sim r^{-a}\), paired using \(r\,dr\), has \(\operatorname{sd}_r=a-1\) and \(\operatorname{sd}_{\mu_0}=a\). The usual independent soft factor \(r^{-1}\) times logarithms is well below the critical exponent \(3\). Establishing such a bound for the complete limiting marked photon distribution, rather than for a selected eikonal graph, is the missing analytic input.

The threshold is sharp. Let

\[
F(s)=(1-s^2)e^{-s^2},\qquad A_\epsilon(r)=\epsilon^{-3}F(r/\epsilon).
\]

The first two relevant moments are

\[
M_1=\int_0^\infty sF(s)\,ds=0,\qquad
M_2=\int_0^\infty s^2F(s)\,ds=-\frac{\sqrt\pi}{8}.
\]

For every smooth radial test,

\[
\int_0^\infty r\,dr\,A_\epsilon(r)f(r)
=M_2f'(0)+O(\epsilon).
\]

Thus the photon functional tends to \(-M_2\delta'_B\), whereas its BRST-multiplied functional tends to

\[
rA_\epsilon\longrightarrow M_2\delta_B\neq0.
\]

Both amplitudes vanish pointwise for every \(r>0\), and every finite-cutoff amplitude is smooth as a Cartesian radial function. Hence scalar convergence and finite-cutoff smoothness do not exclude the critical contact. This example is functional analytic and is not asserted to arise in QED.

## Consequence for the research route

The BRST task can be split into two concrete distribution statements beyond clause (1):

1. Exclude hard marked-current residues of switching degree \(-1\), allowing all other external soft regions. This proves the support statement (H).
2. Bound the longitudinal photon precursor below radial degree \(2\) as a \(dr\)-distribution, or below degree \(3\) in the physical mass-shell convention. This removes every possible boundary contact.

These are sufficient conditions, not assumptions already contained in clause (1). Sector neutrality proves exact endpoint cancellation and exact intertwiner transversality, but has not been shown to exclude either class of distribution residue. The first condition is presently missing even away from zero ghost energy; therefore the stronger claim that every possible BRST defect is confined to \(k=0\) is not yet justified.

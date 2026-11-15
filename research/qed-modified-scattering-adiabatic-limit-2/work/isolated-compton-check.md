# Ordered Compton contribution at fourth order

The targeted check confirms the nonzero off-diagonal hard contribution in [isolated-fourth-order.md](isolated-fourth-order.md), equations (1), (11) and (13a). The outgoing modifier uses the final electron momentum \(p'\), and the incoming modifier uses the initial momentum \(p\). No other literal fourth-order placement before sector conjugation has the same off-diagonal hard support. The displayed spin matrix (13a) is correct.

This check concerns that material new conclusion. It does not recheck the other fourth-order remainder estimates or the claimed complete scalar-plus-Compton decomposition.

## Density order fixes the ray momentum

Write the literal pre-sector series as

\[
e^{eX_\epsilon}\left(\sum_{j\geq0}e^jS_{j,\epsilon}\right)e^{eY_\epsilon},
\qquad
X_\epsilon=-iO_\epsilon,\quad Y_\epsilon=-iI_\epsilon.
\tag{1}
\]

On a one-electron state, the Coulomb factors are exactly one because their density products exclude self-pairs. The hard two-photon term at order four is therefore the coefficient-one placement \(X_\epsilon S_{2,2\gamma,\epsilon}Y_\epsilon\).

For the electron bilinear in the microscopic Compton kernel, the density commutator is

\[
[\rho(P),b^*(\sigma',p')b(\sigma,p)]
=\bigl[\delta_m(P,p')-\delta_m(P,p)\bigr]
b^*(\sigma',p')b(\sigma,p).
\tag{2}
\]

Equivalently, its left density matrix element evaluates at \(p'\), while its right density matrix element evaluates at \(p\). The photon fields commute with these densities. Thus moving a modifier through the Compton kernel without its density commutator would change the answer; keeping the literal order gives the outgoing ray \(p'/(p'\cdot k')\) and incoming ray \(p/(p\cdot k)\).

The signs can also be fixed directly from the revised Fourier convention. On a positive hard photon shell,

\[
\int_{-\infty}^0 e^{i(v\cdot k)t}dt=-\frac{i}{v\cdot k},
\qquad
\int_0^\infty e^{-i(v'\cdot k')t}dt=-\frac{i}{v'\cdot k'}.
\tag{3}
\]

Multiplication by the generator's \(-i\) makes both the incoming creation coefficient and outgoing annihilation coefficient negative:

\[
Y_{\rm create}:\;
-\widetilde\eta(k)\frac{p^\nu}{p\cdot k},
\qquad
X_{\rm annihilate}:\;
-\widetilde\eta(-k')\frac{p'^\mu}{p'\cdot k'}.
\tag{4}
\]

Each actual photon contraction contributes the stated Krein metric \(-g_{\mu\nu}\). There are two contractions, so their metric signs multiply positively. The numerical bracket is consequently contracted with \(p'_\mu p_\nu\), as in the proposed example. With the usual tree coefficient for the stated \(ie\mathcal L\) convention, the remaining common scattering phase is \(-i\); the ordered definition of \(\mathcal H_\eta\) fixes it without any reliance on an amplitude convention.

## No competing off-diagonal hard placement

Choose compact incoming and outgoing electron packet supports near distinct \(p,p'\), with disjoint closures. In a fixed hard photon region, the zero-switching kinematics of the literal quartic placements are:

| Placement | Necessary support |
| --- | --- |
| \(S_{4,0\gamma}\) | \(p=p'\) |
| \(XS_{3,1\gamma}\), \(S_{3,1\gamma}Y\) | \(p=p'+k'\) or \(p+k=p'\) |
| \(X^2S_{2,2\gamma}/2\), \(S_{2,2\gamma}Y^2/2\) | emission or absorption of two positive-energy photons |
| A placement of \(S_1\) with three Weyl generators | the same one-real-photon electron constraint; the other two modifier fields contract with each other |
| Pure Weyl terms and zero-photon \(S_2\) terms with two Weyl generators | unchanged electron momentum |
| \(XS_{2,2\gamma}Y\) | \(p+k=p'+k'\) |

The first and fifth rows miss the selected off-diagonal support. A positive-energy on-shell electron cannot emit or absorb a nonzero positive-energy photon while remaining on the same mass shell: for example \((p+k)^2=m^2+2p\cdot k>m^2\). The same argument excludes two-photon absorption or emission. Thus the middle rows have no fixed hard support. Finite switching does not change this conclusion on the separated compact supports: the excluded energy-momentum constraints remain separated from zero actual injection.

The Compton row is allowed and occurs with coefficient one. There is no second \(YS_2X\) placement in the ordered product (1). The two microscopic photon orderings are already the two channels of its Compton bracket; they must be added, not counted as a second Weyl placement.

This support argument suffices to exclude cancellation of the selected off-diagonal hard form by another pre-sector quartic placement. It does not assert an estimate for all soft quartic terms. Sector conjugation is a separate part of the full series and is not included in the pre-sector isolated result under review.

## Exact spinor check

Set \(m=1\) and use the kinematics stated in the proposed example:

\[
p=(1,0,0,0),\quad
k=(1/2,0,0,1/2),\quad
k'=(1/3,1/3,0,0),\quad
p'=(7/6,-1/3,0,1/2).
\]

They obey all four shell conditions and \(p+k=p'+k'\). In the Dirac representation, the canonical positive-energy spinor matrices can be written

\[
U(p)=\sqrt2\begin{pmatrix}I\\0\end{pmatrix},
\qquad
U(p')=\sqrt{\frac{13}{6}}
\begin{pmatrix}
I\\(-2\sigma_1+3\sigma_3)/13
\end{pmatrix}.
\tag{5}
\]

These are the revised spinor convention and satisfy \(\overline U U=2I\). Exact gamma-matrix multiplication, independently carried out with SymPy through \(uv\), gives the contracted channels

\[
\begin{aligned}
M_s&=\frac1{\sqrt{39}}
\begin{pmatrix}31&-1\\1&31\end{pmatrix},\\
M_u&=\frac1{\sqrt{39}}
\begin{pmatrix}-38&5\\-5&-38\end{pmatrix}.
\end{aligned}
\tag{6}
\]

Their sum is

\[
M_s+M_u
=\frac{\sqrt{39}}{39}
\begin{pmatrix}-7&4\\-4&-7\end{pmatrix},
\qquad
\det(M_s+M_u)=\frac53.
\tag{7}
\]

This agrees exactly with (13a). The two ray denominators are \(p\cdot k=p'\cdot k'=1/2\); they are nonzero and multiply the matrix by a nonzero scalar.

To obtain a nonzero form rather than only a pointwise kernel, choose positive-energy Fourier profile bumps near \(k\) and \(k'\), together with their reality-reflected negative-energy bumps and a separate bump fixing \(\widetilde\eta(0)=1\). The inverse Fourier transform is an allowed real Schwartz profile. Choose small electron packet supports near \(p,p'\) and a fixed nonzero spin component. The momentum-transfer constraint selects the \(k\)-to-\(k'\) cross combination; the reversed and equal-center combinations miss these supports. The low-frequency bump can also be separated from this hard transfer. On a sufficiently small regular Compton coarea neighborhood, the selected matrix component has a fixed nonzero sign after removal of its common phase. Hence the smeared off-diagonal form is nonzero.

There is no primitive local counterterm for a two-fermion/two-photon kernel, whose ultraviolet local degree is \(4-3-2=-1\). Self counterterms have diagonal massive support, and one-current counterterms face the excluded one-real-photon kinematics. Thus this nonzero hard contribution cannot be absorbed into the local mass or kinetic choice.

## Source comparison

The authoritative modifier and mode definitions fix (1)–(4). The pinned [1906 source](../input/arxiv-1906.00940v3/source/ir_problem.tex), subsection “Compton scattering,” beginning with the label eq:F_Compton, contains the ordinary nontrivial two-order Compton process and distinguishes it from two-photon emission/absorption. The present check does not import its scalar-model overall phase or its unrelated isolated-self zero claim.

No correction to the density arguments, literal placement, or explicit example in the proposed hard Compton term is needed.

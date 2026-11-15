# Forward exchange and the second Born cut

The forward region is permitted by \(\mathcal D_2\): incoming particles must have distinct velocities, but an outgoing momentum may equal its corresponding incoming momentum. The source's second-order proof already constructs a transverse finite-part distribution there using the actual switched mass-shell deltas and the Dollard subtraction. At fourth order, its complete \(2+2\) unitarity cut has a switching-independent limit. A separate microscopic attachment identity identifies the leading simultaneous two-exchange kernel and gives an integrable recoil remainder when the two exchanged momenta have comparable scales.

The complete forward fourth-order coefficient is not established here. Nested soft scales and the corresponding momentum-shift subtraction still require matching, and the \(1+3\) unitarity term cannot be discarded from low-order convergence alone. The new derivations below await independent review.

## What the second-order source actually subtracts

The pinned [Duch source](../input/arxiv-1906.00940v3/source/ir_problem.tex), subsection Møller/Bhabha scattering, lines 2785–2845, retains two independent Fourier switching injections \(\epsilon Q_1,\epsilon Q_2\). The microscopic exchange term contains

\[
\operatorname{PV}\frac1{k^2}
\delta\bigl((p_1+k-\epsilon Q_1)^2-m^2\bigr)
\delta\bigl((p_2-k-\epsilon Q_2)^2-m^2\bigr)
\tag{1}
\]

times the incoming wave packet evaluated at those shifted on-shell momenta. Positive-energy restrictions are understood and equal one in the small forward neighborhood under consideration. The compensating asymptotic term contains

\[
\operatorname{PV}\frac1{k^2}
\delta\bigl(2p_1\cdot(k-\epsilon Q_1)\bigr)
\delta\bigl(2p_2\cdot(k+\epsilon Q_2)\bigr)
\widetilde\eta(k-\epsilon Q_1)
\widetilde\eta(-k-\epsilon Q_2)
\tag{2}
\]

times the unshifted wave packet, with the compensating coefficient fixed by the modifier. Equations (1) and (2) describe the exact denominator and delta structure; their overall Fourier and spin factors are those of the source and the QED Wick expansion. They must be combined before either delta pair is replaced by its zero-switching limit.

In the center-of-mass frame write

\[
p_1=(E/2,0,0,Q),\qquad
p_2=(E/2,0,0,-Q),\qquad Q\ne0.
\]

After using the two deltas, the forward branch of the transfer has transverse component \(\kappa\in\mathbb R^2\), zero time component, and longitudinal component

\[
k^3=Q-\sqrt{Q^2-|\kappa|^2}
=\frac{|\kappa|^2}{2Q}+O(|\kappa|^4).
\tag{3}
\]

Its Jacobian is smooth and nonzero near \(\kappa=0\). The singular part of the resulting operator therefore has the form

\[
C(p_1,p_2)\int\frac{d^2\kappa}{|\kappa|^2}
\left[f\bigl(p_1+K(\kappa),p_2-K(\kappa)\bigr)
-|\widetilde\eta(0,\kappa,0)|^2f(p_1,p_2)\right],
\tag{4}
\]

plus locally integrable terms and the regular opposite branch. Here \(C\) includes the fixed Fourier normalization and forward current matrix element. In QED the leading spinor numerator is \(4p_1\cdot p_2\) times spin identities. Replacing it by its forward value changes only an integrable \(O(|\kappa|)\) remainder. No new freely adjustable normalization is present in this four-fermion exchange singularity.

The bracket in (4) vanishes to first order, so its radial integral is finite. This is a forward distribution on smooth wave packets, not a pointwise scattering amplitude at zero transfer. The condition \(Q\ne0\) is the incoming velocity separation; it is not a prohibition of \(\kappa=0\). The source proves the stronger Hilbert-space second-order convergence for its prescribed domain and normalization.

## Universal two-exchange singularity

The positive-energy two-electron part of the direct box has, after the loop-energy integration, the usual intermediate-state resolvent factor

\[
\frac1{4E_{\ell}E_{\mathbf P-\ell}}
\frac1{P^0-E_{\ell}-E_{\mathbf P-\ell}+i0},
\tag{5}
\]

with its overall factor of \(i\) inherited from the propagator convention. Its on-shell part is fixed by

\[
\operatorname{Im}\frac1{x+i0}=-\pi\delta(x).
\]

In the center-of-mass frame, the forward intermediate branch has the same quadratic longitudinal recoil as (3). To leading order the cut double-exchange kernel consequently contains the transverse convolution

\[
\int\frac{d^2z}{|z|^2|\kappa-z|^2},
\tag{6}
\]

with coefficient given by the product of the two Born current residues. This is a scheme-independent singular structure; changing local ultraviolet constants cannot remove a nonlocal transverse exchange pole.

For diagnosis only, exclude disks of radius \(\lambda\) around the two endpoints and keep a fixed local upper cutoff. At fixed nonzero \(\kappa\), the endpoint regions give

\[
\int_{|z|>\lambda,\,|\kappa-z|>\lambda}
\frac{d^2z}{|z|^2|\kappa-z|^2}
=\frac{4\pi}{|\kappa|^2}\log\frac{|\kappa|}{\lambda}
+O(|\kappa|^{-2}).
\tag{7}
\]

Each endpoint contributes \(2\pi|\kappa|^{-2}\log(|\kappa|/\lambda)\). This transverse cutoff is not being substituted for the problem's adiabatic switching; it only displays the logarithmic kernel that a valid switched subtraction must cancel. After the endpoint logarithms are removed, a finite-part \(\log|\kappa|/|\kappa|^2\) distribution and a convention-dependent diagonal term remain possible. The diagonal term is fixed by the actual profile subtraction, not by the off-forward formula alone.

The [angular forward note](forward-angular.md) supplies a precise intrinsic finite-part realization and proves that its powers act on smooth angular wave packets. The remaining issue is the identification of the full switched microscopic coefficient with that realization.

## Exact on-shell attachment identity

There is a direct microscopic route to the leading two-exchange kernel. Label the two photons temporarily, and let their momentum injections into one external electron line be \(r_1,r_2\), each including its own actual switching momentum. Set

\[
a_i=2p\cdot r_i,\qquad
A_i=a_i+r_i^2,\qquad
C=2p\cdot(r_1+r_2)+(r_1+r_2)^2.
\]

After integrating the final external mass shell, the two attachment orders have the scalar denominator structure

\[
\delta(C)\left\{\frac1{A_1+i0}+\frac1{A_2+i0}\right\}.
\tag{8}
\]

Their leading Dirac numerators coincide: repeated on-shell numerator identities give the product of the two forward current factors, with errors vanishing to first order in \((r_1,r_2)\). The two-ray box and crossed-box sum contains the two possible orders on each line. With labelled photons these are four terms; the unlabelled perturbation coefficient carries the usual \(1/2!\).

At zero recoil, the restriction of the two simple boundary values to \(a_1+a_2=0\) is well-defined term by term, and

\[
\boxed{
\delta(a_1+a_2)
\left\{\frac1{a_1+i0}+\frac1{a_2+i0}\right\}
=-2\pi i\,\delta(a_1)\delta(a_2).
}
\tag{9}
\]

This follows from \((a+i0)^{-1}-(a-i0)^{-1}=-2\pi i\delta(a)\). It retains the independent switching injections inside the \(a_i\). It is essential to keep the sum in (8): rewriting it as \(\delta(C)/(A_1A_2)\) and then setting recoil to zero creates a product with dependent conormals and is not a valid shortcut.

Applying (9) to both lines produces one independent pair of linear ray constraints for each photon. At zero switching these project each photon momentum onto the common two-dimensional spacelike transverse plane of the two distinct timelike velocities. Thus the leading labelled two-exchange kernel factorizes into two one-exchange transverse kernels, with the factor \(1/2\) for the unlabelled coefficient. This derives the leading convolution from microscopic attachment order, rather than assuming exponentiation of a plane-wave amplitude.

The Gaussian Dollard expansion supplies the two singly-soft subtractions and their common overlap. In frozen transverse variables its action on a smooth packet has the structure

\[
f(\kappa_1+\kappa_2)
-h(\kappa_1)f(\kappa_2)
-h(\kappa_2)f(\kappa_1)
+h(\kappa_1)h(\kappa_2)f(0),
\tag{10}
\]

where the smooth profile factor satisfies \(h(0)=1\). This bracket is \(O(|\kappa_1||\kappa_2|)\) on compact support, by two applications of the fundamental theorem of calculus. It is integrable against \(d^2\kappa_1d^2\kappa_2/(|\kappa_1|^2|\kappa_2|^2)\). The overlap term is indispensable; subtracting only the two endpoint logarithms of an off-forward amplitude does not specify it.

## Comparable-scale recoil estimate

The recoil replacement in (8) admits a local uniform distribution estimate when both photon momenta have comparable small Euclidean norms. Put

\[
k_i=rK_i,\qquad \epsilon=rt,\qquad
0\leq t\leq1,
\]

with \(K_i\) in fixed annuli and the scaled switching variables in a compact set. Write the endpoint momenta on the first line as \(r_i=rW_i\); on the second line use the opposite photon momenta and its independent switching injections. Then the normalized first-line expression is

\[
L_{r,t}=
\delta\bigl(a_1+a_2+r c\bigr)
\left\{\frac1{a_1+r b_1+i0}
+\frac1{a_2+r b_2+i0}\right\},
\tag{11}
\]

where \(a_i=2p\cdot W_i\), \(b_i=W_i^2\), and \(c=(W_1+W_2)^2\). Its zero-recoil value is the right side of (9), with the scaled injections retained.

Consider each summand of the product of the two line expressions separately. It contains two external mass-shell delta functions, one intermediate electron denominator on each line, and the two photon propagators. This product is a smooth distribution family in \(r\) near zero, uniformly on the stated compact scaled support:

* At \(t>0\), the independent switching variables on each line make its total mass-shell constraint and its one selected intermediate denominator independent coordinates. Keeping both \(K_i\) as coordinates leaves the photon distributions untouched.
* At \(t=0\), impose the two total linear constraints. The total transfer \(U=K_1+K_2\) lies in the common spacelike transverse plane. The selected massive pole on either line is then a condition of the form \(p\cdot K_1=0\) or \(p'\cdot K_1=0\); the two massive normals are independent because \(p\ne p'\).
* If a selected massive pole is present, both photon momenta are orthogonal to that timelike velocity. Neither photon can then be nonzero null. Thus a massive singularity cannot coexist with a photon pole on this support.
* For the photon-only part, a positive conormal cancellation would require \(\alpha K_1+\beta(K_1-U)=0\), \(\alpha,\beta\geq0\). Since \(U\) is spacelike or zero, the on-shell conditions force an excluded photon origin. At \(U=0\), the two photon poles coincide with the same \(+i0\) prescription and do not pinch.

These conditions are uniform by compactness, including \(t=0\), and persist for small recoil. They give

\[
L_{r,t}L'_{r,t}\prod_i(K_i^2+i0)^{-1}
-L_{0,t}L'_{0,t}\prod_i(K_i^2+i0)^{-1}
=O_{\mathcal D'}(r)
\tag{12}
\]

on the comparable-scale sector. The two photon measures provide \(r^8\), their propagators \(r^{-4}\), the two intermediate massive denominators \(r^{-2}\), and the two external mass-shell deltas \(r^{-2}\). The leading scaling is marginal, so (12) gives an \(O(r)\) shell contribution. The comparable-scale recoil remainder is summable. If both photon momenta are \(O(\epsilon)\), retain their fixed distributions on scaled balls and use the independent switching coordinates; the corresponding difference is \(O(\epsilon)\).

This estimate covers the simultaneous forward corner including zero total transfer. It does not cover \(|k_1|\ll|k_2|\) or the reverse. In those sectors a joint \(O(|k_2|)\) gain can still leave a logarithm in \(|k_1|\); a genuine forest subtraction must retain the change of the larger exchange under the smaller recoil. The [two-soft forest note](two-soft-forest.md) illustrates the required smaller-scale gain for a related denominator kernel, but its cumulative propagators are not identical to the external cut constraints in (8).

## Actual switched unitarity cut

Let \(A_{n,\epsilon}=[e^n]S_{\rm mod}(\eta,g_\epsilon)\). Every finite-cutoff factor is formally Krein unitary. Therefore

\[
A_{4,\epsilon}+A_{4,\epsilon}^*
=-A_{1,\epsilon}^*A_{3,\epsilon}
-A_{2,\epsilon}^*A_{2,\epsilon}
-A_{3,\epsilon}^*A_{1,\epsilon}.
\tag{13}
\]

For a scheme satisfying the source's second-order normalizations, its strong theorem proves

\[
(A_{2,\epsilon}\Psi\mid A_{2,\epsilon}\Phi)
\longrightarrow (A_2\Psi\mid A_2\Phi)
\tag{14}
\]

for the prescribed fixed test states, including forward packets. This is the complete modified \(2+2\) cut, with the actual switching retained. On two-electron states its elastic part contains the microscopic double-exchange cut, the mixed microscopic/Dollard terms, and the squared diagonal subtraction. Formula (14) proves finiteness of their sum without replacing a product of switched energy factors by an ill-defined square of a conservation delta.

For diagonal two-electron states the limiting elastic cut is positive and finite. It is not the cut of an isolated bare box. Equation (13) shows why it also does not by itself determine the fourth-order Hermitian part: the two \(1+3\) terms require additional control.

With compact massive packets and compact Fourier switching, the first-order modified state has one photon with \(|k|\leq C\epsilon\) for small \(\epsilon\); mass-gap-forbidden creation channels vanish. The source's weighted first-order estimate gives \(\|A_{1,\epsilon}\Psi\|=O(\epsilon)\), because its pointwise radial weight yields

\[
\epsilon^{2\delta}\int_0^{C\epsilon}r^{1-2\delta}dr=O(\epsilon^2),
\qquad0<\delta<1.
\]

It would therefore suffice to prove

\[
\left\|\mathbf1_{\{|k|\leq C\epsilon\}}A_{3,\epsilon}\Phi\right\|
=o(\epsilon^{-1})
\tag{15}
\]

in the relevant two-electron/one-photon intermediate sector, with the analogous bra bound. Existing estimates restricted away from forward scattering do not establish (15).

The necessity of an additional estimate is algebraically real. The formal unitary scalar family \(\exp(ia\epsilon e+ib\epsilon^{-1}e^3)\) has first- and second-order coefficients tending to zero but a fourth-order coefficient tending to \(-ab\); its \(1+3\) term does not vanish. Low-order convergence and exact unitarity cannot remove this possibility alone.

## Remaining forward task

The forward singularity has a well-defined subtraction mechanism rather than an evident counterexample: the source constructs the one-exchange finite part, the Gaussian overlap supplies a double subtraction, the complete \(2+2\) cut converges, and the simultaneous comparable-scale recoil remainder is integrable. What is still missing is the uniform nested-scale microscopic matching with the external mass-shell constraints retained, together with the soft-forward radiative estimate needed to discard the \(1+3\) term. Neither follows by extrapolating the already proved nonforward fourth-order bounds.

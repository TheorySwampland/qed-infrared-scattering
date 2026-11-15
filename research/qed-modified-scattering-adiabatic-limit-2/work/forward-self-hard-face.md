# The softer exchange face after self-band integration

In the ordered region where an exchanged photon has scale \(\lambda\) and a same-particle loop photon has spatial scale \(r\), with \(\epsilon\leq\lambda\ll r\), the microscopic-minus-ray self/current defect gains \(\lambda\) after its proper local jets are subtracted and added back consistently. The estimate is uniform in \(\epsilon/\lambda\). It uses the full spatial-band pushforward, including the photon-energy integration and the symmetry-complete current partners.

This is a post-pushforward estimate, awaiting independent review. It does not assert equality of the unintegrated loop-momentum kernels. The finite-cutoff Gaussian self band is retained throughout; replacing its endpoint phase by its fixed-band zero limit would lose the nonuniform contribution at the common switching boundary.

## Fixed band and input

Use the real, time-local spatial photon bands of [self-jet-induction.md](self-jet-induction.md), with an auxiliary unit timelike vector \(w\) fixed during Ward differentiation. The same band is used in the proper self block, its complete current insertion, the cut-related pieces, and the reference subtraction. At the physical ray set \(p=mw\). Incoming massive momenta lie in a compact set separated from same-side coincidence.

Let \(\Delta\Sigma_r\) and \(\Delta V_r^\mu\) denote the microscopic-minus-ray proper two-fermion and current blocks after the complete loop-energy and spatial-angular band integration. The cited derivation gives, for residual variables \(u\) smaller than a fixed multiple of \(r\),

\[
\|\partial_u^j\Delta\Sigma_r\|
\leq C_j r^{2-j}L(r)^M,\quad j\leq2,
\qquad
\|\partial_u^j\Delta V_r\|
\leq C_j r^{1-j}L(r)^M,\quad j\leq1,
\tag{1}
\]

where \(L(r)=1+|\log r|\). These are defect estimates. The unsubtracted ray symbol instead has self degree one and current degree zero, and would give only the weaker ratio \(\lambda/r\).

Equation (1) includes the unbounded energy variable of the spatial band: the near-cone region, off-cone energy shells, the negative-energy electron pole, and the large-energy tail have already been recombined. Their individual contributions are not separately assigned Hermitian scalar jets. Little-group covariance, parity, the adjoint relation, time reversal, and the joint Ward Taylor map are applied to that recombined bulk group.

## Current remainder

Put \(q=\lambda Q\), \(\epsilon=\lambda s\), with \(0\leq s\leq1\), and initially keep all normalized switching variables in a fixed compact set. For the proper current block, its residual variables consist of the actual current transfer and the independent self/current injections. They have magnitude \(O(\lambda)\). The degree-zero subtraction and (1) give

\[
(1-T_u^0)\Delta V_r^\mu
=O\bigl(\lambda L(r)^M\bigr).
\tag{2}
\]

The two external massive shell constraints and the exchanged photon remain present. Their normalized distribution family is bounded by the constrained atlas in [forward-vertex-self.md](forward-vertex-self.md): the total shell injections are independent of the relative self variables. The Born shell is marginal after its \(d^4q\) measure is included. Thus multiplying (2) by that constrained Born family does not remove its \(\lambda\) gain.

No restriction to the exact charge fiber is used. The estimate applies on the whole compact normalized \((Q,s)\) region, including \(|q|\sim\epsilon\).

## Serial self remainder uses its actual scale

An external-self serial denominator need not be of order \(\lambda\). It can carry only the self block's total switching injection and hence be of order \(\epsilon\). Bounding it indiscriminately by \(\lambda^{-1}\) would be wrong when \(s\to0\).

Keep the actual on-shell momentum \(p_*\) at that external end. On the outgoing side this is the transported \(p'\), not its prematurely frozen value \(p\). Write the relative and total self injections as \(\epsilon A\) and \(\epsilon B\), independent of the total shell injection \(T\). Taylor's formula gives

\[
\begin{aligned}
R\Sigma_r(p_*;\epsilon A)
:={}&\Delta\Sigma_r(p_*+\epsilon A)
-\Delta\Sigma_r(p_*)
-\epsilon A\cdot\partial\Delta\Sigma_r(p_*)\\
={}&\epsilon^2 A_iA_j\int_0^1(1-t)
\partial_i\partial_j\Delta\Sigma_r(p_*+t\epsilon A)\,dt.
\end{aligned}
\tag{3}
\]

The exact serial propagator has denominator

\[
(p_*+\epsilon B)^2-m^2+i0
=\epsilon\bigl(2p_*\cdot B+\epsilon B^2+i0\bigr).
\tag{4}
\]

The factor in parentheses is a uniformly bounded one-variable boundary-value distribution after rectifying its energy coordinate; its test variables are independent of the two external mass-shell constraints. Equations (1), (3), and (4) therefore give

\[
R\Sigma_r\,G_{\rm serial}
=O_{\mathcal D'}\bigl(\epsilon L(r)^M\bigr)
=O_{\mathcal D'}\bigl(\lambda L(r)^M\bigr),
\tag{5}
\]

uniformly through \(s=0\). Numerator matrices and a finite number of compact external-momentum derivatives obey the same estimate. The mass-value contact and the linear kinetic jet in (3) are retained in the joint local-jet group; they are not discarded.

This ordering also prevents a spurious term \(\lambda^2/\epsilon\). Such a term is produced by expanding an outgoing self insertion around the incoming mass shell and then estimating its serial propagator before its mass contact is paired. Recenter at the actual on-shell endpoint first, or use the exact mass-subtracted divided difference. In particular,

\[
\frac{F(p_*+\epsilon A)-F(p_*)}
{\epsilon(2p_*\cdot B+\epsilon B^2+i0)}
=
\frac{\int_0^1 A\cdot\partial F(p_*+t\epsilon A)\,dt}
{2p_*\cdot B+\epsilon B^2+i0}.
\tag{6}
\]

The cancellation of the explicit \(\epsilon^{-1}\) in (6) precedes a bound. It remains valid as a distribution in independent \(A,B\); it is not division by a vanishing ordinary function.

## Local jet and its addback

The joint self/current Taylor maps of the complete band group give the polarized version of the local operator

\[
Z\bigl(i\partial_t+e_q h_q\Phi_q\bigr)
+\frac i2\dot Z+M,
\tag{7}
\]

where at the order considered \(Z-1\) is proportional to the product of the two independent self switches. The coefficient of the distinguished current is the same kinetic coefficient. Each switching derivative in \(\dot Z\) retains its original slot.

With the matched reference mass density, the exact conjugation in [local-ray-jet.md](local-ray-jet.md) removes the internal kinetic/current factors before the \(q\) photon is contracted. Remote scattering endpoints have \(Z=1\). This identity applies to arbitrary independent self switches and distinguished-current switch; it does not require \(q/\epsilon\to\infty\), diagonalizing the switching tests, or moving a time-ordered product through a modifier. It also applies when the exchanged \(q\) photon is Wightman: its mass-shell measure is applied only after the operator identity.

The mass coefficient of each shell is not declared zero. Its jet is subtracted in the defect forest and added back with its assigned local mass contact. The complete mass assignment and the kinetic/current Ward partner remain those of the fixed scheme. Their bounds from (1) are

\[
a_r=O(r^2L(r)^M),\qquad z_r=O(rL(r)^M).
\tag{8}
\]

When the hard-band sum is replaced by its complete local coefficient, the omitted kinetic/current tail below \(\lambda\) is \(O(\lambda L(\lambda)^{M'})\). The omitted mass value must stay paired with its contact as in (6), not estimated as \(O(\lambda^2)/\epsilon\). The paired local Taylor tail has derivative \(O(\lambda L(\lambda)^{M'})\), so its serial contribution is again \(O(\lambda L(\lambda)^{M'})\). This is precisely where retaining the serial contact is needed for uniformity in \(s\).

## Mixed and Weyl pieces

A mixed real \(k\) photon changes the first external shell to \((p+q\pm k+\epsilon T)^2=m^2\). On compact normalized insertion tests, timelikeness gives

\[
|k|\leq C(|q|+\epsilon|T|).
\tag{9}
\]

Thus the harder mixed \(k\) branch has empty support once \(\lambda/r\) is sufficiently small. For Schwartz insertion tests, it instead forces \(|T|\gtrsim r/\epsilon\); the polynomial coordinate losses are absorbed by arbitrarily rapid switching tails. A microscopic-minus-ray mixed factor already gains \(r\), from the exact-minus-eikonal real-soft propagator or numerator. Combining that gain with one power of the hierarchy tail gives \(r(\lambda/r)=\lambda\). In the comparable-scale part, \(r\asymp\lambda\) supplies the same bound directly.

The actual profile-convolution/Weyl replacement has a different, directly adequate bound. On a \(k\) band, \(\delta j=O(\epsilon/(r+\epsilon))\), the ordinary mode is \(O((r+\epsilon)^{-1})\), and the shell measure has size \(r^2\). The quadratic replacement error is consequently \(O(\epsilon)\) when \(r\geq\lambda\geq\epsilon\), hence \(O(\lambda)\). The Schwartz-profile and switching-tail estimates are those of [self-energy-tail.md](self-energy-tail.md).

These statements concern the defect and replacement errors. The Gaussian band itself is retained exactly.

## Retain the finite Gaussian band

For a spatial band bounded away from zero, its ray spectral density has the form \(\rho_r(\omega)=\omega A_r(\omega)\), with \(A_r\) even, supported at \(|\omega|\asymp r\), and \(A_r(0)=0\). Its sine kernel has the scaled form \(S_r(\tau)=r^2\widehat S_r(r\tau)\), with a uniformly Schwartz family \(\widehat S_r\), and

\[
\int_0^\infty\tau S_r(\tau)\,d\tau=0,
\qquad
\int_0^\infty\tau^2|S_r(\tau)|\,d\tau=O(r^{-1}).
\]

The exact half-ray formula therefore gives

\[
E_{r,\epsilon}=O(\epsilon/r).
\tag{10}
\]

At each fixed band its endpoint phase tends to zero. This convergence is not uniform in the subsequent band sum. In particular, \(\epsilon/r=(\lambda/r)(\epsilon/\lambda)\) is a hierarchy-ratio gain, not the global \(\lambda\) gain in (5). The bands near \(r\sim\epsilon\) retain the finite full-line phase \(c_2=i/(8\pi)\) established in [full-line-self-phase.md](full-line-self-phase.md).

The Gaussian source and modifier identities are kept at finite \(\epsilon\), with their independently switched, labeled photon colors. They preserve this phase. No step replaces their full current correction by zero on the basis of an exact forward charge fiber or a fixed-band limit.

## Ordered-sector estimate and limitation

Let \(\mathcal D_{qk,r}\) be the complete microscopic-minus-ray current/self defect after the joint local jets, their mass contacts, and endpoint conjugation have been combined, and after the spatial \(k\) band has been pushed forward. The preceding estimates give, in the constrained normalized Born-shell seminorms,

\[
\boxed{
\|\mathcal D_{qk,r}\|
\leq C\lambda L(r)^M,
\qquad \epsilon\leq\lambda\leq c r.
}
\tag{11}
\]

The bound includes the independent serial and shell variables and is uniform in \(\epsilon/\lambda\). Summing the harder bands gives

\[
\int_\lambda^{r_0}\frac{dr}{r}\,
C\lambda L(r)^M
\leq C'\lambda L(\lambda)^{M+1},
\tag{12}
\]

which is integrable against the marginal exchanged-photon measure \(d\lambda/\lambda\). The local-jet tails have the same positive degree. This proves the needed smaller-scale and global gain for this ordered defect sector after the band pushforward.

It does not prove a literal identity \(P_qM_{qk}=\mathfrak\Gamma_qP_qM_k\) at every unintegrated loop momentum. The scalar jet classification and the mass-value assignment used above belong to the integrated, symmetry-complete spatial band. The exact finite-cutoff Gaussian factorization supplies the reference part; (11) controls the microscopic difference from that reference. The reverse ordering, the comparable common face, and the finite reference addbacks still have to be associated consistently to conclude the full forward current group.

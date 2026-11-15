# Forward radiation and the fourth order one plus three cut

The connected order-three exchange-bremsstrahlung block obeys a bound strong enough to control its contribution to the fourth-order \(1+3\) unitarity cut, even at forward massive transfer. With compact Fourier switching support, compact separated outgoing electron momenta, and emitted photon \(h=\epsilon H\), \(H\) in a fixed bounded part of the positive light cone, its wave function satisfies

\[
|F^{[3]}_\epsilon(p,p',\epsilon H)|
\leq C_\Phi\epsilon^{-1}(1+|\log\epsilon|).
\tag{1}
\]

This uses the exact two external mass-shell constraints and the independent switching injections. It does not treat the Born exchange as a smooth function at forward transfer. The photon norm of this block in \(h^0\leq C\epsilon\) is therefore \(O(1+|\log\epsilon|)\), and its pairing with the \(O(\epsilon)\) first-order modified state vanishes.

The one-electron radiative block with a spectator can be bounded using the joint charged \(s=1\) normalization estimate, with its external photon absorbed by an invertible shift of the independent injections. Modifier-containing terms have corresponding elementary soft-photon power bounds. Under the scheme and compact-support hypotheses stated below, these estimates yield vanishing of the complete two-electron/one-photon part of the \(1+3\) cut. The derivation awaits independent review. It does not establish the forward fourth-order dispersive coefficient or a full two-scale radiative limit for arbitrary photon energy relative to transfer.

## Support and the required norm

Take fixed smooth compact two-electron input packets \(\Psi,\Phi\), each vanishing near coincident massive momenta. Initially assume \(\widetilde g\) is smooth and compactly supported, with the reality condition corresponding to real \(g\), and \(g(0)=1\). Profiles remain arbitrary real Schwartz functions of integral one. Sector measures are the allowed compact finite-variation measures.

Let

\[
A_{j,\epsilon}=[e^j]S_{\rm mod}(\eta,g_\epsilon).
\]

As explained in [forward-exchange.md](forward-exchange.md), the first-order modified state has, for small \(\epsilon\), only the relevant two-electron/one-photon component, with \(h^0\leq C\epsilon\), massive momenta in a fixed compact separated set \(\mathcal K\), and

\[
\|A_{1,\epsilon}\Psi\|\leq C_\Psi\epsilon.
\tag{2}
\]

Mass-gap-forbidden creation components vanish for sufficiently small switching support. Let \(P_\epsilon\) project onto this compact massive region and \(h^0\leq C\epsilon\). It suffices to prove

\[
\|P_\epsilon A_{3,\epsilon}\Phi\|=o(\epsilon^{-1}).
\tag{3}
\]

All estimates use the positive Fock norm to bound the Krein pairing. The fundamental symmetry is bounded, so this introduces no additional factor. The outgoing massive region is allowed to meet the incoming forward and exchanged-forward diagonals; only same-side coincidence is excluded.

## Exact connected exchange kernel

Fix outgoing electron momenta \(p,p'\in\mathcal K\) and let the emitted photon be \(h=\epsilon H\). Consider emission on the first electron line; the other line and exchange pairing are handled identically. Orient the virtual exchanged photon momentum as \(k\), and write its three independent switching injections as \(\epsilon Q_0,\epsilon Q_1,\epsilon Q_2\). Set

\[
r_1=h-\epsilon Q_0,
\qquad r_2=k-\epsilon Q_1,
\qquad r'_2=-k-\epsilon Q_2.
\tag{4}
\]

The incoming electron momenta are \(p+r_1+r_2\) and \(p'+r'_2\). Integrating their mass shells leaves

\[
C_1=2p\cdot(r_1+r_2)+(r_1+r_2)^2,
\qquad
C_2=2p'\cdot r'_2+(r'_2)^2.
\tag{5}
\]

Positive-energy restrictions are retained; they are smooth constants in the small compact transfer region. The two attachment orders on the emitting line contain

\[
\frac1{k^2+i0}\,
\delta(C_1)\delta(C_2)
\left\{\frac{N_1}{A_1+i0}+\frac{N_2}{A_2+i0}\right\},
\tag{6}
\]

where

\[
A_i=2p\cdot r_i+r_i^2.
\]

The \(N_i\) include the actual Dirac numerators, incoming wave packet, and smooth measure factors. For the present power estimate no equality of the two numerators is assumed. They are smooth with bounded derivatives on the compact regions after scaling.

On \(C_1=0\), the second denominator has the exact transported form

\[
A_2=-2(p+r_2)\cdot r_1-r_1^2.
\tag{7}
\]

This is the same restriction identity used in [forward-nested.md](forward-nested.md). It retains the outgoing endpoint of the exchange. In particular, when \(h=O(\epsilon)\), both attachment denominators cost \(\epsilon^{-1}\), even if \(|k|\gg\epsilon\). Equation (7) is applied to one boundary value restricted to its external delta. No product of opposite prescriptions on a single line is introduced.

## Exchange scale independent of emitted-photon scale

For a virtual-transfer annulus, write

\[
k=\rho K,\qquad t=\epsilon/\rho,\qquad
U=H-Q_0,\quad V=K-tQ_1,\quad W=-K-tQ_2,
\tag{8}
\]

where \(K\) lies in a fixed annulus, \(\epsilon\leq\rho\leq\rho_0\), and \(0<t\leq1\). The emitted photon remains \(\epsilon H\); it is not set proportional to the virtual-transfer shell radius. Define

\[
\begin{aligned}
B_1&=C_1/\rho
=2p\cdot(V+tU)+\rho(V+tU)^2,\\
B_2&=C_2/\rho
=2p'\cdot W+\rho W^2,\\
D_1&=A_1/\epsilon
=2p\cdot U+\epsilon U^2,\\
D_2&=2(p+\rho V)\cdot U+\epsilon U^2.
\end{aligned}
\tag{9}
\]

The normalized shell kernel from (6) is, up to smooth fixed factors,

\[
\epsilon^{-1}\frac1{K^2+i0}
\delta(B_1)\delta(B_2)
\left\{\frac{N_1}{D_1+i0}-\frac{N_2}{D_2-i0}\right\}.
\tag{10}
\]

Its prefactor follows directly from \(d^4k=\rho^4d^4K\), the photon factor \(\rho^{-2}\), the two mass-shell factors \(\rho^{-2}\), and the emitted-leg denominator \(\epsilon^{-1}\). The transfer shell is marginal; it costs no additional inverse power of \(\rho\).

The distribution in (10), with the explicit \(\epsilon^{-1}\) removed, has a uniform finite test-function seminorm bound, including \(t=0\):

* At \(t=0\), the two constraints are \(2p\cdot K+\rho K^2=0\) and \(-2p'\cdot K+\rho K^2=0\). Their normals in \(K\) are independent uniformly for small \(\rho\), because \(p,p'\) stay separated. If also \(K^2=0\), the second constraint gives \(p'\cdot K=0\), impossible for a nonzero null \(K\) and timelike \(p'\). Thus the photon pole is absent on this constrained annulus. Each \(D_j\) still has an independent \(Q_0^0\) coordinate with a future-timelike coefficient. The transported momentum \(p+\rho V\) is future timelike on the chosen small neighborhood.
* For \(t\) bounded below by a positive number, each summand has independent coordinates for the two deltas and its one massive pole. In the first summand use \(Q_0^0\) for \(D_1\), \(Q_1^0\) for \(B_1\), and \(Q_2^0\) for \(B_2\). The Jacobian is triangular up to smooth terms and bounded away from zero on each such compact \(t\) interval. In the second summand one can instead use the original \(A_2/\epsilon\) with \(Q_1^0\), then \(Q_0^0\) for \(B_1\) and \(Q_2^0\) for \(B_2\). The virtual momentum \(K\) stays independent, so its photon boundary value is an unchanged tensor factor.
* A finite cover combines these two coordinate descriptions. They are stable for small \(\rho\), uniformly in bounded \(H\), compact separated \((p,p')\), and compact scaled switching variables. Pulling back the fixed one-dimensional delta and Cauchy distributions then gives the uniform seminorm bound.

It follows that each virtual annulus contributes at most \(C\epsilon^{-1}\). There are \(O(1+|\log\epsilon|)\) annuli between \(\epsilon\) and \(\rho_0\).

For the inner region \(|k|\leq C\epsilon\), set \(k=\epsilon K\) on a ball including \(K=0\). The three switching-energy coordinates separate the two massive deltas and the selected intermediate pole as above, with \(t=1\). The independent photon distribution \((K^2+i0)^{-1}\) is well defined on this ball. The scaling is

\[
\epsilon^4\epsilon^{-2}\epsilon^{-2}\epsilon^{-1}
=\epsilon^{-1}.
\tag{11}
\]

Thus the inner region has the same bound as one outer annulus. Compact incoming and outgoing massive momenta bound the entire transfer. Away from the small forward region, the spectator mass-shell constraint keeps the exchanged photon uniformly spacelike; the remaining emitted-leg pole still costs only \(\epsilon^{-1}\). The exchanged-forward singularity is the same argument after relabeling the electron endpoints and retaining the Fermi sign.

This proves (1), uniformly on the selected output compact set. Integrating its square with \(d\mu_0(h)=\epsilon^2H^0\,dH^0d\omega/[2(2\pi)^3]\) gives

\[
\|P_\epsilon A^{[3]}_{\epsilon,\rm connected\ tree}\Phi\|
\leq C_\Phi(1+|\log\epsilon|).
\tag{12}
\]

Hence the connected-tree contribution to the \(1+3\) cut is \(O(\epsilon(1+|\log\epsilon|))\) and vanishes. This conclusion needs no forward finite-part identification of the third-order **limit**: the weaker power bound already suffices for the cut.

## Angular finite part and the transported soft current

The angular operator in [forward-angular.md](forward-angular.md) also identifies a controlled reference for the leading soft-forward kernel. On a compact elastic two-body fiber with relative momentum bounded away from zero, write

\[
(T_\chi f)(n)=\int_{S^2}
\frac{f(n')-\chi(n,n')f(n)}{1-n\cdot n'}\,d\Omega(n'),
\qquad \chi(n,n)=1.
\]

For any smooth matrix multiplier \(j(n,\omega)\), its commutator has the ordinary integrable kernel

\[
[M_j,T_\chi]f(n)
=\int_{S^2}
\frac{j(n,\omega)-j(n',\omega)}{1-n\cdot n'}f(n')\,d\Omega(n').
\tag{13}
\]

The profile-dependent diagonal subtraction cancels exactly. The numerator is \(O(\theta)\), so (13) maps smooth angular packets continuously to smooth angular packets. Simultaneous rotation derivatives give, for example,

\[
\|[M_j,T_\chi]f\|_{C^k}
\leq C_k\|j\|_{C^{k+1}}\|f\|_{C^k}.
\tag{14}
\]

For the photon current, \(j\) is the smooth angular function formed from \(p^\mu/(p\cdot n_\gamma)\), while the actual soft multiplier is \(j/r_\gamma\). Thus the outgoing-minus-incoming soft factor of an elastic finite-part Born operator is a commutator of the form \(r_\gamma^{-1}[M_j,T_\chi]\), which has no unextended forward \(\theta^{-2}\) pole. Keeping the two endpoint values is essential; replacing both by one frozen momentum would erase this commutator.

Multiplication by \(1-\widetilde\eta(r_\gamma n_\gamma)=O(r_\gamma)\) makes this reference contribution bounded in the same angular operator seminorm. This is an exact statement about the finite-part reference operator. For the full radiative kernel, changing the total two-body momentum by the emitted photon also changes the conservation surface and the fiber; equations (4)–(11) retain that change. No identification of the entire switched kernel with (13) is asserted. In particular, a full arbitrary-ratio limit in \((r_\gamma,|k|,\epsilon)\) would require more than this angular commutator.

## One-electron radiative block with spectator

The order-three microscopic coefficient also contains a radiative one-electron block with the other electron as spectator. Its loop, self-insertion and vertex pieces must be grouped as the charged kernel with one removed external photon. Use the scheme constructed in [joint-normalization.md](joint-normalization.md), and the reduced-kernel conventions of [normalization-scheme.md](normalization-scheme.md). For every fixed small \(\kappa>0\), its bound is

\[
t_{p,1}(\epsilon A)=O_{\mathcal D'}(\epsilon^{-\kappa}),
\tag{15}
\]

uniformly for compact on-shell base momentum \(p\), including the finite tangential derivatives needed below. This is the jointly switched \(s=1\) estimate, not a statement about a plane-wave vertex form factor.

If the photon is removed at vertex \(j\), absorb its phase \(h=\sigma\epsilon H\) into that vertex injection. Choose the relative and total variables

\[
A'_i=Q_i+\sigma H\delta_{ij}\quad(i<n),
\qquad B'=\sum_{i=1}^{n}Q_i+\sigma H.
\tag{16}
\]

If \(j=n\), only \(B'\) is shifted. For each bounded \(H\), (16) is an invertible triangular change of the full injection list. The reduced numerical kernel is independent of \(B'\), while the on-shell incoming endpoint is \(p+\epsilon B'\). Integrating its spatial momentum leaves

\[
\delta\bigl((p+\epsilon B')^2-m^2\bigr)
=\epsilon^{-1}\delta(2p\cdot B'+\epsilon B'^2).
\tag{17}
\]

The energy derivative of the argument on the right stays nonzero. Apply this delta in the independent \(B'\) variable first, and then use (15) on the correlated but uniformly smooth relative-variable switching test. This gives the output bound

\[
|F^{[3]}_{\epsilon,\rm one\ electron}(p,p',\epsilon H)|
\leq C\epsilon^{-1-\kappa},
\qquad
\|P_\epsilon A^{[3]}_{\epsilon,\rm one\ electron}\Phi\|
\leq C\epsilon^{-\kappa}.
\tag{18}
\]

The spectator delta simply evaluates the smooth two-electron input wave function. Antisymmetrization gives a finite sum of the same estimates. Tangential regularity ensures uniformity on the compact output set. This includes the grouped charged radiative loop and its allowed local terms; using a mass-unsubtracted isolated self insertion would not give the bound.

## Modifier-containing third-order term

Let \(W\) denote any linear outgoing, incoming, or sector Weyl generator, with the coupling removed, and let \(C\) denote a quadratic Coulomb multiplier. On compact massive supports,

\[
|w_\epsilon(p,k)|\leq
\frac{C_N(1+k^0)^{-N}}{k^0+\epsilon},
\qquad
\|w_\epsilon(p,\cdot)\|_{L^2(d\mu_0)}
\leq C(1+|\log\epsilon|)^{1/2}.
\tag{19}
\]

The required finite massive derivatives obey the same power estimate. Every contraction of two Weyl coefficients is therefore at most logarithmic. Coulomb multipliers are \(O(1+|\log\epsilon|)\) on compact separated two-electron velocities. Their self-pair is absent by the stated normal ordering. Compact sector measures preserve (19); they introduce no Coulomb velocity-diagonal multiplier.

The degree-three products are exhausted by their number of microscopic vertices:

| Microscopic order | Remaining modifier structure in the one-photon projection | Bound at \(h=\epsilon H\) |
| --- | --- | --- |
| Zero | Three linear Weyl factors, or one Weyl factor times a Coulomb phase | \(\epsilon^{-1}\) times a fixed logarithmic power |
| One | Two Weyl factors or one Coulomb phase, distributed on either side | \(\epsilon^{-1}\) times a fixed logarithmic power |
| Two | One Weyl factor on either side | \(\epsilon^{-1-\kappa}\) times a fixed logarithmic power |

For zero microscopic vertices, the surviving external photon contributes one factor (19), and the remaining factors form a logarithmic contraction or Coulomb multiplier. At one microscopic vertex, either the external photon is the microscopic photon and the two Weyl factors contract, or the external photon is a Weyl photon and the microscopic photon contracts with the other Weyl factor. In the second case the internal real photon has energy \(O(\epsilon)\): a compact massive on-shell electron cannot emit or absorb a nonzero real photon with only an \(O(\epsilon)\) injected momentum. Its measure supplies \(\epsilon^2\), while the Weyl coefficient and the bare first-order wave function each cost \(\epsilon^{-1}\). Their internal convolution is bounded, leaving the one external \(\epsilon^{-1}\) factor. The phase-times-first-order case is immediate.

At two microscopic vertices, a photonless elastic exchange block multiplied by a spectator Weyl photon has the bound \(\epsilon^{-1}(1+|\log\epsilon|)\). The elastic forward block has one photon denominator and two on-shell constraints: the argument of (8)–(11) without the emitted-leg denominator gives at most one logarithm, uniformly on bounded families of smooth compact massive input packets. When the Weyl factor is on the input side, it multiplies that packet by \(w_\epsilon(p,h)\), rather than being an independent scalar. For \(h=\epsilon H\) with bounded \(H\), the Cauchy-transform representation of the ray coefficient makes \(\epsilon w_\epsilon(p,h)\) uniformly bounded with every fixed finite number of massive-momentum derivatives. The required input family is therefore bounded after extracting the one factor \(\epsilon^{-1}\). A normalized one-electron self block instead obeys the \(s=0\) version of the joint bound, giving the harmless weaker allowance \(\epsilon^{-1-\kappa}\) after the external Weyl factor.

The other cases are a two-photon microscopic term with one photon annihilated by \(W\), or a Compton term acting on the photon created by \(W\). If the final photon has energy \(O(\epsilon)\), the interacting other photon also has energy \(O(\epsilon)\). For Compton scattering, write the on-shell relation

\[
p_{\rm out}=p_{\rm in}+k'-h+\epsilon Q.
\]

Compact timelike \(p_{\rm in}\) gives \(p_{\rm in}\cdot k'\geq c|\mathbf k'|\). Its squared on-shell equation implies

\[
2p_{\rm in}\cdot k'\leq C\epsilon(1+|\mathbf k'|),
\]

so the term proportional to \(\epsilon|\mathbf k'|\) can be absorbed and \(|\mathbf k'|\leq C'\epsilon\). Two-photon emission has the same conclusion from positivity of both photon energies. The two-vertex wave function is at most \(O(\epsilon^{-2})\): its remaining total on-shell energy delta costs \(\epsilon^{-1}\), and its one internal electron denominator costs \(\epsilon^{-1}\) in an independent relative switching-energy variable. For disconnected one-vertex interactions, two energy factors give the same power. Pure-photon two-point terms obey this bound as well under the photon normalization. Multiplication by \(w_\epsilon(k')=O(\epsilon^{-1})\) and integration over \(d\mu_0(k')=O(\epsilon^2)\) leaves \(O(\epsilon^{-1})\).

These estimates include products with linear generators on both sides and with the sector operator: total charge and charge density factors are finite smooth multipliers on the fixed massive sectors. Thus, for some finite \(N\) and every sufficiently small chosen \(\kappa>0\),

\[
\|P_\epsilon A^{[3]}_{\epsilon,\rm modifier}\Phi\|
\leq C_\Phi\epsilon^{-\kappa}(1+|\log\epsilon|)^N.
\tag{20}
\]

## Cut conclusion and remaining scope

Combining (12), (18), and (20), choose \(0<\kappa<1\). On this compact packet class with compact Fourier switching support,

\[
\boxed{
\|P_\epsilon A_{3,\epsilon}\Phi\|
\leq C_\Phi\epsilon^{-\kappa}(1+|\log\epsilon|)^N
=o(\epsilon^{-1}).
}
\tag{21}
\]

Equation (2) now gives

\[
|(A_{1,\epsilon}\Psi\mid A_{3,\epsilon}\Phi)|
\leq C\epsilon^{1-\kappa}(1+|\log\epsilon|)^N
\longrightarrow0,
\tag{22}
\]

and similarly for the \(3+1\) term. Together with the established strong second-order limit, the fourth-order unitarity identity therefore yields the Hermitian-part limit

\[
\lim_{\epsilon\downarrow0}
\bigl(\Psi\mid(A_{4,\epsilon}+A_{4,\epsilon}^*)\Phi\bigr)
=-(A_2\Psi\mid A_2\Phi)
\tag{23}
\]

for these two-electron states and this switching class, under the joint scheme hypothesis used in (15). This conclusion includes forward transfer. It is a limit of the Hermitian part, not an existence theorem for \(A_4\) itself.

The connected-tree estimate (1) does not depend on the charged-loop normalization input; the extension from that block to the complete cut uses the grouped \(s=1\) estimate and the modifier classification. An arbitrary-Schwartz switching extension of the shrinking-photon **norm** bound (21) has not been written here. Scalar switching localization alone does not prove it, because the output projection depends on \(\epsilon\); one must control the associated finite derivative losses in the external momentum variables. Nor does (21) give a uniform radiative bound for all independent ratios of emitted-photon energy and transfer: it deliberately controls the \(h^0=O(\epsilon)\) region selected by the first-order factor. The full radiative soft-forward limit and the dispersive forward fourth-order assembly remain separate tasks.

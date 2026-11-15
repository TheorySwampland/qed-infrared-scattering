# One-particle self phase and the printed zero claim

This is a targeted check of the actual one-particle order-\(e^2\) coefficient, prompted by [full-line-self-phase.md](full-line-self-phase.md). Direct expansion of the authoritative modifiers and an independent position-space commutator calculation confirm

\[
[e^2]S_{\rm mod}\big|_{\rm isolated\ one\ charged\ line}
=\frac{i}{8\pi}\,1
\tag{1}
\]

for a mass-normalized microscopic scheme, with the vacuum group normalized separately. The result applies equally to an electron and a positron. No allowed residual local self counterterm, one-particle Coulomb term, or sector-conjugation term cancels it.

The precise source discrepancy is in the reduction of the general expression to the microscopic dispersive term alone. The source's general second-order formula need not itself be algebraically wrong: its two asymptotic difference groups together retain the commutator responsible for (1). The claim that those contributions vanish on the isolated one-particle channel is incompatible with the explicit modifier definition.

## Exact expansion

Suppress \(e\), and let

\[
L=\mathcal L(g),\qquad
O=\mathcal L_{\rm out}(\eta,g),\qquad
I=\mathcal L_{\rm in}(\eta,g),\qquad
E=L-O-I.
\]

On the one-massive-particle sector, the normal-ordered Coulomb density product is identically zero. Before sector conjugation, the explicit product

\[
e^{-ieO}
\left(1+ieL-\frac{e^2}{2}T(L,L)+\cdots\right)
e^{-ieI}
\]

has coefficient

\[
A_2=-\frac12T(L,L)+OL+LI-OI-\frac12O^2-\frac12I^2.
\tag{2}
\]

Expanding \(L=O+I+E\) in the ordinary products, without changing the time-ordered term, gives

\[
A_2
=-\frac12\bigl(T(L,L)-L^2\bigr)
+\frac12[O,I]
+\frac12[O-I,E]-\frac12E^2.
\tag{3}
\]

The sector operator has first coefficient \(R_1=-iU\), with \(U\) the Hermitian smeared sector vertex. Conjugation adds only

\[
[R_1,iE]=[U,E]
\tag{4}
\]

at this order. Terms from \(R\) and \(R^{-1}\) acting on the zeroth-order identity cancel exactly. The sector current commutes with the massive density, so it creates no extra Coulomb-density term.

For compact one-particle packets and compact normalized Fourier switching support, \(E\) produces only a photon with energy \(O(\epsilon)\), with bounded wave function and norm \(O(\epsilon)\). The asymptotic and sector generators restricted to this photon region have bounded norm, since their modes are bounded by \(C/(r+\epsilon)\) and

\[
\int_0^{C\epsilon}\frac{r\,dr}{(r+\epsilon)^2}=O(1).
\]

Thus the last two terms of (3) and (4) vanish as forms. This is the existing first-order recoil estimate, not a new assumption that a vanishing first-order vector can be multiplied by an arbitrary unbounded operator. Only the overlapping soft-photon projection is used. The fixed-distribution localization and dyadic argument in [forward-cut-tail.md](forward-cut-tail.md) supplies the corresponding Schwartz-switch extension.

The mass-normalized microscopic dispersive term in (3) vanishes by the symmetric two-switching-slot argument: its leading threshold terms are \(s\log|s|\) and \(s\), and the external on-shell delta pairs \(s\) with \(-s+O(\epsilon^2)\). This is the calculation retained from the source's self-energy subsection, with the revised field convention used for its numerical kernel. The term left to evaluate is therefore \([O,I]/2\).

## Independent commutator calculation

Fix one charged momentum \(p=mv\). Both density factors act at this momentum, and their charges multiply to \(q^2=1\). In the rest frame \(v=(1,\mathbf0)\), the projected photon field is \(A_0\). The stated photon CCR gives

\[
[A_0(x),A_0(y)]
=\frac{i}{2\pi}\operatorname{sgn}(x^0-y^0)\,
\delta\bigl((x-y)^2\bigr).
\tag{5}
\]

The positive sign is important: the scalar-field commutator has the opposite sign, and the QED \(A_0\) covariance has Krein sign \(-1\).

At switching equal to one, substitute \(x=vt+X\), \(y=vs+Y\), where \(t\geq0\), \(s\leq0\), and the two profile factors are \(\eta_v(X)\eta_v(Y)\). Put \(\tau=t-s\geq0\), \(a=X^0-Y^0\), and \(r=|\mathbf X-\mathbf Y|\). The length of the set of splits \(t-s=\tau\) is \(\tau\). Hence

\[
[O,I]
=\frac{i}{2\pi}
\int d^4X\,d^4Y\,\eta_v(X)\eta_v(Y)\,F(a,r),
\tag{6}
\]

where, for \(r>0\),

\[
\begin{aligned}
F(a,r)
&=\int_0^\infty d\tau\,\tau\,
\operatorname{sgn}(\tau+a)
\delta\bigl((\tau+a)^2-r^2\bigr)\\
&=\frac{(r-a)_+-(-r-a)_+}{2r}.
\end{aligned}
\tag{7}
\]

This function lies between zero and one and satisfies

\[
F(a,r)+F(-a,r)=1.
\tag{8}
\]

Exchanging \(X,Y\) in (6) leaves the profile product unchanged and sends \(a\) to \(-a\). Since \(\int\eta_v=1\), equations (6)–(8) give

\[
[O,I]=\frac{i}{4\pi}\,1.
\tag{9}
\]

The \(r=0\) set is harmless in the distributional integral. This derivation requires neither an even profile nor a positive profile; reality and the given normalization suffice.

The actual switch \(g_\epsilon(vt+X)g_\epsilon(vs+Y)\) converges to one in this expression. Before cancellation of the two light-cone roots, the absolute root weight is bounded by a constant times \(1+|a|/r\). The \(1/r\) singularity is locally integrable in the three spatial difference variables; the Schwartz profile product controls its large-coordinate moments. Since \(g_\epsilon\) is uniformly bounded, dominated convergence proves the same limit for every fixed allowed switching function. Lorentz transformation returns the result to every timelike \(v\), and the constants are uniform on compact massive-momentum support.

As a check on normalization, the momentum-space radial density is

\[
C=\frac{4\pi}{2(2\pi)^3}=\frac1{4\pi^2}.
\]

The QED covariance sign \(\kappa=-1\) gives \([O,I]=-i\kappa\pi C=i/(4\pi)\), agreeing with (9). Its coefficient in (3) is one half, proving (1).

## What the source formula retains

In the pinned [1906 source](../input/arxiv-1906.00940v3/source/ir_problem.tex), the two asymptotic groups inside the parentheses labelled eq:second_order_general are

\[
\mathcal B
=\overline T(O+I,O+I)-(O+I)^2
-2\overline T(I,O)+2IO.
\tag{10}
\]

Any bilinear symmetric interpretation of this anti-time-ordered product consistent with the explicit same-half-line modifiers must satisfy, on one charged particle,

\[
\overline T(O,O)=O^2,\qquad
\overline T(I,I)=I^2.
\tag{11}
\]

This follows because the quadratic Coulomb factor is zero there. Expanding (10) using only symmetry and (11), independently of how the mixed product is named, gives

\[
\mathcal B
=O^2+I^2+2\overline T(I,O)
-(O^2+I^2+OI+IO)
-2\overline T(I,O)+2IO
=-[O,I].
\tag{12}
\]

The overall source prefactor is \(i^2/2=-1/2\), so (12) supplies exactly \(+[O,I]/2\). If a convention sets the mixed difference \(\overline T(I,O)-IO\) to zero, the other difference in (10) remains \(-[O,I]\). If instead it sets the first difference to zero, the mixed group must retain \(-[O,I]\). They cannot both be discarded.

The source's self-energy subsection begins by identifying the isolated contribution with \(T(L,L)-L^2\) alone and concludes zero. That reduction loses (12). An unstated modification of the mixed anti-time-ordering convention cannot fix the problem while preserving bilinearity, symmetry, the same-half-line explicit modifiers, and ordinary multiplication of the linear Weyl generators.

## No available cancellation

At this order the connected local self ambiguity is \(P(q)=a+b\slashed q\). Finite adiabatic convergence fixes the projected mass combination \(a+mb=0\). The residual term \(b(\slashed q-m)\) is exactly zero after symmetrizing the two equal switching slots. Indeed, the two routed internal momenta average to \((p+p')/2\), and

\[
\bar u(p)
\left(\frac{\slashed p+\slashed p'}2-m\right)
u(p')=0.
\tag{13}
\]

A remaining scalar mass term instead produces the known \(\epsilon^{-1}\) line-integral divergence. It cannot tune a finite universal phase. The stronger full-matrix mass prescription only reduces this freedom further.

The Coulomb exponent has the specified sum over distinct particles and is zero on one particle. The ordinary density product in the linear-generator commutator retains its diagonal one-particle contraction. The domain's exclusion of coincident momenta of distinct massive particles does not remove this contraction. Changing the particle's charge sign or the value assigned to a half-line step function at its endpoint does not change (9).

A vacuum counterterm belongs to a separate disconnected channel and cannot cancel a charged-particle phase selectively. Terms of lower derivative degree diverge under switching removal; a degree-four vacuum term depends on the switching shape and is incompatible with a universal cancellation for all switches. A deliberate particle-number rephasing of the modifiers could remove (1), but no such factor appears in the authoritative definition.

The checked discrepancy therefore changes the isolated self coefficient from the printed zero to a finite universal phase. It does not by itself obstruct any conjectured scattering clause: the phase is independent of switching and profile and commutes with the free BRST charge.

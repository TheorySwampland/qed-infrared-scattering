# The isolated charged-line phase at second order

The revised explicit modifiers retain an ordinary incoming–outgoing Weyl commutator on a one-electron state. Their Coulomb exponents remove particle self-pairs, but that does not remove the self contribution to the commutator of their linear generators. With mass normalization, the isolated second-order coefficient therefore has the finite phase

\[
\boxed{[e^2]S_{\rm mod}\big|_{\text{one charged particle, self group}}
=\frac{i}{8\pi}\,1}
\tag{1}
\]

in the QED conventions of the authoritative problem. The same result holds for a positron. This calculation is new and awaits independent review. It does not refute any clause of the proposition: the phase is finite, independent of switching and profile, and commutes with the BRST charge. It does invalidate importing the printed source's zero isolated-self conclusion without checking the explicit modifier algebra.

## Exact cutoff algebra

Suppress the coupling and write the Hermitian smeared vertices as

\[
L=\mathcal L(g),\qquad
O=\int gJ_{\rm out}\cdot A,\qquad
I=\int gJ_{\rm in}\cdot A,\qquad
E=L-O-I.
\]

Consider matrix elements between compact smooth one-electron wave packets with no photons. The normal-ordered Coulomb density product is zero in this massive sector. Expanding the two Weyl factors and the microscopic series gives, before sector conjugation,

\[
A_2=-\tfrac12T(L,L)+OL+LI-OI-\tfrac12O^2-\tfrac12I^2.
\tag{2}
\]

This is an identity for the explicit series in the problem. Replacing \(L=O+I+E\) only in its ordinary products gives

\[
\boxed{
A_2=-\tfrac12\bigl(T(L,L)-L^2\bigr)
+\tfrac12[O,I]
+\tfrac12[O-I,E]-\tfrac12E^2.
}
\tag{3}
\]

Sector conjugation adds \([R_1,iE]\), where \(R_1=[e]R\). There is no second-order sector term acting on the identity. The commutator in (3) uses the ordinary density product. It must not be changed to its Wick-ordered two-particle part.

For compact Fourier switching support, the relevant component of \(E\) has photon energy \(O(\epsilon)\), bounded wave function, and norm \(O(\epsilon)\) on these packets. This is the first-order delta-recoil estimate used in [forward-cut-tail.md](forward-cut-tail.md). On that same photon region the \(O,I,R_1\) modes, bounded by \(C/(r+\epsilon)\), have bounded norm because

\[
\int_0^{C\epsilon}\frac{r\,dr}{(r+\epsilon)^2}=O(1).
\]

Consequently the last two terms of (3) and the sector commutator tend to zero as forms. Creation of extra massive particles is excluded near zero actual injection by the mass gap. Vacuum terms are a separate disconnected group with the existing vacuum normalization. The estimates are uniform on bounded compact switching-test families; polarization and [scaling-tail.md](scaling-tail.md) extend the resulting scalar point value to arbitrary Schwartz switching.

## The microscopic dispersive term

The first term of (3) is the ordinary microscopic time-ordered coefficient minus its ordinary-product contribution. Its connected two-fermion numerical kernel is the dispersive self-energy matrix. The direct revised Wick calculation in [self-energy.md](self-energy.md) gives a mass-zero threshold expansion whose positive-energy matrix element has the form

\[
a\,s\log|s|+b\,s+O(s^2\log|s|),
\qquad s=q^2-m^2,
\tag{4}
\]

with the prescribed local scheme constants. The source's printed slash coefficient differs from the revised field convention, but the odd leading dependence in (4) does not.

Keep the two independent self injections \(\epsilon A\) and \(\epsilon(B-A)\). The outgoing mass shell constrains

\[
2p\cdot B=O(\epsilon),
\]

on bounded normalized tests. Symmetrizing the two switching slots therefore pairs the two leading residual energies as \(s\) and \(-s+O(\epsilon^2)\). The \(s\log|s|\) and linear terms cancel to the required order. The remaining external energy delta costs \(\epsilon^{-1}\), leaving \(O(\epsilon(1+|\log\epsilon|)^N)\), or the weaker sufficient \(O(\epsilon^{1-\delta})\) for any fixed small \(\delta>0\). The spinor changes and analytic kinetic terms satisfy the same estimate by the on-shell Dirac equations.

Thus

\[
\lim_{\epsilon\downarrow0}
\bigl(\Psi\mid(T(L,L)-L^2)\Phi\bigr)_{
\rm connected\ self}=0.
\tag{5}
\]

This is the part of the source's isolated-self calculation that survives unchanged in structure. It does not dispose of the second term in (3).

## Incoming–outgoing commutator

On a charged one-particle state, both current densities act at its momentum \(p=mv\); their charge signs square to one. The commutator is diagonal in momentum and spin. With the QED photon CCR, the projected photon covariance has sign \(\kappa=-1\). In the rest frame of \(v\), write its profile-smeared covariance as

\[
\langle\Phi(t)\Phi(s)\rangle
=\kappa\int_0^\infty\omega A_v(\omega)
e^{-i\omega(t-s)}d\omega,
\]

\[
A_v(\omega)
=\frac1{2(2\pi)^3}\int_{S^2}
|\widetilde\eta_v(\omega,\omega n)|^2d\Omega,
\qquad A_v(0)=\frac1{4\pi^2}=:C.
\tag{6}
\]

Here \(\eta_v\) is the Lorentz-transformed real profile. The function \(A_v\) is real, even, and Schwartz, since the profile is real and Schwartz. Its zero value is fixed by \(\widetilde\eta(0)=1\), independently of \(v\).

Put

\[
S_v(\tau)=\int_0^\infty\omega A_v(\omega)\sin(\omega\tau)d\omega.
\]

At switching equal to one the cross-half-line commutator is

\[
[O,I]=-2i\kappa
\int_0^\infty dt\int_{-\infty}^0ds\,S_v(t-s)
=-2i\kappa\int_0^\infty\tau S_v(\tau)d\tau.
\tag{7}
\]

This integral converges. The cosine transform of the even Schwartz function \(A_v\) is Schwartz, and \(S_v\) is minus its derivative. Therefore

\[
\int_0^\infty\tau S_v(\tau)d\tau
=\frac\pi2 A_v(0)=\frac\pi2C,
\qquad
[O,I]\longrightarrow-i\kappa\pi C.
\tag{8}
\]

The actual spacetime switch in the problem gives the same limit. In position space the commutator is supported on the light cone of

\[
v(t-s)+X-Y,
\qquad t\geq0, s\leq0.
\]

Writing \(\tau=t-s\), the length of the allowed split into \(t,s\) is \(\tau\). In the rest frame, the light-cone delta integrates \(\tau\) with weight bounded by a constant times \(1+|X^0-Y^0|/|\mathbf X-\mathbf Y|\). Its spatial singularity is locally integrable, and the two Schwartz profiles control every large-coordinate moment. Thus bounded \(g_\epsilon\) permits dominated convergence to one in this cross-half-line expression, uniformly on compact massive supports. Taylor expansion of the switch gives an \(O(\epsilon)\) error with finite profile/switching seminorms. This cross expression has no divergent same-half-line mass integral.

Equations (3), (5), and (8) give

\[
\lim A_2=-\frac{i\kappa\pi C}{2}\,1
=\frac{i}{8\pi}\,1,
\tag{9}
\]

on the specified isolated charged-line channel. The same computation applies to positrons. The positive result for \(\kappa=-1\) is fixed by the metric sign in the stated photon CCR.

## Relation to the half-ray comparator

In [self-ray-comparator.md](self-ray-comparator.md), each smooth half-ray gives

\[
E_\pm\longrightarrow i\pi C/4.
\]

For incoming times \(t>s\) with \(t,s<0\), reflection gives a positive separation \(t-s\); it does not reverse the sign of the sine kernel. Hence the two endpoint phases add. The dressed full chronological source is a scalar,

\[
D_{\rm out}U_{\rm ren}D_{\rm in}
=c_+c_-\,1,
\]

and its order-two value is exactly (9). Its coefficient with an uncontracted photon is zero even though its scalar coefficient is nonzero. This is the distinction needed in the marked radiative calculation.

## Source comparison and consequence

The pinned source's isolated-self subsection reduces the channel to the term in (5) and concludes zero. Its general formula `eq:second_order_general` need not itself be algebraically false: as the independent position-space check in [self-phase-source-check.md](self-phase-source-check.md) shows, its two asymptotic difference groups together retain \(-[O,I]\) inside the overall prefactor \(-1/2\). They cannot both be discarded on a one-particle state. The ordinary self part survives because only the Coulomb exponent has the Wick-ordered density product. The subsequent reduction to (5) alone cannot be imported as a zero statement for this series. No input definition or source file is altered by this observation.

The charge Ward identity still reads \(\int I_g^0=Q S_{\rm mod}(g)\). Its isolated order-two value is therefore \(Q\) times (9), rather than zero. Any continuous current charge jet must reproduce that phase; a current correction relative to the same scattering factor still has the original physical charge. Hard photon bands bounded away from zero have \(A_v(0)=0\), so this phase is absent in the fixed-hard-band charge-jet calculation.

The phase is independent of both profiles, and on the one-particle sector the ordinary Weyl intertwiner is canceled by its inverse in the covariance identity. It also commutes with the free BRST charge. Thus the finding changes the bookkeeping of the forward soft-current reference but supplies no counterexample to convergence, profile covariance, or BRST descent. The full all-order question remains open.

# Forward vertex and external self-energy group

The one-loop vertex remainder has a uniform distributional estimate through zero momentum transfer: the two electron denominators have the same Feynman prescription, so coincident incoming and outgoing velocities produce a squared pole, not a pinch. The estimate remains valid after the two external electron mass-shell constraints and the exchanged Born photon are retained. Subtracting the forward jet of this remainder gains the product of the transfer and loop scales.

The actual vertex/self/Weyl group with its loop photon bounded away from zero also has a forward adiabatic limit. Its constant charge jet cancels by the Ward-related kinetic/current insertion before a limit is taken. What remains unproved is the complete soft-loop current reference in the joint transfer/switching boundary. The charge Ward identity fixes its exact zero-transfer fiber, but does not alone give a joint current jet. The finite isolated particle phase described below must be retained. The derivations await independent review.

## Group and momentum constraint

Keep compact incoming electron momenta \(p,p_2\), separated from coincidence, and use one direct exchange routing. Write \(q\) for the exchanged photon and \(k\) for the photon in the one-loop correction on the first charged line. The outgoing momenta are integrated against smooth compact packets with their actual mass shells. For the virtual vertex and external-self terms the constraints are

\[
C_1=(p+q+\epsilon T)^2-m^2,
\qquad
C_2=(p_2-q+\epsilon T_2)^2-m^2.
\tag{1}
\]

The exchanged photon contributes \((q^2+i0)^{-1}\). The virtual loop momentum cancels from (1). No constraint is used to set an internal switching injection to zero.

The group under consideration includes the proper one-loop current vertex, its incoming and outgoing external-self insertions, the corresponding same-particle mixed/Weyl terms, and the local mass/kinetic/current counterterms. The exchanged photon's modifier completion is also retained when a forward finite part is formed. Photon self-energy in the exchanged line, the two-interparticle-photon box group, and sector conjugation are distinct groups.

For a vertex graph, independent linear combinations of the four original vertex injections can be chosen as \(A,B,T,T_2\). On \(C_1=0\), put \(p'=p+q+\epsilon T\). Its internal electron denominators then have the form

\[
D_1=(p-k+\epsilon A)^2-m^2+i0,
\qquad
D_2=(p'-k+\epsilon B)^2-m^2+i0.
\tag{2}
\]

Both prescriptions are \(+i0\). In an external-self term use its relative injection, its independent serial total, and the current-vertex injection as three independent variables on the corrected line; the total \(T\) in (1) is again independent of the two self variables. This prevents an artificial multiplication of the serial pole with a delta in the same variable.

## Coincident-velocity vertex lemma

For the common prescription,

\[
\frac1{D_1D_2}
=\int_0^1\frac{da}{[aD_1+(1-a)D_2]^2}.
\tag{3}
\]

The convex momentum \(P_a=ap+(1-a)p'\) remains future timelike uniformly on compact massive sets, including \(p'=p\). Write \(k=rK\), \(\epsilon=rt\). The combined denominator, divided by \(r\), is

\[
a_0=-2P_a\cdot K
+2t\{a p\cdot A+(1-a)p'\cdot B\},
\]

\[
a_0+r b_0,
\qquad
b_0=a(-K+tA)^2+(1-a)(-K+tB)^2.
\tag{4}
\]

On a compact \(K\) annulus, the photon factor times \((a_0+r b_0+i0)^{-2}\) is a smooth distribution family in \(r,t,p,p',a\). At \(t=0\), a nonzero null \(K\) cannot satisfy \(P_a\cdot K=0\). At \(t>0\), use the energy component of \(A\) or \(B\), choosing the Feynman weight at least \(1/2\), as the massive-pole coordinate. This construction is uniform at the Feynman-parameter endpoints. Higher powers from parameter derivatives have the same common prescription.

Subtracting the eikonal denominator product therefore gains \(r\) in a finite normalized distribution seminorm. The Dirac numerator difference has the same gain. A finite number of derivatives in either on-shell massive momentum does not change it. For the soft-localized exact-minus-eikonal remainder \(R_\epsilon(p,p')\), including a localized smooth test in the independent injections,

\[
\sup_\epsilon\|R_\epsilon\|_{C^j(p,p')}<\infty,
\qquad
\|R_\epsilon-R_0\|_{C^j(p,p')}
\leq C_j\epsilon(1+|\log\epsilon|).
\tag{5}
\]

For the rate, the outer normalized difference is \(O(r)\), including its derivative in \(t\). Comparing \(t=\epsilon/r\) with zero costs \(O(\epsilon)\) per shell. The inner ball contributes \(O(\epsilon)\), using independent switching energies while keeping the photon distribution fixed at its origin. Summing the outer shells gives (5).

Schwartz injection tests are allowed. On \(|Q|\asymp R\), either \(|tQ|\) stays in a fixed small set and the preceding compact atlas applies, or \(t\gtrsim R^{-1}\). In the latter region the selected switching-energy coordinate has derivative bounded below by \(c/R\), after localizing actual injections near zero. Its coordinate losses are polynomial in \(R\), and Schwartz decay sums them. The complement of the actual-injection localization is rapidly small, including finite external momentum derivatives, by temperedness. This argument concerns the vertex subgraph before multiplying it by the forward Born distribution.

There is no additional hard vertex threshold at \(q=0\). Ordinary on-shell Feynman parameters give the denominator polynomial

\[
\Delta=m^2(u+v)^2-q^2uv
=(u+v)^2[m^2-q^2\theta(1-\theta)],
\qquad \theta=u/(u+v).
\]

For the spacelike transfer between future on-shell massive momenta, the bracket is bounded below by \(m^2\). Its only small endpoint is the soft loop already retained in (4); this observation is not substituted for the finite-switching proof.

## Add the forward constraints

Set \(q=\lambda Q\), \(k=rK\), with both normalized momenta on compact annuli, and \(\epsilon\leq\min(\lambda,r)\). The two natural switching ratios are

\[
t_q=\epsilon/\lambda,\qquad t_k=\epsilon/r.
\]

First impose \(C_1=0\) when writing \(D_2\). In particular,

\[
\frac{\delta(C_1)}{C_1+r d_2+i0}
=\frac1r\frac{\delta(C_1)}{d_2+i0}.
\tag{6}
\]

This removes the spurious \((\lambda/r)C_1\) term that would appear if one scaled the unrestrained second electron denominator first.

The normalized virtual product is uniform through both \(\lambda/r\to0\) and \(r/\lambda\to0\):

* If \(t_q=0\), the two constraints put the nonzero \(Q\) in the spacelike transverse region of the distinct velocities \(p,p_2\); the \(Q\)-photon pole is absent. If \(t_q>0\), independent \(T,T_2\) energy coordinates separate the deltas while the photon distribution in \(Q\) remains fixed.
* If \(t_k=0\), the timelike convex momentum in (3) excludes an intersection of the \(K\)-photon pole with the combined electron pole. If \(t_k>0\), an independent \(A\) or \(B\) energy coordinate supplies that pole coordinate. The external constraints involve neither of these independent relative coordinates.

Small recoil preserves these facts. The measures and distributions have exactly marginal leading degree:

\[
d^4q\,d^4k: \lambda^4r^4,
\quad(q^2k^2)^{-1}: \lambda^{-2}r^{-2},
\quad\delta(C_1)\delta(C_2):\ \lambda^{-2},
\quad(D_1D_2)^{-1}:\ r^{-2}.
\tag{7}
\]

There is no negative power of \(\lambda/r\) hidden in (7).

Hold the actual constraints (1) fixed when subtracting the forward jet of the loop remainder. Since \(p'-p=q+\epsilon T=O(\lambda)\), (5) and the parameter-family proof give the double-shell estimate

\[
\boxed{
\text{vertex recoil remainder minus its forward jet}
=O_{\mathcal D'}(\lambda r).
}
\tag{8}
\]

The \(O(\lambda)\) factor is a coefficient difference; it does not replace \(\delta(C_1)\) by a delta with \(q=0\). Its \(|T|\) factor is absorbed by a Schwartz seminorm. Thus this explicitly jet-subtracted remainder has a forward switching-independent limit, including its dispersive boundary values. Its double-shell integral is bounded by \(\int d\lambda/\lambda\,dr/r\,\lambda r\).

## Mixed real-photon constraint

For a mixed loop photon on the massless shell, the first constraint instead reads

\[
C_1^{\rm mix}=(p+q\pm k+\epsilon T)^2-m^2.
\tag{9}
\]

For compact normalized switching tests, timelikeness and \(p\cdot k\geq c|k|\) imply

\[
|k|\leq C(|q|+\epsilon)
\tag{10}
\]

on its small-momentum support. Thus the region \(|k|\gg|q|\geq\epsilon\) is empty. For Schwartz tests, the omitted region forces \(|T|\gtrsim |k|/\epsilon\) and has arbitrarily rapid tail suppression after the finite coordinate losses are included.

When \(r\leq C\lambda\), write \(s=r/\lambda\). The normalized first constraint is

\[
2p\cdot(Q\pm sK+t_qT)
+\lambda(Q\pm sK+t_qT)^2,
\]

and the second is the corresponding \(p_2\) expression. At zero switching, the second delta excludes a nonzero-null \(Q\), and the two massive normals remain independent. At positive switching the \(T,T_2\) energies separate them. An electron propagator adjacent to the real \(k\) is off its pole at \(t_k=0\); at positive \(t_k\) its independent relative injection supplies a pole coordinate. A Weyl denominator has the same property. This gives a smooth normalized mixed family through \(s=0\), including the actual delta shift in (9).

The mixed constraint is a reason not to replace the complete current group by a plane-wave form factor multiplying the Born kernel. Mixed terms have a shifted conservation surface. They must be combined with their reference and diagonal subtractions before the joint forward limit is taken.

## Actual hard-loop group

Fix \(\kappa>0\), and apply the same real spatial-in-\(w\) photon filter, vanishing for \(|k_\perp|<\kappa\), to the virtual self/vertex blocks and their cut-related terms. Its positive-energy gap makes the hard block smooth in all sufficiently small actual insertions. This is the time-local filter needed for its adjoint reality; an arbitrary four-energy cutoff is not assigned that property. The auxiliary \(w\) is held fixed during the Ward derivative and is set to \(p/m\) afterward.

Split the local mass-value subtraction consistently between this hard part and its soft complement; their sum remains the fixed microscopic normalization. The hard self/current Taylor jets have the covariant Hermitian form

\[
D_Z=Z^{1/2}D Z^{1/2},
\qquad
\frac{\delta D_Z}{\delta A_\mu}
=Z\frac{\delta D}{\delta A_\mu},
\]

with the derivative-switching and mass-cross terms retained as in [local-ray-jet.md](local-ray-jet.md). Consequently a current insertion between the two corrected Green kernels satisfies the exact identity

\[
G_Z\left(Z\frac{\delta D}{\delta A_\mu}\right)G_Z
=Z^{-1/2}
G\frac{\delta D}{\delta A_\mu}G
Z^{-1/2}.
\tag{11}
\]

The internal kinetic/current factors cancel. Remote scattering endpoints have \(g=0\), so their \(Z\) factors are one. This is the finite-cutoff cancellation of the hard constant charge jet, rather than an inference from the proper vertex alone. All momenta carried by derivatives of switching remain in (11).

After this cancellation, the hard-loop correction is \(O(|q|+\epsilon)\) in the finite joint test seminorms. The constrained Born shell is marginal by the one-exchange version of (7). Its outer forward shells are therefore summable, and its inner \(|q|=O(\epsilon)\) contribution vanishes. Hard mixed real photons are absent near the forward tip by (10). The hard pure-Weyl mode is the outgoing-minus-incoming current difference, \(O(|p'-p|)+O(\epsilon)\) on a hard photon band; its contractions have the same or better forward degree.

Thus, for every fixed \(\kappa>0\), this **actual hard-loop vertex/self/Weyl group**, including its prescribed forward exchange subtraction, has a switching-independent forward limit on the compact packet class. Its constants may depend on \(\kappa\). No uniform \(\kappa\downarrow0\) conclusion is inferred from this statement alone.

## Exact charge identity and its limitation

Let \(L_g=R(g)S^{\rm as}_{\rm out}(g)\), \(P_g=S^{\rm as}_{\rm in}(g)R(g)^{-1}\), and write the full current insertion

\[
I_g^\mu(x)=L_g\sum_{n\geq0}\frac{(ie)^n}{n!}
T(J^\mu(x),\mathcal L(g)^{\otimes n})P_g.
\]

The global charge Ward identity gives, with the normalization of the proposition,

\[
\int d^3\mathbf x\,I_g^0(t,\mathbf x)=Q\,S_{\rm mod}(g).
\tag{12}
\]

The [direct isolated-line calculation](full-line-self-phase.md), with its [targeted source check](self-phase-source-check.md), gives the finite one-electron coefficient \(c_2=i/(8\pi)\) for the revised explicit modifiers. The printed source's zero conclusion drops the incoming–outgoing Weyl commutator. Equation (12) therefore fixes the complete integrated order-two current correction to \(Q c_2\), rather than zero. Any continuous zero-transfer charge jet must reproduce that scattering phase; it is not an independent finite coupling constant. The current relative to the same scattering factor still has charge \(Q\). A fixed hard photon band has zero spectral weight at the origin, so it carries none of this endpoint phase and the hard-band cancellation in (11) is unchanged.

The finite-switching two-point Ward identity can equivalently be written, in a consistent Fourier convention,

\[
iq_\mu I_g^\mu(q;p',p)
=G_g(p',p+q)-G_g(p'-q,p).
\tag{13}
\]

It includes the proper vertex and both external-self pieces. The derivative relation at \(q=0\) requires an admissible restriction or joint continuity; differentiating a singular on-shell proper self-energy does not prove it.

For example, the illustrative conserved family

\[
\frac{|p'-p|_{\rm E}^2}{|p'-p|_{\rm E}^2+\epsilon^2}
(p'+p)^\mu
\]

vanishes on the exact forward fiber and obeys \((p'-p)_\mu R^\mu=0\), yet has a nonzero iterated forward limit. It is not a QED counterexample. It demonstrates why (12)–(13) do not supply the missing joint estimate.

## Remaining soft reference

The only part not controlled by (8) and the hard-loop theorem is the complete soft current reference and its forward jet, including the shifted mixed constraints (9), serial mass terms, and the zero-energy Weyl/Coulomb contributions. A prospective colored reconstruction uses one interparticle exchange color \(q\) and one same-particle color \(k\):

\[
F_{qk}=M_{qk}
-\mathfrak B_kM_q-\mathfrak B_qM_k
+\mathfrak B_q\mathfrak B_k I.
\tag{14}
\]

Here \(\mathfrak B_q\) must be the prescribed unintegrated forward exchange reference of [forward-box.md](forward-box.md), with transported outgoing momenta. The same-particle current reference \(\mathfrak B_k\) must retain its mass subtraction and all internal injections. A finite half-ray phase at a smooth hard insertion is not, by itself, a proof of its joint current-transfer point value at \(q\sim k\sim\epsilon\).

If (14) is shown to vanish on both normalized soft faces and on the common recoil face, the uniform constrained family above would give the needed smaller-scale gain and permit reconstruction against the established Born finite part. Equivalently, one may prove a uniform positive-power bound for the complete current jet after (11) and the soft Gaussian terms are combined. Neither conclusion is asserted here. The separate real-photon marked self-ray calculation probes a related boundary, but its on-shell photon support does not automatically settle the virtual exchanged current.

The strongest result presently established is therefore the full constrained vertex-recoil estimate, the forward limit of the actual hard-loop group, and the precise soft current reference left to match. The complete forward vertex/self group remains open; no counterexample to the revised proposition has been obtained.

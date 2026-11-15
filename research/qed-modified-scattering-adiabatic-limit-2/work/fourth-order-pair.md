# Distinct ray matching at fourth order

The fourth-order group containing one additional soft photon with endpoints on two distinct external rays can be matched to the specified Dollard product on compact generic four-electron scattering support. The matching includes the Feynman endpoint prescriptions, the charge weights, the mixed Wightman contractions, and the exponential combinatorics. Its reference contribution has a finite advanced outgoing–incoming limit; the microscopic difference has an integrable soft remainder.

This closes the distinct-ray matching step left conditional in [the earlier virtual note](virtual-matching.md). It is a research derivation awaiting independent review. The same-ray external self-energy group is excluded and must still be supplied separately before claiming a complete fourth-order theorem.

That separate self group and the other coefficient terms are combined in [the restricted fourth-order assembly](fourth-order-assembly.md).

## Support and group

Use the compact massive wave-packet support in [the hard-complement note](fourth-order-hard.md): all four external velocities are distinct, both exchange invariants \(t,u\) are bounded away from zero, and \(s\) stays above and away from \(4m^2\). Fix one Born fermion pairing and treat the exchange pairing with its original Fermi sign. The hard Born kernel is regular on this support after its total momentum delta is tested.

Label the two incoming and two outgoing external rays by \(a\), let \(s_a=+1\) for outgoing and \(s_a=-1\) for incoming, and let \(q_a\) denote the eigenvalue of the charge density on that particle. For four electrons, every \(q_a=1\). Introduce independent formal labels \(\lambda_a\) on soft endpoints; these labels do not modify the charge operator in the sector input. The coefficient of \(\lambda_a\lambda_b\), \(a\ne b\), isolates one photon endpoint on each of two distinct rays.

The group consists of the microscopic fourth-order distinct-ray virtual terms, their mixed first-order-dressing/third-order-microscopic terms, and the pure second-order dressing terms multiplying the Born kernel. A local ultraviolet counterterm accompanying a primitive vertex graph is regular and is included in the hard remainder. Same-ray self-energy diagrams and terms proportional to \(\lambda_a^2\) are not part of the claim.

## Endpoint prescription

With the Fourier convention of the proposition, define the profile-smeared half-ray current

\[
j_a^\mu(x)=q_a\frac{p_a^\mu}{m}
\int_{\mathbb R}d\tau\,\theta(s_a\tau)
\eta(x-\tau p_a/m).
\]

Its Fourier transform is

\[
\widetilde j_a^\mu(\ell)
=s_a i q_a\widetilde\eta(\ell)
\frac{p_a^\mu}{p_a\cdot\ell+s_a i0}.
\tag{1}
\]

For example, \(\int_0^\infty e^{ia\tau}d\tau=i/(a+i0)\), while the past half-line gives \(-i/(a-i0)\). The factors of \(m\) cancel between the velocity numerator and denominator.

At a microscopic outgoing electron endpoint, let \(\ell\) be the soft momentum flowing away from that endpoint after subtracting its switching injection. The internal electron momentum is \(p+\ell\). The on-shell numerator identity and the stated \(+ie\mathcal L\) convention give the leading endpoint factor

\[
(ie)\frac{i\,2p^\mu}{2p\cdot\ell+i0}
=-e\frac{p^\mu}{p\cdot\ell+i0}.
\tag{2}
\]

At an incoming endpoint the internal momentum is \(p-\ell\), giving

\[
(ie)\frac{i\,2p^\mu}{-2p\cdot\ell+i0}
=+e\frac{p^\mu}{p\cdot\ell-i0}.
\tag{3}
\]

These are precisely \(ie\widetilde j_a^\mu(\ell)\) with \(\widetilde\eta\) replaced by one. For a positron, the minus sign in the diagonal normal-ordered current supplies \(q_a=-1\); each endpoint therefore has one factor \(q_a\), and a pair has \(q_aq_b\). No extra orientation-dependent prescription is inferred from a photon-mass regulator.

The discarded exact Dirac numerator terms contain \(\slashed\ell\), and the exact denominator differs by \(\ell^2\). The hard kernel is shifted by \(O(\ell)\). These are the first-order soft remainders treated below. A profile factor can be inserted into the leading endpoint because \(\widetilde\eta(\ell)-1=O(|\ell|)\); doing so changes a finite remainder but not the singular matching.

## Photon contraction and combinatorics

Put

\[
j_o=g\sum_{a\in\mathrm{out}}\lambda_a j_a,
\qquad
j_i=g\sum_{a\in\mathrm{in}}\lambda_a j_a.
\]

For a fixed external momentum configuration, these are commuting c-number currents. The eikonal reference for the microscopic hard process is

\[
U(j_o+j_i)=T\exp\bigl(ieA(j_o+j_i)\bigr),
\qquad A(j)=\int j^\mu A_\mu,
\tag{4}
\]

multiplying its Born kernel. Equations (2)–(3) identify each microscopic soft endpoint with the corresponding term in (4), with the actual Feynman prescription retained.

For \(a\ne b\), the order-two coefficient of (4) is

\[
\frac{(ie)^2}{2}
\sum_{a,b}\lambda_a\lambda_b
\int j_a^\mu(x)j_b^\nu(y)
T(A_\mu(x),A_\nu(y))\,dx\,dy.
\tag{5}
\]

The two ordered labels \((a,b)\) and \((b,a)\) cancel the factor \(1/2\) for an unordered distinct pair. This is also the microscopic factor: choosing two soft vertices out of four in the time-ordered coefficient leaves \(1/(2!2!)\), with the hard \(1/2!\) already in the Born coefficient and the two endpoint assignments cancelling the soft \(1/2!\). At third order, selecting one soft vertex leaves \(1/(2!1!)\), as required for the mixed term.

The microscopic two-endpoint contraction in (5) is Feynman. In a mixed term the dressing factor lies to the left or right of the microscopic product, so its contraction is the corresponding ordered Wightman two-point function. This is exactly the contraction obtained by expanding the operator product

\[
D_o(j_o)\,U(j_o+j_i)\,D_i(j_i).
\tag{6}
\]

The pure terms in (6) are the quadratic Weyl coefficients and the Coulomb phases in the explicit Dollard definition. For \(a\ne b\), normal ordering of the massive densities leaves their weight unchanged. Hence every distinct-pair coefficient, including its \(q_aq_b\) factor, occurs in (6) with the same contraction prescription and exponential coefficient as in the modified scattering expansion.

This identification uses the whole pair group. A Feynman graph by itself does not have its divergence cancelled by a single Coulomb term; the mixed Wightman and quadratic Weyl terms are required.

## Exact reference cancellation

For the purpose of a distinct-pair coefficient, replace \(D_s\) by the full quadratic-current modifier: this changes only terms \(\lambda_a^2\). The exact Gaussian identity proved in [the virtual note](virtual-matching.md) then gives

\[
D_o(j_o)U(j_o+j_i)D_i(j_i)
=\exp\bigl[-ie^2d_{\rm adv}(j_o,j_i)\bigr]
\quad\text{in every coefficient }\lambda_a\lambda_b, a\ne b.
\tag{7}
\]

Thus the total reference coefficient is zero for two rays on the same side and is the corresponding \(-ie^2d_{\rm adv}\) contraction for an outgoing and an incoming ray. The latter has a finite switching-independent limit for Schwartz profiles. Its position-space proof uses advanced support: for outgoing and incoming proper times \(t,s\geq0\), the profile separation needed to meet the past light cone grows at least like \(t+s\), giving an integrable bound \(C_N(1+t+s)^{2-N}\), \(N>4\). Derivatives with respect to velocities only add polynomial factors in \(t,s\), which are absorbed by increasing \(N\); the convergence is consequently uniform with the finite external derivatives required on compact massive support.

The exact identity is used before any momentum-space soft partition. If the microscopic comparison is localized near a soft photon, the part of the full reference outside that neighborhood is a regular remainder: separated timelike velocities give transverse eikonal pole surfaces away from the photon origin, and the profile supplies rapid decay at large photon momentum. This avoids incorrectly treating a momentum-cutoff advanced propagator as if it still had advanced position-space support.

## Microscopic remainder

The virtual pair remainder is precisely the sum of the following terms:

* The difference between the two exact massive denominators and their eikonal denominators.
* Numerator and smooth hard-kernel differences vanishing to first order in the soft momentum and switching injections.
* The difference between the full microscopic momentum delta and the hard reference delta, retained through massive wave-packet testing.
* Profile factors minus their value at zero.

The first two terms are covered by [the one-soft boundary estimate](one-soft-boundary.md). Its [Schwartz-tail extension](one-soft-tail.md) applies after localizing the hard variables near their regular compact support. The total delta is absorbed by the massive submersion map; replacing its soft switching injections by zero changes the tested virtual hard factor by \(O(\epsilon)\), yielding \(O(\epsilon(1+|\log\epsilon|))\). All these remainders have switching-independent limits.

For a mixed term, the contracted photon is on \(H_0\). The analogous local estimate is simpler but must still retain its switching denominators. On a dyadic shell \(k=rK\), with \(K\in H_0\) in a fixed annulus and \(t=\epsilon/r\), the measure contributes \(r^2\) and the two endpoint denominators contribute \(r^{-2}\). At \(t=0\), neither massive eikonal denominator vanishes because \(p\cdot K\ne0\) for nonzero null \(K\) and timelike \(p\). At \(t>0\), each potentially singular endpoint has its own independent switching-injection coordinate. The resulting boundary-value product is therefore a uniformly smooth distribution family on compact scaled support.

A first-order numerator, denominator-curvature, profile, or hard-delta error supplies \(O(r)\) per outer shell. In the inner region \(k=\epsilon K\), keeping the massless shell measure as a fixed distribution and using the independent switching variables as massive-pole coordinates gives \(O(\epsilon)\). This is the same coordinate proof as the virtual boundary lemma with the photon Feynman distribution replaced by the massless shell measure. Its switching-tail argument also transfers: large switching annuli cost only polynomial seminorm losses, absorbed by the Schwartz tests.

In a mixed microscopic term, the full momentum delta can contain the real contracted photon momentum \(k\), whereas the reference hard delta does not. After the massive submersion pushforward this difference is \(O(|k|+|q|)\), not zero. It is precisely one of the integrable first-order shell errors just described. Dropping the delta shift before this step would miss a finite contribution.

The pure dressing terms already belong exactly to the reference group and require no microscopic endpoint approximation. The remaining hard microscopic pieces are handled by [the hard-complement result](fourth-order-hard.md).

## Sector term

For the fixed four-electron transition the total charge is two on both sides, so the sector current has the same c-number value before and after the hard kernel. At reference level, \(R\) conjugates the c-number factor on the right of (7) and cancels with \(R^{-1}\). The formal ray labels were inserted only at soft photon endpoints, so this statement does not alter the sector measure.

Actual mixed remainders with one sector endpoint use an on-shell photon contraction, not the virtual potential denominator pair. The preceding mixed estimate is uniform on compact sector velocities, even if one equals an external velocity, because at zero switching a timelike momentum has no nonzero-null orthogonality. Finite total variation then permits integration over every allowed compact signed sector measure. No additional sector-dependent singular reference coefficient survives.

## Result and remaining step

On the stated compact generic support, the sum of all fourth-order terms tagged by \(\lambda_a\lambda_b\), \(a\ne b\), has a switching-independent form limit. Its value consists of the convergent microscopic remainders and the finite advanced reference term. The argument applies to each Born pairing with its inherited spin and exchange factors and is insensitive to finite local vertex or vacuum-polarization normalization changes in the hard complement.

The theorem concerns the distinct-ray pair group, not the complete coefficient. It deliberately leaves the \(\lambda_a^2\) same-ray group to the mass-normalized self-energy analysis. The full proposition additionally requires all orders, arbitrary \(\mathcal D_2\) supports, profile covariance, and BRST compatibility. None of those broader conclusions follows solely from the pair matching established here.

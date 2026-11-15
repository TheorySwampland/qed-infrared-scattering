# Hard complement at fourth order

The primitive one-loop box, vertex, and photon-polarization contributions to generic compact nonforward four-electron scattering have a smooth dependence on all switching momenta near zero after their soft corners are removed and their local ultraviolet extension is made. Consequently their massive wave-packet matrix elements have a switching-independent adiabatic point value. The physical two-electron cut above threshold does not obstruct this local conclusion: its interior is smooth, while the threshold is excluded.

This is a local fourth-order result awaiting independent review. It supplies the hard-complement step left open in [the virtual matching note](virtual-matching.md); it does not cover the external self-energy serial propagator or the full \(\mathcal D_2\) momentum domain.

## Support and routing

Take incoming future on-shell electron momenta \(p_1,p_2\), outgoing momenta \(p_3,p_4\), and first impose exact conservation only to classify the singularity at zero switching momentum. Set

\[
P=p_1+p_2=p_3+p_4,\qquad
d=p_1-p_3=p_4-p_2,
\]

\[
s=P^2>4m^2,\qquad t=d^2<0,
\qquad u=(p_1-p_4)^2<0.
\]

Restrict the massive packets to a compact set with \(s-4m^2\), \(-t\), and \(-u\) bounded away from zero, and all four velocities distinct. Work separately in the finite local charts needed to absorb the full switched momentum delta. The latter is retained in the actual coefficient; it is not replaced by a conservation constraint before wave-packet testing.

A convenient direct-box routing has denominator functions

\[
f_0=k^2,\quad f_d=(k-d)^2,\quad
f_1=(p_1-k)^2-m^2,\quad
f_2=(p_2+k)^2-m^2.
\tag{1}
\]

For the crossed box replace the last function by

\[
f_4=(p_4-k)^2-m^2.
\tag{2}
\]

The corresponding vertex triangle has denominators

\[
k^2,\quad (p_1-k)^2-m^2,\quad (p_3-k)^2-m^2.
\tag{3}
\]

Each denominator carries its Feynman \(+i0\) prescription. Reversing a loop routing does not change that prescription. At nonzero switching momenta each line momentum is shifted by a linear combination of independent vertex injections. All resulting denominator functions are smooth perturbations of (1)–(3).

Choose smooth soft cutoffs near \(k=0\) and, for a box, \(k=d\), with disjoint neighborhoods uniform on the compact external support. The hard complement vanishes in smaller neighborhoods of those points. Switching momenta are kept sufficiently small that their displaced soft corners remain inside the deleted neighborhoods.

## Compact loop region

On a fixed compact loop-momentum region in the hard complement, every simultaneous set of vanishing denominator functions has independent gradients with respect to the four loop variables. The argument is explicit.

### Photon and electron

If \(k^2=0\) and \((p-k)^2=m^2\), with \(p^2=m^2\) future timelike, then \(p\cdot k=0\), forcing \(k=0\). Similarly, \((k-d)^2=0\) together with an adjacent electron denominator in (1) or (2) forces \(k=d\), because the other external momentum at that vertex is on shell and timelike.

Every photon/electron pair in the box is adjacent to an on-shell external electron. Thus no mixed photon/electron intersection remains in the hard complement. The same observation applies to the vertex triangle. In particular, no triple or quadruple intersection survives there.

### Photon pair

At a two-photon intersection, \(k\) and \(k-d\) are nonzero null vectors. Their normals \(2k\) and \(2(k-d)\) could be dependent only if those null vectors were collinear, in which case \(d\) would also be null. Since \(d^2=t<0\), their normals are independent.

### Electron pair

For the direct box let \(l_1=p_1-k\), \(l_2=p_2+k\). Both satisfy \(l_j^2=m^2\) at their intersection and \(l_1+l_2=P\). Dependent normals require \(l_1=\pm l_2\). The plus sign would give \(s=4m^2\), and the minus sign would give \(P=0\). Both are excluded.

For the crossed box, \(l_1=p_1-k\), \(l_4=p_4-k\) have fixed difference \(p_1-p_4\), whose square is \(u<0\). Dependence again requires \(l_1=\pm l_4\), giving either zero difference or a difference of square \(4m^2\). Neither is spacelike. The same argument with difference \(p_1-p_3\) proves transversality for the two massive denominators of the vertex triangle and for the two-electron polarization bubble at spacelike momentum transfer.

Individual photon normals are nonzero away from their cone tips, and individual massive normals cannot vanish on a nonzero-mass shell. These cases exhaust the simultaneous singularities on the compact hard loop support.

### Smooth boundary value

Where several denominator functions vanish, use them as part of a local coordinate system. Their Feynman boundary-value product becomes a fixed tensor product of \((x_j+i0)^{-1}\), multiplied and tested with smooth coordinate Jacobians. A finite partition of unity therefore makes the complete loop integrand a smooth family of compactly supported distributions in the external momenta and switching injections.

The rank conditions are uniform by compactness and persist for sufficiently small switching injections. Pairing with the loop cutoff produces a \(C^\infty\) function of those parameters. This is a distributional argument across the actual Minkowski poles, not an assertion of absolute integrability.

The direct box contains the physical two-electron cut for \(s>4m^2\). At its interior the two massive shells intersect transversely in the full four loop variables, even though the energy contour has the familiar pinch. Integration with a compact smooth test therefore remains smooth in \(s\) locally. The loss of rank at \(s=4m^2\) explains why the threshold, rather than the entire cut, must be excluded.

## Ultraviolet completion

The preceding compact argument must be supplemented by a bound at large loop momentum. Consider a one-loop rational kernel

\[
I(k,z)=\frac{N(k,z,m)}{\prod_{j=1}^n((k+\ell_j(z))^2-m_j^2+i0)},
\tag{4}
\]

where \(z\) denotes independent off-shell external four-momenta and the \(\ell_j\) are linear functions of them. Taylor subtraction is performed in these independent variables before the on-shell restriction. Let \(d_N\) be the maximal numerator degree in \(k\), and let \(\omega=4+d_N-2n\) be the superficial degree.

On a Euclidean dyadic annulus set \(k=RK\), \(\lambda=R^{-1}\). Each denominator becomes

\[
R^2\left((K+\lambda\ell_j(z))^2-\lambda^2m_j^2+i0\right).
\]

The scaled numerator has a polynomial expansion in \(\lambda\). Its leading term is independent of the external momenta; every external-momentum derivative supplies at least one power of \(\lambda\), with the corresponding reduction in numerator degree included.

The product of the scaled propagators is a uniformly smooth distribution family at \(\lambda=0\). One direct proof uses Feynman parameters:

\[
\prod_{j=1}^n(f_j+i0)^{-1}
=(n-1)!\int_{\alpha_j\geq0,\,\sum\alpha_j=1}
\left(\sum_j\alpha_jf_j+i0\right)^{-n}d\alpha.
\tag{5}
\]

On the fixed annulus and compact external support,

\[
\partial_K\left(\sum_j\alpha_jf_j\right)
=2K+O(\lambda)
\]

is uniformly nonzero for small \(\lambda\), including the boundary of the compact parameter simplex. The single boundary value in (5) is consequently a smooth uniform distribution family. Coincident leading light cones are harmless here because every denominator has the same Feynman prescription; there is no cancellation of positive conormals.

For \(\omega\geq0\), subtract the Taylor polynomial in \(z\) through degree \(\omega\), localized to sufficiently large loop momenta. The Taylor remainder supplies \(\lambda^{\omega+1}\). The unrenormalized shell prefactor is \(R^\omega\), so the renormalized shell pairing is

\[
O\!\left(R^\omega\lambda^{\omega+1}\right)=O(R^{-1}).
\tag{6}
\]

The estimate holds after any fixed number of external derivatives: derivatives up to the Taylor degree differentiate a Taylor remainder of lower degree but themselves supply the missing powers of \(\lambda\); higher derivatives annihilate the subtraction polynomial and already supply at least \(\omega+1\) powers. The dyadic sum therefore converges with all external derivatives.

| Primitive graph | Superficial degree | Required UV Taylor degree | Renormalized shell bound |
| --- | ---: | ---: | --- |
| Box | \(-2\) | None | \(O(R^{-2})\) |
| Vertex | \(0\) | \(0\) | \(O(R^{-1})\) |
| Photon polarization | \(2\) | \(2\) | \(O(R^{-1})\) |
| Electron self-energy kernel alone | \(1\) | \(1\) | \(O(R^{-1})\) |

Localizing the subtraction to the ultraviolet region avoids adding a spurious infrared subtraction at the Taylor point. The polynomial subtraction realizes one local extension of the primitive distribution. Any other Epstein–Glaser extension differs by a finite local polynomial of the allowed degree, which is smooth in the switching momenta. Thus the smoothness conclusion is insensitive to finite local normalization choices. This argument does not construct a Ward-compatible scheme by itself; it shows that the ultraviolet extension contributes no new hard-region obstruction to the point value.

## Switching limit

Restore the exact total delta function

\[
\delta^{(4)}\!\left(p_3+p_4-p_1-p_2+\sum_vq_v\right).
\]

As proved in [the virtual matching note](virtual-matching.md), its massive momentum map is a submersion on the present support. Absorb it using local external coordinates. The remaining hard kernel, spinors, test functions, and Jacobian are smooth in the independent \(q_v\), with compact remaining external integration. The tested hard coefficient is therefore a smooth function \(H(q_1,\ldots,q_4)\) near the origin.

For independent compact Fourier switching tests \(F_v\),

\[
\int \prod_v d^4Q_v\,F_v(Q_v)\,
H(\epsilon Q_1,\ldots,\epsilon Q_4)
\longrightarrow H(0)\prod_v\int d^4Q_vF_v(Q_v).
\tag{7}
\]

This is the required local switching-independent point value. For arbitrary Schwartz Fourier tests, the complement of a fixed neighborhood of \(q=0\) vanishes by tempered-distribution localization: the rescaled tests decay faster than every inverse power there, including all derivatives needed by the fixed tempered seminorm. The smooth local part converges by the ordinary approximate-identity argument. Thus compact Fourier support is not needed for this hard-complement conclusion.

## Exact remaining scope

The statement applies to primitive microscopic hard-complement kernels and their local counterterms on the specified compact generic scattering support. The hard one-particle-irreducible self-energy kernel is also smooth after removal of its soft corner, but an external-leg graph multiplies it by a propagator whose momentum approaches the electron shell with the switching scale. That serial propagator is not part of the hard theorem and must be combined with mass normalization and the one-sided modifier block.

The soft corners, same-ray self term, modifier matching, and extension to arbitrary \(\mathcal D_2\) supports remain separate steps. The present result establishes that a hard physical two-particle cut does not introduce an additional obstruction in the generic compact fourth-order problem.

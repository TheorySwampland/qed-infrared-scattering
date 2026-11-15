# A common scale for forward exchange and a self photon

The complete fourth-order group with one interparticle photon and one same-particle self photon has a recoil gain on a common photon annulus, uniformly when the switching scale is smaller than that annulus. The external-self serial pole must first be combined with its proper mass subtraction. The corresponding frozen two-physical-ray reference is the product of its ordinary self phase and its cross-particle Gaussian reference, with the prescribed Wick-ordered Coulomb term retained.

This note supplies the common-scale step for [forward-vertex-self.md](forward-vertex-self.md). It does not prove the nested \(|k|/|q|\to0\) or \(|q|/|k|\to0\) estimates, nor a uniform claim on full normalized photon balls through both origins. The derivation awaits independent review.

## Parameter and group

Keep incoming massive momenta \(p_1,p_2\) in a compact set separated from coincidence. The photon \(q\) joins the two physical charged lines; \(k\) has both charged endpoints on line 1. Each endpoint is microscopic, outgoing asymptotic, or incoming asymptotic. Include every electron-line order, every ordinary Weyl contraction, the cross-particle Coulomb placement, and the local self-mass/current partners in one fixed normalization scheme.

Use real nonnegative spatial photon filters in a fixed auxiliary timelike frame. After rescaling,

\[
q=\lambda Q,\qquad k=\lambda K,\qquad
\epsilon=\lambda s,\qquad 0\leq s\leq1,
\tag{1}
\]

both spatial photon norms lie in fixed annuli bounded above and below. Their energies are not cut off in the definition of the group. The same filter is used in a color's Feynman, Wightman, commutator, and Coulomb terms. This preserves chronological and adjoint identities. A temporary energy subdivision may be used only in an estimate and is then recombined.

For four microscopic vertices the massive constraints are

\[
\begin{aligned}
C_1&=(p_1+q+\epsilon T_1)^2-m^2,\\
C_2&=(p_2-q+\epsilon T_2)^2-m^2.
\end{aligned}
\tag{2}
\]

The self momentum cancels from these constraints, but its independent switching injections do not. In mixed branches, a Wightman photon with only one microscopic endpoint occurs in that line's total momentum. Such branches use their actual displaced massive shells; (2) is not imposed on them by analogy.

On the fully microscopic branch, loop measures, photon factors, electron factors, and final shell deltas have total degree

\[
\lambda^8\lambda^{-4}\lambda^{-2}\lambda^{-2}=1.
\tag{3}
\]

The analogous complete mixed branches have the same marginal degree. All estimates below refer to this marginally normalized, massively tested coefficient, after integration of the complete self photon band and its relative injection variables. They are not separate bounds for every raw opposite-half-line contraction.

## Exact colored Gaussian value

Write \(O_a\) and \(I_a\) for the outgoing and incoming switched endpoint currents of physical line \(a\), at their actual outgoing and incoming momentum arguments. Let \(W(A,B)\) be the ordinary photon contraction and \(F(A,B)\) its chronological contraction. The numerical factors of \(i\) are included according to the same convention as [virtual-matching.md](virtual-matching.md).

The Gaussian chronological source, multiplied on the left and right by its inverse half-ray Weyls, has scalar logarithm

\[
-\frac12F(O+I,O+I)
+\frac12W(O,O)+W(O,I)+\frac12W(I,I)
+C_o+C_i+m,
\tag{4}
\]

where \(C_o,C_i\) are precisely the prescribed Coulomb terms and \(m\) is the assigned local self-mass subtraction. The normal-ordered linear photon source cancels exactly. Give the self pairing on line 1 color \(x\), and the interparticle pairing color \(y\). The selected part of (4) is

\[
x c_1+y b_{12},
\tag{5}
\]

with

\[
\begin{aligned}
c_1={}&-i\,d_{\rm adv}(O_1,I_1)
-\frac i2\{d(O_1,O_1)+d(I_1,I_1)\}+m_1,\\
b_{12}={}&-i\{d_{\rm adv}(O_1,I_2)+d_{\rm adv}(O_2,I_1)\}.
\end{aligned}
\tag{6}
\]

The cross same-side pairs have canceled against the Coulomb term. The self same-side pairs have not: the Coulomb density is Wick ordered, whereas the Weyl contractions are ordinary products. Exponentiating (5) gives the exact colored identity

\[
[e^4xy]G_{\rm Gaussian}=c_1(k)b_{12}(q).
\tag{7}
\]

There is no factor \(1/2\), because the two colors are distinguishable. The four original switching slots remain independent by polarization, with the slot symmetrization inherited from the original coefficient. Formula (7) is an unintegrated tensor-distribution identity in those slots and the two photon colors. It includes all microscopic, mixed, pure Weyl, mass, and Coulomb placements.

After the self color is integrated and its endpoints are equal, its limit is \(c_{\rm diag}=i/(8\pi)\), by [full-line-self-phase.md](full-line-self-phase.md). This constant must not replace \(c_1(k)\) inside a joint scaling limit that has not yet been justified.

For later reconstruction, if \(\mathfrak\Gamma_c\) and \(\mathfrak\Gamma_b\) are the two unintegrated endpoint Schur operations, the inclusion–exclusion identity is

\[
M_{kq}=F_{kq}+\mathfrak\Gamma_cM_q
+\mathfrak\Gamma_bM_k-\mathfrak\Gamma_b\mathfrak\Gamma_c I.
\tag{8}
\]

On the diagonal, matching \(M_k\to c_{\rm diag}I\) makes the last two reference terms cancel after their justified integration. The remaining reference multiplies the actual one-color exchange. Setting the isolated self coefficient to zero would give the wrong contact. None of these Schur operations commutes a density through a recoil-changing kernel.

## The external-self division

For \(s\) bounded below, independent switching energies rectify all selected electron denominators and final massive deltas while the photon variables are held fixed, as in [marked-self-ray.md](marked-self-ray.md). The only new boundary is \(s=0\).

Consider an external-self ordering, with both self endpoints before or after the exchange endpoint. Its serial photon sum is empty. Choose the independent relative self injection \(A\) and total self injection \(B\), based at the on-shell electron momentum adjacent to this block. The serial denominator is

\[
\lambda s\{2p\cdot B+\lambda s B^2+i0\}.
\tag{9}
\]

The proper self block is smooth in residual momenta smaller than its spatial photon band, once the full photon energy has been integrated. The time-local band gives a positive hard-photon gap; negative-energy terms are a smooth massive-gap complement. The positive-energy projected, proper mass-subtracted QED-minus-ray block that multiplies the leading serial numerator has the form

\[
\Delta\Sigma_\lambda(\lambda sA)
=\lambda^2\{F_\lambda(sA)-F_\lambda(0)\},
\tag{10}
\]

with a uniformly smooth \(F_\lambda\) for small \(s\). This is the one-loop self-defect estimate of [self-jet-induction.md](self-jet-induction.md). Complementary spin-projector terms contain a nonleading external or serial numerator and have the same extra recoil power; (10) is not asserted for an arbitrary unprojected matrix component. Its subtraction is an assigned piece of the fixed complete mass normalization, not a newly chosen cutoff normalization.

Hadamard's formula gives

\[
\frac{\Delta\Sigma_\lambda(\lambda sA)}
{\lambda s\{2p\cdot B+\lambda sB^2+i0\}}
=\lambda\frac{A^\alpha\int_0^1
\partial_\alpha F_\lambda(tsA)dt}
{2p\cdot B+\lambda sB^2+i0}.
\tag{11}
\]

The right side is \(O_{\mathcal D'}(\lambda)\), uniformly through \(s=0\), because \(A\) and \(B\) remain independent and the denominator is a fixed one-variable Cauchy distribution after smooth rectification. The un-subtracted block would contain \(\lambda F_\lambda(0)/s\) and would not have this property. The corresponding ordinary leading ray block has degree \(\lambda\), instead of \(\lambda^2\), in (10), and yields the bounded frozen Gaussian term.

The two constraints in (2) can be rectified using two components of \(Q\), with independent normals \(p_1,p_2\); the serial \(B\) remains a separate variable. At \(s=0\), a nonzero \(Q\) satisfying both constraints is spacelike. The exchanged Feynman pole is therefore absent on this constrained annulus. This proves the external-self estimate without replacing the total injection by a conservation relation inside the serial denominator.

## Vertex and mixed branch

For the microscopic vertex ordering, the self photon straddles the exchange endpoint. On the two external massive shells its two electron denominators have the same \(+i0\) prescription. At \(s=0\) and zero recoil they coincide; their product is a squared pole, not an opposite-prescription product. Feynman parameterization makes the repeated pole explicit. Its common massive normal is timelike, so it cannot meet the nonzero null self-photon pole. The spacelike exchange argument following (11) handles the other photon.

The proper current defect has degree \(\lambda\), and its normalized family is smooth in recoil and small \(s\). It therefore contributes \(O(\lambda)\). This also follows from the constrained vertex estimate in [forward-vertex-self.md](forward-vertex-self.md). That estimate and (11) use the same mass/current normalization and must be added before comparing their local jets.

The remaining endpoint types give the following finite compact cover near \(s=0\).

* If a line has exactly one microscopic endpoint of a Wightman color and no second microscopic Wightman endpoint to balance it, its massive shell requires a nonzero null momentum to have zero pairing with a future timelike momentum. Its common-annulus support is empty for sufficiently small \(s\).
* If both Wightman colors have their microscopic endpoints on line 1, the surviving routing is Compton absorption/emission. Each intermediate denominator has size \(\lambda\), and the exact final shell groups the two orders by \(A_1+A_2=-2\ell_1\cdot\ell_2\). Retaining all switching injections gives the same recoil gain as equation (19) of [marked-self-ray.md](marked-self-ray.md). The radial photon-shell coarea has nonzero derivative.
* If the exchange color is microscopic at both ends and the self color has one microscopic endpoint, the second massive shell forces the nonzero exchange momentum spacelike at \(s=0\). The first shell contains \(Q\) plus the signed null self momentum. An intermediate massive pole would force that nonzero null momentum to have zero timelike pairing, so it is absent. The two massive normals and the Wightman-shell normal give a uniform coordinate cover.
* A pure asymptotic self contraction contributes no massive recoil of its own. Its density labels are evaluated at the actual endpoints; their change is \(O(\lambda)\). A pure asymptotic exchange or a Coulomb placement is treated with the complete self band, including its local mass assignment. No individual opposite-half-line self product is assigned a uniform bound.

The complete mass-subtracted Gaussian self band is uniformly bounded for \(0\leq s\leq1\). In the spatially filtered spectral representation its normalized spectral density is \(\omega A(\omega)\), with \(A\) smooth and supported away from zero. The endpoint calculation in [self-ray-comparator.md](self-ray-comparator.md) then has \(A(0)=0\); its phase is \(O(s)\) as \(s\to0\). Its norm and mixed terms must first be combined into that phase. This removes the apparent divergence of a raw opposite-half-line product and bounds the last branch above.

The elementary spinor projections, massive packet changes, and profile factors are smooth multipliers in these compact families. Each difference from its zero-recoil value supplies \(\lambda\). For small actual momenta, \(\widetilde\eta(\lambda K-\lambda sQ)-1=O(\lambda)\), with the required test derivatives; no derivative of a photon partition is taken through the current Ward identity.

## Photon-energy tail and frozen cross reference

The definition of the annulus is spatial. The energy tails of the self color are those already estimated in [self-jet-induction.md](self-jet-induction.md): a self defect has size \(O(\lambda^2)\), its first residual derivative \(O(\lambda)\), and a current defect \(O(\lambda)\) after full energy integration. Formula (11) uses these full-energy bounds. A temporary compact energy cutoff is not used to assert a Gaussian identity.

For a microscopic exchange endpoint the external massive shell confines its energy to \(O(\lambda)\) on compact momentum sets; a Wightman exchange has that property directly. Pure Weyl exchange contractions are also on shell. A Coulomb exchange may have unbounded energy, but its two distinct-ray denominators and its photon factor give a summable tail. For \(|q^0|=u\gg\lambda\), the spatial measure is \(O(\lambda^3)\), the photon denominator is \(O(u^{-2})\), and the two ray denominators are \(O(u^{-2})\). A smooth profile or recoil difference supplies at most one factor of \(u\), so the integrated tail is \(O(\lambda)\). The same-side unmodified Coulomb term is recombined with its Gaussian partners before taking this difference.

With the spatial filters retained, the strict zero-recoil profile is the point source on each ray. Its outgoing and incoming currents have time support in \([0,\infty)\) and \(( -\infty,0]\). After the complete reference exchange-energy integral has been performed, the spatial filter preserves advanced time support. Its advanced propagator vanishes at equal time, so

\[
d_{\rm adv}(O_a,I_b)=0
\qquad\text{for the point-ray frozen source}.
\tag{12}
\]

Thus the integrated frozen cross reference is zero, \(b_{12}^{(0)}=0\), at every positive normalized switching scale. This is not a zero statement for its raw \(q\)-distribution: an arbitrary extra test or cutoff in \(q^0\) would invalidate the time-support argument. The self phase need not vanish, but the integrated product in (7) is zero. With actual Schwartz profiles retained, formula (7) remains the exact unintegrated reference; its difference from the point-ray value has the profile recoil factor just described. This use of (12) requires the common time-local filter and does not apply to an arbitrary energy-cut individual cell.

## Common-annulus result and remaining boundary

Let \(\widehat M_{kq}(\lambda,s)\) be the complete marginally normalized group on the common spatial annuli, after its self-mass assignment, massive testing, and recombination of both complete photon-energy integrals. For compact independent switching tests, the preceding estimates give

\[
\sup_{0<s\leq1}
\left|\widehat M_{kq}(\lambda,s)
-\widehat G_{kq}(0,s)\right|
\leq C\lambda\,\mathfrak p(\varphi),
\qquad
\widehat G_{kq}(0,s)=0,
\tag{13}
\]

where \(\mathfrak p\) is a finite seminorm of the independent switching and massive packet tests. No additional arbitrary photon-energy test is included in this assertion. A formulation retaining the actual-profile Gaussian reference replaces the zero on the right by its integrated product (7) and gives the same recoil estimate. A fixed finite number of massive derivatives is allowed. Constants depend on the annular ratio bounds and are not asserted uniform when one photon leaves this common scale.

The result cannot be promoted by declaring the entire normalized \((Q,K)\) ball a smooth family at \(s=0\). Its origins contain the two independent marginal soft integrals, and an empty-prefix serial factor reappears when a harder self pair closes. For \(|q|\ll|k|\), one needs the degree-one proper self jet and degree-zero current jet, including their addback, to gain the softer transfer. For \(|k|\ll|q|\), one needs the complete softer self reference multiplying the actual transported exchange kernel; the finite self phase cannot be replaced by zero or by its limiting constant before this addback is controlled. Those are the two nested forest boundaries left outside (13).

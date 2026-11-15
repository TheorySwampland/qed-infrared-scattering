# Causal geometry of a massive shell restriction

A finite positive-energy Landau network with massive external particles has a useful rigidity property. If every external endpoint lies on the straight line through the origin in its own momentum direction, and distinct external particles on either side have distinct velocities, a connected component with at least two external particles on one side has no nontrivial event away from the origin. The exceptions are isolated one-particle continuations and zero-momentum massless edges. Allowing external photons adds collinear null networks.

This note proves the finite-network geometry and identifies its use in a wavefront criterion. It does not independently prove that every renormalized QED kernel satisfies that criterion, that no contribution from loop momentum infinity is missing, or that the resulting bounds are uniform at every soft hierarchy. Those analytic bridges remain explicit. The derivation awaits independent review.

## Network and shell-normal condition

Use metric signature \((+---)\). A reduced Landau graph is obtained by contracting edges with zero Landau parameter. Its remaining internal edges are directed from an earlier event \(x\) to a later event \(y\), carry future on-shell momentum \(K\), and satisfy

\[
y-x=\alpha K,\qquad \alpha>0.
\tag{1}
\]

An internal charged edge has \(K^2=m^2\), with the same positive electron mass as an external charged particle. An internal photon has \(K^2=0\) and \(K\ne0\). Negative-energy fermion routings are read as future-directed antiparticles; electric charge does not change the momentum argument below. Every vertex conserves four-momentum, with future momenta flowing into and out of it. All source injections are zero for this geometric statement.

Attach external incoming and outgoing particles with future momenta \(p_i\), \(p_i^2=m^2\). External incoming edges supply momentum and external outgoing edges remove it. Suppose the endpoint event of each external leg satisfies

\[
x_i=\tau_i p_i,\qquad \tau_i\in\mathbb R.
\tag{2}
\]

No sign condition is imposed on \(\tau_i\). For each side separately, assume no two external momenta have the same velocity. Since their masses coincide, this is equivalent to distinct momenta. Incoming and outgoing momenta may coincide.

Condition (2) is the candidate obstruction to restriction to the product of external mass shells. The conormal to a shell is a real multiple of its momentum. After the overall translation variable is included, an external-momentum covector normal to all the shells corresponds to endpoint events of the form (2), up to the usual incoming/outgoing signs, which can be absorbed into the unrestricted \(\tau_i\). A source theorem is still required to assert that every relevant kernel wavefront covector has such a reduced-graph realization.

## Terminal energy lemma

Let \(p^2=m^2\), \(p^0>0\), and suppose

\[
p=\sum_{a=1}^{s}P_a+\sum_{b=1}^{t}k_b,
\qquad P_a^2=m^2,\quad k_b^2=0,
\tag{3}
\]

where all summands are future and every \(k_b\ne0\). If at least one charged summand is required by charge conservation, then (3) forces \(s=1\), \(t=0\), and \(P_1=p\).

Indeed, in the rest frame of \(p\), every charged energy is at least \(m\), and every nonzero photon has positive energy. Equality with total energy \(m\) permits only one charged particle at rest. Equivalently, the reverse triangle inequality gives \(\sqrt{(\sum P_a)^2}\ge sm\), and adding a nonzero future null momentum strictly increases the invariant mass of a future timelike vector.

The charge qualification matters. A massive external charged particle cannot be assembled solely from photons, even though several future photons can have a timelike sum. Charge conservation at every reduced vertex provides the qualification. A local contracted QED subgraph preserves that conservation.

The reversed statement holds when a single incoming charged particle splits into internal future particles: the only possibility is one identical charged momentum. A vertex of this type is called a one-particle continuation below. It can carry a local two-fermion insertion; the terminology is geometric and does not declare its coefficient to be zero.

## Eliminate a latest positive event

Consider a connected component and choose a vertex \(x\) of largest time coordinate, with \(x^0>0\). Equation (1) implies that no internal edge leaves \(x\). Incoming internal edges, if any, carry strictly positive energy.

At most one incoming external leg can end at \(x\). Otherwise (2) makes two incoming future massive momenta parallel to the same nonzero timelike \(x\), contradicting same-side separation. The same argument permits at most one outgoing external leg. If an external massive leg occurs, \(x\) is timelike.

If no outgoing external leg occurs, energy conservation is impossible for a vertex incident to any incoming momentum. An isolated vertex with no incident active or external edge does not belong to the connected component under consideration.

If both an incoming and an outgoing external leg occur, (2) and the equal mass give the same momentum on both. They cancel in momentum conservation, leaving no incoming internal momentum. Thus this vertex is an isolated one-in/one-out component; it cannot be the latest vertex of a larger connected active network.

The remaining case has one outgoing external momentum \(p\), no incoming external leg, and internal momenta summing to \(p\). Its nonzero external charge requires a charged internal leg. The terminal energy lemma makes the vertex a one-particle continuation: exactly one internal charged edge enters with momentum \(p\), and there is no photon edge.

Delete that terminal vertex and its internal edge, and attach the same outgoing external leg to the preceding vertex \(y=x-\alpha p\). Equation (2) is preserved:

\[
y=(\tau-\alpha)p.
\tag{4}
\]

The external particle list and its same-side separation have not changed. Momentum and charge conservation at \(y\) are unchanged after this replacement. Since the network is finite, repeating this procedure either removes every latest positive event or reduces the entire connected component to one incoming and one outgoing particle with identical momentum.

Distinct maximal-time vertices cause no problem: an active edge cannot join them because its time displacement in (1) is strictly positive. Apply the same argument to each terminal vertex.

## Eliminate an earliest negative event

Reverse the argument at a vertex of smallest time coordinate with \(x^0<0\). No internal edge enters it. There is at most one incoming and at most one outgoing external leg. A sole incoming charged leg can supply only one identical outgoing internal charged momentum, by the reversed terminal energy lemma. Delete that continuation and move the external incoming endpoint along its unchanged momentum line.

The procedure preserves (2), charge conservation, and same-side separation. It terminates for the same reason. Thus a connected component that is not an isolated one-in/one-out continuation has neither a positive-time nor a negative-time vertex after these removals.

Every remaining event has time zero. Equation (1) then allows no active internal edge, since \(K^0>0\). Connectedness leaves a single contracted vertex. If the component has at least two external particles on either side, (2) forces the position of that vertex to be the origin. All its external position covectors are consequently zero.

This proves the stated finite-network rigidity. It allows ordinary hard scattering at the origin; it excludes a nonzero covector simultaneously normal to every external massive shell in the corresponding positive-energy reduced-graph class.

## One-particle and soft exception

A connected component with precisely one incoming and one outgoing massive leg can collapse to a vertex at any \(x=\tau p\), with equal momenta. Its overall translation delta therefore retains a shell-normal direction. It is incorrect to apply the preceding multi-particle conclusion to this case.

In the scattering problem this is the proper self/identity channel. Its full-matrix mass normalization, independent serial total, local kinetic/current jet, and finite modifier phase must be treated by the existing self-ray forest. The geometric argument neither sets that phase to zero nor replaces its mass subtraction.

The exclusion \(K\ne0\) for massless edges is equally essential. The photon distribution at its cone tip has wavefront directions not represented by a finite \(\alpha K\) with nonzero \(K\). Limits in which a photon momentum tends to zero and a Landau parameter becomes unbounded can retain a nonzero displacement. The soft forests, rather than this hard-network lemma, must control those configurations. Deleting a soft edge in a source wavefront theorem may disconnect the reduced graph into exceptional one-particle components; that is a genuine case to retain.

## External photon boundary

With an external photon of nonzero momentum \(k\), the shell-normal endpoint condition is \(x=\tau k\). A nonzero event supporting that endpoint is null. It cannot simultaneously lie on the momentum line of an external massive leg. Several external photon endpoints can, however, lie on the same nonzero event if their momenta are collinear.

At a latest positive event with only external photon endpoints, all their momenta are parallel to one null direction \(n\). Momentum conservation makes the net incoming internal momentum a multiple of \(n\). If it is nonzero and future, every internal incoming momentum is also a photon parallel to \(n\); a charged particle or two nonparallel future null momenta would give a timelike sum. A zero net momentum permits no positive internal energy.

Consequently the trimming argument can stop on a collinear null network. Its edges and external endpoints remain on the same null line through the origin. The reverse conclusion holds at an earliest negative event. This is precisely a boundary that massive same-side separation does not exclude. Ward momentum factors and the neutral-photon collinear estimates are needed there; physical transverse external polarization is not assumed in the proposition.

## What the wavefront bridge must prove

The [primary-source analysis](hard-landau-source.md) supplies a useful formulation of the first bridge. Declare every interaction vertex external in the numerical momentum-space graph, with independent momentum variables \(K_v\). Let \(U(K)\) be its renormalized distribution, subject to the scheme qualifications in that note. For shell coordinates \(P\) and independent vertex injections \(q_v\), set

\[
F(P,q)_v=q_v+\sum_{i\text{ at }v}\sigma_i p_i(P_i),
\qquad \sigma_i\in\{+1,-1\}.
\tag{5}
\]

The map is a submersion because \(D_qF\) is the identity. Thus \(F^*U\) is defined before restricting \(q\) or integrating the massive packets. A target covector \((x_v)_v\) pulls back to

\[
\left(
\bigl[\sigma_i(Dp_i)^Tx_{v_i}\bigr]_i,
(x_v)_v
\right).
\tag{6}
\]

For its massive part to vanish, every \(x_{v_i}\) must be normal to the corresponding massive shell, hence obey (2). The finite-network argument then excludes a nonzero purely injection covector in the connected multi-particle hard class, provided the source wavefront bound applies and its soft, one-particle, and ultraviolet exceptions have actually been removed. Compact massive testing consequently has a smooth injection dependence near zero by the proper-pushforward wavefront criterion. This conclusion concerns the tested amplitude; ordinary threshold distributions can remain before testing.

One need not integrate all massive variables before using the result. Write \(H(P,u)=F^*U\), with \(u\) the independent recoil injections retained in the hard graph. The same calculation gives

\[
\operatorname{WF}(H)\cap
\{(P,0;0,\zeta):\zeta\ne0\}=\varnothing.
\tag{7}
\]

On a fixed compact hard region, closedness and conic compactness yield \(|\zeta|\leq C_H|\xi_P|\) after shrinking the recoil neighborhood. The detailed microlocal transfer in [massive-transfer.md](massive-transfer.md), equations (7)–(11), now applies to a normalized soft family whose covectors satisfy \(|\eta_P|\leq C_S|\eta_z|\). Under an actual recoil map \(u=R_\rho(P,z)=O(\rho)\) in finite smooth seminorms, the pulled-back hard covector has \(z\)-component at most \(C\rho\) times its massive component. It cannot cancel an opposite soft covector when \(CC_S\rho<1\).

This gives a local product and parameter-Taylor theorem with the hard coefficient retained as a distribution in the massive variables. Required derivatives merely increase a finite distribution order. For smooth regularizations of \(H\), the existing ordered attachment and local current identities apply literally. Passing to the common wavefront topology preserves them. If the branch recoil maps reduce to the same lower-family map on every soft face, distribution-valued Hadamard division preserves the forest's positive scale factor. The Gaussian reference addbacks must also retain their established recoil independence and density order. Merely knowing the separately tested hard limit would not prove these composition statements.

The constant \(C_H\), the recoil neighborhood, and the finite distribution seminorm bounds here belong to a **fixed** hard localization. The source criterion does not by itself make them uniform as a hard photon cutoff shrinks into the soft forest. Nor does it prove the required ultraviolet-scheme comparison for an isolated cutoff fragment. Those remaining interfaces prevent promoting this application to a full QED scattering theorem.

To turn this lemma into a hard-kernel insertion theorem, the following analytic statements must be supplied for the actual completed QED group.

* Its wavefront set after ultraviolet extension and internal integration is contained in an appropriate positive-energy reduced-graph set, including local counterterms, soft-edge deletion, and any possible limit at loop momentum infinity.
* The independent source injections remain parameters in that statement. Testing external massive variables should remove every vertical source covector in the stated regular region, or yield the explicitly sufficient finite-order distribution-valued recoil transport bound.
* Removal of zero-momentum photon neighborhoods and the proper one-particle jet forest leaves a uniform conic separation on each compact selected packet set. Quantitative dependence on a shrinking soft boundary must be retained; pointwise exclusion at a fixed hard cutoff is insufficient for the complete forest.
* Disconnected one-particle components, external photon collinear sets, and the full ultraviolet insertion forest are reconstructed with their actual weights. They are not discarded because the connected multi-particle hard geometry is regular.

The classical argument concerns finite active momenta. For such a directed network, every time slice carries total positive internal energy at most the total external incoming energy. This bounds the energy of every active edge on compact external supports. It suggests why a nontrivial active-edge escape to infinity is incompatible with this physical network, but it is not a proof that a renormalized Feynman pushforward has no additional ultraviolet wavefront mechanism. Collapsed zero-parameter subgraphs remain an independent part of the source theorem and scheme comparison.

The result provides a concrete geometric reduction of the massive hard restriction problem. It does not assert smoothness of the untested scattering amplitude at ordinary thresholds, nor treat a separated Cutkosky component as if it were the full Feynman boundary value.

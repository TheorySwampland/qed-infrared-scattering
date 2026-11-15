# Counterexample to the stated intertwiner domain invariance

Under the ordinary joint-topology meaning of the test-domain definition, the assertion that every coefficient of the profile intertwiner maps \(\mathcal D_2\) into itself is false. An explicit allowed vector \(\Psi\in\mathcal D_2\) has

\[
\boxed{[e]V_{\rm out}(\eta',\eta)\Psi
=[e]V_{\rm in}(\eta',\eta)\Psi\notin\mathcal D_2.}
\tag{1}
\]

The calculation is independent of the renormalization scheme. It concerns the first intertwiner coefficient, before any scattering or adiabatic-limit estimate. The vector and its image are well-defined Fock vectors; the obstruction is domain closure, not a divergent matrix element. The construction below also has a transverse, BRST-closed version.

Status: explicit research derivation, independently corroborated by the different closed-form construction in [profile-domain-check.md](profile-domain-check.md). The result remains available for further review. The precise formulation consequence is described at the end.

## Domain being tested

The [authoritative revised proposition](../input/109-qed-modified-scattering-adiabatic-limit.md), lines 137–141, requires a wave function to vanish on a neighborhood of

\[
\{(p_1,\ldots,p_n,k_1,\ldots,k_l):p_i=p_j
\text{ for some }i\ne j\}.
\tag{2}
\]

This is a subset of the joint massive and massless momentum space. An open neighborhood of it may narrow as a photon energy tends to infinity. No photon-independent cylindrical neighborhood is specified. Line 281 then asserts that each intertwiner coefficient maps \(\mathcal D_2\) into itself. Lines 317–334 use those coefficients as arguments of forms whose declared domain is \(\mathcal D_2\times\mathcal D_2\).

The counterexample exploits the distinction between a joint open zero neighborhood and infinite-order flatness at the massive diagonal. Photon annihilation can preserve the latter while destroying the former.

## Mass, sector, and profile

Fix \(m=1\), and set

\[
w=(\sqrt2,0,0,1)\in H_1,
\qquad \varrho_0=0,\qquad \varrho_1=\delta_w.
\tag{3}
\]

These are allowed compact signed measures with the required total masses. On the two-electron sector, \(Q=2\), so \(d\widehat\varrho=2\delta_w\).

For \(a>0\), define the real Schwartz profile

\[
\eta_a(x)=(4\pi a)^{-2}
\exp\!\left[-\frac{(x^0)^2+|\mathbf x|^2}{4a}\right].
\]

Its integral is one and, with the specified Fourier convention,

\[
\widetilde\eta_a(q)
=\exp[-a((q^0)^2+|\mathbf q|^2)].
\]

Choose \(\eta=\eta_1\), \(\eta'=\eta_2\). On \(k=r(1,\omega)\), \(r>0\),

\[
\Delta(k):=\widetilde\eta'(k)-\widetilde\eta(k)
=e^{-4r^2}-e^{-2r^2}<0.
\tag{4}
\]

All scalar Weyl and Coulomb phases start at \(e^2\). Thus both intertwiners have the same first coefficient

\[
F:= [e]V_s(\eta',\eta)
=\int(d\rho-Q\delta_w)(p)\int d\mu_0(k)
\left[
\Delta(k)\frac{p^\mu}{p\cdot k}a_\mu^*(k)
-\overline{\Delta(k)\frac{p^\mu}{p\cdot k}}a_\mu(k)
\right],
\quad s={\rm out,in}.
\tag{5}
\]

Reversing the profile pair changes the sign of \(F\), so the same failure occurs in the ordered profile direction used in clause (2).

## One admissible input vector

Choose nonnegative smooth bumps

\[
\phi\in C_c^\infty(B_1(0)\subset\mathbb R^3),
\qquad \chi\in C_c^\infty((-1,1)),
\qquad \phi(0)=\chi(0)=1.
\]

For integers \(n\geq10\), put

\[
x_n=(1/(2n),0,0),\qquad
w_n=1/(100n^2),\qquad a_n=e^{-n^4},
\]

\[
h_n(P)=
\phi\!\left(\frac{\mathbf p_1-x_n}{w_n}\right)
\phi\!\left(\frac{\mathbf p_2+x_n}{w_n}\right),
\qquad
h(P,r,\omega)=\sum_{n\geq10}a_nh_n(P)\chi(r-10n).
\tag{6}
\]

There is no angular dependence in this first version. Take opposite electron spins and one spatially polarized photon:

\[
\Psi=\int d\mu_1(p_1)d\mu_1(p_2)d\mu_0(k)\,
h(P,k^0,\widehat k)
b^*(1,p_1)b^*(2,p_2)a_3^*(k)\Omega.
\tag{7}
\]

The infinite series in (6) defines one wave function of definite particle content, not an infinite linear combination required to belong to the algebraic span. On every bounded photon-energy interval only finitely many summands occur. Consequently the wave function is smooth in the full joint space. Its massive support is bounded, and on the \(n\)-th photon shell

\[
|\partial_P^\alpha\partial_r^\beta h|
\leq C_{\alpha,\beta}e^{-n^4}n^{2|\alpha|}.
\]

Since \(r\asymp n\), for every Schwartz weight \(N\),

\[
\sup(1+|P|+|r|)^N
|\partial_P^\alpha\partial_r^\beta h|
\leq C_{\alpha,\beta,N}
\sup_{n\geq10}e^{-n^4}n^{N+2|\alpha|}<\infty.
\tag{8}
\]

The bounds are uniform in angles. Extending (6) to all real \(r\) by the same formula gives the required smooth Schwartz radial extension. Thus \(\Psi\in\mathcal D_1\), and its Fock norm is finite.

Let \(d(P)=|\mathbf p_1-\mathbf p_2|\). On the support of a summand,

\[
d(P)\geq\frac1n-\frac1{50n^2}\geq\frac{0.98}{n},
\qquad 1+|r|\geq10n.
\]

Hence the joint open set

\[
\mathcal U=\{(P,r,\omega):d(P)(1+|r|)<1\}
\tag{9}
\]

contains the entire coincidence set \(p_1=p_2\), at every finite photon momentum, and \(h\) vanishes on \(\mathcal U\). There are no other massive pairs. This proves \(\Psi\in\mathcal D_2\) under the literal joint-neighborhood definition.

The CAR implement antisymmetry automatically. Equivalently, the canonical nonzero spin components are proportional to \(h_{12}(p_1,p_2,k)=h(p_1,p_2,k)\) and \(h_{21}(p_1,p_2,k)=-h(p_2,p_1,k)\). The swapped support satisfies the same bound (9). Antisymmetry therefore does not invalidate membership in the test domain.

## The zero-photon component of the image

Let \(\Pi_{0\gamma}\) project onto the photon vacuum. Charge-density action on (7) gives the sum of the two electron currents, with no extra fermionic sign. Since

\[
[a_3(k),a_3^*(k')]=-g_{33}\delta_0(k,k')
=\delta_0(k,k'),
\]

equation (5) gives

\[
\Pi_{0\gamma}F\Psi
=\int d\mu_1(p_1)d\mu_1(p_2)\,
H(P)b^*(1,p_1)b^*(2,p_2)\Omega,
\tag{10}
\]

\[
H(P)=\sum_{n\geq10}a_nh_n(P)c_n(P),
\]

\[
c_n(P)=-\int d\mu_0(k)\,
\Delta(k)
\left[
\frac{p_1^3}{p_1\cdot k}
+\frac{p_2^3}{p_2\cdot k}
-\frac2{w\cdot k}
\right]\chi(r-10n).
\tag{11}
\]

Every quantity in this integral is real. On all massive bumps, \(|\mathbf p_i|\leq1\) and \(|p_i^3|\leq1/100\), so

\[
\frac{p_1^3}{p_1\cdot k}
+\frac{p_2^3}{p_2\cdot k}
-\frac2{w\cdot k}
\leq\frac1r\left[
\frac{\sqrt2+1}{50}-\frac2{\sqrt2+1}
\right]
<-\frac3{4r}.
\tag{12}
\]

Together with (4), this shows \(c_n(P)<0\) wherever \(h_n(P)>0\). There is no cancellation among the bumps.

At their centers

\[
P_n=(\mathbf p_1,\mathbf p_2)=(x_n,-x_n),
\]

both physical \(z\) components vanish. The coefficient is particularly explicit:

\[
c_n(P_n)
=-\frac{I_nJ}{(2\pi)^3},
\]

\[
I_n=\int_0^\infty dr\,
\chi(r-10n)(e^{-2r^2}-e^{-4r^2})>0,
\qquad
J=\int_{S^2}\frac{d\omega}{\sqrt2-\omega_3}>0.
\tag{13}
\]

For example, \(J=4\pi\log(\sqrt2+1)\). The massive supports of different \(h_n\) are disjoint: \(|x_n-x_{n+1}|=1/[2n(n+1)]>w_n+w_{n+1}\). Therefore

\[
H(P_n)=a_nc_n(P_n)\ne0,
\qquad
P_n\longrightarrow(\mathbf0,\mathbf0).
\tag{14}
\]

The limit point corresponds to the coincident massive pair \((p_0,p_0)\), \(p_0=(1,\mathbf0)\). Every open massive neighborhood of that diagonal point contains some \(P_n\), and indeed an open region on which \(H\) is nonzero.

The action is well defined. On the compact massive support, the relative photon kernel and each massive derivative are bounded at zero photon energy and rapidly decreasing at infinity. In (11), the Gaussian factor even gives rapid decay of every massive derivative of \(c_n\) as \(n\to\infty\). Combining this with \(e^{-n^4}\) and the polynomial derivative costs of \(h_n\), the series for \(H\) converges with every derivative. It is smooth, compactly supported in massive momentum, and flat to all orders on the massive diagonal. The creation part of \(F\Psi\) is also a well-defined \(\mathcal D_1\) two-photon component. Flatness and Fock regularity do not create the missing open zero neighborhood.

## Why the algebraic span cannot repair the image

The ordered spin coefficient of a zero-photon two-electron state is uniquely recovered by

\[
(\Omega\mid b(2,p_2)b(1,p_1)\,\cdot\,).
\tag{15}
\]

For a finite \(\mathcal D_2\) representation, projection to this particle sector and reordering the two fermions gives a finite sum of smooth coefficients, each vanishing on an open massive-diagonal neighborhood. Permuting the massive labels preserves the diagonal. Their finite intersection is again an open neighborhood of the entire diagonal, on which the resulting coefficient must vanish.

The coefficient (14) has no such neighborhood. Equality of smooth Fock wave functions almost everywhere would imply equality everywhere, and its nonzero values persist on open bumps of positive measure. Hence \(\Pi_{0\gamma}F\Psi\notin\mathcal D_2\). Since particle-sector projection preserves the defining finite-span property, \(F\Psi\notin\mathcal D_2\).

The creation part of (5) has two photons and cannot cancel (10). The scalar phases begin at \(e^2\) and cannot affect \([e]V_s\). The failure is therefore present in both intertwiners and for every renormalization scheme.

## Transverse physical version

The example can be made BRST closed. Replace \(a_3^*(k)\) in (7) by

\[
\sum_{j=1}^3\varepsilon^j(\omega)a_j^*(k),
\qquad
\boldsymbol\varepsilon(\omega)
=\zeta(\omega_3)(\mathbf e_3-\omega_3\omega),
\tag{16}
\]

where \(\zeta\geq0\) is a nonzero even smooth function supported in \((-1/4,1/4)\). This is a finite sum of allowed definite-polarization vectors with the same domain property. It satisfies \(\omega\cdot\boldsymbol\varepsilon=0\), so the free BRST charge annihilates the photon packet, and the state has ghost number zero.

For \(n\geq10\), the massive bumps satisfy \(|\mathbf p_i|<1/10\). Put \(\mathbf e(\omega)=\mathbf e_3-\omega_3\omega\). On the support of \(\zeta\),

\[
\left|\sum_{i=1}^2
\frac{\mathbf p_i\cdot\mathbf e}{p_i^0-\mathbf p_i\cdot\omega}\right|
\leq\frac29,
\qquad
\frac{2(1-\omega_3^2)}{\sqrt2-\omega_3}
>\frac{15}{14}.
\tag{17}
\]

Thus the contraction of the current bracket in (11) with (16) is strictly negative wherever \(\zeta>0\). Equations (4) and the positive spatial photon CCR again give a strictly negative annihilation coefficient on every massive bump. The zero-photon component therefore has exactly the same failure (14). At the centers the physical \(x\)-current contribution integrates to zero by \(\omega_3\)-reflection, while the sector contribution is proportional to the positive integral \(\int\zeta(\omega_3)(1-\omega_3^2)/(\sqrt2-\omega_3)\,d\omega\).

So the obstruction does not depend on choosing an unphysical photon polarization.

## Formulation consequence

Equation (1) contradicts the stated coefficientwise \(\mathcal D_2\) invariance. Clause (2), as written solely for forms on \(\mathcal D_2\), consequently invokes arguments outside their declared domain for allowed test vectors. No choice of \(T\), normalization constant, or switching function can change this first-order intertwiner action.

This is a failure of the literal domain formulation. It is not a proof that a modified scattering limit diverges, or that the all-order construction fails on a repaired domain. In particular, two different repairs would change the question: require a massive-only open neighborhood, uniform over the photon variables, or enlarge the domain to a suitable flat-at-coincidence class. The former excludes (6); the latter contains the output (10). Neither is the joint-neighborhood definition presently displayed in the authoritative input.

Existing compact-photon or pure-massive-input calculations are not refuted by this construction. The input (6) uses an essential correlation between shrinking massive separation and unbounded photon energy. The polynomial flatness estimates remain valid for it and for its image; what fails is the additional assertion that flatness after photon integration implies an actual open zero neighborhood.

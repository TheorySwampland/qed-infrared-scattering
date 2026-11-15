# Domain obstruction in the revised QED scattering proposition

The specified formulation is **not well posed on its stated test domain**. Its explicit assertion that every profile-intertwiner coefficient maps \(\mathcal D_2\) into itself is false already at order \(e\). Consequently property (2) is not a law of the declared forms on \(\mathcal D_2\times\mathcal D_2\) for all the allowed vectors. This obstruction is independent of the renormalization scheme.

Two independent explicit constructions establish the domain failure: the [original bump construction](../work/profile-domain-counterexample.md) and the [independent check](../work/profile-domain-check.md), whose simpler closed-form example is reproduced below. The formulation conclusion remains **awaiting further review**. It is a formulation obstruction, **not** an infrared-divergence counterexample or a disproof of dressed QED on a repaired domain.

## Exact requirement that fails

The [authoritative revision](../input/109-qed-modified-scattering-adiabatic-limit.md), lines 137–141, defines \(\mathcal D_2\) using a neighborhood of the **joint** coincidence set

\[
\{(p_1,\ldots,p_n,k_1,\ldots,k_l):p_i=p_j
\text{ for some }i\ne j\}.
\]

An open neighborhood of this set can narrow in the massive variables as a photon energy tends to infinity. Joint Schwartz decay does not make its width uniform over the photon variables.

Line 281 asserts that each intertwiner coefficient preserves \(\mathcal D_2\). Property (2), lines 317–334, then inserts those images into forms defined only on \(\mathcal D_2\times\mathcal D_2\), and explicitly defines multiplication of a form using operators on that domain. The following allowed input contradicts that asserted invariance.

## Allowed input

Fix \(m=1\), \(p_0=(1,\mathbf0)\), and

\[
\varrho_0=0,\qquad \varrho_1=\delta_{p_0}.
\]

This is an allowed compact sector input. On a two-electron state, \(\widehat\varrho=2\delta_{p_0}\).

Write \(p(x)=(\sqrt{1+|x|^2},x)\) and \(k=r(1,n)\). Choose a nonnegative smooth compactly supported \(\chi\) equal to one on \(|x|\leq1\), and a smooth step \(\beta\) with

\[
0\leq\beta\leq1,\qquad \beta(t)=0\ (t\leq1),
\qquad \beta(t)=1\ (t\geq2).
\]

Use the two-electron, one-photon wave function

\[
F(x,y,r,n)=\chi(x)\chi(y)e^{-r^2}\beta(r|x-y|),
\]

with creators \(b^*(1,p(x))b^*(2,p(y))a_1^*(k)\). Distinct electron spins make this a legitimate nonzero Fock vector; the CAR supply its canonical antisymmetry.

This function has every required joint Schwartz seminorm. Derivatives of the step occur only where \(1\leq r|x-y|\leq2\), so their inverse separation factors are bounded by powers of \(r\), which the Gaussian absorbs. Near every point with \(x=y\) and finite \(r\), the function is identically zero. In fact it vanishes on the open set

\[
U=\{(x,y,r,n):r|x-y|<1\},
\]

which contains the entire joint coincidence set. Thus the resulting vector \(\Psi\) belongs to the literal \(\mathcal D_2\).

Take the normalized real Schwartz profiles

\[
\eta_a(z)=\left(\frac a\pi\right)^2
 e^{-a[(z^0)^2+|\mathbf z|^2]},
\qquad \eta=\eta_{1/4},\quad \eta'=\eta_{1/2}.
\]

On the positive photon shell,

\[
\widetilde\eta'(k)-\widetilde\eta(k)
=e^{-r^2}-e^{-2r^2}>0\quad(r>0).
\]

No switching function or time-ordered product is used in this example.

## First-order image

The scalar Weyl and Coulomb phases start at order \(e^2\). Both intertwiners therefore have the same first-order coefficient

\[
V_1=\int(d\rho-d\widehat\varrho)(p)\int d\mu_0(k)
\bigl(e^{-r^2}-e^{-2r^2}\bigr)
\frac{p^\mu}{p\cdot k}\{a_\mu^*(k)-a_\mu(k)\}.
\]

Project \(V_1\Psi\) onto its zero-photon, two-electron component. Only the annihilation term contributes. The sector reference momentum has zero spatial component, and \([a_\mu,a_1^*]=\delta_{\mu1}\delta_0\). At \(x=d e_1,y=0\), \(0<d<1\), the resulting smooth massive wave function is exactly

\[
\boxed{
u(d e_1,0)=-\frac{\operatorname{arsinh}d}{4\pi^2}
\int_0^\infty
\bigl(e^{-2r^2}-e^{-3r^2}\bigr)\beta(rd)\,dr\ne0.}
\]

The angular integral used here is

\[
d\int_{S^2}\frac{d\Omega_n}{\sqrt{1+d^2}-dn_1}
=4\pi\operatorname{arsinh}d.
\]

Every integral converges absolutely. The radial integral is strictly positive because \(\beta(rd)=1\) for \(r\geq2/d\).

These nonzero values occur arbitrarily close to the massive coincidence point \((x,y)=(0,0)\). The output therefore vanishes on **no** open neighborhood of that diagonal. It remains smooth and flat there: its radial integral is bounded above by

\[
\int_{1/d}^\infty e^{-2r^2}dr\leq\frac d4e^{-2/d^2},
\]

with analogous bounds for derivatives. Flatness is insufficient for the written neighborhood condition.

The finite-span definition does not help. Every zero-photon canonical spin component of a finite \(\mathcal D_2\) sum vanishes on the intersection of finitely many massive-diagonal neighborhoods. That intersection is still a neighborhood, whereas \(u\) is nonzero arbitrarily close to the diagonal. Its two-photon companion cannot cancel a zero-photon component. Hence

\[
[e]V_{\rm out}(\eta',\eta)\Psi\notin\mathcal D_2,
\qquad
[e]V_{\rm in}(\eta',\eta)\Psi\notin\mathcal D_2.
\]

Reversing the profiles only changes the first-order sign. A transverse BRST-closed variant is also given in both derivations, so the obstruction does not rely on a longitudinal or negative-norm photon.

## Consequence and scope

This disproves a required domain assertion of the specified formulation for one allowed mass and sector, independently of every scheme \(T\). No choice of normalization constants can change the first-order intertwiner or the test-domain definition.

If the false invariance assertion is ignored and only the three conjectural clauses are retained, property (2) has arguments outside the declared domain of its forms. Some low-order forms have natural larger domains, but no all-order extension prescription or continuity topology is provided. Such an extension cannot be inferred merely from the displayed form law.

Thus the literal formulation has a negative well-posedness result. The calculation does not show that an adiabatic coefficient diverges, or that profile covariance fails after a justified enlargement or restriction of the domain. The previous sign correction and the finite self phase are unrelated to this obstruction.

Two possible repairs would define different questions:

* Require a massive-only open zero neighborhood independent of every photon variable. Photon annihilation then preserves that zero set.
* Use a suitable domain flat to all orders at massive coincidence and prove the forms and intertwiners on that domain.

Neither repair is imposed in this research unit, and the authoritative input has not been modified. The all-order scattering problem after a domain repair remains unresolved here.

## Retained exploration

The [partial scattering report](partial-result.md) and [work map](../work/README.md) retain the earlier constructive work, including the complete pure two-electron fourth-order coefficient, its profile identity, regular-hard-core soft forests, neutral-kernel estimates, and the hard-shell source analysis. Those results do not supply the missing open-neighborhood invariance. Pure-massive and compact-photon subcalculations are not refuted by the counterexample.

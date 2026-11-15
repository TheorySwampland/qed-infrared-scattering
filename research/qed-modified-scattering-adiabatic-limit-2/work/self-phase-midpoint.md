# Same-ray phase and midpoint subtraction

The Gaussian reference current has a same-ray phase whose leading term grows like the inverse switching scale. A midpoint subtraction removes that term and leaves a switching-independent endpoint constant. Subtracting only the total phase density on an unshifted ray can instead leave a finite switching-dependent term. This distinction matters when matching a reference current to a local microscopic mass counterterm.

This is an exact statement about the specified smooth-current phase, awaiting independent review. It is not a counterexample to the revised proposition and does not identify an allowed Epstein–Glaser normalization: the actual Dollard Coulomb phase is Wick ordered and omits this self-pair. The missing microscopic comparison is described in [the virtual-matching note](virtual-matching.md).

## Phase and variable change

Fix a future unit timelike vector \(v\), a real Schwartz profile \(\eta\), and a real Schwartz switching function \(g\) with \(g(0)=1\). Consider the outgoing scalar self-phase

\[
d_\epsilon=\int_0^\infty dt\int_0^\infty ds
\int d^4z\,d^4z'\;
\eta(z)\eta(z')D((t-s)v+z-z')
g(\epsilon(tv+z))g(\epsilon(sv+z')),
\tag{1}
\]

with \(D(x)=\delta(x^2)/(4\pi)\). In QED the additional velocity contraction is \(v^2=1\). Define

\[
u=(t+s)/2,\quad \tau=t-s,\quad
Z=(z+z')/2,\quad w=z-z',\quad d=\tau v+w,
\]

\[
W_\eta(Z,w)=\eta(Z+w/2)\eta(Z-w/2).
\]

The Jacobians have absolute value one, and the time region is \(u\geq|\tau|/2\). Thus

\[
d_\epsilon=\int d\tau\,d^4Z\,d^4w\;W_\eta(Z,w)D(d)
\int_{|\tau|/2}^{\infty}du\;
g(\epsilon(uv+Z+d/2))g(\epsilon(uv+Z-d/2)).
\tag{2}
\]

All moments of the absolute profile-weighted cone measure in \((\tau,Z,w)\) are finite. To see this, set \(y=\tau v+w\) and parameterize either component of the light cone by \(y=\pm r(1,\omega)\). Uniformly for \(v\) in a compact timelike set,

\[
|y-\tau v|_{\mathrm E}\geq c_v(r+|\tau|).
\]

The cone measure is proportional to \(r\,dr\,d\omega\). The product of Schwartz profiles decays rapidly in \((Z,w)\), so arbitrary polynomial factors in \((\tau,Z,w)\) remain integrable. This argument accommodates signed profiles by using absolute values in the bound.

## Midpoint subtraction

Introduce the finite smooth phase density

\[
M_{\eta,v}(Z)=\int d\tau\,d^4w\;
W_\eta(Z,w)D(\tau v+w)
\]

and the subtraction

\[
C_\epsilon^{\rm mid}
=\int d^4Z\,M_{\eta,v}(Z)
\int_0^\infty du\;g(\epsilon(uv+Z))^2.
\tag{3}
\]

The density and all its moments are finite, by the preceding estimate; differentiating the profile proves smoothness and rapid decay in \(Z\).

The symmetric product of switching functions in (2) differs from \(g(\epsilon(uv+Z))^2\) by a second-order Taylor remainder in \(\epsilon d\). Integration in \(u\) costs at most one power \(\epsilon^{-1}\), with polynomial weights in \((Z,d)\). Consequently its contribution to (2) is \(O(\epsilon)\). More explicitly, for bounded \(\epsilon\leq1\), the Schwartz seminorms of \(g\) give

\[
\int_0^\infty du\;
\left|g(\epsilon(uv+Z+d/2))g(\epsilon(uv+Z-d/2))
-g(\epsilon(uv+Z))^2\right|
\leq C\epsilon |d|^2(1+|Z|+|d|)^N
\]

for some finite \(N\). There is no first-order term because the displacement is symmetric. The finite profile moments justify integrating this estimate.

Subtracting (3) leaves the missing lower interval \(0\leq u\leq|\tau|/2\). Dominated convergence, using the first \(\tau\) moment, gives

\[
\boxed{
d_\epsilon-C_\epsilon^{\rm mid}
\longrightarrow
-\frac12 E_{\eta,v},\qquad
E_{\eta,v}=\int d\tau\,d^4Z\,d^4w\;
|\tau|W_\eta(Z,w)D(\tau v+w).
}
\tag{4}
\]

The error is \(O(\epsilon)\) for the fixed Schwartz data, since the next moments are finite. The result depends on \(g\) only through \(g(0)^2=1\). The analogous incoming formula uses a past-directed half-ray and has the same endpoint mechanism.

## Why an unshifted subtraction differs

Let

\[
\mu_{\eta,v}=\int d^4Z\,M_{\eta,v}(Z),\qquad
\beta_{\eta,v}^{\alpha}=\int d^4Z\,Z^\alpha M_{\eta,v}(Z).
\]

The simpler unshifted expression is

\[
C_\epsilon^0
=\mu_{\eta,v}\int_0^\infty du\;g(\epsilon uv)^2
=\frac{\mu_{\eta,v}}\epsilon\int_0^\infty ds\;g(sv)^2.
\tag{5}
\]

Scale \(s=\epsilon u\) in (3), Taylor expand in \(\epsilon Z\), and integrate the finite moments. This gives

\[
C_\epsilon^{\rm mid}-C_\epsilon^0
\longrightarrow
\beta_{\eta,v}^{\alpha}
\int_0^\infty ds\;\partial_\alpha(g^2)(sv).
\tag{6}
\]

Thus subtraction (5) leaves

\[
d_\epsilon-C_\epsilon^0
\longrightarrow
-\frac12 E_{\eta,v}
+\beta_{\eta,v}^{\alpha}
\int_0^\infty ds\;\partial_\alpha(g^2)(sv).
\tag{7}
\]

The component of \(\beta\) parallel to \(v\) gives an endpoint term, because \(\int_0^\infty v^\alpha\partial_\alpha(g^2)(sv)ds=-1\). A transverse component generally gives switching-shape dependence.

For example, in the rest frame choose \(g(t,\mathbf x)=h(t)\chi(\mathbf x)\), with \(h(0)=\chi(0)=1\). Then

\[
\int_0^\infty ds\;\partial_i(g^2)(s,\mathbf0)
=2\partial_i\chi(0)\int_0^\infty h(s)^2ds,
\]

which is not fixed by the normalization at the origin. Such transverse first moments cannot be excluded for the allowed profiles. If \(\eta_a(z)=\eta(z-a)\), then

\[
M_{\eta_a,v}(Z)=M_{\eta,v}(Z-a),\qquad
\beta_{\eta_a,v}=\beta_{\eta,v}+\mu_{\eta,v}a,
\]

while \(\mu\) and \(E\) are unchanged. Translating a centered nonnegative profile in a transverse direction therefore produces the effect explicitly.

In the rest frame the total density has the familiar finite integral

\[
\mu_{\eta,(1,\mathbf0)}
=\int d^4z\,d^4z'\;
\frac{\eta(z)\eta(z')}{4\pi|\mathbf z-\mathbf z'|}.
\]

It is strictly positive for a nonnegative nonzero profile. This supplies a concrete class for the translation example without relying on a possible vanishing first moment of a signed profile.

## Consequence for microscopic matching

Equations (4) and (7) distinguish two reference subtractions with the same leading \(\epsilon^{-1}\) behavior but different finite behavior. Matching only the coefficient of the divergent mass term is insufficient to establish switching independence.

The midpoint expression (3) is a profile-dependent reference functional. It has not been shown to equal the contribution of a permitted local QED mass normalization. Conversely, the switching-dependent term in (7) has not been shown to occur in the actual modified scattering coefficient. In the latter, the same-ray Coulomb factor is absent from the start, and microscopic, Weyl, and mixed terms must be compared together.

The useful next requirement is therefore precise: retain the localization of the mass subtraction and its finite first moments while matching the full one-sided self/Weyl block. A calculation that replaces it by a constant times an unshifted ray integral before taking the limit can manufacture a spurious switching dependence.

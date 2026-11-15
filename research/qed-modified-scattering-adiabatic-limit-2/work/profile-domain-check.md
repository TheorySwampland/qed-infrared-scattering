# Independent check of the profile domain

The literal joint-space neighborhood condition in the [authoritative test-domain definition](../input/109-qed-modified-scattering-adiabatic-limit.md) is not preserved by the first-order annihilation part of the stated profile intertwiner. The explicit counterexample below uses allowed Gaussian profiles, an allowed sector, and an admissible joint Schwartz packet. Its photon-free output is flat at massive coincidence but does not vanish on any neighborhood of that coincidence.

This independently disproves the asserted endomorphism property $[e]V_{\rm out/in}:\mathcal D_2\to\mathcal D_2$. It exposes a domain/well-posedness obstruction in property (2) as a law of forms on $\mathcal D_2\times\mathcal D_2$. It is not a divergent adiabatic coefficient or a disproof of a repaired dressed-QED construction on another domain.

## Literal condition

The input defines the wavefunction on the joint space of massive momenta and massless radial/angular variables. It then requires vanishing on a neighborhood of

\[
\{(p_1,\ldots,p_n,k_1,\ldots,k_l):p_i=p_j
\text{ for some }i\ne j\}.
\]

Under the ordinary topological meaning of “neighborhood,” its width in massive variables can depend on the photon energy. The Schwartz condition does not supply a uniform width. The input explicitly permits unrestricted photon momenta. It does not impose a massive-cylinder neighborhood independent of all photon variables.

The same input asserts that every intertwiner coefficient maps $\mathcal D_2$ into itself and defines the product of a form with operators only for operators on $\mathcal D_2$. The following construction uses precisely the explicit domain and kernel, without changing either.

## Admissible packet

Set $m=1$, let $p_0=(1,\mathbf0)$, and choose the sector

\[
\varrho_0=0,\qquad\varrho_1=\delta_{p_0}.
\tag{1}
\]

Both measures satisfy the specified compact-support and total-mass conditions. On the two-electron sector, $\widehat\varrho=2\delta_{p_0}$.

Write $p(x)=(\sqrt{1+|x|^2},x)$ and $k=r(1,n)$, $n\in S^2$. Choose a real nonnegative $\chi\in C_c^\infty(\mathbb R^3)$ equal to one for $|x|\leq1$. Choose a smooth step $\beta$ with

\[
0\leq\beta\leq1,\qquad
\beta(t)=0\ (t\leq1),\qquad
\beta(t)=1\ (t\geq2).
\]

Define, for all real $r$,

\[
F(x,y,r,n)
=\chi(x)\chi(y)e^{-r^2}\beta(r|x-y|).
\tag{2}
\]

The dependence on $n$ is constant. Consider the vector

\[
\Psi=\int d\mu_1(p(x))\,d\mu_1(p(y))\,d\mu_0(k)\;
F(x,y,r,n)
b^*(1,p(x))b^*(2,p(y))a_1^*(k)\Omega.
\tag{3}
\]

The two electron spin labels are distinct. No spatial antisymmetry of $F$ is required in this fixed ordered spin component; the Fock antisymmetry is supplied by the creators.

The function (2) is smooth, including at $x=y$. Around any point with $x=y$ and finite $r$, it is identically zero. Derivatives of $\beta(r|x-y|)$ can occur only where $1\leq r|x-y|\leq2$. There, inverse powers of $|x-y|$ from differentiating its norm are bounded by powers of $r$. Every fixed mixed derivative is consequently bounded by a polynomial in $r$ times $e^{-r^2}$ on compact massive support. This proves all joint Schwartz seminorms required by $\mathcal D_1$, uniformly in $n$.

Moreover,

\[
U=\{(x,y,r,n):r|x-y|<1\}
\tag{4}
\]

is open, contains the whole joint coincidence set $x=y$, and $F$ vanishes on $U$. Thus $\Psi\in\mathcal D_2$ under the stated condition. The massive exclusion narrows at large positive photon energy, but that is permitted by (4).

## Allowed profile

For $a>0$ set

\[
\eta_a(z)=\left(\frac a\pi\right)^2
\exp\{-a[(z^0)^2+|\mathbf z|^2]\}.
\]

This is real Schwartz with integral one. With the specified Minkowski Fourier convention,

\[
\widetilde\eta_a(q)
=\exp\left\{-\frac{(q^0)^2+|\mathbf q|^2}{4a}\right\}.
\]

Choose

\[
\eta=\eta_{1/4},\qquad\eta'=\eta_{1/2}.
\]

On the positive photon shell their difference is

\[
\Delta(r)=\widetilde\eta'(k)-\widetilde\eta(k)
=e^{-r^2}-e^{-2r^2}>0\qquad(r>0).
\tag{5}
\]

No switching function or renormalization scheme enters this construction.

## First-order annihilation

The Coulomb factor and the scalar Weyl phase start at order $e^2$. Therefore both outgoing and incoming intertwiners have the same first-order coefficient,

\[
V_1=\int(d\rho-d\widehat\varrho)(p)
\int d\mu_0(k)\,
\Delta(r)\frac{p^\mu}{p\cdot k}
\{a_\mu^*(k)-a_\mu(k)\}.
\tag{6}
\]

The profiles used here make $\Delta$ real. On (3), the massive density contributes the two electron momenta minus $2p_0$ in the sector current. Its spatial component $\mu=1$ has no sector contribution because $p_0^1=0$. The oscillator convention gives

\[
[a_\mu(k),a_1^*(k')]=-g_{\mu1}\delta_0(k,k')
=\delta_{\mu1}\delta_0(k,k').
\]

Let $P_{2e,0\gamma}$ project to the same two-electron spin component with no photons. The creation part of (6) cannot contribute to this projection. Its wavefunction is exactly

\[
\begin{aligned}
u(x,y)
=-\frac{\chi(x)\chi(y)}{2(2\pi)^3}
\int_0^\infty dr\,
\bigl(e^{-2r^2}-e^{-3r^2}\bigr)\beta(r|x-y|)\\
\times\int_{S^2}d\Omega_n
\left\{
\frac{x_1}{\sqrt{1+|x|^2}-x\cdot n}
+\frac{y_1}{\sqrt{1+|y|^2}-y\cdot n}
\right\}.
\end{aligned}
\tag{7}
\]

The factor $r$ in $d\mu_0=r\,dr\,d\Omega/[2(2\pi)^3]$ canceled the ray kernel's $1/r$. All integrals are absolutely convergent; the packet is already zero near the photon origin.

Evaluate (7) at $x=d e_1$, $y=0$, with $0<d<1$. Define

\[
I(d)=\int_0^\infty dr\,
\bigl(e^{-2r^2}-e^{-3r^2}\bigr)\beta(rd)>0.
\]

The angular integral is

\[
d\int_{S^2}\frac{d\Omega_n}{\sqrt{1+d^2}-dn_1}
=2\pi\log\frac{\sqrt{1+d^2}+d}{\sqrt{1+d^2}-d}
=4\pi\operatorname{arsinh}d.
\]

Thus

\[
\boxed{
u(d e_1,0)
=-\frac{\operatorname{arsinh}d}{4\pi^2}\,I(d)\ne0
\qquad\text{for every }0<d<1.
}
\tag{8}
\]

These nonzero points approach the massive diagonal at $(x,y)=(0,0)$. There is therefore no neighborhood of that diagonal on which the photon-free output vanishes.

## Flatness does not repair membership

The output is nevertheless a smooth compactly supported massive wavefunction. All massive derivatives can be passed under the absolutely convergent integral; on the support of the massive cutoffs the timelike ray denominators and their derivatives are uniformly bounded after the displayed $1/r$ has been removed.

The condition $\beta(rd)=0$ for $r\leq1/d$ gives, for example,

\[
0<I(d)\leq\int_{1/d}^\infty e^{-2r^2}dr
\leq\frac d4e^{-2/d^2}.
\]

Derivatives obey analogous Gaussian-tail bounds. Thus $u$ is flat to every order on the massive diagonal. It belongs to the massive Schwartz class, but flatness is strictly weaker than vanishing on an open neighborhood. Equation (8) proves the distinction in this example.

Taking the finite linear span in the definition of $\mathcal D_2$ does not rescue the output. The photon-free, fixed-spin component of each generating $\mathcal D_2$ vector vanishes on some massive neighborhood of coincidence. A finite sum vanishes on the intersection of finitely many such neighborhoods. Its smooth canonical wavefunction cannot equal (7), which is nonzero on open sets arbitrarily close to $(0,0)$. Other photon-number components cannot cancel this projection.

Consequently

\[
[e]V_{\rm out}(\eta',\eta)\Psi\notin\mathcal D_2,
\qquad
[e]V_{\rm in}(\eta',\eta)\Psi\notin\mathcal D_2.
\tag{9}
\]

Reversing the two profiles only reverses the first-order sign and leaves the conclusion unchanged.

## Transverse physical variant

The same mechanism can be placed in the free BRST-closed sector. Replace $a_1^*(k)$ in (3) by

\[
\sum_{j=1}^3(\delta_{j1}-n_jn_1)a_j^*(k).
\]

Its polarization has zero time component and is orthogonal to $\mathbf k$, so the state is BRST closed with ghost number zero. Its coefficients still satisfy the same joint Schwartz and neighborhood condition.

At $x=d e_1,y=0$, its annihilation output is proportional, with the same nonzero radial factor, to

\[
d\int_{S^2}\frac{1-n_1^2}{\sqrt{1+d^2}-dn_1}\,d\Omega_n>0.
\]

It is again nonzero arbitrarily close to coincidence. This variant is not needed for (9), but shows that the defect is not caused by choosing a longitudinal or negative-norm photon.

## Consequence for the specified proposition

The explicit assertion that the intertwiner coefficients are endomorphisms of $\mathcal D_2$ is false for the literal joint-neighborhood domain. The obstruction occurs at first order, for the allowed sector (1), before any time-ordered product or normalization choice is involved.

Property (2) evaluates $B_\eta^{[j]}$ on these intertwiner images, while the proposition declares $B_\eta^{[j]}$ only as a form on $\mathcal D_2\times\mathcal D_2$ and defines the form product using operators on that domain. Equation (9) removes the asserted typing justification. Some low-order forms have additional natural extensions—for example $B^{[0]}$ is the ambient Krein pairing—but this does not define the all-order form law on the extra vectors. No continuity topology or extension prescription for all $B^{[j]}$ is supplied in the authoritative text.

There are two different conclusions to keep separate. The stated invariant-domain claim is directly disproved. If only the three conjectural clauses are retained while that false claim is ignored, clause (2) is not a well-defined law of the forms on their declared domain without additional extension data. This check does not exhibit an infinite matrix element, a violation of the profile identity after a justified extension, or a failure of another infrared scattering construction.

An additional massive-cylinder condition would exclude the example: require an open neighborhood $U_M$ of the massive coincidence set such that $F(P,k)=0$ for every $P\in U_M$ and every photon variable. Photon annihilation then preserves that zero set because it does not alter the massive momenta. This is stronger than the written joint-space condition; it is not stated implicitly by Schwartz decay. Alternatively one could formulate the forms and intertwiners on a suitable massive-diagonal-flat domain and prove the required extension there. Either change is a repair of the specified domain/formulation, not a consequence of its current definition.

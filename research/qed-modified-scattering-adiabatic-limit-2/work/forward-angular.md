# Forward angular subtraction and its powers

The two-dimensional forward Coulomb singularity defines a continuous operator on smooth angular wave packets once its diagonal value is subtracted. Every finite power of that operator is also defined. Its spherical-harmonic eigenvalues grow only logarithmically. These facts rule out a simple objection to forward higher-order forms based on multiplying two unextended \(1/|\kappa|^2\) kernels.

This is a result about the angular subtraction operator and its smooth-coefficient variants, awaiting independent review. It does not identify the full fourth-order QED coefficient with its square. The actual switched second-Born/dispersive comparison is a separate task. The source's full second-order Møller calculation, label `eq:moller_limit` in the [pinned TeX](../input/arxiv-1906.00940v3/source/ir_problem.tex), motivates the subtraction: its exact shell term and its asymptotic diagonal term are not separately integrable, but their difference is.

## Angular operator

For \(f\in C^\infty(S^2)\), define

\[
(Tf)(n)=\int_{S^2}
\frac{f(n')-f(n)}{1-n\cdot n'}\,d\Omega(n').
\tag{1}
\]

This is an ordinary absolutely convergent integral for every fixed \(n\). If \(\theta\) is the angle from \(n\) to \(n'\), then \(f(n')-f(n)=O(\theta)\), \(1-n\cdot n'\asymp\theta^2\), and \(d\Omega\asymp\theta\,d\theta\,d\varphi\). Thus

\[
\|Tf\|_{C^0}\leq C\|f\|_{C^1}.
\tag{2}
\]

The kernel and measure are rotation invariant. Therefore \(T\) commutes with each infinitesimal rotation \(L_j\) on smooth functions. One can establish this by differentiating the exact rotation covariance of (1), using (2) to pass the difference quotient. Since these vector fields span the tangent directions,

\[
\|Tf\|_{C^k}\leq C_k\|f\|_{C^{k+1}}.
\tag{3}
\]

In particular, \(T:C^\infty(S^2)\to C^\infty(S^2)\) is continuous and every finite composition \(T^N\) exists. The definition is a composition of already extended operators; it is not the pointwise square of a singular kernel.

## Exact spectrum

Rotation covariance diagonalizes \(T\) in spherical harmonics. Evaluate a zonal harmonic at its axis and use the normalization \(P_\ell(1)=1\):

\[
TY_{\ell m}=\lambda_\ell Y_{\ell m},\qquad
\lambda_\ell=2\pi\int_{-1}^{1}
\frac{P_\ell(t)-1}{1-t}\,dt.
\]

The Legendre identity

\[
\ell(P_\ell-P_{\ell-1})
=(t-1)(P_\ell'+P_{\ell-1}')
\]

gives

\[
\int_{-1}^{1}\frac{P_\ell(t)-P_{\ell-1}(t)}{1-t}\,dt
=-\frac2\ell.
\]

Summing from \(1\) to \(\ell\) proves

\[
\boxed{\lambda_\ell=-4\pi H_\ell,\qquad
H_\ell=\sum_{j=1}^{\ell}\frac1j,\quad H_0=0.}
\tag{4}
\]

For each fixed integer \(N\geq0\), real \(s\), and \(\delta>0\), this yields

\[
\|T^Nf\|_{H^s(S^2)}
\leq C_{N,s,\delta}\|f\|_{H^{s+\delta}(S^2)}.
\tag{5}
\]

Indeed, \(H_\ell=O(1+\log(1+\ell))\), and every fixed logarithmic power is bounded by an arbitrarily small positive power of \(1+\ell\). Smooth wave packets therefore control all finite powers with much less loss than the elementary bound (3) suggests.

The quadratic identity

\[
\langle f,Tf\rangle
=-\frac12\int_{S^2}\!d\Omega(n)\int_{S^2}\!d\Omega(n')\,
\frac{|f(n')-f(n)|^2}{1-n\cdot n'}
\tag{6}
\]

also follows by interchanging the two variables. The diagonal spectral realization with eigenvalues (4) is self-adjoint on its natural logarithmically weighted domain. Thus \(\exp(i\alpha T)\), for real \(\alpha\), is a well-defined unitary angular reference family, and its formal coefficients are \((iT)^N/N!\). This is a reference model, not a claim of nonperturbative QED scattering.

## Profile-dependent subtraction

Let \(\chi(n,n')\) be smooth with \(\chi(n,n)=1\). The more general subtraction

\[
(T_\chi f)(n)
=\int_{S^2}\frac{f(n')-\chi(n,n')f(n)}{1-n\cdot n'}\,d\Omega(n')
\]

satisfies

\[
T_\chi=T+M_{c_\chi},\qquad
c_\chi(n)=\int_{S^2}
\frac{1-\chi(n,n')}{1-n\cdot n'}\,d\Omega(n').
\tag{7}
\]

The coefficient \(c_\chi\) is smooth. In local coordinates centered at the diagonal, the numerator and every derivative obtained by moving both arguments together vanish to first order in their separation. The same integrable estimate used in (2) applies; rotation vector fields give a global version of this argument.

Hence changing the subtraction profile changes a smooth diagonal multiplication term, not the order of the forward singularity. Every finite power of \(T_\chi\) remains a continuous operator on \(C^\infty(S^2)\), even though it need not be diagonal in spherical harmonics. This observation does not authorize changing the profile prescribed in the proposition: its subtraction is fixed by the actual Dollard formula.

## Smooth spin and kinematic coefficient

On a compact two-electron center-of-mass region with relative momentum magnitude \(Q\geq Q_*>0\), elastic directions can be parameterized by \(n,n'\in S^2\). The direct transfer obeys

\[
-(p_1'-p_1)^2=2Q^2(1-n\cdot n').
\tag{8}
\]

The on-shell two-body measure, flux factors, and spinor numerators are smooth in the remaining compact variables. Near the forward diagonal, a matrix-valued smooth coefficient \(a(n,n')\) can be split as

\[
a(n,n')=a(n,n)+\bigl(a(n,n')-a(n,n)\bigr).
\]

The first term multiplies \(T\) and a profile-dependent diagonal term. The second is \(O(\theta)\); divided by \(1-n\cdot n'\), its kernel is locally integrable. It defines a continuous operator on smooth angular sections. Repeated simultaneous rotation derivatives preserve the vanishing at the diagonal, so derivatives can be controlled without reintroducing an unextended \(\theta^{-2}\) singularity. All constants are uniform on compact kinematic sets with \(Q\geq Q_*\).

The exchange channel has the analogous singularity at the exchanged diagonal \(n'=-n\), with the inherited spin permutation and Fermi sign. Pullback by the smooth antipodal/permutation map reduces it to the same operator class. No scalar-model normalization factor is used to replace the QED spinor coefficient.

Thus the local form of the known second-order forward subtraction belongs to a class closed under finite operator composition on smooth compact angular packets. The domain's same-side velocity separation removes \(Q=0\); it does not require removal of the angular diagonal \(n'=n\).

## What this does and does not settle

The finite form \(\langle T_\chi f,T_\chi h\rangle\) and the distribution kernel of \(T_\chi^2\) exist. The apparent product of two forward Coulomb poles must be treated through these subtracted operators or an equivalent distributional construction. Bare pointwise multiplication of \((1-n\cdot n')^{-1}\) is not the relevant operation.

For the full modified scattering series, formal unitarity relates the Hermitian part of the fourth-order coefficient to lower-order products. The angular result supports the existence of the second-order cut form; the source already supplies a stronger second-order Fock-norm limit on its domain. Neither fact alone controls the fourth-order dispersive part, and cutoff terms involving the first and third orders still need their own estimates.

To prove the actual forward fourth-order limit, the microscopic box/crossed-box contributions, their on-shell cuts, and the specified Coulomb subtraction must be combined before removing switching. One must identify their subtracted angular distribution and its finite diagonal part, not declare it equal to \(T_\chi^2/2\) by analogy. This is the forward-matching task to which the present operator calculation applies.

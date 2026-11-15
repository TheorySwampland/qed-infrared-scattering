# External self-energy and Weyl matching

Mass normalization reduces a switched external self-energy block attached to a smooth hard scattering kernel from a possible \(\epsilon^{-1}\) singularity to \(O_{\mathcal D'}(1+|\log\epsilon|)\). Consequently its smooth hard factor can be frozen with an \(O(\epsilon|\log\epsilon|)\) error. A one-dimensional spectral comparison then cancels both its logarithm and its finite switching-shape dependence against the same-ray mixed and quadratic Weyl terms.

This gives a local self-ray group result at fourth order, on compact nonforward massive wave packets and compact Fourier switching support. The real-soft contractions are localized near zero photon momentum; complementary hard regions and the complete fourth-order operator-product matching are separate. The result is awaiting independent review and does not establish the complete fourth-order coefficient.

The complementary pieces are subsequently combined, under explicit generic support restrictions, in [the fourth-order assembly](fourth-order-assembly.md).

## Convention and source limitation

All fields and propagators in this note follow the explicit [revised proposition](../input/109-qed-modified-scattering-adiabatic-limit.md). In particular,

\[
\psi(x)=\int d\mu_m(p)\,[b(p)u(p)e^{-ipx}+d^*(p)v(p)e^{ipx}],
\qquad (\slashed p-m)u(p)=0.
\]

The source's [self-energy calculation](../input/arxiv-1906.00940v3/source/ir_problem.tex), at the label `eq:self_energy_qed`, supplies the near-shell mechanism but its printed numerical matrix cannot be transferred unchanged. Its earlier `eq:psi_field` uses the opposite creation/annihilation placement. In the explicit revised convention the one-loop numerator is

\[
\gamma^\mu(\slashed r+m)\gamma_\mu=-2\slashed r+4m.
\tag{1}
\]

The nonlocal logarithmic matrix therefore has a minus sign before its \(\slashed q\) term, whereas the source prints a plus. This is a convention-sensitive source comparison, not a contradiction in the revised proposition. The second-order cancellation of the microscopic dispersive odd \(s\log|s|\) term survives this coefficient difference. It does not remove the incoming–outgoing Weyl commutator retained in [the isolated-line phase calculation](full-line-self-phase.md).

For a direct check independent of a loop regularization, the positive-energy spectral density of the composite \(\slashed A\psi\) is

\[
t^+(q)=\frac{\theta(q^0)\theta(q^2-m^2)}{8\pi}
\left(1-\frac{m^2}{q^2}\right)
\left[\left(1+\frac{m^2}{q^2}\right)\slashed q-4m\right].
\tag{2}
\]

Indeed, the photon contraction contributes \(-g_{\mu\nu}\), so the cut numerator is the negative of (1). The two-body phase-space integral is \((1-m^2/q^2)/(8\pi)\), and its average massive momentum is \(\langle r\rangle=(q^2+m^2)q/(2q^2)\). These three facts give (2). The spectral density fixes the nonlocal logarithmic coefficient; an allowed local finite renormalization cannot alter its relative mass and slash terms.

Use the ordinary revised Wick propagators \(i(\slashed q+m)/(q^2-m^2+i0)\) and \(-ig_{\mu\nu}/(k^2+i0)\). Denote the real dispersive matrix by \(X\), with the convention \(t-t_0=-iX\), where \(t_0\) is the symmetric cut contribution. Up to allowed local terms it has the mass-normalized expression

\[
\begin{aligned}
X(q)=\frac1{4\pi^2}\bigg[&
\left(1-\frac{m^2}{q^2}\right)
\left(m-\frac14\left(1+\frac{m^2}{q^2}\right)\slashed q\right)
\log\left|1-\frac{q^2}{m^2}\right|\\
&+\frac{m^2}{4q^2}\slashed q-\frac m4
+c_1+c_2(\slashed q-m)\bigg].
\end{aligned}
\tag{3}
\]

Here \(c_1=0\) is the mass normalization. The rational term can also be obtained by integrating the two Feynman-parameter moments \(\int_0^1\log(m^2-sy)\,dy\) and \(\int_0^1y\log(m^2-sy)\,dy\), with the numerator (1). Only the nonlocal term and its on-shell residue are needed for the logarithmic conclusion below. Local linear terms can affect a finite answer but not the logarithm.

## Serial propagator

For an outgoing leg, keep its on-shell momentum \(p\) fixed when absorbing the total conservation delta into the other massive wave-packet variables. This is possible on the compact separated support used in [virtual matching](virtual-matching.md). Let the two self-energy switching injections be \(\epsilon Q_1,\epsilon Q_2\), and write

\[
A=Q_1,\qquad B=Q_1+Q_2,\qquad
\alpha=2p\cdot A,\qquad \beta=2p\cdot B.
\]

The momentum entering the loop is \(p+\epsilon A\), while the serial propagator connecting the self-energy block to the hard vertex has momentum \(p+\epsilon B\). Signs of the injections can be reversed by routing; the essential point is that \(A\) and \(B\) are independent variables before testing, and the serial propagator is not an on-shell delta distribution.

The on-shell spinor identities give, for \(c_1=0\),

\[
\begin{aligned}
&\overline u(p)X(p+\epsilon A)
\frac{\slashed p+\epsilon\slashed B+m}
{(p+\epsilon B)^2-m^2+i0}\\
&\qquad=
\frac{\alpha\,\overline u(p)}{4\pi^2(\beta+i0)}
\left[\log\epsilon+\log|\alpha/m^2|+c_2-\frac14\right]
+O_{\mathcal D'}(\epsilon(1+|\log\epsilon|)).
\end{aligned}
\tag{4}
\]

The estimate is on compact independent \((A,B)\) tests, uniformly for \(p\) in a compact set. The full Feynman matrix has the same \(\log\epsilon\) coefficient, but also has a cut contribution in the finite part. Equation (4) is explicitly the dispersive block.

To justify the distributional expansion, use \(\alpha_\epsilon=2p\cdot A+\epsilon A^2\) and \(\beta_\epsilon=2p\cdot B+\epsilon B^2\) as independent local coordinates. Their energy derivatives stay nonzero on the compact support. The functions \(x\log|x|\), \(\log|x|\), and the one-variable boundary value \((y+i0)^{-1}\) are fixed distributions in these coordinates. Smooth coordinate dependence, Taylor expansion of the remaining matrix factors, and the identity

\[
\log|\epsilon\alpha_\epsilon/m^2|
=\log\epsilon+\log|\alpha_\epsilon/m^2|
\]

give (4) in a finite test-function seminorm. This avoids multiplying a singular expansion by a coincident one-variable propagator: the loop off-shellness and serial off-shellness have independent coordinates.

Without mass normalization, the same calculation contains the leading term

\[
\frac{2mc_1}{4\pi^2\epsilon(\beta+i0)}\overline u(p).
\tag{5}
\]

It is the normalized block, not the unsubtracted same-ray eikonal product, that has only logarithmic growth.

## Freezing the hard factor

Let \(H_\epsilon(A,B,z)\) be the remaining smooth hard kernel after the conservation-delta pushforward, with all variables in fixed compact sets. Suppose

\[
H_\epsilon-H_0=O(\epsilon)
\]

in every finite test-function seminorm required by (4). Then the difference made by freezing this factor in the mass-normalized self-energy block is

\[
O(\epsilon(1+|\log\epsilon|))\longrightarrow0.
\tag{6}
\]

The same conclusion holds for the full Feynman block, since its extra threshold-cut term has degree one in the small off-shellness and no additional inverse power of \(\epsilon\). This proves a local hard-attachment factorization estimate without assuming that the isolated second-order scattering limit may be multiplied by a moving hard process.

It does not permit replacing the hard factor by its value before mass normalization. Equation (5) would then turn an \(O(\epsilon)\) hard-factor change into an order-one contribution.

## Symmetry and the surviving logarithm

At leading frozen hard order, diagonal switching is symmetric under \(Q_1\leftrightarrow Q_2\), which sends \(\alpha\) to \(\beta-\alpha\). Thus

\[
\frac12\left\{
\frac\alpha{\beta+i0}+
\frac{\beta-\alpha}{\beta+i0}
\right\}=\frac12.
\tag{7}
\]

The leading dispersive serial logarithm is therefore \(\log\epsilon/(8\pi^2)\), independent of the switching shape. Including the two microscopic vertices and the serial Feynman propagator gives the relative self-energy contribution

\[
-\frac{\log\epsilon}{8\pi^2}\,H_0
=\frac{\log(1/\epsilon)}{8\pi^2}\,H_0.
\tag{8}
\]

This is per outgoing external electron ray; reversing the ray gives the same real logarithmic coefficient. In the Feynman convention used here, the relative factor multiplying (4) is \(-1\): the two vertices give \(i^2=-1\), the serial propagator gives \(i\), and \(t-t_0=-iX\).

At second order with two on-shell electron ends, the source instead has an on-shell delta imposing \(\beta=O(\epsilon)\). The odd leading numerator then cancels under \(\alpha\leftrightarrow-\alpha\). Equation (7) explains precisely why that zero cannot be transported to an attached external leg: the serial boundary value \((\beta+i0)^{-1}\) converts the symmetric numerator into a constant.

## Weyl logarithm

Let \(j_{\epsilon,p}^\mu(k)\) be the switched outgoing ray's one-photon coefficient, with its sign chosen so that the microscopic leading outgoing emission and the outgoing modifier have opposite linear generators. Define its Minkowski self-contraction

\[
C_{\epsilon,p}=\int_{H_0}d\mu_0(k)\,
g_{\mu\nu}j_{\epsilon,p}^\mu(k)
\overline{j_{\epsilon,p}^\nu(k)}.
\]

The logarithmic term is

\[
C_{\epsilon,p}=\frac1{4\pi^2}\log(1/\epsilon)+O(1).
\tag{9}
\]

For \(|k|\gg\epsilon\), the coefficient is \(\widetilde\eta(k)p^\mu/(p\cdot k)\) plus a switching correction that does not change the logarithmic coefficient. The region \(|k|=O(\epsilon)\) is bounded after scaling and contributes only to the finite part. Since \(\widetilde\eta(0)=1\), the angular coefficient is fixed by

\[
\int_{S^2}d\omega\,
\frac{m^2}{(p^0-\mathbf p\cdot\omega)^2}=4\pi,
\qquad
d\mu_0(k)=\frac{r\,dr\,d\omega}{2(2\pi)^3}.
\tag{10}
\]

The Cauchy-transform estimates in [the radiative calculation](radiative-tree.md) control the switching convolution; away from the inner region one may expand it in \(\epsilon/r\), and its error contributes only \(O(1)\) to (9). The claim is uniform on compact massive-momentum sets. It fixes the coefficient, not the finite switching-dependent part.

With the photon CCR in the proposition, a timelike ray has \(\langle A(j)^2\rangle=-C_{\epsilon,p}\). The microscopic quadratic ray term, the mixed microscopic–modifier term, and the quadratic Weyl term consequently have logarithmic contributions

\[
\frac12 C_{\epsilon,p}H_0,
\qquad -C_{\epsilon,p}H_0,
\qquad \frac12 C_{\epsilon,p}H_0,
\tag{11}
\]

respectively. The first agrees with (8). The other two follow directly by expanding the opposite linear generators and their Wick contraction. The actual normal-ordered Coulomb phase has no particle self-pair and supplies no additional self logarithm here. Thus (11) sums to zero.

For the mixed term, the difference between the exact microscopic real-soft electron denominator and its eikonal approximation has an \(O(1)\) switching convolution, by the radiative estimate. Multiplying by the other ray factor gives a bound of the form \(r\,dr/(r+\epsilon)\), which is integrable at zero. Smooth first-order hard or numerator errors satisfy the same bound. Hence these replacements preserve the logarithmic coefficient; they cannot be used to discard finite terms.

## Why the dispersive part alone is insufficient

Put \(f(x)=x\log|x/m^2|\). The symmetric finite dispersive numerator has the useful exact identity

\[
\frac{f(\alpha)+f(\beta-\alpha)}{\beta+i0}
=\int_0^1\left[\log|(\alpha-t\beta)/m^2|+1\right]dt.
\tag{12}
\]

The numerator vanishes at \(\beta=0\), so the boundary prescription disappears in this particular dispersive combination. The resulting locally integrable logarithm still depends nontrivially on the two switching tests. Matching only its \(\log\epsilon\) coefficient does not control that finite dependence.

For the full Feynman logarithm \(f_F(x)=x\log(-x-i0)\), one instead has

\[
f_F(\alpha)+f_F(-\alpha)=-i\pi|\alpha|.
\tag{13}
\]

Therefore (12) cannot be applied to the microscopic time-ordered self-energy without first combining its cut part with the actual ordinary-product contributions. Dropping that cut would change the problem.

The spectral comparison below retains this full causal prescription. The [four-dimensional self-phase calculation](self-phase-midpoint.md) explains why directly subtracting a multiple of an unshifted ray integral from the actual spacetime-smeared Gaussian self phase is not justified. The comparison below instead normalizes a reference self-energy symbol at zero off-shellness and matches it to the already mass-normalized microscopic symbol. It does not insert or delete a self-pair Coulomb term in the prescribed modifier.

## Exact half-ray comparison

Let \(h\in\mathcal S(\mathbb R)\) be real with \(h(0)=1\). In the application \(h(t)=g(tv)\), or \(g(-tv)\) after reversing the ray. Let \(A\) be a real even Schwartz function and put

\[
\rho(\omega)=\omega A(\omega),\quad \omega>0,
\qquad C=A(0),\qquad
\mu=\int_0^\infty A(\omega)\,d\omega.
\]

Define

\[
H_\epsilon(\omega)=\int_0^\infty h(\epsilon t)e^{i\omega t}\,dt,
\qquad
C_\epsilon=\int_0^\infty\rho(\omega)|H_\epsilon(\omega)|^2\,d\omega,
\]

\[
M_\epsilon=\int_0^\infty d\tau\int_0^\infty du\,
h(\epsilon(u+\tau))h(\epsilon u)
\int_0^\infty d\omega\,\rho(\omega)e^{-i\omega\tau}.
\tag{14}
\]

The two half-planes in \((t_1,t_2)\), related by complex conjugation, partition the full positive quadrant. Therefore

\[
\operatorname{Re}M_\epsilon=\frac12 C_\epsilon
\tag{15}
\]

exactly at every positive \(\epsilon\).

Set \(B(s)=\int_0^\infty h(u+s)h(u)\,du\) and \(K_s(\tau)=\int_0^\infty\rho(\omega)\sin(\omega\tau)\,d\omega\). Since \(h\) is real,

\[
B'(0)=\int_0^\infty h'(u)h(u)\,du=-\frac12.
\]

Evenness of \(A\) implies that its cosine transform is Schwartz and that \(K_s\), its negative derivative, is Schwartz. Sine inversion or one integration by parts followed by cosine inversion gives

\[
\int_0^\infty K_s(\tau)\,d\tau=\mu,
\qquad
\int_0^\infty\tau K_s(\tau)\,d\tau=\frac{\pi C}{2}.
\]

Taylor expansion of \(B(\epsilon\tau)\), justified by these moments, yields

\[
\operatorname{Im}M_\epsilon
=-\frac{\mu B(0)}\epsilon+\frac{\pi C}{4}+O(\epsilon).
\]

Consequently the mass-normalized model satisfies

\[
\boxed{
M_{\epsilon,\rm ren}-\frac12 C_\epsilon
\longrightarrow\frac{i\pi C}{4},
\qquad
M_{\epsilon,\rm ren}:=M_\epsilon+\frac{i\mu B(0)}\epsilon.
}
\tag{16}
\]

The cancellation includes the entire finite real switching dependence, not only its logarithm. The endpoint term depends on \(h\) only through \(h(0)^2\), fixed to one here.

The subtraction in (16) is exactly zero-off-shellness normalization of the causal reference self-energy. With \(F_\epsilon(a)=\widetilde h_\epsilon(-a)\) and

\[
\Sigma_A(a)=\int_0^\infty\frac{\rho(\omega)}{\omega-a-i0}\,d\omega,
\qquad \Sigma_A(0)=\mu,
\]

Fourier transformation of the two positive time integrals gives

\[
M_{\epsilon,\rm ren}
=\int\frac{da\,db}{(2\pi)^2}\,
F_\epsilon(a)F_\epsilon(b)
\frac{\Sigma_A(a)-\Sigma_A(0)}{a+b+i0}.
\tag{17}
\]

There is no additional overall \(i\) in (17). It follows directly from \((x+i0)^{-1}=-i\int_0^\infty e^{ixt}dt\), with the negative sign in \((\omega-a-i0)^{-1}\) canceling the product of the two \(-i\) factors. Near zero,

\[
\Sigma_A(a)-\Sigma_A(0)
=-Ca\log(-a-i0)+D_Aa+O(a^2),
\tag{18}
\]

where a fixed reference energy scale inside the logarithm can be absorbed in \(D_A\).

If another mass-zero scalar symbol differs from (18) by \(Da+O_{\mathcal D'}(|a|^{1+\delta})\), \(\delta>0\), its serial quotient changes the limit by \(D/2\). Indeed, interchange \(a,b\) in the linear part and use \((a+b)/(a+b+i0)=1\); the remainder scales as \(O(\epsilon^\delta)\) on compact independent insertion tests. For a \(a^2\log(-a-i0)\) remainder the bound is \(O(\epsilon(1+|\log\epsilon|))\). A different \(|a|\) cut term would not satisfy this conclusion, which is why agreement of the full causal logarithm is essential.

## Comparison with the prescribed Weyl factor

Choose a real even smooth frequency cutoff \(\chi\), compactly supported and equal to one near zero. It localizes the real-soft contractions; it is a partition of the calculation, not a change of the scattering definition. Put \(v=p/m\), \(n=(1,\omega)\), and define

\[
A_p(\nu)=\chi(\nu)^2
\int_{S^2}\frac{d\omega}{2(2\pi)^3(v\cdot n)^2}
\left|\widetilde\eta\!\left(\frac{\nu n}{v\cdot n}\right)\right|^2.
\tag{19}
\]

For every real Schwartz profile, \(A_p\) is real, even, and Schwartz; it depends smoothly on \(p\) on compact velocity sets. Equation (10) gives \(A_p(0)=1/(4\pi^2)\). The frequency-filtered current \(v^\mu\widetilde\eta(k)\chi(v\cdot k)H_\epsilon(v\cdot k)\) has precisely the norm \(C_\epsilon\) of this model.

The actual switched profile coefficient has the convolution of \(\widetilde\eta(k-\epsilon Q)\) with the switching, whereas this reference uses \(\widetilde\eta(k)\). On compact velocity sets, the Cauchy-transform argument used for the radiative channel, now applied to the numerator difference, gives

\[
|j_{\eta,\epsilon}(k)-\widetilde\eta(k)j_{0,\epsilon}(k)|
\leq C_N\frac{\epsilon}{r+\epsilon}(1+r)^{-N},
\qquad r=k^0.
\tag{20}
\]

For compact Fourier switching support, this follows immediately by writing the numerator difference as \(-\epsilon Q\cdot\int_0^1\partial\widetilde\eta(k-s\epsilon Q)ds\); the test numerator and its required derivatives are \(O(\epsilon)\), uniformly down to \(r=O(\epsilon)\). Schwartz profile decay supplies the large-\(r\) factor. The separate coefficients are bounded by \(C_N(r+\epsilon)^{-1}(1+r)^{-N}\). Thus their quadratic contractions differ by

\[
O\!\left(\epsilon\int_0^1\frac{r\,dr}{(r+\epsilon)^2}\right)
=O(\epsilon(1+|\log\epsilon|)).
\tag{21}
\]

This justifies using the frequency-filtered model for the pure Weyl self term. It does not compare the omitted four-dimensional Coulomb self phase with a local counterterm; no such comparison is used.

For the same-ray mixed term, the exact microscopic real-soft propagator may be replaced by its eikonal value up to the integrable \(O(1)\) error already discussed after (11). Inserting \(\widetilde\eta(k)\) into its leading coefficient changes it by another bounded error because \(\widetilde\eta(k)-1=O(r)\). Smooth hard-factor changes have size \(O(r+\epsilon)\) and give the same integrable error after the two soft denominators. After massive testing, all these remainders are dominated by \(Cr/(r+\epsilon)\,dr\) and converge pointwise for every \(r>0\), so their limits are switching independent. Equation (20) removes the remaining profile-convolution difference. The singular mixed contribution is consequently \(-C_\epsilon\), and the pure Weyl contribution is \(+C_\epsilon/2\), up to finite switching-independent terms and vanishing errors.

## Local self-ray conclusion

The complete causal microscopic projected block, after the local mass normalization and smooth hard-factor freezing, has the same threshold symbol \(-Ca\log(-a-i0)\) as (18), with \(C=1/(4\pi^2)\). Equation (2) fixes its cut as well as its dispersive coefficient. Its difference from the reference model is a linear analytic term plus \(O(a^2\log(-a-i0))\); the spinorial expansion (4) shows that the relevant linear variable is \(p\cdot Q_1\), with no surviving transverse linear ratio. Equations (7) and (17)–(18) therefore show that this replacement changes the limit only by a switching-independent constant times the hard Born kernel.

Combining the microscopic model with the same-ray mixed and pure Weyl terms now uses (16):

\[
M_{\epsilon,\rm ren}-C_\epsilon+\frac12C_\epsilon
\longrightarrow\frac{i\pi C}{4}.
\tag{22}
\]

The displayed endpoint is the reference-model contribution. The actual local self-ray group also has the finite analytic and real-soft remainders described above; no claim that its complete answer equals only \(i\pi C/4\) is made. Every such remainder has a switching-independent limit under the stated compact support and hard regularity conditions.

This proves local switching independence for the external self-energy plus its corresponding same-ray mixed and quadratic Weyl contributions, with a smooth real-soft frequency cutoff and compact Fourier switching support. No zero isolated second-order scattering coefficient is used as a factorization assertion; [the later cutoff-algebra calculation](full-line-self-phase.md) retains a finite scalar phase for the revised modifiers. The argument here uses the revised Wick contraction, mass-zero normalization, the independent-injection serial estimate, and the exact spectral comparison.

The complete fourth-order conclusion still requires assembling these groups with all distinct-ray terms using the actual operator-product weights and prescriptions, handling sector terms, removing the restrictions on the massive support and switching tails, and controlling the complementary hard regions. The all-order proposition remains unresolved.

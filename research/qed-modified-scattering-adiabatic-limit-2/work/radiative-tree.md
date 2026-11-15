# Third order radiative scattering on separated wave packets

For a restricted two-electron to two-electron-plus-photon channel, the order \(e^3\) modified scattering form has a switching-independent adiabatic limit. The restriction is compact massive wave-packet support separated from both same-side velocity coincidence and every zero incoming–outgoing momentum transfer. The outgoing photon may have arbitrarily small energy and arbitrary smooth angular dependence there. The result holds for every profile, sector input, and allowed renormalization scheme. It is a channel-specific derivation, awaiting independent review, and does not prove the full third-order coefficient on \(\mathcal D_2\), much less the all-order proposition.

The main estimate includes the region in which photon energy is comparable with the switching scale and includes the massive propagator poles. After testing the massive momenta, each bare tree or linear-dressing contribution is bounded by \(C/(r+\epsilon)\), where \(r=k^0\). This is integrable against \(d\mu_0(k)=r\,dr\,d\omega/[2(2\pi)^3]\). The limiting dressed sum is bounded as \(r\downarrow0\). Its finite soft limit includes a derivative of the momentum-conservation distribution; dropping the distinction between \(\delta(P+k)\) and \(\delta(P)\) loses that term.

## Channel and support

Write \(p_1,p_2\) for incoming electron momenta and \(p_3,p_4\) for outgoing electron momenta, all in \(H_m\), and put

\[
P=p_3+p_4-p_1-p_2,\qquad k=rn,\qquad n=(1,\omega),\quad \omega\in S^2.
\]

Take a finite spin sum of incoming two-electron wave functions and outgoing two-electron-one-photon wave functions. Their massive supports are compact. On the product of their supports assume, for some positive constants,

\[
|\mathbf p_1-\mathbf p_2|\geq d,
\qquad |\mathbf p_3-\mathbf p_4|\geq d,
\qquad -(p_a-p_b)^2\geq\kappa
\quad(a=1,2;\ b=3,4).
\tag{1}
\]

The last condition excludes both direct and exchange forward transfer. Such supports can be chosen around a nonforward elastic Møller configuration and are compatible with antisymmetrization. They are stronger than the domain condition in the proposition. Let the photon radial support lie in \([0,r_0)\), for a sufficiently small fixed \(r_0\); the radial-angular wave function is smooth up to \(r=0\), with no condition that it vanish there.

The order-two hard coefficient is written

\[
\mathcal H_2(p)=(2\pi)^4\delta^{(4)}(P)H(p),
\tag{2}
\]

where the spin indices are suppressed and \(H\) includes the direct and exchange Born terms and their relative fermionic sign. Condition (1) makes \(H\), and the small switching-momentum deformations of its hard photon denominators, smooth on the relevant compact support. No explicit convention for the overall phase of \(H\) is needed below: all relative emission signs use the proposition's \(S=T\exp(+ie\int JA)\).

## Which cutoff terms survive

At order three a connected graph with four external electron lines and one external photon has one internal electron line and one internal photon line. It is a tree. The photon is emitted from one of the four external electron legs of a direct or exchange Born graph.

After restricting all switching momenta to a sufficiently small neighborhood of zero, disconnected microscopic terms cannot meet (1): an electron not participating in the hard exchange would have outgoing momentum equal or close to its incoming momentum. The same support condition eliminates modifier products involving at most one microscopic interaction vertex. The modifiers and Coulomb phases leave each massive momentum unchanged, so they cannot supply the missing hard transfer.

Consequently the surviving terms are

\[
S^{[3]}_{\rm tree}
+D^{[1]}_{\rm out}S^{[2]}_{\rm hard}
+S^{[2]}_{\rm hard}D^{[1]}_{\rm in}
+[R^{[1]},S^{[2]}_{\rm hard}].
\tag{3}
\]

The last commutator is zero, even before taking the limit. The hard term has no photon operator, preserves total charge, and commutes with \(Q\). The sector current depends on the massive operators only through \(Q\), so its linear photon generator commutes with that hard term. Thus every allowed sector input gives the same answer in this channel. The quadratic Coulomb phases do not contribute to (3).

There is no finite-renormalization parameter in these connected trees. Their total external field dimension is seven, giving negative superficial extension degree, and their proper tree subgraphs are also superficially convergent. Local second-order vacuum, self-energy, or photon two-point terms have spectator or momentum-diagonal support and cannot meet (1). This establishes the scheme independence claimed for the restricted channel.

Removing the restriction to small switching momenta is legitimate by the tempered-distribution localization argument used in the source's Lemma 6.2: after multiplying by a smooth function supported away from simultaneous zero switching momentum, the pairing with the dilated Schwartz switching functions decays faster than any prescribed power. The required finite-cutoff matrix elements and their switching-momentum distributions are supplied by the proposition and source Theorem 5.8. This argument is applied after fixing the compact external wave packets.

## Massive wave-packet reduction

For a diagram whose photon-emitting electron has momentum \(p_a\), keep \(p_a\) as an integration coordinate. Eliminate the overall conservation delta using the total momentum of the two electrons on the opposite side of the process. This is possible because the map

\[
\Sigma:H_m\times H_m\longrightarrow\mathbb R^4,
\qquad \Sigma(p,p')=p+p'
\tag{4}
\]

is a submersion whenever \(p\neq p'\). Indeed, a covector annihilating its differential must satisfy

\[
\mathbf a=a_0\mathbf p/p^0=a_0\mathbf p'/p'^0.
\]

Distinct massive momenta have distinct velocities, so this forces \(a=0\). Compact support and the first two bounds in (1) give a finite cover of uniformly regular coarea charts. In these charts the conservation delta simply fixes four coordinates; the remaining density is smooth in its argument.

This choice matters: the emitting momentum stays fixed while the switching-energy integration is performed. There is no hidden differentiation of its propagator pole through the momentum-conservation constraint.

Let \(q_j=\epsilon s_j\) be the three switching momenta. For an outgoing emitting leg the potentially singular electron denominator is

\[
(p_a+k-q_j)^2-m^2+i0
=2p_a\cdot(k-\epsilon s_j)+(k-\epsilon s_j)^2+i0.
\tag{5}
\]

An incoming leg gives the corresponding expression with the sign of \(k-\epsilon s_j\) reversed. After the coarea reduction, the other hard propagator is smooth and uniformly bounded, as are its derivatives. Multiplication by the three Fourier switching factors, followed by integration over the other two switching variables, leaves a family \(f_{\epsilon,p_a,k}(s_j)\) bounded in every fixed Schwartz seminorm, uniformly in \(p_a\) in its compact set and in \(r,\omega\). Derivatives in \(s_j\) acting on the smooth hard factors or the local switching cutoff bring nonnegative powers of \(\epsilon\); the original Schwartz switching factors control the tails. Spinor numerators and the external wave functions preserve these bounds.

For the linear Dollard terms the same argument gives an eikonal denominator \(p_a\cdot(k-\epsilon s_j)\pm i0\), with smooth profile factor \(\widetilde\eta(k-\epsilon s_j)\). These factors also preserve the uniform Schwartz bounds.

## Uniform convolution estimate

Let \(p\) range over a compact subset \(K\subset H_m\), and let \(f=f_{\epsilon,p,r,\omega}\) be uniformly bounded in sufficiently many Schwartz seminorms on \(\mathbb R^4\). For sufficiently small positive \(r,\epsilon\),

\[
\begin{aligned}
\left|\int d^4s\,
\frac{f(s)}{2p\cdot(k-\epsilon s)+i0}\right|
&\leq\frac{C}{r+\epsilon},\\
\left|\int d^4s\,
\frac{f(s)}{2p\cdot(k-\epsilon s)+(k-\epsilon s)^2+i0}\right|
&\leq\frac{C}{r+\epsilon}.
\end{aligned}
\tag{6}
\]

The difference of the two convolutions is uniformly \(O(1)\). The result also holds with \(k-\epsilon s\) replaced by its negative and with either eikonal boundary prescription. This is a distributional convolution estimate; it does not take absolute values of a principal-value kernel before integration.

Here is a proof. Set \(\mathbf v=\mathbf p/p^0\) and introduce

\[
C_\pm(z,\mathbf s)
=\int_{\mathbb R}\frac{f(s^0,\mathbf s)}{z-s^0\pm i0}\,ds^0.
\]

The one-dimensional Cauchy transform satisfies, for \(j=0,1\),

\[
|\partial_z^j C_\pm(z,\mathbf s)|
\leq C_{j,N}(1+|\mathbf s|)^{-N}(1+|z|)^{-j-1}.
\tag{7}
\]

Near bounded \(z\), subtract the value of the numerator at the pole in the principal-value integral and use its first derivative. At large \(|z|\), split the integration into \(|s^0|<|z|/2\) and its Schwartz tail. Differentiating once, or integrating by parts before repeating the estimate, gives the extra inverse power in (7). The delta contribution is bounded by the same Schwartz estimates. Thus (7) follows from finitely many seminorms of \(f\), including when the family depends on \(\epsilon,p,r,\omega\).

Put

\[
\begin{gathered}
\mathbf w=\mathbf k-\epsilon\mathbf s,
\quad E=\sqrt{m^2+|\mathbf p+\mathbf w|^2},
\quad \lambda=r/\epsilon,\\
b=\frac{k^0-\mathbf v\cdot\mathbf k}{\epsilon}+\mathbf v\cdot\mathbf s,
\quad z_+=\frac{p^0+k^0-E}{\epsilon},
\quad z_-=\frac{p^0+k^0+E}{\epsilon}.
\end{gathered}
\]

Exact positive- and negative-energy partial fractions give, after the \(s^0\) integration,

\[
\frac{C_+(z_+,\mathbf s)-C_-(z_-,\mathbf s)}{2\epsilon E},
\qquad
\frac{C_+(b,\mathbf s)}{2\epsilon p^0}
\tag{8}
\]

for the exact and eikonal propagators respectively. Uniformly for compact \(p\),

\[
|z_+-b|\leq C\epsilon(\lambda+|\mathbf s|)^2,
\qquad
|E^{-1}-(p^0)^{-1}|\leq C\epsilon(\lambda+|\mathbf s|),
\qquad z_-\geq 2m/\epsilon.
\tag{9}
\]

The bounds on the energy and its Hessian used here hold globally because \(m>0\).

If \(\lambda\leq1\), equations (7)–(9) directly bound the difference in (8) by an integrable polynomial in \(|\mathbf s|\) times an arbitrarily high inverse power of \(1+|\mathbf s|\). The individual eikonal term is \(O(\epsilon^{-1})\).

If \(\lambda>1\), split \(|\mathbf s|\leq a\lambda\) from its complement, with \(a>0\) fixed sufficiently small. On the first region, \(b\), \(z_+\), and the segment between them have magnitude at least \(c\lambda\), provided \(r_0\) is small. This uses the uniform gap \(1-|\mathbf v|>0\). The \(C_+'\) bound supplies \(\lambda^{-2}\) for the pole shift, and the \(C_+\) bound supplies \(\lambda^{-1}\) for the residue change. Both differences in (8) are therefore integrably \(O(1)\). On the complementary region, the Schwartz factor in \(\mathbf s\) absorbs the powers of \(\lambda+|\mathbf s|\) in (9). The negative-energy term is bounded by \(z_-^{-1}/\epsilon=O(1)\). The eikonal term itself is \(O((\epsilon\lambda)^{-1})=O(r^{-1})\), with its complementary-region tail controlled in the same way. This proves (6) and the uniform difference estimate. The proof for an incoming leg is identical with \(b,z_+\) negative on the first region; (7) depends only on their magnitudes, and the negative-energy pole remains separated for small \(r_0\).

## Adiabatic limit in the restricted channel

For each fixed \(r>0\), all small-switching-momentum denominators are nonsingular, so the usual approximate-identity limit gives the translation-invariant tree or linear-dressing kernel. Every switching factor contributes

\[
\int\frac{d^4s}{(2\pi)^4}\,\widetilde g(s)=g(0)=1.
\]

The limit at fixed nonzero \(k\) is therefore independent of the switching function. The finite set of diagrams is dominated after massive testing by (6). Since

\[
\frac{r}{r+\epsilon}\leq1,
\qquad
\int_0^\epsilon\frac{r\,dr}{r+\epsilon}
=\epsilon(1-\log2),
\tag{10}
\]

dominated convergence applies to the photon radial integral, uniformly in its compact angular sphere. In particular, \(r\lesssim\epsilon\) has vanishing contribution. Applying this to every term in (3), and using localization for the removed switching tails, proves the asserted actual cutoff-removal result for the specified matrix elements.

It is not necessary to prove a uniform finite-cutoff cancellation between the tree and dressing terms to obtain this form limit: each real-soft contribution is separately locally integrable after wave-packet testing. This feature is specific to a real external soft photon. It does not control a logarithmically marginal virtual soft loop.

## Limiting soft cancellation with the conservation delta retained

Define

\[
J^\mu(p,k)=\frac{p_3^\mu}{p_3\cdot k}+\frac{p_4^\mu}{p_4\cdot k}
-\frac{p_1^\mu}{p_1\cdot k}-\frac{p_2^\mu}{p_2\cdot k}.
\tag{11}
\]

For an outgoing electron leg, the additional vertex and propagator have relative factor \((i\gamma^\mu)i(\slashed p+\slashed k+m)/(2p\cdot k+i0)\). The Dirac equation gives

\[
\overline u(p)\gamma^\mu(\slashed p+\slashed k+m)
=2p^\mu\overline u(p)+\overline u(p)\gamma^\mu\slashed k.
\]

The leading factor is therefore \(-p^\mu/(p\cdot k)\) times the hard coefficient. The incoming leg gives the opposite sign. Smooth changes in the hard propagator and the spinor numerator contribute only bounded remainders after division by \(p\cdot k\), because \(p\cdot k\geq cr\) on the compact massive support. Summing the external attachments gives

\[
\mathcal H^{\mu}_{3,\rm tree}(p,k)
=-(2\pi)^4J^\mu(p,k)\delta^{(4)}(P+k)H(p)
+\mathcal R^\mu(p,k),
\tag{12}
\]

where the remainder is bounded after massive testing as \(r\downarrow0\). The hard kernels in the individual diagrams are smooth deformations of \(H\); their differences from \(H\) are \(O(r)\). Equation (12) fixes a coefficient of the photon creation operator. Contracting with a photon test polarization through the Krein pairing gives the same relative cancellation.

The half-line Fourier transforms give an outgoing creation coefficient \(+\widetilde\eta(k)p^\mu/(p\cdot k)\) and an incoming coefficient \(-\widetilde\eta(k)p^\mu/(p\cdot k)\). Hence the linear dressings add

\[
(2\pi)^4\widetilde\eta(k)J^\mu(p,k)\delta^{(4)}(P)H(p).
\tag{13}
\]

To see precisely why (12)+(13) is bounded, write \(J^\mu(p,rn)=r^{-1}J^\mu(p,n)\). For a smooth compact massive test density \(\phi(p,r,\omega)\), set

\[
F^\mu(q,r,\omega)
=\int\prod_{a=1}^4d\mu_m(p_a)\,
\phi(p,r,\omega)J^\mu(p,n)H(p)
(2\pi)^4\delta^{(4)}(P-q).
\tag{14}
\]

The submersion argument makes \(F\) smooth in \(q,r,\omega\) with uniformly bounded derivatives on the compact support. The leading dressed sum paired with \(\phi\) is exactly

\[
\frac{\widetilde\eta(rn)F^\mu(0,r,\omega)
-F^\mu(-rn,r,\omega)}{r}.
\tag{15}
\]

Since \(\widetilde\eta(0)=1\), both differences in the numerator are \(O(r)\). Its finite limit is

\[
\left.\frac{d}{dr}\widetilde\eta(rn)\right|_{r=0}
F^\mu(0,0,\omega)
+\left.\frac{d}{dt}F^\mu(tn,0,\omega)\right|_{t=0},
\tag{16}
\]

plus the finite contribution from \(\mathcal R\), if that remainder is evaluated to its limit. The second term in (16) is the conservation-delta shift. Thus the dressed coefficient need not vanish in the zero-energy limit; the result is boundedness and local integrability, not a zero soft theorem.

## Longitudinal photon

The complete translation-invariant tree coefficient in this channel obeys

\[
k_\mu\mathcal H^\mu_{3,\rm tree}(p,k)=0.
\tag{17}
\]

This follows directly by contracting the emitted-photon vertex with \(\slashed k\). On each electron line, the difference of adjacent inverse Dirac propagators cancels the intervening propagator; the outgoing and incoming attachments then give opposite copies of the same hard current. The free Dirac equations remove the external inverse propagators. Both direct and exchange Born graphs have this cancellation. The identity is applied with the full conservation delta \(\delta(P+k)\) retained.

The dressing term is separately transverse because

\[
k_\mu J^\mu(p,k)=1+1-1-1=0.
\tag{18}
\]

Thus the limiting dressed radiative coefficient is transverse. Under the explicit BRST charge, \([Q_{\rm BRST},a_\mu^*(k)]=-k_\mu c_1^*(k)\), so this controls the one-longitudinal-photon or corresponding one-ghost test of the restricted radiative channel. It is not a proof of the order-three BRST identity for all particle contents or ghost sectors.

## Scope and next step

This derivation controls an actual order-three cutoff coefficient for a nonempty compact-support subclass of \(\mathcal D_2\), including the emitted photon's zero-energy boundary. The pole-inclusive convolution estimate and the opposite-side coarea choice are the parts needed beyond the translation-invariant tree soft theorem. The support restriction removes forward exchange and all virtual soft-loop regions, so this calculation does not decide the conjecture.

The next use of the estimate is inside a hard scattering graph with one virtual soft exchange, where the photon propagator and two massive denominators are simultaneously singular. The real-photon argument cannot be promoted by simply replacing \(d\mu_0\) by a four-dimensional loop integral: the virtual soft region is marginal, and the full microscopic–Dollard subtraction must be matched before integration.

Definitions and signs are those of the [revised proposition](../input/109-qed-modified-scattering-adiabatic-limit.md). The finite-cutoff operator setup and localization argument are in [Duch's pinned source](../input/arxiv-1906.00940v3/source/ir_problem.tex), Theorem 5.8, the distribution following it, and Lemma 6.2. The tree reduction, coarea argument, convolution estimate, and support-restricted conclusion above are derived here; they are not an all-order theorem quoted from that source.

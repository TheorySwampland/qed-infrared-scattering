# Two-soft forest on two separated rays

An exact two-attachment identity produces a concrete forest subtraction for a scalar two-ray exchange kernel. Its recoil remainder gains the smaller soft scale, which is enough to control both singly-soft corners and the joint corner. With compatible boundary-value prescriptions, the cumulative massive poles can be retained: a positive-cone condition replaces the stronger full-rank condition used in the one-soft note.

This result concerns the specified scalar denominator kernel with compact switching-momentum tests and a common smooth hard factor. It is not a computation of the complete order-$e^6$ QED coefficient. The calculation and its distributional extension await independent review.

## Switched attachment identity

On one oriented massive ray, let the two injected momenta be

\[
r_i=k_i+q_i,
\qquad a_i=2p\cdot r_i,
\qquad A_i=a_i+r_i^2,
\]

\[
z=2r_1\cdot r_2,
\qquad C=2p\cdot(r_1+r_2)+(r_1+r_2)^2=A_1+A_2+z.
\]

The sum over the two scalar attachment orders is exactly

\[
\mathcal O_p
=\frac1{A_1C}+\frac1{A_2C}
=\frac1{A_1A_2}-\frac{z}{A_1A_2C}.
\tag{1}
\]

The switching injections have not been set to zero. The identity holds before removing compatible regulators: replace $A_i$ and $a_i$ by $A_i+i\delta_i$ and $a_i+i\delta_i$, and replace $C$ by $C+i(\delta_1+\delta_2)$, with $\delta_i>0$. The relation used in (1) is then an exact relation of regularized denominators. It does not license arbitrary independent prescriptions on the cumulative denominator.

The leading singly-soft replacements and their overlap are

\[
P_1\mathcal O_p=\frac1{a_1A_2},
\qquad
P_2\mathcal O_p=\frac1{A_1a_2},
\qquad
P_{12}\mathcal O_p=\frac1{a_1a_2}.
\]

Their inclusion–exclusion remainder is the explicit kernel

\[
\mathcal O_p-P_1\mathcal O_p-P_2\mathcal O_p+P_{12}\mathcal O_p
=\frac{r_1^2r_2^2}{a_1A_1a_2A_2}
-\frac{2r_1\cdot r_2}{A_1A_2C}.
\tag{2}
\]

Thus replacing the ordered sum by the product of two independent exact one-attachment denominators would omit the mixed recoil term. That term is not an independent eikonal photon cumulant.

## Two-ray kernel

Let $p,p'\in H_m$ range over a compact set separated from $p=p'$. Orient both photon momenta from the first ray to the second, and retain independent injections at their four endpoints:

\[
r_i=k_i+\epsilon Q_i,
\qquad s_i=-k_i+\epsilon Q_i',
\qquad i=1,2.
\]

Define

\[
a_i=2p\cdot r_i,\quad A_i=a_i+r_i^2,
\qquad
b_i=2p'\cdot s_i,\quad B_i=b_i+s_i^2,
\]

\[
C=2p\cdot(r_1+r_2)+(r_1+r_2)^2,
\qquad
C'=2p'\cdot(s_1+s_2)+(s_1+s_2)^2,
\]

\[
z=2r_1\cdot r_2,\qquad z'=2s_1\cdot s_2,
\qquad
K_i=\frac1{A_iB_i},\quad E_i=\frac1{a_ib_i}.
\]

Each ray carries the compatible prescription from (1). Photon denominators have their Feynman prescriptions. Suppress those prescriptions in the algebra below.

The sum of the four attachment-order combinations is

\[
G_{12}=\mathcal O_p\mathcal O_{p'}
=K_1K_2\left(1-\frac zC\right)
\left(1-\frac{z'}{C'}\right).
\]

The actual leading singly-soft kernels of this summed scalar denominator expression are $E_1K_2$ and $K_1E_2$. Their common leading kernel is $E_1E_2$. Therefore

\[
\begin{aligned}
\mathcal R_{12}
&=G_{12}-E_1K_2-K_1E_2+E_1E_2\\
&=(K_1-E_1)(K_2-E_2)
+K_1K_2\left(-\frac zC-\frac{z'}{C'}
+\frac{zz'}{CC'}\right).
\end{aligned}
\tag{3}
\]

The two photon propagators multiply the whole right side. Formula (3) is a graph-kernel forest identity with all four switching injections retained. The first term is a product of the two one-soft denominator remainders. The remaining terms describe recoil along a line carrying both attachments.

## Ordered soft scale

Consider $|k_1|\asymp tr$, $|k_2|\asymp r$, with $0<t\leq1$ and $r$ small, and suppose initially that $\epsilon\leq tr$. Write

\[
k_1=trK_1,\qquad k_2=rK_2,
\qquad\epsilon=tr\,s,\quad 0\leq s\leq1,
\]

where both $K_i$ lie in fixed annuli. On the first ray,

\[
r_1=trW_1,\quad W_1=K_1+sQ_1,
\qquad
r_2=rW_2,\quad W_2=K_2+tsQ_2.
\]

The second ray has the analogous formulas with $K_i$ replaced by $-K_i$ and independent $Q_i'$. In particular,

\[
C=r\left[2p\cdot(tW_1+W_2)+r(tW_1+W_2)^2\right],
\qquad
z=tr^2\,2W_1\cdot W_2.
\tag{4}
\]

Thus each term with one cumulative recoil denominator has an explicit factor $tr$ after extracting the marginal scaling of the two photon exchanges. The product of the two one-soft remainders has a factor $tr^2$, and the term with two cumulative recoil denominators has a factor $t^2r^2$.

Away from the poles this is ordinary power counting. The following argument makes it a compact-test distribution estimate including the poles.

## Positive-cone condition

A product of boundary values with a common sign does not require linearly independent differentials. It is enough that no nonzero nonnegative combination of the differentials of the simultaneously singular defining functions vanishes. This condition gives a smooth parameter family when it holds uniformly on compact supports.

One way to see the condition is to use the positive-parameter integral representation of each $(f+i0)^{-1}$. After localizing to the factors near their poles, the product has phase $\sum_j\lambda_j f_j$ with $\lambda_j\geq0$. The stated condition bounds the coordinate gradient below by a positive constant times $\sum_j\lambda_j$ after normalizing the parameter simplex. Repeated integration by parts gives convergence of the oscillatory integral and finite test-function seminorm bounds, also after parameter derivatives or higher powers of the same denominators. Smooth factors away from their poles are harmless. A finite cover supplies uniformity. The sign-reversed version is identical after reversing the common cone.

For the present kernel, test the condition at zero recoil, $r=0$. When $t>0$ and $s>0$, the time component of each independent $Q$ block occurs with a positive coefficient in all massive denominators involving that block. Consequently an active massive factor cannot participate in a vanishing positive combination: its $Q$ components cannot be canceled by any photon differential. Once massive coefficients vanish, the two photon differentials have separate nonzero $K_i$ blocks and cannot cancel.

At $t=0$ and $s>0$, the first-ray and second-ray denominators for photon 1 still have their independent $Q_1,Q_1'$ blocks. Their coefficients must vanish in a positive cancellation. The cumulative denominators reduce to the photon-2 massive denominators, possibly with duplicate factors. Independence of $p,p'$ and the impossibility of a nonzero null vector being perpendicular to a timelike vector give the remaining condition. Duplicates with the same prescription add positive coefficients; they do not produce a cancellation.

It remains to treat $s=0$, where the injections disappear. At zero recoil the possible singular functions, up to positive rescalings, are

\[
K_1^2,\ K_2^2,\quad
p\cdot K_i,\ -p'\cdot K_i,\quad
p\cdot(tK_1+K_2),\ -p'\cdot(tK_1+K_2).
\tag{5}
\]

Allow zero coefficients for any absent or nonsingular factor. A positive cancellation would imply equations of the form

\[
\alpha_1K_1+(\lambda_1+t\lambda_c)p
-(\mu_1+t\mu_c)p'=0,
\]

\[
\alpha_2K_2+(\lambda_2+\lambda_c)p
-(\mu_2+\mu_c)p'=0,
\tag{6}
\]

with every coefficient nonnegative. A coefficient can be nonzero only if its corresponding function in (5) vanishes.

* If $\alpha_i>0$, then $K_i$ is null. Hence $\lambda_i=\mu_i=0$, because a nonzero null $K_i$ is not orthogonal to either timelike velocity.
* If exactly one photon coefficient is positive and $t>0$, the equation for the other photon and independence of $p,p'$ force $\lambda_c=\mu_c=0$. The remaining equation then forces the nonzero null vector to vanish, a contradiction.
* If both photon coefficients are positive and $t>0$, equations (6) make $K_1,K_2$ positive multiples of the same vector $\mu_cp'-\lambda_cp$. Thus $tK_1+K_2$ is a nonzero null vector. Any active cumulative massive factor would require it to be orthogonal to a timelike vector, again a contradiction. If neither cumulative factor is active, equations (6) already contradict $\alpha_i>0$.
* If both photon coefficients vanish, independence of $p,p'$ forces every massive coefficient to vanish.
* At $t=0$, the first equation is a separate one-photon equation and the cumulative denominators are duplicates in the second equation. The same single-photon argument gives only the zero combination.

This covers every subset of active denominators. In particular, the locus $tK_1+K_2=0$ causes no positive cancellation. If both photon poles are active, equations (6) would require their momenta to have the same orientation, whereas this locus requires opposite orientation.

The parameter and support sets are compact, including $t=0,s=0$, and the normalized nonnegative coefficient simplex is compact. The absence of a zero combination is therefore uniform. Small fixed positive recoil $r$ preserves the condition. Additional eikonal factors appearing in $K_i-E_i$ merely duplicate existing zero-recoil denominators with the same prescription. They obey the same condition.

The normalized distributions on the right side of (3) are consequently bounded in a finite compact-test seminorm, uniformly in $0\leq t,s\leq1$ and sufficiently small $r$.

## Distributional remainder estimate

For each photon exchange, the photon propagator contributes two inverse scale powers and the two massive denominators contribute two more. These cancel the four powers from its momentum measure. After this marginal scaling is removed, (3) and (4) give

\[
\text{one double-annulus contribution}=O(tr)
\tag{7}
\]

in a finite distribution seminorm, for compact switching tests and uniformly bounded smooth hard factors. The constant is uniform at the nested-scale boundaries. In logarithmic scale coordinates, $tr$ gains one power of each coordinate:

\[
\int_0^1\frac{dt}{t}\int_0^{r_0}\frac{dr}{r}\,tr<\infty.
\]

This is stronger than a gain only under simultaneous scaling. Summing double annuli for which either photon momentum is below $\delta$ gives a bound of order

\[
O\!\left(\delta\,[1+\log(r_0/\delta)]\right),
\tag{8}
\]

which tends to zero uniformly in the adiabatic parameter.

If $|k_1|\lesssim\epsilon\leq|k_2|$, use $k_1=\epsilon K_1$ with $K_1$ in a ball and $k_2=rK_2$. This is the same scaling with $s=1$ and $t=\epsilon/r$, except that the photon-1 distribution includes its origin. Retain the fixed distribution $(K_1^2+i0)^{-1}$ rather than pulling it back through $K_1^2$ at zero. The independent $Q_1,Q_1'$ blocks preclude cancellation between its wavefront covectors and a massive factor. At $t=0$, the remaining cumulative factors involve only photon 2. Thus the same compact distribution bound applies. Formula (7) becomes $O(\epsilon)$ per photon-2 shell, and their sum is $O(\epsilon[1+|\log\epsilon|])$.

When both photon momenta are $O(\epsilon)$, scale both by $\epsilon$. Keep the two fixed photon distributions as a tensor product and use the independent switching blocks for the massive factors. The same factorization in (3) gives an $O(\epsilon)$ contribution.

These bounds establish a switching-independent local limit for the specified two-ray forest kernel, tested against compact $F(Q_1,Q_2,Q_1',Q_2')$ and a common smooth hard factor. Away from the soft union the limit is independent of $Q$, so the limiting dependence on $F$ is only through $\int F$.

## What the Dollard expansion supplies

For a fixed configuration of ray momenta the charge densities in the asymptotic current act as commuting numbers. Let $L_a$ denote the linear photon exponent on each branch of the finite-cutoff modifier and eikonal evolution, and let $P_a$ denote its quadratic phase, with all factors $g(x)$ retained. The branch product is Gaussian:

\[
\prod_a\exp(eL_a+e^2P_a)
=\exp\left(e\sum_aL_a+e^2P\right),
\]

where $P$ contains the displayed phases and the pairwise commutators from the exact BCH formula. Its photon vacuum expectation is $\exp(e^2B)$ for a quadratic current functional $B$. This follows from the specified linear Weyl factors and quadratic Coulomb phases; it does not use translation invariance or remove the switching.

Give two photon contractions independent formal labels. Then $B=z_1B_1+z_2B_2$ and the coefficient of $z_1z_2$ is exactly $B_1B_2$. There is no additional connected two-photon cumulant. The normal ordering of massive densities in the Coulomb phase changes self-pair contributions; the present two-ray exchange block uses distinct rays.

Equivalently, after a one-edge eikonal contribution has been identified with a compensating modifier kernel $b_i$, expansion of the Gaussian compensator gives the exact labelled coefficient

\[
M_{12}-b_1M_2-b_2M_1+b_1b_2H.
\tag{9}
\]

The coefficient $+1$ of the overlap is fixed: the $1/2!$ in the quadratic exponential is canceled by the two label assignments. Thus the actual commuting-current modifier algebra supplies both singly-soft subtraction terms and their common overlap. Arbitrary finite switching factors are present inside each $b_i$.

Identifying $b_i$ with the complete leading soft kernel of a microscopic QED graph is still necessary. The exact Gaussian statement proves the combinatorics once that identification is made; it does not prove the identification. In particular, the linear modifier insertions can contract with microscopic vertices, so $b_i$ must include those mixed contractions as well as pure modifier contractions and the Coulomb phase. It cannot be read off from the Coulomb phase alone.

Formula (3) supplies the corresponding explicit forest remainder for the summed scalar two-ray denominator block. The factors from the fixed profile are smooth in the soft momenta; their matching to the common anchor of microscopic vertices is another part of the full graph identification.

## Momentum-shift obstruction

The common external momentum in (1) and (2) must be kept fixed when defining the leading ray factors. Recoil translations do not commute with those factors. Let $\tau_r f(p)=f(p+r)$ and let $M_f$ denote multiplication. With $a=2p\cdot r_1$, $b=2p\cdot r_2$, and $z=2r_1\cdot r_2$,

\[
[\tau_{r_1},M_{1/b}]
=-\frac{z}{b(b+z)}\tau_{r_1}.
\]

Hence the shifted attachment operators $E_i=M_{1/(2p\cdot r_i)}\tau_{r_i}$ obey

\[
[E_1,E_2]
=\frac{z(b-a)}{ab(a+z)(b+z)}\tau_{r_1+r_2}.
\tag{10}
\]

This commutator improves simultaneous scaling, but in the region $|r_1|\ll|r_2|$ it can still have a $1/|r_1|$ singularity. It therefore cannot be discarded solely on the basis of joint soft power counting. In (1), summing both microscopic attachment orders before performing the frozen-momentum subtraction incorporates the mixed recoil into the explicit $z/C$ term. A full QED argument must do the corresponding reorganization for Dirac numerators and for momentum shifts of the hard kernel.

## Remaining matching problem

The result establishes a genuine two-scale forest remainder for a particular two-ray scalar exchange block, including its cumulative poles and the switching boundary region. It does not cover self-energy rays with coincident velocities, additional singular hard factors, correlated endpoint injections, or the full set of QED numerator and counterterm terms. The Schwartz-tail extension also needs separate work: the compact proof uses a small recoil region in which all relevant massive sheets retain their orientation, whereas large switching injections can reach additional sheets.

The most useful next step is to derive the four terms in (3) directly from the complete mixed microscopic/modifier expansion for a fixed nonzero hard process, keeping the endpoint switching variables explicit. Equation (10) identifies one term that must be retained during that matching.

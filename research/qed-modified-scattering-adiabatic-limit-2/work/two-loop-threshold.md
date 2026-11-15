# Two-loop microscopic threshold coefficient

The ordinary translation-invariant two-loop electron self-energy has the Gaussian-comparator double-logarithmic coefficient in an infrared-finite field-renormalization scheme. The coefficient is extracted here from the exact result of [Hönemann, Tempest, and Weinzierl, arXiv 1811.09308v3](https://arxiv.org/html/1811.09308v3), equations (49), (116), and (121). This calculation supplies microscopic one-variable threshold data. It does **not** identify a two-loop self-energy with independently switched internal vertices, and does not by itself prove the required multivariable adiabatic limit.

The extraction is a research calculation awaiting independent review. Its symbolic arithmetic is reproduced by [check-two-loop-threshold.py](check-two-loop-threshold.py).

## Scheme and projection

Write \(\delta\) for the dimensional regulator in \(D=4-2\delta\), reserving \(\epsilon\) for the adiabatic parameter elsewhere in this unit. Let

\[
a=\frac{\alpha}{4\pi}=\frac{e^2}{16\pi^2},
\qquad x=\frac{p^2}{m^2},\qquad z=x-1,
\qquad L=\log(-z-i0).
\]

The source uses \(-i\Sigma=-ia^\ell(\Sigma_V\slashed p+\Sigma_Sm)\) at loop order \(\ell\). Its standard Dirac propagator agrees with the revised convention of this unit. The opposite sign of its interaction vertex is immaterial to these even-vertex self-energy diagrams.

Work in Feynman gauge, with renormalization scale \(\mu=m\). Choose the one-loop constants

\[
Z_m^{(1)}=-\frac3\delta-4+O(\delta),\qquad
Z_3^{(1)}=-\frac4{3\delta}+O(\delta),\qquad
Z_2^{(1)}=-\frac1\delta+f+O(\delta),
\tag{1}
\]

where \(f\) is an arbitrary finite field-renormalization parameter. The mass and photon choices implement physical mass and zero-momentum photon normalization. The field choice retains only its ultraviolet pole, with a finite adjustable part. It differs from the source's displayed on-shell \(Z_2^{(1)}=-3/\delta-4+\cdots\), which includes an infrared pole. The order-two overall mass and field counterterms are local and cannot change the logarithmic coefficients extracted below.

For \(p=(m+\omega)v\), \(v^2=1\), project onto the positive-energy spinor sector:

\[
\Sigma_+(\omega)=\frac14\operatorname{tr}[(1+\slashed v)\Sigma(p)],
\qquad
\frac{\Sigma_+^{(\ell)}(\omega)}m
=a^\ell[\sqrt{1+z}\,\Sigma_V^{(\ell)}+\Sigma_S^{(\ell)}].
\tag{2}
\]

The mass subtraction sets \(\Sigma_+(0)=0\). Finite analytic linear terms remain allowed and are not fixed in this note.

## Bare threshold data

Let \(q\) be the source's elliptic expansion coordinate at \(x=1\), and put \(L_q=\log q+3\log2\). The needed terms of its Hauptmodul are

\[
z=-8q+24q^2+O(q^3),\qquad
q=-\frac z8+\frac{3z^2}{64}+O(z^3),\qquad
L_q=L-\frac{3z}{8}+O(z^2).
\tag{3}
\]

The nonanalytic fragments needed from the bare two-loop finite coefficient are

\[
V_{\rm bare}=12\left(1+\frac{68}{3}q\right)L_q^2
-4(1+86q)L_q+\text{analytic}+O(q^2L_q^2),
\]

\[
S_{\rm bare}=-24\left(1+\frac{40}{3}q\right)L_q^2
+20\left(1+\frac{436}{15}q\right)L_q
+\text{analytic}+O(q^2L_q^2).
\tag{4}
\]

The shift of \(L_q\) in (3) is necessary: its multiplication by the constant \(L_q^2\) coefficient contributes to the desired \(zL\) term. Applying (2) gives the bare projected nonanalytic part

\[
\sqrt{1+z}\,V_{\rm bare}+S_{\rm bare}
=-12L^2+16L
+z\left(12L^2-\frac{68}{3}L\right)
+\text{analytic}+O(z^2L^2).
\tag{5}
\]

## Subgraph counterterm

The source's general counterterm formula (49) can be used without adopting its later on-shell substitution. Insert (1) instead. Only its one-loop master \(J_2\) carries a threshold logarithm:

\[
J_2=-2\delta L+2\delta^2H+O(\delta^3),
\qquad H=\operatorname{Li}_2(x)+L^2.
\]

The resulting finite nonlocal counterterm parts are

\[
V_{\rm CT}=\left(1-\frac{13}{x^2}\right)H
+\left[f\left(1-\frac1{x^2}\right)
+\frac{17}{x^2}-\frac{12}{x}-1\right]L,
\]

\[
S_{\rm CT}=\left(\frac{36}{x}-12\right)H
+\left[\frac{4f-164/3}{x}+\frac{104}{3}-4f\right]L.
\tag{6}
\]

Terms from \(J_1\) and the overall two-loop counterterms are analytic near \(x=1\) and have been omitted. The nonlocal \(1/\delta\) terms cancel between the bare result and these subgraph counterterms; retaining the on-shell infrared part of \(Z_2\) would not give this finite scheme.

Using

\[
\operatorname{Li}_2(1+z)=\zeta_2-zL+z+O(z^2L)
\]

in (6), the projected counterterm logarithms are

\[
\sqrt{1+z}\,V_{\rm CT}+S_{\rm CT}
=12L^2-16L
+z\left[-16L^2+\left(\frac{68}{3}-2f\right)L\right]
+\text{analytic}+O(z^2L^2).
\tag{7}
\]

Adding (5) and (7) cancels the constant threshold logarithms and leaves

\[
\boxed{
\frac{\Sigma_+^{(2)}(\omega)}m
=a^2z[-4L^2-2fL]
+\text{analytic}+O(z^2L^2).
}
\tag{8}
\]

The analytic constant is removed by the two-loop mass normalization. Its remaining analytic linear part is scheme dependent.

## Comparison with the ray recursion

Since \(z=2\omega/m+O(\omega^2/m^2)\), equation (8) gives

\[
\frac{\Sigma_+^{(2)}(\omega)}\omega
=-\left(\frac{e^2}{4\pi^2}\right)^2
\left[\frac12L^2+\frac f4L\right]
+\text{analytic constant}+O(\omega L^2).
\tag{9}
\]

The one-loop formula in the same scheme gives

\[
\frac{\Sigma_+^{(1)}(\omega)}\omega
=\frac{\alpha}{4\pi}[-4L-f]+O(\omega L)
=-\frac{e^2}{4\pi^2}\left[L+\frac f4\right]+O(\omega L).
\tag{10}
\]

Thus the proper two-loop double logarithm has coefficient \(-C^2/2\), where \(C=1/(4\pi^2)\). It is not obtained by simply squaring a proper one-loop self-energy with a positive factor \(1/2\). Dyson expansion combines it with the reducible product:

\[
\omega G_+(\omega)
=1+\frac{\Sigma_+^{(1)}}\omega
+\left(\frac{\Sigma_+^{(1)}}\omega\right)^2
+\frac{\Sigma_+^{(2)}}\omega+\cdots.
\]

At order \(e^4\), its nonanalytic part is

\[
\left(\frac{e^2}{4\pi^2}\right)^2
\left[\frac12L^2+\frac f4L\right],
\tag{11}
\]

up to an analytic constant. For the convenient finite choice \(f=0\), the proper single logarithm in the variable \(L=\log(1-p^2/m^2-i0)\) vanishes and the proper double logarithm is precisely negative one half of the square of the one-loop coefficient. Changing the reference energy inside the logarithm redistributes its single-log and analytic coefficients, so the log convention must be retained when comparing formulas.

Grozin's [HEET lecture, arXiv 1305.4245](https://arxiv.org/html/1305.4245), sections 1.4–1.5, provides the related effective-theory interpretation and a two-loop field-matching coefficient. It is not used as a proof of (8), and neither that matching formula nor the extraction here supplies the independently switched multivariable estimate.

## Switching limitation

The ordinary two-loop self-energy is a function of one external four-momentum because translation invariance identifies the momenta at its internal interaction vertices. In the adiabatically switched four-vertex block, the middle switching injections are independent. Setting them to zero before the limit changes the required distributional problem.

Equation (8) verifies the necessary diagonal threshold coefficient from an explicit microscopic two-loop calculation. A proof for the specified scattering series must still control the full multi-insertion symbol, its nested mass subtractions, and its matching with all actual Weyl terms as the injections scale together and in subregions. The present calculation is evidence for that matching and a fixed coefficient target, not its replacement.

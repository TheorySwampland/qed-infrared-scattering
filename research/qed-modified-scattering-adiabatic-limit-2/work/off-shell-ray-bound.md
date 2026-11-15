# Off-shell bound for a completed proper chord block

Date: 2026-11-15. Status: a denominator theorem and a conditional mass-forest consequence. For a proper photon-chord block with its completed ordinary mass forest, the restricted soft kernel obeys a uniform \(O(r\log^P r)\) bound at base momentum \(p+k\) as well as \(p-k\), where \(k\) is null, \(|k|=r\), and independent switching injections have size \(\epsilon\lesssim r\). This is not an extension of the primary Blanchard–Seneor theorem by citation; it follows from the proper-ray denominator geometry and the named mass-forest hypotheses below.

The result supplies a restricted above-shell replacement for the missing estimate in [the self-chain BRST note](brst-self-chain.md). It does not prove full microscopic/Weyl matching, ordinary mass-forest closure for every renormalized QED graph, or a bound for a general current inserted inside a block. The derivation awaits independent review.

## Graph and mass-forest input

Fix a compact set of \(p\in H_m\), a compact angular set, and

\[
k=r n(\omega),\qquad n(\omega)=(1,\omega),\qquad
P=p+\varsigma k,\quad\varsigma\in\{+1,-1\}.
\]

Choose the upper soft scale sufficiently small that both choices of \(P\) remain timelike with the same time orientation. Put

\[
\Delta=P^2-m^2=2\varsigma p\cdot k.
\]

On these compact sets,

\[
c r\leq|\Delta|\leq C r.
\tag{1}
\]

Consider a single proper oriented electron-line word with virtual photon chords. A photon momentum \(\ell_e\) enters positively at its first endpoint and negatively at its second. Its open set at an internal electron cut \(j\) is \(O_j\neq\varnothing\). The last empty-prefix serial propagator is amputated. Retain all independent relative switching variables \(A\), on a fixed compact normalized support. Its internal electron momenta have the form

\[
P+R_j,\qquad
R_j=\sum_{e\in O_j}\ell_e+\epsilon c_j(A),
\]

where each \(c_j\) is a fixed linear map. The denominators are

\[
D_j=\Delta+2P\cdot R_j+R_j^2+i0,
\qquad F_e=\ell_e^2+i0.
\tag{2}
\]

The ordinary mass-forest input is the completed-group statement in [self-mass-forest.md](self-mass-forest.md), restricted to the present microscopic proper chord class:

* Each contracted hard zero-photon two-fermion component includes its fixed full-matrix mass-value subtraction and the corresponding addback. It supplies one power of its softer residual variables.
* The exact quotient count and these mass gains give degree at least one on every nonempty proper soft face.
* Lower hard components and their finite parameter derivatives obey the corresponding compact normalized bounds. In particular, a completed un-subtracted proper shell has size at most its smallest photon scale times finite logarithms, and one residual derivative costs at most one inverse smallest scale.
* The full outer mass value at \(p\) is zero. Complementary hard momentum pieces are already controlled as smooth local/hard coefficients near that mass-shell point; their finite first derivatives are part of the regular-hard hypothesis.

These are hypotheses about a completed group including fixed counterterms, not graphwise zeros imposed on each scale cell. The exact quotient degree and the denominator lemmas do not by themselves prove this closure. The companion forest work is responsible for its microscopic realization. For the one-loop proper block there is no nontrivial lower mass forest, so the argument below is unconditional within the stated soft/hard localization. Known completed low-order groups can also be inserted directly.

## Denominator with a residual gap

First drop the quadratic recoil from (2). On photon annuli \(\ell_e=\rho_eL_e\), normalize each electron factor by

\[
d_j=\max\left(r,\{\rho_e:e\in O_j\}\right).
\tag{3}
\]

The word “open” is essential: a completed harder photon no longer contributes to \(R_j\). The normalized defining function is

\[
\widehat D_j^{\rm lin}
=\frac{\Delta}{d_j}
+2P\cdot\sum_{e\in O_j}\frac{\rho_e}{d_j}L_e
+\frac{2\epsilon}{d_j}P\cdot c_j(A).
\tag{4}
\]

At a nonzero photon momentum, the photon block of a putative positive conormal cancellation has the form

\[
\alpha_eL_e
+P\sum_{j:e\in O_j}
\beta_j\frac{\rho_e}{d_j}=0,
\qquad\alpha_e,\beta_j\geq0.
\tag{5}
\]

If the photon factor is singular, \(L_e\) is nonzero null; otherwise its conormal coefficient is zero. Since \(P\) is timelike, (5) forces the nonnegative sum and \(\alpha_e\) to vanish. Thus every massive coefficient whose prefix retains this nonzero photon at leading normalized order vanishes. This argument does not use the sign of \(\Delta\), or even the massive activity equation.

The new case is a prefix dominated by the residual scale \(r\), with every open photon tending to zero relative to \(r\). Its normalized value is

\[
\Delta/r+O(\epsilon/r).
\]

By (1), it is bounded away from zero when \(r\geq C_0\epsilon\), with \(C_0\) chosen from the compact injection support and the finite word. Such a factor is inactive, so its \(\beta_j\) is zero too.

This proves the no-pinch condition at all boundaries of the scale-ratio cube after \(r\) is included as a distinguished reference scale. A prefix either retains a leading nonzero photon, which is removed by (5), or is gapped by \(\Delta/r\). Closed harder chords can change the active maximum but do not alter this dichotomy.

## Photon origin and partial pushforward

Assign photons with \(|\ell_e|\lesssim r\) to fixed compact balls by \(\ell_e=rL_e\), retaining their Feynman propagators as fixed distributions. The product must remain controlled at their origins; treating \(d(\ell_e^2)\) as a nonzero conormal there would be incorrect.

At a point where some \(L_e\) vanish, allow the corresponding fixed photon distributions arbitrary cotangent directions in their own momentum blocks. Every nonzero photon still eliminates the massive coefficients on its open interval by (5). Any massive coefficient left over then has only zero open photons. Its defining value is \(\Delta/r+O(\epsilon/r)\), so it is inactive. All massive coefficients therefore vanish, leaving no other factor that could cancel a photon-origin covector.

The same argument applies with higher annular photon classes present. First remove the massive coefficients crossed by nonzero retained photons in each class. Any remaining residual-class prefix is gapped. The product criterion with the fixed photon tensor then controls every mixed origin stratum.

This is stronger than requiring a joint pushforward in photon and switching variables. For \(r\geq C_0\epsilon\), the photon-variable conormal condition alone holds uniformly with \(A\) and \(k\) as parameters. Hence the photon partial pushforward is a smooth family in compact normalized \(A\), with finite derivative bounds. It is legitimate to hold the external null momentum fixed while testing the relative injections. No substitution of a narrow \(\epsilon\)-test into an unproved above-shell Blanchard–Seneor estimate is involved.

Compactness of normalized momenta, the closed ratio cube, and the compact timelike base set makes the separation uniform. In each normalized electron denominator the exact recoil term is

\[
d_j W_j^2,\qquad W_j=R_j/d_j,
\]

which is a uniformly small smooth perturbation when the largest soft scale is sufficiently small. The separation and the finite parameter-derivative estimates therefore persist for the exact denominators (2), with their actual Feynman prescriptions. The above-shell absorptive part is retained; no absolute-value propagator replacement is made.

## Outer photon region

Use the full outer mass condition to write the proper completed kernel as its value difference from the on-shell zero-injection point. This includes the smooth hard term and the full mass addback. Use the same residual-independent photon partition for both values, and keep its scale weights fixed during each Taylor interpolation. Split that decomposition at a fixed constant multiple of \(r\); comparable-scale cells are assigned to the inner part.

First take cells in which every photon scale is at least a fixed multiple of \(r\). Let \(\rho_*\) be the smallest photon scale in such a cell. Before the outer value subtraction, the completed ordinary mass forest gives

\[
\|H_{\boldsymbol\rho}(u)\|
\leq C\rho_*\,\mathcal L_{\boldsymbol\rho}^{M},
\qquad
\|\partial_uH_{\boldsymbol\rho}(u)\|
\leq C\mathcal L_{\boldsymbol\rho}^{M},
\tag{6}
\]

where \(u\) collects the residual external shift and all actual relative injections, and \(\mathcal L_{\boldsymbol\rho}\) denotes a finite logarithmic weight in the scales and their ratios. The parameter range \(|u|\lesssim r\leq c\rho_*\) is covered by the annular denominator theorem, including the straight-line interpolation to \(u=0\).

Taylor's integral identity gives

\[
\|H_{\boldsymbol\rho}(u)-H_{\boldsymbol\rho}(0)\|
\leq C r\,\mathcal L_{\boldsymbol\rho}^{M}.
\tag{7}
\]

The normalized switching variables enter \(u\) only through \(\epsilon A\), so \(|u|\lesssim r\) holds on their compact support. There are \(O((1+|\log r|)^N)\) outer scale cells for a fixed \(N\)-photon word. Summing (7) produces

\[
O\bigl(r(1+|\log r|)^P\bigr)
\tag{8}
\]

for some finite graph-dependent \(P\).

The subtraction is a decomposition of the fixed mass-normalized kernel. It is not a separate renormalization at each \(r\), at each switching function, or at each cell.

## Inner and mixed photon region

In every remaining scale sector, at least one photon lies below the reference scale \(r\). Combine all such photons into fixed \(r\)-scale balls. The preceding photon-origin argument supplies the uniformly bounded normalized product for the off-shell kernel on these balls.

Contract the harder components before counting the residual quotient. If \(m\) photons remain in the \(r\)-scale quotient and \(v_h\) harder components have \(h\) residual photon ports, its electron count is

\[
n_{\rm el}=2m-1+\sum_h(1-h)v_h.
\]

The bare scale degree is

\[
1-v_0+\sum_{h\geq2}(h-1)v_h.
\]

Each completed \(h=0\) hard component supplies one residual factor of size \(r\), including its retained mass addback. Therefore the quotient has degree at least one, exactly as in the ordinary mass-forest count. Since the lower photon balls are tested as fixed distributions, there is no further small-ratio loss hidden at their origins. In particular, the proof of the normalized product included the boundary \(\epsilon/r=0\); merely counting finer bins down to \(\epsilon\) would instead leave an unjustified \(\log(r/\epsilon)\). Every fixed assignment of harder scales is bounded by

\[
C r\,\mathcal L^M.
\tag{9}
\]

Summing its finitely many harder scale labels again gives (8). The on-shell zero-injection contribution subtracted from this same region must also be retained. Its completed mass-forest bound is summable at the lower photon scales:

\[
\sum_{\rho_*\lesssim r}
\rho_*\,(1+|\log\rho_*|+\text{higher-scale logarithms})^M
\leq C r(1+|\log r|)^{P'}.
\tag{10}
\]

Equation (10) is also the overlap bound for replacing a scale-restricted mass addback by the full fixed mass constant. Deleting that overlap would change the kernel and would not prove the estimate for the chosen scheme.

## Uniform result

Combining the outer difference, the inner quotient, its on-shell addback, and the smooth hard term gives

\[
\boxed{
U_{p+\varsigma k,0}(\epsilon A)
=O\!\left(r(1+|\log r|)^P\right),
\qquad
\varsigma=\pm1,
\quad C_0\epsilon\leq r\leq r_0.
}
\tag{11}
\]

The statement is uniform as a finite-seminorm estimate on compact \(A\) tests. In the proper chord class the photon partial pushforward described above additionally gives smooth compact-\(A\) parameter bounds. It retains the full spinor matrix and all relative switching injections.

Any fixed finite number of normalized \(A\) derivatives preserves the power in (11). In the inner region each derivative contributes \(\epsilon/r\); in an outer cell a derivative of order \(j\geq1\) is bounded by

\[
\epsilon^j\rho_*^{1-j}\mathcal L^M\leq C r\mathcal L^M,
\]

since \(\epsilon\lesssim r\leq\rho_*\). Tangential derivatives of the on-shell \(p\) and angular derivatives of \(k/r\) likewise preserve the power: they keep the normalized \(\Delta/r\) and the defining functions in a bounded smooth parameter family. Actual unscaled radial differentiation can lose an inverse \(r\), as expected for threshold logarithms; no stronger derivative assertion is needed here.

Equation (11) is a conditional theorem for a completed ordinary mass forest. Its denominator and fixed-gap partial-pushforward parts are independent of the unresolved full matching induction. For a one-loop proper block, the outer mass subtraction and the inner degree-one bound establish (11) directly. At higher orders one must identify the completed counterterm group satisfying the stated ordinary forest hypotheses before invoking it.

## Consequence for the above-shell self chain

Suppose the blocks after an elementary ghost insertion in [brst-self-chain.md](brst-self-chain.md) belong to this completed proper chord class. Keep their independent relative and total injections. For \(r\geq C_0\epsilon\), a serial propagator with base \(P=p+k\) has the gap

\[
|(P+\epsilon C)^2-m^2|\geq cr
\]

on compact total-injection support, and hence costs \(r^{-1}\). Each proper block together with that propagator now costs only a finite power of \(1+|\log r|\), by (11). The same statement holds for the subthreshold sign.

The one-fixed-null-half-edge lemma from the self-chain note permits the subsequent distinct-ray soft graph to be tested with \(k\) held as a parameter, including arbitrary relative virtual/ghost scale order. Applying the proper blocks after that testing does not require a singular restriction or an unproved normal derivative of a general numerical kernel.

If \(\kappa_-\) denotes the total Blanchard–Seneor loss of preceding externalmost blocks, a ghost cell is consequently bounded by

\[
C\epsilon^{-\kappa_-}r(1+|\log r|)^M.
\]

Its ghost-scale sum is finite, while the subsequent paired soft photons supply at most their previously counted logarithms. Thus the outer-ghost BRST contribution is

\[
O\!\left(\epsilon^{1-\kappa_-}(1+|\log\epsilon|)^N\right)\longrightarrow0
\qquad(\kappa_-<1).
\tag{12}
\]

The inner region \(r=O(\epsilon)\) is already covered by the independently switched initial-zone estimate. This removes the above-shell sign restriction for these completed proper chord blocks. It does not do so for arbitrary closed-fermion-loop insertions, unresolved hard subgraphs, or an elementary current hidden inside a mixed-scale numerical block.

## Remaining limitation

The missing input has been separated more sharply. A positive residual gap is not a new proper-ray denominator obstruction: both signs in (1) give the same photon-only partial-pushforward theorem. The remaining condition is ordinary mass-forest closure with its addbacks and controlled hard coefficients. Full microscopic-minus-ray defect matching requires additional degree-one self and degree-zero current jet bookkeeping, which this estimate does not use or establish.

Even with (11), a marked current inside a general block at \(|k|\gg\epsilon\) retains several different relative momenta and cannot be reduced to a single base shift \(p\mapsto p+k\) without an additional factorization or current-kernel argument. That problem, arbitrary singular hard embeddings, and the complete scattering limit remain open.

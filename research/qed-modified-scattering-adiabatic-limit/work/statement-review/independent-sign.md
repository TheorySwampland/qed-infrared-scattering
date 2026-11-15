# Independent sign checkpoint

Written after reading the source TeX and Atlas statement, before opening `output/result.md` or `work/obstruction.md`.

Let `D_s(eta,g) = S_s^as(eta,g)` and

\[
N_s(\eta,g)=\int :d\rho(p_1)d\rho(p_2):\,\frac{p_1\cdot p_2}{m^2}\Phi_s(\eta,\eta,g,p_1,p_2).
\]

Source (5.57), TeX 1422–1430, is `D_s = W_s exp(+i e^2 N_s/2)` in QED; the scalar replacement of the metric gives a minus. Thus `D_out(eta') D_out(eta)^-1` has Coulomb factor `exp(+i e^2 Delta N_out/2)`, whereas `D_in(eta')^-1 D_in(eta)` has `exp(-i e^2 Delta N_in/2)`. The density-integrated cross terms cancel by symmetry, giving `Delta N_s = integral :rho rho: (p1.p2/m^2) Phi_s(eta'-eta,eta'+eta)`. These are the opposite Coulomb signs to (5.74), TeX 1575.

The cutoff product (5.66) forces the exact decomposition `S_eta' = L S_eta R`, with

\[
L=R_{\eta'}D_{\rm out,\eta'}D_{\rm out,\eta}^{-1}R_\eta^{-1},\qquad
R=R_\eta D_{\rm in,\eta}^{-1}D_{\rm in,\eta'}R_{\eta'}^{-1}.
\]

Hence the intended incoming intertwiner at arguments `(eta',eta)` has sector arrangement `R_eta' D_in,eta'^-1 D_in,eta R_eta^-1`. The second line of printed (5.78), TeX 1620, instead has inverse sector factors in the wrong places. At first order this would give the Weyl density `rho + hat varrho`, rather than the `rho - hat varrho` in (5.75).

The proof of Theorem 5.10 is in the scalar model. Its displayed third exponential, TeX 1682–1684, is `+i Phi(eta-eta',eta+eta')/2 = -i Phi(eta'-eta,eta'+eta)/2`, consistent with the scalar specialization of (5.57), but opposite to the scalar specialization of printed (5.74). Its next sentence, TeX 1686, incorrectly equates the limits.

The propagator is `D_0^D(x)=delta(x^2)/(4 pi)` (TeX 3794–3800), positive and homogeneous of degree -2. For `eta_a(x)=a^-4 eta(x/a)`, `j_s(eta_a;x)=a^-3 j_s(eta;x/a)`, so

\[
\Phi_s(\eta_a,\eta_a,g_\epsilon)=\Phi_s(\eta,\eta,g_{a\epsilon}).
\]

Theorem 5.3 gives a positive coefficient of `log(1/epsilon)`, and therefore a profile change `-c(p1,p2) log a`, where

\[
c=\frac{1}{4\pi\sqrt{(v_1\cdot v_2)^2-1}},\qquad p_i=mv_i.
\]

The printed momentum formula at TeX 1259 appears to have `m^2` where dimensional consistency and its velocity proof, TeX 1363, require `m^4`. This does not affect the sign test; it can be done at `m=1`.

For a neutral electron–positron packet with disjoint massive momentum supports, `hat varrho=0` when `varrho_0=0`, since `Q=0`. The charge measure is electron minus positron (TeX 625–628); the normal-ordered pair sum consists of two ordered unlike-charge terms, each negative, with no self-pair. If `kappa=(p1.p2/m^2)c>0`, then each integrated phase difference is `+2 kappa log a` on this packet. The actual scattering coefficient changes by `+2i kappa log a`; printed (5.74) in (5.94) predicts `-2i kappa log a`.

The common Weyl factor in (5.75) has inverse obtained by reversing its profile arguments. Its outgoing/incoming products cancel at order two, including the quadratic displacement terms and the BCH cocycle. Terms involving the first-order scattering coefficient vanish using Theorem 6.1(A), TeX 1940–1943. The scheme-dependent second-order Bogoliubov coefficient cancels at finite cutoff between the two profiles. This argument needs only the same scheme at both profiles, not a preferred normalization.

Pullback of an operator product `A S B` on forms means `S(A^* Psi, B Psi')`; the adjoint on the first vector and conjugate-linearity of that slot restore the original left phase. It cannot reverse the Coulomb signs. The Atlas's displayed argument order agrees with source (5.94), TeX 1801.

Theorem 5.10 asserts its ratio limits both as operators and as all-order formal series (TeX 1623). Theorem 6.1 itself states first-order vanishing and second-order convergence/BRST controls; Comment (1) after Conjecture 5.12, TeX 1814, additionally says the scattering assertions of the conjecture hold at orders one and two. Thus the discrepancy is not hidden beyond the source's claimed low-order regime.

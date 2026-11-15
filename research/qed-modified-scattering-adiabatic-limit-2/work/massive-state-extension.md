# Extending compact massive packets by polynomial bounds

A compact-packet adiabatic theorem extends to the massive Schwartz part of \(\mathcal D_2\) if its constants and its allowed switching radius lose only powers of energy and inverse same-side separation. A coarse finite-cutoff bound supplies the complementary switching range. Infinite-order flatness at massive coincidence then makes the packet decomposition summable.

This is a transfer lemma, awaiting independent review. It does not assert those polynomial constants for every QED graph. It identifies exactly what the compact graph estimates must provide and uses no uniform-width assumption on the zero neighborhood in the definition of \(\mathcal D_2\).

## State class

Fix finite massive particle contents in the bra and ket, with their spin and charge labels. Initially there are no photons; fixed compact photon data can be included as parameters if the same estimates are available. In massive spatial momenta let

\[
E(P)=\left(1+\sum_a|\mathbf p_a|^2\right)^{1/2},
\qquad
d(P)=\min\left(1,\min_{a<b}|\mathbf p_a-\mathbf p_b|\right).
\tag{1}
\]

For zero or one massive particle put \(d=1\). The ket and bra each use their own coincidence set. Incoming–outgoing equal momenta are not excluded by (1).

The tested functions are Schwartz in the massive spatial variables and vanish on an open neighborhood of their coincidence set. In particular every derivative vanishes on that set. The [flatness argument](domain-tail.md) gives, for any prescribed \(M,L,N\),

\[
|\partial^\alpha f(P)|
\leq C_{M,L,N}\,d(P)^N E(P)^{-L},
\qquad |\alpha|\leq M.
\tag{2}
\]

The constant is bounded by a finite Schwartz seminorm of \(f\). To obtain (2) near a closest pair diagonal, use Taylor's formula in the pair's normal difference variable. Its segment has length comparable to \(d(P)\), and for \(d(P)\leq1\) it changes the energy weight by at most a fixed factor. There are finitely many pairs. No uniform radius of the original open zero neighborhood is needed.

## Coarse finite-cutoff bound

Let \(B_\epsilon(f,g)\) be a fixed-order cutoff form with the switching family fixed. Assume that its finite-cutoff coefficient and adjoint act on \(\mathcal D_1\), with the joint switching distribution property of source Theorem 5.8(C). Then a coarse bound on pure massive Schwartz packets has the form

\[
|B_\epsilon(f,g)|
\leq C\epsilon^{-K}P_k(f)P_k(g),
\qquad 0<\epsilon\leq1,
\tag{3}
\]

for finite \(K,k\). The same conclusion applies to a selected group if that group and its adjoint have the corresponding finite-cutoff domain and distribution properties. These properties must be identified for a selected expression; they are not inferred from an isolated rescaled denominator bound.

Here is a justification of (3) that does not assume a uniform adiabatic estimate. For a fixed joint switching test \(h\) and coefficient \(A_n(h)\), the map from a pure massive Schwartz packet to \(\mathcal H\) has closed graph. If packets converge in Schwartz space and their images converge in Hilbert norm, pairing with \(\Xi\in\mathcal D_1\) identifies the image limit using \(A_n(h)^*\Xi\). Density and the bounded fundamental symmetry give equality. The closed-graph theorem therefore gives continuity in the massive packet.

For fixed packet, the analogous closed-graph argument in \(h\) gives continuity from its Schwartz test space to \(\mathcal H\), as in [forward-cut-tail.md](forward-cut-tail.md). The separately continuous bilinear map in the two Fréchet variables is jointly continuous. Hence

\[
\|A_n(h)f\|\leq C P_j(h)P_k(f).
\tag{4}
\]

Dilating \(h\) to the switching family costs only a finite inverse power of \(\epsilon\) in \(P_j\). Pairing with the bra proves (3). Finite products defining cut forms have the same conclusion by applying (4) to each factor. The particular exponent \(K\) is unimportant; it is a finite-cutoff continuity exponent, not the desired infrared power.

For the complete cutoff series the adjoint domain assertion follows from finite-cutoff unitarity and its polarized coefficient identities. A graph subgroup may instead require its own adjoint Wick-product construction. The transfer below can also simply take (3) as a stated hypothesis.

## Polynomial compact estimate

Suppose compact-packet convergence has been proved, with the following quantitative support dependence. For packets supported where \(E\leq R\) and \(d\geq\delta\), on both sides, assume

\[
|B_\epsilon(f,g)|
\leq C R^a\delta^{-b}P_m(f)P_m(g)
\tag{5}
\]

whenever

\[
0<\epsilon\leq\epsilon_0(R,\delta),
\qquad
\epsilon_0(R,\delta)\geq c R^{-u}\delta^v,
\tag{6}
\]

where all exponents are fixed for the chosen perturbative order and graph class. One may reduce the allowed radius to \(cR^{-u}\delta^v\leq1\). The seminorm order \(m\) must be independent of \(R,\delta\); a growing derivative order is not a polynomial constant and would not meet this hypothesis.

For the remaining switching range, (3) gives

\[
\epsilon^{-K}\leq c^{-K}R^{uK}\delta^{-vK}
\quad\text{if }\epsilon\geq cR^{-u}\delta^v.
\]

Combining the two ranges yields a uniform estimate for all \(0<\epsilon\leq1\):

\[
\boxed{
|B_\epsilon(f,g)|
\leq C'R^A\delta^{-B}P_M(f)P_M(g),
}
\tag{7}
\]

with finite fixed \(A,B,M\). This step prevents a gap in which the packet energy or inverse separation grows too quickly for the compact proof's switching radius. No small-cutoff theorem is used outside its stated range.

## Dyadic packet decomposition

Choose a smooth partition in massive energy and distance from coincidence. Denote its pieces by

\[
f_{j,l}=\chi_j(E)\theta_l(d)f,
\qquad j,l\in\mathbb N_0,
\tag{8}
\]

with energy \(E\asymp2^j\), separation \(d\asymp2^{-l}\) for \(l>0\), and a final region \(d\gtrsim1\) at \(l=0\). A smooth surrogate for the minimum in (1), comparable to it and with polynomial derivative bounds, can be used when several pair diagonals are present. For example, outside their union, \((1+\sum_{a<b}|\mathbf p_a-\mathbf p_b|^{-2})^{-1/2}\) has the required behavior; each separated annular cutoff extends smoothly by zero across the diagonals.

Every piece has compact support separated from coincidence. Derivatives of the separation cutoff cost finite powers of \(2^l\). Equation (2) absorbs these losses. Thus, for arbitrary desired \(L,N\),

\[
P_M(f_{j,l})
\leq C_{M,L,N}(f)\,2^{-jL}2^{-lN},
\tag{9}
\]

with \(C_{M,L,N}(f)\) a finite Schwartz seminorm. The same holds for the bra. The sum in (8) converges in every Schwartz seminorm, not only in the Hilbert norm.

For a pair \(f_{j,l},g_{j',l'}\), use \(R\leq C2^{\max(j,j')}\) and \(\delta\geq c2^{-\max(l,l')}\) in (7). The rougher bound

\[
R^A\delta^{-B}
\leq C2^{A(j+j')}2^{B(l+l')}
\]

is enough. Choose \(L>A+1\) and \(N>B+1\) in (9). The resulting fourfold series of form bounds is absolutely summable, uniformly in \(\epsilon\). For every fixed tuple, the already proved compact-packet limit applies. Dominated summation gives

\[
\boxed{
\lim_{\epsilon\downarrow0}B_\epsilon(f,g)
=\sum_{j,l,j',l'}
\lim_{\epsilon\downarrow0}
B_\epsilon(f_{j,l},g_{j',l'}).
}
\tag{10}
\]

At fixed positive \(\epsilon\), equality with the original form follows from the Schwartz convergence of the packet sums and (3). Switching independence passes term by term to (10). The bound also gives continuity of the resulting form in a finite Schwartz seminorm restricted to flat packets. This is a conclusion of the estimate, not an added topology in the authoritative proposition.

## Rate if available

Suppose the local difference from the compact limit satisfies (5) with an extra factor \(\epsilon^\alpha(1+|\log\epsilon|)^N\), \(\alpha>0\). In the complementary range \(\epsilon\geq cR^{-u}\delta^v\),

\[
\epsilon^{-K}
\leq\epsilon^\alpha c^{-(K+\alpha)}
R^{u(K+\alpha)}\delta^{-v(K+\alpha)}.
\]

The compact limiting form has a polynomial bound by (7); multiplying it by \(\epsilon^\alpha\epsilon_0^{-\alpha}\geq1\) gives the same type of complementary estimate. Enlarging the polynomial exponents in (7), the dyadic sum therefore preserves the positive rate and its logarithmic factor. Arbitrarily high Schwartz decay and flatness absorb those fixed larger powers.

## What still has to be proved for QED

The lemma does not turn qualitative compact convergence into (5)–(6). The required polynomial control must include all pieces of the completed graph group: denominator margins, coordinate Jacobians, hard-loop complements, profile derivatives, sector measures, and the radius on which its soft expansion is valid. The existing [domain denominator estimate](domain-tail.md) supplies an important subset of those bounds, not the whole statement.

Nor does this argument cover arbitrary joint photon tails automatically. Photonic boundary-tangent seminorms and mixed massive/photon tails must be included in the local and coarse estimates if they occur. The present application is to the massive Schwartz part of the stated domain, especially two-electron channels. Other particle contents, self/interparticle combinations, and singular hard kernels still require their own completed estimates before (10) can be used.

# Relation to prior work · 先行工作

The comparison concerns a particular limit of dressed matrix elements in four-dimensional spinor QED. A matching result would have to implement the specified intertwiner on the uniform domain, evaluate the prescribed finite-cutoff coefficients, remove the switch in one scheme, establish profile covariance and descend to the free BRST quotient. The paper gives an argument for this conjunction under ordinary graded Wick extraction. Its correctness is open to review.

比对单位是四维旋量 QED 中一组具体的修饰散射形式。需要在统一域上实现指定的交织算符，依规定次序计算有限截断系数，用同一方案撤去开关，证明轮廓协变并下降到自由 BRST 商空间。正文在通常的分次 Wick 抽取约定下给出这一合取的候选证明，结论有待审阅。

## Formulation · 题面

* The [specified proposition](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/109-qed-modified-scattering-adiabatic-limit.md#conjecture) is the merged uniform-domain revision of 16 November 2026. The commit is `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`, the file blob is `4403ec057d08e9539d6cb393a0275d51926ca02d` and the raw file SHA-256 is `e34be917954cc1c87594efa95662fa9073d8578e1c9eec97f189e5841ab0356c`. The [maintainer’s reply](https://github.com/chimingchang/theoretical-physics-research-atlas/pull/3#issuecomment-6952373168) identifies the merged repair.
* [相位审查](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/109-qed-modified-scattering-adiabatic-limit-review-2026-11-15.md)区分了截断时两侧同号的 Coulomb 指数、变换轮廓时出正入负的相对指数以及正号的 Weyl 标量指数。[自由场约定](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/109-qed-free-field-conventions-review-2026-11-16.md)另行明确了 Dirac 模、自旋和鬼场的配对。
* The [intermediate version](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/problems/109-qed-modified-scattering-adiabatic-limit.md) permitted a zero neighborhood to shrink with photon energy. The [domain audit](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/109-qed-uniform-domain-audit-2026-11-16.md) explains why this fails under annihilation. Section 3 treats all derivatives, weights, products and phases in the repaired setting.
* [Duch 的原猜想](https://arxiv.org/abs/1906.00940v3)还涉及相互作用场。旧版的相位冲突及中间版的一阶域反例都不能否定现行合取。分次符号以分离点的自由场乘积为准。文献 [1801.10147v2](https://arxiv.org/abs/1801.10147v2) 式 (2.3) 后对偶参数的说法若读成逐槽左微商后完全不带抽取符号，会导致第 6 节展示的矛盾。论文不声称两种约定等价。

## Literature · 文献边界

| Material | Scope compared with the paper |
| --- | --- |
| [Dollard](https://doi.org/10.1063/1.1704171), [Kulish and Faddeev](https://doi.org/10.1007/BF01066485), [Epstein and Glaser](https://www.numdam.org/item/AIHPA_1973__19_3_211_0/) | Long-range asymptotic dynamics, photon dressing and causal perturbation theory are prior constructions. |
| [Dütsch and Fredenhagen](https://arxiv.org/abs/hep-th/9807078v2), [Brunetti and Fredenhagen](https://arxiv.org/abs/math-ph/9903028v1), [Duch](https://arxiv.org/abs/1801.10147v2) | The paper uses the local Ward method, scaling-degree extension, Wick multiplication and causal splitting. A weak adiabatic limit for vacuum correlations alone would leave the mass-shell estimate (L3) to prove. |
| [Duch, Conjecture 5.12 and Theorem 6.1](https://arxiv.org/abs/1906.00940v3), [Duch and Dybalski, Sections 4.3 and 5](https://arxiv.org/abs/2307.06114v1) | The low-order comparison and proposed scattering prescription are attributed to these sources. The current domain and signs are separately specified. |
| [Wawrzycki, generalized scattering](https://arxiv.org/abs/1810.09802v4) and [interacting fields](https://arxiv.org/abs/2203.05854v2) | White-noise analysis and Hida operators. A comparison of these spaces and scattering prescriptions with (I2)–(I4) would require an additional theorem. |
| [Prabhu, Satishchandran and Wald](https://arxiv.org/abs/2203.14334v3), [Prabhu and Satishchandran](https://arxiv.org/abs/2402.18637v3) | Memory, asymptotic algebras and amplitudes. We have not identified their amplitudes with the coefficients of (I3). In particular, an obstruction involving massless charged matter does not settle the massive spinor question. |
| [Christodoulou and Toumbas](https://arxiv.org/abs/2511.16419v3), [Frolov and Schwarz](https://arxiv.org/abs/2608.00204v3), [Ammon, Brandts, Capone and Hollweck](https://arxiv.org/abs/2608.18205v1), [Prabhu and Upadhyay](https://arxiv.org/abs/2611.29691v1) | Subleading soft emission, inclusive observables, a coherent-state generating functional and a nonrelativistic Coulomb problem respectively. Their statements do not provide the specified simultaneous normalization and cutoff theorem. |

低阶散射、真空弱绝热极限、相互作用场、记忆效应与代数散射、软辐射、相干态边界条件、包容截面和非相对论势散射分别有独立的研究内容。上述比较针对各文献的命题对象，不对其中每个证明作正确性判定。

## Public catalogue · 公开目录

The following versions were inspected on 12 December 2026 UTC. Searches covered the names of the construction and its authors, modified scattering, adiabatic limits, infrared-finite QED, charged states, Ward and BRST identities, and combinations of these terms. Catalogue searches and title or abstract comparisons are bounded checks.

* [OpenAI's mathematics manuscripts](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) and [Ten Proofs](https://github.com/openai/ten-proofs/blob/94bc0feb6a9ff12c7d31d6de640a725c9d43d2b6/README.md). The modified-scattering match in the manuscript collection concerns the classical relativistic Vlasov–Maxwell system. The [single-minus amplitude result](https://openai.com/index/new-result-theoretical-physics/) concerns gluons.
* [Anthropic research](https://www.anthropic.com/research) and [formal mathematics](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md). No entry located there supplied the QED kernels and four joint conclusions.
* Google DeepMind's [Formal Papers and PaperLib](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md), [AlphaProof Nexus](https://github.com/google-deepmind/alphaproof-nexus-results/blob/0647711a71183c1ea492ad60860776617ce1ea88/README.md), [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec) and [Superhuman Reasoning](https://github.com/google-deepmind/superhuman/blob/cec5818b73529a492d37c2cdc09e45d21dd368a0/README.md). The [Dollard match in PaperLib](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/IntegralEquation/ProductIntegral/Basic.lean) concerns product integrals.
* The Hexagon manuscripts on the [Coulomb phase](https://hexagonmath.org/2611.00369v2) and [Higgs phase](https://hexagonmath.org/2611.00321v2) study Osterwalder–Schrader axioms for three-dimensional scalar QED. Those Euclidean field questions differ in dimension, matter representation and observable from the scattering forms here.

本次查重截至上述日期，未定位到具备相同对象和全部量词的公开证明或反例。这只说明已检材料的覆盖范围，不能证明问题仍公开，也不能保证各个局部估计均属首次提出。没有用目录命中、关联形式化或未发表候选替代数学证明。

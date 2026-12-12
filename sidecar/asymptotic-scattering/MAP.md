# Statement and evidence · 命题与证据

The two full papers use the same numbers. Theorem 2.2 is the proposed answer to the [uniform-domain formulation](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/109-qed-modified-scattering-adiabatic-limit.md#conjecture). It uses (S1), including signs for the extraction of odd fields even when the original arguments are even. The paper supplies derivations of its local estimates and a separate implication from those estimates to the scattering result. No part of the paper is presented as independently certified.

两版论文的编号相同。定理 2.2 是所附候选证明的结论，取普通分次 Wick 展开的 (S1) 读法。各节给出局部结果的推导，第 11 节再明确列出自身所需的假设。因而可以先审查局部结果，再独立审查由它们到散射合取的推论。下表的「独立」指逻辑依赖关系，不表示已经通过外部认证。

## Claim · 结论

| Assertion | Mathematical content and dependence | English / 中文 |
| --- | --- | --- |
| (0) | Theorem 3.1, (D1)–(D3). The zero neighborhood is uniform in every massless variable. Derivative bounds with polynomial losses in the inverse separation give an endomorphism, its products and its Krein adjoint for the prescribed phase signs. Independent of a choice of time-ordered products. | [Domain](en/domain.tex) · [统一域](zh/domain.tex) |
| (1), fixed cutoff | Theorem 3.1. For any allowed scheme the distribution tests precede the ordinary integrals. Section 10.1 extends the needed finite product identities to the larger packet space by continuity in weighted positive norms. | [Testing](en/domain.tex) · [截断测试](zh/domain.tex) · [Product](en/timelike.tex) · [乘积](zh/timelike.tex) |
| (1), limit | Theorem 11.1 gives (V1) using the inputs listed below. Section 11.2 integrates the logarithmic derivative and interpolates the switch shape. The exponent may depend on the order and particle counts. | [Variation](en/limit.tex) · [变分与极限](zh/limit.tex) |
| (2) | Section 11.3. The finite relative factors have the coefficient error (D6). Pairing it costs at most the arbitrarily small power in (P7). The left Krein adjoint puts the same ordered pair of profiles on both test vectors. | [Covariance](en/limit.tex) · [轮廓协变](zh/limit.tex) |
| (3) | Section 11.4. A.5 and A.10 give the microscopic commutator (V7). The half-line endpoint charges cancel before the limit. An explicit derivative of the switch absorbs (P7). The form on closed ghost-number-zero vectors annihilates exact representatives. | [BRST](en/limit.tex) · [物理商下降](zh/limit.tex) |
| Quantifiers | Sections 2, 6 and 12. A single scheme is fixed before the profiles, switches, orders and packets. The construction even avoids using the sector data at normalization. The formulation requires only one scheme for each fixed mass and sector. | [Statement](en/setting.tex) · [主命题](zh/setting.tex) · [Assembly](en/conclusion.tex) · [证明汇总](zh/conclusion.tex) |

## Proof · 证明依赖

* **局部归一化**。第 4、5、6 节按顶点数联合归纳。在本阶先用低阶真切割构造中性核的低动量项，再施加 Ward、伴随及离散对称条件。最后用 (S10)–(S11) 的实质量常数固定 (L7)。配对的数值端点槽对下一阶接触项的贡献相消，混合算符槽的非零贡献由 (S3)、(S7)、(S8) 恢复。[Neutral](en/neutral.tex) · [中性核](zh/neutral.tex) · [Scheme](en/scheme.tex) · [共同方案](zh/scheme.tex)
* **带电线**。(L3)–(L4) 作用于完整的两带电端连通核。在固定顶点数下，对每个预先指定的有限参数导数阶数使用同一正指数。常数和测试阶数可变。没有对单个抽出的费米收缩作此断言。[Charged line](en/line.tex) · [单条带电线](zh/line.tex)
* **光子切割**。(U2)–(U3)、(U7) 经 (F1)–(F14) 接到 (N1)–(N3)。先完成度规和 Ward 收缩，再形成适用于联合测试的非负上界。软腿与交叉腿同时取得增益时要核对条件纤维。带长程质量切割的分支保留真实相位。[Fiber](en/photon-norm.tex) · [固定总动量](zh/photon-norm.tex) · [Decomposition](en/photon.tex) · [分解](zh/photon.tex)
* **大距离估计**。第 9 节的 (P1)–(P3) 规定波包及类时消去的条件。(P4)–(P6) 在未作正上界替换的真实项上伸缩，固定组内坐标使数值分布的测试阶数独立于分部次数。外区二端口的一次项相消要求先对变分位置求和。(P7) 的一般界另可用于角帽。[Partition](en/position.tex) · [位置分群](zh/position.tex) · [Exterior](en/exterior.tex) · [远外区](zh/exterior.tex)
* **单侧作用与扇区**。(T2) 的角导数结论要求相应的输入角导数。接收估计先指定有限个半范数，再选用以生成误差的截断并留出支撑余量。相对乘积 (T4)–(T6) 消去两侧修饰变分，(V2)–(V6) 另行消去扇区交换子。只有完成这两层抵消才调用 (V1)。[Comparison](en/timelike.tex) · [类时比较](zh/timelike.tex) · [Limit](en/limit.tex) · [扇区与极限](zh/limit.tex)
* **有限相位核对**。(I1)、(I5) 检验单个带电粒子的二阶形式。此处使用已作质量归一化的单线估计与紧支撑带电波包。它是主证明的推论及符号检查，未作为独立的全阶输入。

The external mathematical results used for the local extension are identified in Sections 4 and 6, including the scaling-degree extension and the Wick multiplication theorem. The role of each cited construction is described in [the literature comparison](PRIOR.md). The verification of a phase or a special channel is never used as a substitute for a bound on all channels.

## Formal status · 形式化范围

| Category | Scope for this paper |
| --- | --- |
| Mathematical argument | The complete proposed derivation and the stated conditional implications in the two articles. Includes a domain theorem and finite-cutoff testing independent of the long-distance argument. |
| Lean statement or proof | None supplied for the specified Krein–Fock domain, the scheme, the modifier kernels, or their conjunction. No mathematical result in this paper is mapped to a completed Lean declaration. |
| Compiled Lean result | None claimed. All compilation instructions here concern TeX. |
| Comparator acceptance | None. A review of the formulation has no implication for acceptance of a solution. |

本题没有可附的匹配 Lean 证明、已编译解答或 Comparator 验收记录。文档一致性检查只比较源码、数学表达式、交叉引用和交付文件。即使这些检查均通过，纸面证明的正确性仍需独立判断。

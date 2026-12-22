# Atlas 109 题面问题与建议表述

日期：2026-11-15。Lacia 根据 Owner 的决定整理。

本说明记录 Atlas #109 的两次题面缺陷、复核结论和一个尚未确立的建议版本，属于 `sidecar/` 中的非权威材料。Owner 已决定：本批不再修订 Atlas #109，也不继续研究；本地 Atlas 提交 `9e3b44f` 保留但不发布，[PR #3](https://github.com/chimingchang/theoretical-physics-research-atlas/pull/3) 和 fork 的 `main` 不作改动。两个已结束研究单元的输入、输出和工作记录保持原样。

下面的建议题面不是文献正式更正，不是作者已确认的原意，也不是已经证明成立的数学命题。它说明如何排除已发现的定义域障碍，并将尚未证明的解析要求明确列为结论。

## 经过

| 阶段 | 版本与材料 | 发生的事情 |
| --- | --- | --- |
| 原 Atlas 题面 | `c239c9d`；[原文快照](../../research/qed-modified-scattering-adiabatic-limit-2/work/domain-review/atlas-c239c9d.md) | 通过规范性引用选定 Duch 的源文定义，包括测试域与 profile intertwiner。 |
| 第一次研究及复核 | `4849d652`；[第一单元结果](../../research/qed-modified-scattering-adiabatic-limit/output/result.md)、[statement-review 入口](../../research/qed-modified-scattering-adiabatic-limit/work/statement-review/README.md) | 找到并复核了阶数为 \(e^2\) 的矛盾：源文 intertwiner 的相位符号与其 cutoff 构造不一致。 |
| 第一次修订 | [Atlas `8de03b0`](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/commit/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d)、PR #3；[重写说明](../../research/qed-modified-scattering-adiabatic-limit/work/statement-review/rewrite-notes.md) | Fable 修正相位符号，并把题面展开为自包含版本。该修订没有识别出后续的定义域缺陷。 |
| 修正后的研究 | `6faebdb`；[第二单元结果](../../research/qed-modified-scattering-adiabatic-limit-2/output/result.md) | 在 `8de03b0` 的定义域上发现阶数为 \(e\) 的反例：光子湮灭后，波函数离开题面所声明的测试域。 |
| 本次复核 | 研究归档 `fbf2c72`；[domain-review 入口](../../research/qed-modified-scattering-adiabatic-limit-2/work/domain-review/README.md) | Lacia 独立核对两个构造，确认反例及其来源归属；形成了本地 Atlas 候选修订 `9e3b44f`。 |
| 最终处置 | Owner 的本次决定 | 不发布该本地 Atlas 修订；仅在本目录保留中文说明与建议题面，本批到此停止。 |

`work/domain-review/` 中的 PR 更新草稿及“等待 Owner 批准”描述，记录的是当时的准备状态。上表的最终处置取代该发布计划；历史归档不回写。

## 第一次符号问题

原题面把 Duch，arXiv:1906.00940v3，Definition 5.9 中的 profile intertwiner 当作定义。第一次研究与复核发现，其 Coulomb 相位式 (5.74) 的符号与源文自己的 Dollard modifier 及 cutoff 乘积相反；复核还发现 scalar Weyl 相位式 (5.75) 的独立符号错误。对适当的实偶 profile 和中性电子—正电子态，原题面的 profile 关系在 \(e^2\) 阶与 cutoff 构造给出相反的非零项。

Fable 的 `8de03b0` 把 Coulomb 因子的 \(\mp\) 改为 \(\pm\)，上号对应 out；把 scalar Weyl 相位的 \(-e^2/2\) 改为 \(+e^2/2\)。这解决了当时展示的符号障碍。后来的域问题是另一处独立缺陷，不能表述为“同一个符号错误修了一次仍然失败”。符号推导与复核范围见[第一次复核报告](../../research/qed-modified-scattering-adiabatic-limit/work/statement-review/review.md)及[独立符号计算](../../research/qed-modified-scattering-adiabatic-limit/work/statement-review/independent-sign.md)。

第一次自包含重写还调整了源文印出的 Dirac 模展开和 ghost 配对，并补充了若干定义。这些修改的具体来源和独立复核边界见 [statement-review/README.md](../../research/qed-modified-scattering-adiabatic-limit/work/statement-review/README.md)；本次域复核没有为它们增加一份全面的独立认证。

## 第二次定义域问题

第二单元使用的[权威输入](../../research/qed-modified-scattering-adiabatic-limit-2/input/109-qed-modified-scattering-adiabatic-limit.md)与 `8de03b0` 数学内容相同，仅将仓库链接归一化。该题面允许波函数在质量动量与光子动量的联合空间中，于质量重合集合的某个开邻域上消失，同时声称每个 intertwiner 系数都保持这个测试域。

问题在于，联合空间中的邻域可以随光子能量增大而在质量变量方向收缩。研究会话构造了满足全部已写条件的波函数；一阶光子湮灭把光子变量积分掉之后，输出在质量重合处无限阶平坦，但在任意接近重合的位置仍然非零，因此不再具有所要求的零邻域。Schwartz 衰减不能把无限阶平坦变成开邻域消失。

这直接反驳了旧题面的域保持断言，也使仅在该域上定义的形式无法直接接受 profile 关系右侧的所有参数。它没有展示某个散射绝热系数发散，也没有反驳在经过论证的其他域上的散射构造。原[离散 bump 构造](../../research/qed-modified-scattering-adiabatic-limit-2/work/profile-domain-counterexample.md)、[闭式核对](../../research/qed-modified-scattering-adiabatic-limit-2/work/profile-domain-check.md)和 Lacia 的[独立复核](../../research/qed-modified-scattering-adiabatic-limit-2/work/domain-review/review.md)保存了推导，此处不重复。

## 来源判定

Lacia 的结论是：研究会话正确读取了其权威输入；在联合空间支撑的通常拓扑读法下，缺口已经存在于源文，Fable 将这个不足的读法写明并继承了域保持断言。

| 位置 | 原有内容 | 归属判断 |
| --- | --- | --- |
| [源 TeX](../../research/qed-modified-scattering-adiabatic-limit-2/input/arxiv-1906.00940v3/source/ir_problem.tex) 第 1390–1403 行，§5.4、式 (5.55) | 先说质量动量充分接近时波函数消失，再用 “supported away from” 指向包含光子变量的联合重合集合。 | 没有明示一个独立于全部光子动量的质量零邻域。 |
| 同一 TeX 第 1603、1623 行，Theorem 5.10 | 声称 intertwiner 作为形式级数属于 \(L(\mathcal D_2)\llbracket e\rrbracket\)。 | 域保持断言来自源文，并非 Fable 首次添加。 |
| `c239c9d` | 直接引用上述域和 intertwiner 定义。 | 原 Atlas 继承了该定义问题。 |
| `8de03b0` 及重写说明 | 将 “supported away from” 明确读作在联合集合的某个邻域上消失。 | Fable 选择并写明了较弱读法，没有补上统一性要求。 |

源文“质量动量充分接近时消失”也可能意指更强的条件，即一个只依赖质量动量、对全部光子变量统一的零邻域。这是合理的意图解释，但不是已写公式的推论，也没有作者澄清作为依据。TeX 第 1399 行被注释掉的支撑不相交公式进一步支持较弱读法，但该注释不是正式发表的规范性定义。精确原文、版本对应和注释身份见[逐字对照](../../research/qed-modified-scattering-adiabatic-limit-2/work/domain-review/source-comparison.md)。

因此可以说“文献的字面域定义与域保持断言存在不相容”，不能据此说“文献所意图的全阶散射猜想已经被反驳”。

## 建议题面

以下只选择一个候选方向，不把它作为本批新的研究任务，也不替换两个单元的权威输入。为区别旧域，使用新记号 \(\mathcal D_1^{\mathrm u}\)、\(\mathcal D_2^{\mathrm u}\)。

建议性补丁：[suggested-statement.patch](suggested-statement.patch) 是未发布的本地 Atlas 提交 `9e3b44f`（分支 `fix/109-uniform-domain`），基于 `8de03b0`，可用 `git am` 应用到 Atlas。它按下面的建议重写 #109 的题面、加一份带日期的复核记录并同步索引，状态为 A / Status uncertain；只作建议，没有提交上游。

### 保留的构造

自由 Krein–Fock 空间、场与 BRST 算子、允许的 Epstein–Glaser 方案、cutoff 散射级数 \(S^T_{\rm mod}\) 以及修正后的 \(V_{\rm out/in}\)，采用 [8de03b0 的完整定义快照](../../research/qed-modified-scattering-adiabatic-limit-2/work/domain-review/atlas-8de03b0.md)。这里保留第一次修订后的相位符号，不再改变散射算子的公式。

电子质量 \(m>0\)。sector 输入仍是 \(H_m\) 上紧支撑、有限全变差的实有符号测度 \((\varrho_0,\varrho_1)\)，满足 \(\varrho_0(H_m)=0\)、\(\varrho_1(H_m)=1\)，且 \(\widehat\varrho=\varrho_0+Q\varrho_1\)。profile 是积分为一的实 Schwartz 函数；switching 函数 \(g\) 为实 Schwartz 函数，\(g(0)=1\)，\(g_\epsilon(x)=g(\epsilon x)\)。电子、正电子、光子、ghost 的种类及统计约定沿用上述定义。

### 测试域

对具有 \(n\) 个有质量粒子和 \(l\) 个无质量粒子的生成向量，记有质量粒子的三动量为 \(P\in\mathbb R^{3n}\)，无质量粒子的径向与角向变量为 \((r,\omega)\in\mathbb R^l\times(S^2)^l\)。波函数具有平滑的径向延拓 \(F(P,r,\omega)\)，并要求对每个 \(N\geq0\)、多重指标 \(\alpha\) 和球面上的任意有限阶平滑切向微分算子 \(D_\omega\)，包括恒等算子，均有

\[
\sup_{P,r,\omega}(1+|P|+|r|)^N
\left|\partial_{P,r}^{\alpha}D_\omega F(P,r,\omega)\right|<\infty.
\]

这些生成向量的有限线性张成定义 \(\mathcal D_1^{\mathrm u}\)。再令

\[
\Delta_n^M=\{P:\vec p_i=\vec p_j\text{，某个 }i\ne j\}.
\]

用于 \(\mathcal D_2^{\mathrm u}\) 的每个生成向量必须存在一个开集 \(U_M\subset\mathbb R^{3n}\)，满足 \(\Delta_n^M\subset U_M\)，且

\[
F(P,r,\omega)=0
\qquad\text{对所有 }P\in U_M\text{ 和所有 }(r,\omega).
\]

\(\mathcal D_2^{\mathrm u}\) 是这些向量的有限线性张成。\(U_M\) 可以依赖波函数，但不能依赖任何光子或 ghost 的动量；不要求它在质量动量趋于无穷时仍具有某个固定正宽度。条件针对全部质量粒子对，\(n<2\) 时为空条件。无质量粒子不必有红外 cutoff，波函数在 \(r=0\) 可以保留方向依赖。

### 要证明的命题

对每个 \(m>0\) 及每个上述 sector 输入，存在一个完整的重整化方案 \(T\)，使以下四项共同成立。方案先于 profile、switching 函数、微扰阶数和测试向量选定，不能逐个矩阵元重新调整。

**(0) Intertwiner 的域实现。** 对所有 profile 对 \((\eta,\eta')\)、\(s\in\{\mathrm{out},\mathrm{in}\}\)、整数 \(q\geq0\) 及 \(\Psi\in\mathcal D_2^{\mathrm u}\)，按保留的 Fock 公式定义的 \([e^q]V_s(\eta',\eta)\Psi\) 存在且属于 \(\mathcal D_2^{\mathrm u}\)。这要求全部积分及乘子作用保持上述完整 Schwartz 正则性与统一零邻域。它是独立于方案的待证结论；若失败，候选命题即失败，不将后面三项写成一个前提失败便自动成立的条件命题。

**(1) 绝热极限。** 对所有 profile \(\eta\)、switching 函数 \(g\)、整数 \(q\geq0\) 及 \(\Psi,\Psi'\in\mathcal D_2^{\mathrm u}\)，

\[
B^{[q]}_\eta(\Psi,\Psi')
=\lim_{\epsilon\downarrow0}
(\Psi\mid[e^q]S^T_{\rm mod}(\eta,g_\epsilon)\Psi')
\]

存在为有限复数，并且独立于 \(g\)。

**(2) Profile 协变。** 对所有 profile 对、阶数和上述测试向量，

\[
B^{[q]}_{\eta'}(\Psi,\Psi')
=\sum_{a+b+c=q}
B^{[b]}_\eta\bigl([e^a]V_{\rm out}(\eta,\eta')\Psi,
[e^c]V_{\rm in}(\eta,\eta')\Psi'\bigr).
\]

和式遍历非负整数 \(a,b,c\)。该等式使用 (0) 所要求的域内向量，不默许把 \(B^{[b]}_\eta\) 延拓到其他测试空间。

**(3) BRST 相容。** 对所有 profile、阶数和上述测试向量，

\[
B^{[q]}_\eta(Q_{\rm BRST}\Psi,\Psi')
=B^{[q]}_\eta(\Psi,Q_{\rm BRST}\Psi').
\]

物理商空间采用相同的 BRST 闭向量、恰当向量及 ghost-number-zero 约定，将域换成 \(\mathcal D_2^{\mathrm u}\)。要求的形式在闭向量上下降到该商空间。

这仍然只是形式微扰级数的逐阶散射命题，不包括非微扰 QED 的构造、级数可求和性、渐近完备性或源文的相互作用场部分。

## 建议的来源与证明边界

| 建议或判断 | 来源 | 已建立到何处 |
| --- | --- | --- |
| 旧联合域的一阶反例 | 第二研究会话 `6faebdb`，本次独立复核确认 | 反驳旧域的 intertwiner 自映射断言；未给出修复后散射命题的反例。 |
| 与全部光子变量无关的质量零邻域 | 第二会话明确提出的修复方向，Lacia 采用并核对 | 排除所报反例。产生、湮灭和密度乘子不改变质量动量，因此在作用存在的前提下保持该零集。 |
| 全部角导数的 Schwartz 控制 | Lacia 本次复核新增 | 旧文字仅要求实变量半范数对角变量一致有界，不能自动控制积分后的旁观光子角导数。复核给出的高能壳与窄角 bump 机制说明需要补充正则性；这不是原反例依赖的条件，也不是已发表的源文更正。 |
| 把完整域保持列成结论 (0) | Lacia 本次题面整理新增 | 明确要证明的解析内容，避免把原来的错误背景断言直接移植到新域；列入结论本身不构成证明。 |
| 保留修正后的相位符号与其他对象 | Fable 的 `8de03b0` | 沿用第一次修订；本次不重新认证第一次重写中的全部辅助约定。 |

尤其需要区分“保持零集”和“保持整个测试函数空间”。前者的支撑论证已经核对，后者还需要控制所有半范数、积分和有限阶系数乘积。对光子核，可以使用质量壳分母的多项式增长控制及 profile 差在原点的消失；相关估计路线已记在[复核报告的解析义务部分](../../research/qed-modified-scattering-adiabatic-limit-2/work/domain-review/review.md#further-analytic-obligation)。

尚未在本次复核中建立的关键内容是有限 Coulomb 相位在一般联合波函数上的全局乘子估计，尤其是质量重合附近的导数、质量动量无穷远，以及任意旁观粒子参数的共同控制。源文 Theorem 5.3(A) 给出质量两变量、支撑避开对角线的 Schwartz 乘子陈述；不能仅凭该陈述就省略到新多粒子域及任意有限阶系数的推广论证。可行路线之一是证明所有导数至多具有多项式增长与有限阶对角极点，再利用测试波函数的平坦性吸收这些极点；这只是足够条件的建议，不是本次已经完成的定理。

新域上的全阶绝热极限、profile 协变和 BRST 相容也尚未证明。新域与源文可能意图的域是否等价、能否把限制在新域上的形式延拓到更大的域，同样没有建立；仅有 Fock 空间中的稠密性不能代替形式的连续性与延拓定理。

本地 `9e3b44f` 草案因此曾建议把精确候选的状态记为 `Status uncertain`。这只是未发布草案的判断，没有更改 Atlas 当前状态。该草案的[具体差异](../../research/qed-modified-scattering-adiabatic-limit-2/work/domain-review/atlas-change.patch)与[验证记录](../../research/qed-modified-scattering-adiabatic-limit-2/work/domain-review/validation.md)继续作为历史材料保留；checker 通过仅说明目录、链接和计数一致，不证明数学命题。

Owner 已决定本批不再沿这个候选继续研究，也不再准备 Atlas 发布。本目录仅保存后续阅读所需的前因后果、明确建议及其证明边界。

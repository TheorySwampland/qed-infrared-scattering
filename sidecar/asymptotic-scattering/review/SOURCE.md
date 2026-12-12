# 稿源、勘误与复核范围

本文件用于维护者交接。独立匿名目录按上级的清单提取，不带本目录、仓库历史或构建目录。各路径以研究工作根为基准。论文的独立阅读和重编译不依赖这里提到的私有材料。

## 题面与历史

* 对照 [Theoretical Physics Research Atlas 第 109 题](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/109-qed-modified-scattering-adiabatic-limit.md)。2026 年 12 月 12 日 UTC 重新读取官方默认分支和文件历史，文件 blob 为 `4403ec057d08e9539d6cb393a0275d51926ca02d`，37,151 字节。与下述 Comparator 副本归一化 Markdown 链接目标后相同。不能采用上方旧缓存的十月 `problem.md`。
* `research-task/problem/qed-adiabatic-limit-109/` 的 `status.toml` 对象为 `c09fa727b9121b9e5c5253e80994f36c74bd573b`。旧题与中间版的否定结果分别见本仓 `96eb8b04d87b312e16e7a2338b322769b2453db2`、`fbf2c72ebd604f17b6dd6ee32be5486558c9fa1a`。登记表中统一域尚未尝试的说明早于下述新稿。
* 同仓 `research/qed-modified-scattering-adiabatic-limit-2/` 按 `fbf2c72ebd604f17b6dd6ee32be5486558c9fa1a` 核对。其输入版本为 `8de03b0e1cfa5d3eea3c967a032385b5aec6e49d`。保留 `output/result.md` 的联合邻域反例作为历史边界，复用 `work/joint-normalization.md` 的归一化思路、`work/brst.md` 的有限截断代数和 `work/self-phase-source-check.md` 的相位检验。第 12 节用当前的 (L3) 重新推导微观二阶主项。旧稿中的部分通道结果不充当全阶输入。
* `research-atlas-comparator/problem/0109-qed-modified-scattering-adiabatic-limit/` 的路径修订为 `b3540d760ea505fa79580a1fc5e605c572bbb276`。文件 `source/entry.md`、`status.toml`、`review.toml` 的对象依次为 `71bd3984f177f057a6269cff7d10f4ac04182570`、`c76453bb3a509f2b60d872a5485019594e0c3f78`、`bd74554da052e66d0593f681d9cb6895cc387a3c`。状态为 `Blocked`。2026 年 11 月 26 日的两条通过记录审阅的是题面形式化状况。没有匹配的已编译定理或 Comparator 验收。此次未运行 Lean。

## 数学底本

路径为 `research-atlas-cache/problem/0109-qed-modified-scattering-adiabatic-limit/attempt/20261211-asymptotic-factorization/`。对正文直接沿用其证明和修订，重写问题说明、正式陈述、贯穿条款的证明、双语表述、相位检验与独立参考文献。不是对该候选的第二份独立发现。

| 修订 | 使用范围 |
| --- | --- |
| `2e21a0899c66a1229f9ca471a83815edfbab8918` | 第一份贯穿 (0)–(3) 的候选及两份早期复核的行号基准 |
| `80413b9bb6270d90e5bd4bc23a484c89c6492642` | 补强的分次抽取、(L3) 指数及参数导数、(N1) 联合正上界、固定内部坐标的伸缩、(T2) 角导数与有限半范数 |
| `eb0b23c2d347fc30f3fe00a6657e44ee85980795` | 采用的数学正文，含波包加权稠密性、接收端支撑余量及光子分量自身的能量尺度。该次子目录树为 `dcc8a472ce6ff8c31ab2dbd35505ea0156805de7` |
| `30f1339e1da10ab033d6bdc6cfd52443d9ea0dc2` | 阅读版和复核补记，子目录树 `9c7e0919a483bad34cf33a1bf73b8f90b850c313`。阅读稿 75 页，SHA-256 为 `6e4b6c67533fdf250a536ee022565f369545d65a0da4c10cc9c8e91dbcec14a3`。匿名版本没有嵌入该 PDF |

沿用 `render.py` 的主链选段方式，不打包该程序、其封面或旧阅读稿。未采用定义域末尾的有限矩旁论或中性核 (13) 后的可选加强。英文与中文同章同号。底本局部的裸数字编号在中性章改为 U，在固定纤维章改为 F。(U4) 专指当前实际使用的各分量界，不引用底本可选的 (4)。(D6) 单列相对误差的波包界。原位置节拆为前后两个源文件，仍为一节。

## 独立复核的边界

以下为读取时 `research-discussion/zoo/` 中相应文件的 Git blob，不把工作区文件记为已提交。三条数学审读均有前提，其交集不是全题正确性认证。

| 记录 | 对象 | 采用内容 |
| --- | --- | --- |
| `lean/screen/lattice.md` | `56a30cc051f839962b13e147f5f9b84a5b9e4693` | 旧题排除、公开目录线索。另核对的版本和文献见 [PRIOR.md](../PRIOR.md) |
| `lean/review/qed-input.md` | `102b3020940176ffbbc251a092a6a29c04eaf829` | 在归一化与测试假设下核 (L3)、(N1)，含先取正上界再作复合、软腿与交叉腿的条件概率。未审全局方案 |
| `lean/review/qed-estimate.md` | `474467c7d15682bce6b3edf54457d65f3ef86a42` | 以 (L3)、(N1) 为输入核 (P) 至 (T)，补明角导数、反演及固定分布阶，未覆盖最终合取 |
| `lean/review/qed-limit.md` | `89f32b801376929e02e726431fad4007043dff9e` | 条件核对 (V1) 及其推论，分清真实切割、角帽与接收端截断，另核 (0) 的范围和约定 |

## 在本稿中明确的衔接

* (S1) 给出同序左导数下的完整符号。分离点检验表明偶整槽也不能删除所有抽取符号。(S10) 对下一阶数值成对槽的接触贡献为零。混合算符槽有非零接触，按 (S3)、(S7)、(S8) 算出反馈。
* (L3) 对固定顶点数采用同一正指数。因果分片重新合并后才对称化跨切割收缩。静止系的一次项与带质量动量导数分别处理。
* (N1) 在需要的收缩完成后使用联合测试的正上界。多层旁观者平滑只作估计。只要一个后代含长质量边，整项转入 (P4)–(P6)，不在真实相位中引入该平滑。
* 位置分群给出簇内无序盒的等变平均。先对标记槽求和，才能在二端口的一次项使用分量内对称性。角帽和主项使用不同的任意小损失。
* (T2) 在单侧波包有限半范数中成立，角向结论需要输入角导数。第二个软标记半径独立选取辅助截断，吸收 (V3) 的缩放导数损失。原开关、原扇区与方案保持不变。
* 最终强度见 [MAP.md](../MAP.md)。未收到对整条证明的外部认证。后续若局部估计有实质修正，应从此处依赖向下更新对应章、摘要、主命题、结论、两份说明和校验清单。

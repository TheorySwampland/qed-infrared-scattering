# 有质量电子 QED 的修饰散射形式与绝热极限

**Modified scattering forms and the adiabatic limit in massive-electron QED**

匿名审阅稿。论文提出对修订后统一测试域上全阶散射问题的肯定性证明，采用 (S1) 所写的通常分次 Wick 展开。定理 2.2 是待审主命题。定理 3.1 单独处理交织算符与有限截断配对。定理 11.1 将局部估计接到整个修饰级数的开关变分。纸面候选尚待独立核验。

Anonymous review copy. The paper proposes an all-order construction for the specified uniform-domain scattering question, with the graded extraction rule (S1). Theorem 2.2 states the claim. The domain and finite-cutoff theorem 3.1 is logically independent of the large-distance argument. Theorem 11.1 gives the switch variation under the local estimates listed at the start of Section 11. No part of this argument is claimed to be machine-verified.

## Document · 文件

| Material | 中文 | English |
| --- | --- | --- |
| 论文全文与参考文献 · Article | [PDF · 90 页](output/pdf/paper-zh.pdf) · [TeX](paper-zh.tex) | [PDF · 100 pages](output/pdf/paper-en.pdf) · [TeX](paper-en.tex) |
| 重要性说明 · Significance | [PDF · 2 页](output/pdf/significance-zh.pdf) · [TeX](significance-zh.tex) | [PDF · 2 pages](output/pdf/significance-en.pdf) · [TeX](significance-en.tex) |
| 逐条结论与形式化范围 · Claim and proof map | [MAP.md](MAP.md) | [MAP.md](MAP.md) |
| 题面修订与文献比对 · Version and prior work | [PRIOR.md](PRIOR.md) | [PRIOR.md](PRIOR.md) |
| 归属及使用范围 · Attribution and use | [NOTICE.md](NOTICE.md) | [NOTICE.md](NOTICE.md) |

The expressions in (I3) and (I4) fix the cutoff series and profile intertwiners. Equation references in the articles link to the corresponding displays or their proof sections. The proof of (V1) uses the two types of neutral terms in (N1), the mass-shell estimate (L3), the common dilation (P6), the packet bound (P7) and the one-sided comparison (T2). Section 12 checks a finite phase for a single charge. The English and Chinese texts have the same section and equation numbers. Their page breaks differ.

可先读第 2 节的精确规定和第 11 节的条件推导，再回查第 4 至 10 节的归一化与估计。特别要区分第 3 节对固定开关的无条件实现和以后各节对同一方案的要求。第 12 节的单电荷相位计算核对修饰次序，不作为全阶输入。两版节号和公式号一致，分页各自独立。

## Reproduction · 独立重现

Use a directory containing the files in [SHA256SUMS](SHA256SUMS) and the checksum list itself. No parent checkout, network access or project history is needed. Python 3.10 or later is sufficient for the checksum and bilingual source checks. The optional PDF checks also require Poppler’s `pdfinfo`, `pdffonts` and `pdftotext`. To create a fresh, allowlisted review copy, choose a destination that does not yet exist.

```sh
uv run --no-project --offline python -B check.py
uv run --no-project --offline python -B check.py --pdf
uv run --no-project --offline python -B check.py --export review-copy
uv run --no-project --offline python -B check.py --archive review.zip
```

The checker can also run under an installed Python interpreter without `uv`. The option `--export` copies only the listed files and the checksum list. The alternative `--archive` writes the same 47 files into a ZIP with fixed timestamps, paths and permissions. Extract it and open `asymptotic-scattering/README.md`. In the exported directory, run the same checks before rebuilding. The [four PDF checksums](output/pdf/SHA256SUMS) can be read independently. To test the destinations of internal links in addition, run the following command with pypdf installed or available in the local cache.

```sh
uv run --no-project --offline --with pypdf==7.3.1 python -B check.py --pdf --links
```

摘要和源码检查仅用 Python 标准库。可选的 PDF 文字、字体与匿名元数据检查需要 Poppler，内部链接目标检查另用 pypdf。可用已安装的 `python3 -B` 替代上述命令中的 `uv run --no-project --offline python -B`。匿名副本可选目录或 ZIP。两者只包含清单内的文件和清单本身，不复制父目录、历史、临时文件或构建记录。ZIP 解压后从 `asymptotic-scattering/README.md` 进入。校验文件时不需要源仓库。请先核对交付文件的摘要，再在独立副本中重编译。

### Typesetting · 排版

The review copies use XeLaTeX with TeX Live 2025, latexmk 4.87, TeX Gyre, NewTX and Fandol. A full TeX Live distribution with the Chinese collection provides the standard dependencies. If `yurie-thm` is available it supplies the theorem interface. Otherwise [the shared preamble](style.tex) uses `amsthm` and `aliascnt` with the same section-based numbering. For this edition, rebuilding the four documents in a separate directory with an empty user TeX tree and the standard theorem packages reproduced all four PDFs byte for byte. Other engine or font versions may change these hashes. The [shared bibliography](reference.tex) is typeset directly. No bibliography processor, shell escape or internet request is required.

```sh
sh build.sh paper-zh
sh build.sh paper-en
sh build.sh significance-zh
sh build.sh significance-en
uv run --no-project --offline python -B check.py --rebuilt --logs
```

每次只编译一份文档，辅助文件写入 `.aux/`。[构建脚本](build.sh) 检查日志后将成品放入 `output/pdf/`。在已配置共享编译锁的 macOS 环境中可用环境变量 `TEX_LOCK` 指定锁文件，由脚本对单份编译加锁并降优先级。独立机器无需设置此变量。本版用空的用户 TeX 树在独立目录重编，标准定理宏包生成的四份 PDF 均与交付文件逐字节相同。字体和引擎修订可能改变分页或二进制摘要。

The option `--rebuilt` omits comparison with the byte hashes of the supplied edition. The option `--logs` examines the current PDF files and their local compilation logs. The checker compares the 304 display environments exactly, including their equation labels, and matches the 3,414 inline formulas line by line up to reordering within each paired line. These counts include the two-page note in each language. With build logs it also compares all 170 label numbers, including the 80 displayed equation tags. These tests do not evaluate the proof, translate natural language or run Lean.

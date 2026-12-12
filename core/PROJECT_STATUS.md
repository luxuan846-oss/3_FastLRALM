# LRALM 项目状态

更新日期：2026-11-29（全稿口径统一、精简与去草稿编译同步）。**本文件是当前进度与待办的唯一入口。** 依据 11-29 本地源码、`overleaf/main.log`、`core/定位.md` 及近期对话记录整理。本次整理没有重新核对数学证明。上一版（10-16 至 11-17 的逐条记录，含 Fast LRALM 重构交接细节、10-26 加速与 Tikhonov 线结论表）见 commit `5c34731` 中的同名文件。

## 1. 当前阶段与范围

- **阶段**：完整稿件与全稿口径精简已完成（正文 6 节在 `\suppfalse` 下编译为 33 页正式版 PDF）。剩下的工作主要是 Table 1 重做、剩余引用清理与证明核查。
- **标题**：*Dual-Accelerated Linearized Augmented Lagrangian Method with a Constant Penalty for Nonconvex Composite Optimization*（`main.tex` 第 87–88 行）。
- **主线**：(i) LRALM 族 $\mathcal{C}_\theta$ 的紧复杂度，由有效罚参数 $\rho+s$ 决定；(ii) 族外的 Fast LRALM，固定 $\rho$，对偶 Nesterov 外推，达到 $\mathcal{O}(\epsilon^{-5/2})$。
- **投稿**：目标 Mathematical Programming（MP），备选 SIOPT。
- **arXiv**：2026-11-29 提交 `submit/8444800`（math.OC，无交叉分类，CC BY 4.0，34 页，只含正文、不带附录）。重新打包运行 `python3 arxiv/build_arxiv.py`（脚本会合并成单文件，只保留 arXiv 格式分支，并删去注释和标蓝）；更新版本时在 arXiv 页面用 Update 上传新包。
- **已关闭**：时变中心步长的下界推广；递增 $s_k$ 的补充上界（旧附录 D、E 已删，可由 `git show b69dee2:overleaf/sections/UpperBound.tex` 取回）；合并推论 `cor:effective-penalty`（已注释）。

## 2. 已写入的结果

1. **`thm:lower-bound`**：$\epsilon(\rho+s)\le c_1$ 时，对所有常数 $(\alpha,\beta)$，族复杂度为 $\Omega(\epsilon^{-4})$；常数 $c_1,c_2$ 只依赖 $(\gamma,\eta,\tau,\Delta)$。**`prop:upper-beta1`**（Smoothed GDA，$\beta=1$，$\alpha=c\epsilon^2$）给出匹配的 $\mathcal{O}(\epsilon^{-4})$，合起来为 $\Theta(\epsilon^{-4})$。
2. **`thm:lower-bound-fixed-rho`**：固定 $\rho$、$s=c_s/\epsilon$ 时为 $\Omega(\epsilon^{-3})$，对任意 $c_s>0$ 成立。**`prop:upper-beta0`**（Perturbed Smoothed GDA，$\beta=0$，$\alpha=c_\alpha\epsilon$）给出 $\mathcal{O}(\epsilon^{-3})$；对该命题中的 $c_s$，族复杂度为 $\Theta(\epsilon^{-3})$。
3. **中心步长阈值**：$\alpha=\Theta(\epsilon^2)$ 与 $\alpha=\Theta(\epsilon)$ 是临界尺度，超过后在问题类内存在 $T_\epsilon=+\infty$ 的实例。困难实例为四个分支：plateau（`lem:main-plateau`）、rotation（`lem:main-rotation`）、Huber（`lem:main-huber`）、radial（`lem:main-radial`），证明在附录 B。
4. **`thm:b2-prime-complexity`（Fast LRALM）**：$s=c_s/\epsilon$、$c_s\ge 12\sqrt{\rho/\tau}\,L_h$ 时为 $\mathcal{O}(\epsilon^{-5/2})$。第 4 节的引理全部带证明，红色占位已回填：残差界、乘子一致有界（改用 Khlebnikov 二次 Lyapunov 函数）、fixed-center contraction、proximal descent、center-update error、sufficient descent 与初值差。

**表述约束**：$\Theta(\epsilon^{-3})$ 只对 $s=c_s/\epsilon$ 这一路径成立，不等于整个 $\rho+s\gt c_1/\epsilon$ 区域的最优阶。$\beta=0$ 固定的是对偶中心，原始中心仍移动。不写 "proximal ALM 不能加速"（族外没有证明）。

## 3. 稿件结构

| 位置 | 文件 | 状态 |
|---|---|---|
| §1 | `sections/Introduction.tex` | 动机例子、Related work、比较表、Organization 已写；引用待修订，见 §4.2 |
| §2 | `sections/Preliminaries.tex` | 问题类、reduced / regularized AL、`prop:curvature-smoothness` |
| §3 | `sections/LRALMFamily.tex` | 族定义、`lem:effective-penalty`、两组上下界、困难实例 |
| §4 | `sections/Acceleration.tex` | Fast LRALM 算法、分析框架、全部引理与主定理；路线图 `fig_roadmap_acceleration.tex` |
| §5 | `sections/Experiments.tex` | 已写入 IllCondL1（$\sigma_{\min}\in\{10^{-2},10^{-3},10^{-4}\}$）实验、Jacobian 正则性说明与放低后的目标值解读 |
| §6 | `sections/Conclusion.tex` | 已参照 MOSSP 风格重写为两段精简版 |
| 附录 A | `appendix/ValueFunctions.tex` | 正则化势函数与值函数性质；前三个子节已注释 |
| 附录 B | `appendix/LowerBoundConstructions.tex` | 下界归约、四个分支、两个下界定理的证明 |
| 附录 C | `appendix/UpperBounds.tex` | 两个上界命题经 `lem:ub-reduction` 换算到 Li26（保留 15 处定理定位引用） |

- **编译**：11-29 去掉 `draft` 模式原地编译生成 `main.pdf`（`\suppfalse`，33 页），零报错、零未定义引用；`paper-lint.py` 仅提示 12 条表内简称/罗马数字/附录符号，括号挂引用、未引用公式与禁用措辞均为 0。
- **版本**：11-23 提交 `55f0755` 并推送到 GitHub（含论文、实验、`MILESTONES.md`、引用审计）；Overleaf 远端为 `272032f`，与本地 `overleaf/` 的论文源码一致。88M 的 `novelty-check-20261122/` 和 ReasBook 子模块未提交。

## 4. 当前待办

### 4.1 与老师讨论：Fast LRALM 加速（2026-11-17 定）

每次讨论只谈一块。本次只谈加速，下界、arXiv、署名不在议程中。材料由四部分组成。

**1. 加速的本质。** 固定 $\rho$ 后，$\mathcal{D}_\rho$ 关于 $\boldsymbol\lambda$ 是光滑凹函数，梯度 Lipschitz 常数只依赖 $\rho$。按 Lin–Jin–Jordan（COLT 2020）的归约，加以 $\mathbf{0}$ 为中心、系数 $1/s$ 的对偶正则，问题变成 NC-SC。乘子在半径 $L_h$ 的球内，正则偏差为 $\mathcal{O}(L_h/s)$，取 $s=\Theta(\epsilon^{-1})$，对偶条件数 $\kappa=\Theta(\epsilon^{-1})$。NC-SC 下界 $\Omega(\sqrt{\kappa}\,\epsilon^{-2})$（Zhang 等 UAI 2021；Li 等 NeurIPS 2021）代入得 $\epsilon^{-5/2}$。不加速时对 $\kappa$ 一次依赖，$\kappa\,\epsilon^{-2}=\epsilon^{-3}$，即族内的 $\Theta(\epsilon^{-3})$。加速把 $\kappa$ 降为 $\sqrt{\kappa}$；对偶目标在全空间光滑强凹，无需投影，Nesterov 外推直接加在乘子步上。
- 待核：`prop:upper-beta0` 对 $\kappa$ 的一次依赖需从附录 C 的证明中提取。

**2. 讨论提纲。**
- Related work 中的加速：IAIPAL、iALM 多循环，加速在内层（APG 解强凸子问题），带对数因子；本文单循环，加速在外层乘子步。Zhang–Xu 的单循环结果主项无乘性 $\log(1/\epsilon)$，对数只出现在加性的 $\epsilon^{-1/2}$ 预热项中（11-17 对话核对过 Corollary 4.4）。
- 分析难点：(i) 不投影时外推乘子需另证有界（`lem:b2-prime-multiplier-bounds`）；(ii) 外推后单步不单调，收缩的是估计序列，误差放大 $\sqrt{\kappa}$ 倍，势函数加原始跟踪项与增量项。
- 与别人的区别：ALM 方面，核查过的 20 篇内无非凸 ALM 乘子外推的复杂度结果；minimax 方面，Zhang–Xu 已在 $\mathcal{D}_\rho$ 上（对偶球半径 $2L_h$）给出单循环 $\mathcal{O}(\epsilon^{-5/2})$。请老师确认定位：贡献放在族的紧复杂度，加速部分主张算法与分析更简单（梯度步加外推，无投影，无 extragradient）。

**3. 汇报文献。**

| Method | arXiv | 结论 | 备注 |
|---|---|---|---|
| Zhang–Yang–Guzmán–Kiyavash–He, UAI 2021 | 2103.15888 | NC-SC 下界 $\Omega(\sqrt{\kappa}L\Delta\,\epsilon^{-2})$ | 下界中 $\sqrt{\kappa}$ 的来源 |
| Li–Tian–Zhang–Jadbabaie, NeurIPS 2021 | 2104.08708 | 同一下界，确定性 oracle | 与上一篇并列引用 |
| Lin–Jin–Jordan, COLT 2020 | 2002.02417 | Minimax-PPA；NC-C 得 $\tilde{\mathcal{O}}(\epsilon^{-5/2})$ | 对偶正则归约的来源 |
| Kong–Melo–Monteiro, SIOPT 2023 (IAIPAL) | 2008.00562 | 内层 ACG，$\mathcal{O}(\epsilon^{-5/2}\log^2\epsilon^{-1})$ | 加速 ALM |
| Li–Chen–Liu–Lu–Xu, AISTATS 2021 (iALM) | 2007.01284 | 仿射约束 $\tilde{\mathcal{O}}(\epsilon^{-5/2})$，需正则性条件 | 加速 ALM |

另加：Kong–Monteiro 2024（乘子阻尼中心在 $\mathbf{0}$，$\mathcal{O}(\epsilon^{-3})$，最接近 $\beta=0$ 成员）；Zhang–Xu（arXiv:2609.17973，必须汇报）；Ke–Mei–Zhang（arXiv:2609.25752，多层循环 $\mathcal{O}(\epsilon^{-5/2})$）。

**4. 投稿与实验。** 见 4.3。

### 4.2 引用修订（2026-11-21 开始）

材料：`memory/notes/project/CITATION_AUDIT.md`（引用上下文审计，48 个已引条目尚未全部核完）与 `memory/notes/project/citation-candidates-20261121.md`（候选新引用，已读原文，标 SUPPORTS / PARTIAL / DOES NOT FIT，附 BibTeX）。已落盘的只有 `refer.bib` 删 5 条、增 2 条。待用户拍板后执行：

1. **改写或收窄的句子**：Intro 第 70–81 行八篇文献混在一个 $\epsilon^{-1}$ 参数论断下；GDPA 行混合 `luSingleLoopGradientDescent2022` 与 `sun2024dual_descent_alm_admm`；`carmon2020lower` 只能作为无约束子类继承的下界；`xu2026rada` 需注明 Riemannian 设定；Prelim 第 177–198 行的复合 KKT 残差恒等式属于本文结果。
2. **So 组与谱系**：`li2025nonsmooth`（LZS25，bib 中已有，未引）用于 GS/OS 段；`li2020nonconvex`（Li–Zhu–So–Vidal）与 `charisopoulos2021low` 并列；Zhu–Li（arXiv:2607.08954）为 PARTIAL，只放固定罚加局部正则一类。
3. **查源头**：NC-C 多循环 $\epsilon^{-5/2}$ 补 Lin–Jin–Jordan；`moreau1965`、`nesterov2005smooth` 已在 bib 未引。
4. **元数据**：`zhang2022proximal` 实为 SIOPT 2020；`elbourkhissi2025linearized` 为 arXiv:2301.08345（2023 v1）。（已完成：`zhang2026matching` 已更新为 v2，含 Minhao Zhang、Zi Xu、Anthony Man-Cho So、新标题与 `arXiv:2609.17973v2`，Waterbirds 已从 §5 移除，正文引用已对齐 v2。）
5. **降频**：`li2026smoothing` 正文重复的背景引用合并，附录 19 处定理定位引用保留。
6. **Antigravity 会话（11-21）提出、尚未核对的两条**：比较表把 IAIPAL 并入 iALM 行；`luSingleLoopGradientDescent2022` 被引作 $(\alpha,\beta)=(1,1)$ 的无扰动线性化 ALM 来源。
7. 116 条未引条目投稿前再清理。

### 4.3 实验（r6 已完成，结果已写入 §5.2）

- **两个实验**：实验一 IllCondL1（$\sigma_{\min}\in\{10^{-2},10^{-3},10^{-4}\}$，$\epsilon=10^{-5}$，15000 次调用），看加速优势随病态程度的变化；实验二 Waterbirds Group DRO（照搬 Zhang–Xu §6.2，$\epsilon=10^{-3}$，4000 次调用，正则中心放在初始点），看前期下降更快、最终值有竞争力。MNIST mNPC 太简单，已去掉。
- **对比方法**：Smoothed GDA、Perturbed Smoothed GDA、iALM（Sahin et al. 2019 Alg. 1，$\beta_1=1$、$\sigma_1=10$，内层 Nesterov 动量 0.1）、Zhang–Xu Alg. 1。
- **调参口径（MoSSP 式）**：每个关键参数从 4 个候选值中选，在第 1 个初始点上选参，再从 5 个初始点运行，报 mean ± std 与最小–最大带。$\alpha\in\{1/6,0.3,0.5,0.8\}$，不取 1；Fast LRALM 选出的 $\alpha$ 统一给两个 GDA 基线，附录另报基线各自最优 $\alpha$。不改数据、不挑种子、不删基线；合规的取舍只有选实例、正文横轴范围（Waterbirds 前 1000 次）和报告指标。
- **r5 结论**：Fast LRALM 按定理常数取参（$c_s=24L_h$、定理 $\omega$、$\tau=\rho/4$）在三个实例上都输给 Smoothed GDA，原因是 $\kappa=s/\tau\sim10^7$ 使 $\omega\to1$。r6 改为 $c_s/L_h\in\{0.3,1,3,24\}$、$\omega\in\{$定理值$,0.9,0.95,0.98\}$、$\tau/\rho\in\{1/4,1\}$ 也参与选参，Perturbed Smoothed GDA 的 $c_s$ 用同一组候选值；正文须写明定理常数是充分条件、实验按网格选取。
- **r6 结果**：Fast LRALM 在三个 IllCondL1 实例的全部初始点上达到目标阈值。Waterbirds 上两种 GDA 在 1000 和 4000 次 oracle calls 的平均 best-so-far KKT residual 均低于 Fast LRALM。IllCondL1 上两种 GDA 的轨迹近乎重合，图中用菱形标记区分 Smoothed GDA，不偏移坐标。
- **r7（2026-11-24 运行中）**：选参改为按 viol、stat、obj 三个指标分别选，所有方法统一采用有效性规则（不发散且 $F(x_K)\le F(x_0)$），断点续跑按 `{tag}_{metric}` 跳过已存结果。IllCondL1 σ=1e-2 上三个指标 Fast LRALM 均排第一。浏览器 Colab 运行，由 Claude 通过 colab-mcp 读取进度。
- **$\rho$、$s$ 消融（未完成，2026-11-29 提出，是否运行待老大定）**：r7 只比较算法，没有比较 $\rho$、$s$ 的取法，正文因此不声称 constant penalty 效果最好。现状：(i) 所有 LRALM 类方法在 $\rho\in\{0.03,0.1,0.3,1\}$ 中选常数 $\rho$，选中值多为网格上界 1，少数为 0.3，最优 $\rho$ 没有被网格包住；(ii) Fast LRALM 取 $s=c_sL_h/\epsilon$，迭代中不变但依赖 $\epsilon$，$c_s$ 多选中网格上界 24（$s=1.07\times10^{7}$），部分指标选中 3；(iii) 唯一用递增 penalty 的是 iALM，算法结构不同，差距不能归因于 $\rho$ 的取法；(iv) Smoothed GDA（$s=1$）与 Perturbed Smoothed GDA（$s\propto1/\epsilon$）曲线近乎重合，与 Q1 后半部分一致，只是单一问题上调参后的观察。(v) r7 输出中 Fast LRALM 的最终 feasibility 与 $\lVert\boldsymbol{\lambda}\rVert/s$ 吻合（σ=1e-2：$s=1.07\times10^{7}$ 时 $2.16\times10^{-7}$，$s=1.34\times10^{6}$ 时 $1.73\times10^{-6}$，两者都对应 $\lVert\boldsymbol{\lambda}\rVert\approx2.3$），原因是对偶更新的不动点满足 $(\mathbf{q}-\boldsymbol{\lambda})/\rho=\boldsymbol{\lambda}/s$，feasibility 的下限由 $s$ 决定。
- **消融实验现行方案（2026-11-29 晚与老大定，取代下面各条旧方案）**：两种组织方式，每个小图最多三条线，stationarity 与 feasibility 分两行。图 A 定算法、换参数：linearized ALM（$\rho$ 固定、$\rho$ 大），LRALM 与 Fast LRALM（默认即 $\rho$ 固定加 $s$ 大；改 $s$ 为固定；改 $\rho$ 为大）。图 B 定参数（$\rho$ 固定、$s$ 大）、换算法：linearized ALM、LRALM、Fast LRALM。「固定」指与 $\epsilon$ 无关（$\rho_0=1$、$s_0=10^{2}$），「大」指 $1/\epsilon$ 量级。
  - **$\sigma_{\min}=10^{-3}$ 已完成**：(i) 未调参版本（沿用 r7 在该实例按 viol 选出的 Fast LRALM 配置）在 $\epsilon=10^{-5}$ 时只有默认 Fast LRALM 达标（2513 次）；(ii) 统一 r7 网格调参版本（按第 1 初始点最早到达 $\epsilon$ 选参）：`L1`（$\rho=10$）1743 次（5/5）排第一，`L6`（$\rho=3$）2139 次（5/5，末态 `stat=1.65e-07` 最低），`L3`（$\rho=10$）2912 次（5/5）；`L4`/`L7` 停在 `viol=1.38e-03`，`L2`/`L5`/`L8` 停在 `stat` 约 `3.12–3.18`。结果：`illcond_1e-03_r8_mech_eps1e-05{_tuned,}_L{1..8}`，图：`results/r8_mech/ablation_{params,algos}_eps1e-05_tuned.pdf`。
  - **$\sigma_{\min}=10^{-4}$ 已完成（2026-11-29 晚 Colab + 本地出图）**：同口径网格调参版本（5 种子）：**`L6`（Fast LRALM，$\rho=1$、$s=1.07\times10^7$）1470±45 次（5/5）排第一**（`stat=7.03e-08`，`viol=1.11e-06`），快于 `L1`（$\rho=30$，2290±177 次，5/5，`stat=7.39e-07`，`viol=4.62e-07`）与 `L3`（$\rho=30$，3543±100 次，5/5，`stat=7.66e-07`，`viol=4.23e-06`）；`L4`/`L7` 停在 `viol=1.22e-03`，`L2`/`L5`/`L8` 停在 `stat=2.94–2.99`。若按末态 `viol` 选参，`L6` 在当前网格内仍取同一配置（`7.02e-07`），而 `L1` 取 $\rho=100$ 可达 `2.62e-07`（5774 次达 $\epsilon$）。结果：`illcond_1e-04_r8_mech_eps1e-05_tuned_L{1..8}`，图：`results/r8_mech/ablation_{params,algos}_1e-04_eps1e-05_tuned.pdf`。`plot_r8_mech.py` 已支持 `--sigma` 并过滤日志图中的零值裁剪带。
  - **$\sigma_{\min}\in\{10^{-3},10^{-4}\}$ 扩密精细调参已完成（2026-11-29 晚 Colab + 本地出图）**：共享网格放开 `alpha` 至 `0.95`、`tau/rho` 至 `1.0` 并加密 `OMG`/`CS`/`GC`/`RHO`，先在验证种子 `10` 初筛、前 128 名在 `[10, 11, 12]` 复筛，再在测试种子 `[0..4]` 跑完整轨迹。`1e-3` 上 **`L6`（Fast LRALM，$\rho=1,\tau=1,\alpha=0.95,\omega=0.98,s=1.07\times10^7$）在全部三项指标排第一**：`1076±125` 次达 $\epsilon$（5/5，`stat=4.78e-08`，`viol=6.10e-07`，`obj=0.16450`），快于 `L1`（1743±292 次，`stat=3.72e-07`，`viol=1.70e-06`）与 `L3`（1779±284 次，`stat=3.86e-07`，`viol=1.72e-06`）。`1e-4` 上 **`L6`（$\rho=1,\tau=1,\alpha=0.95,\omega=0.98,s=1.34\times10^6$）仅用 `870±116` 次达 $\epsilon$（5/5）**（`stat=2.26e-08`，`viol=1.52e-06`，`obj=0.13401`），比 `L1`（2290±177 次，`stat=7.39e-07`，`viol=4.62e-07`）少用 62.0%、比 `L3`（2229±138 次，`stat=4.73e-07`，`viol=4.20e-06`）少用 61.0%。注意正文须说明 $\tau=1.0\rho$ 与 $\omega$ 超出 `Acceleration.tex` 标签 `eq:b2-prime-stepsizes` 的充分条件 $\tau\le\rho/4$。结果：`illcond_{1e-03,1e-04}_r8_mech_eps1e-05_fine_L{1,3,6}`，图：`results/r8_mech/ablation_algos{_1e-04,}_eps1e-05_fine.pdf`。
- **机制验证小实验（2026-11-29；方案仍在与老大确认；下面的「同一 $P$ 扫描」是 Claude 误解老大意思后写的，未采用。老大的意思是按线对比（linearized ALM 固定 $\rho$ 与大 $\rho$，LRALM 固定 $s$ 与大 $s$，Fast LRALM 大 $s$），其中固定的 $\rho$ 不必取 1，可在一个区间里选）**：是否加入、放正文还是附录待定。
  - **未采用的方案：同一有效罚参数 $P$ 的扫描**。目的：`LRALMFamily.tex` 的 Lemma（effective penalty）说对偶正则把有效罚参数从 $\rho$ 提到 $\rho+s$；实验比较把 $P$ 放在 $\rho$ 上与放在 $s$ 上的差别。设置：IllCondL1，$\sigma_{\min}=10^{-2}$，5 个初始点，预算 15000 次，$P\in\{1,10,10^{2},10^{3},3\times10^{3},10^{4},10^{5},10^{6}\}$，上限来自 $(L_h+\lVert\boldsymbol{\lambda}\rVert)/\epsilon\approx7\times10^{5}$（$\epsilon=10^{-5}$）。三条曲线，都不调参：(i) linearized ALM，$\rho=P$、$\tau=\rho$、$\alpha=1$、原步长 $1/L_{D_x}(P)$；(ii) LRALM（对偶中心为零），$\rho=1$、$s=P$、$\gamma=\eta=0.5$、$\tau=0.25$、$\alpha=0.5$；(iii) Fast LRALM，同 (ii) 再加 $\omega=0.95$。图：一栏，横轴 $P$，纵轴为预算结束时的 KKT 残差（stat 与 viol 取大），均值加最小到最大带，标 $\epsilon=10^{-5}$ 参考线。能说：$P$ 取到 $1/\epsilon$ 量级时 linearized ALM 因步长缩小走不动，Fast LRALM 仍达到对应精度并好于 LRALM。不能说：Fast LRALM 整体优于 linearized ALM（它在 $P\approx30$ 时残差最低，如实画出）。执行：Colab 里用批量模式跑（约两分钟），打印汇总数字后在本地画图，扫描单元存进 `colab_runner_r8_mech.ipynb`。不做：变动 $\rho_k$、对偶中心移动的 LRALM、大 $\rho$ 配 LRALM 或 Fast LRALM、放宽 $\epsilon$、今天改 §5 主图。
  - **r8 结果（2026-11-29 在 Colab 跑完，5 个初始点的均值；npz 只在 Colab 运行时的 `/content/3_FastLRALM_exp/ill/results/`，Drive 未挂载，尚未取回本地）**：notebook 为 `experiments/ill/colab_runner_r8_mech.ipynb`，画图脚本为 `experiments/ill/plot_r8_mech.py`，两项自检通过（常数方案下 `lalm_sched_run` 等于 `lralm_run`；$\omega=0$ 的 Fast LRALM 等于零中心 LRALM）。到达 $\epsilon$ 的调用数与最终 (stat, viol)：线 1 为 2165，(2e-14, 2e-16)；线 2 为 1848，(7e-15, 2e-16)；线 3 未到达，(1.3e-6, 1.0e-4)；线 4 未到达，viol 停在 1.44e-2，等于 $\lVert\boldsymbol{\lambda}\rVert/s=1.442/100$；线 5 未到达，数值与线 3 相同；线 6 为 2989，(1.5e-9, 2.2e-7)。
  - **与预期的出入**：「大 $\rho$ 或递增 $\rho$ 会变慢」在这个实例上不成立，经典 linearized ALM 取 $\rho=100$ 或递增 $\rho_k$ 比 Fast LRALM 更快并收敛到机器精度。单初始点诊断：linearized ALM 在 $\rho=1,10$ 时分别用 13432、1706 次调用；LRALM（两种中心）在 $\rho=10,100$ 时约 4990、4240 次；Fast LRALM 在 $\rho=10,100$（$\tau=\rho/4$，$\omega=0.95$ 或定理值）15000 次内不收敛。成立的结论：同取 $\rho_0=1$ 时外推把 13432 次（linearized ALM）和未到达（LRALM）降到 2989 次；零中心配常数 $s$ 停在 $\lVert\boldsymbol{\lambda}\rVert/s$。待老大定：这张图是否只留 $s$ 与外推两栏；§5 的 $\rho$ 网格上界为 1 且基线不含经典 linearized ALM，这一点是否在投稿前处理。原因的一个解释（未验证）：$\mathbf{B}$ 行满秩且 $\lVert\mathbf{q}^\star\rVert_\infty\lt1$，解附近等同于 Jacobian 正则的等式约束问题，经典 ALM 线性收敛且 $\rho$ 越大越快。
  - **11-29 后续诊断与审查（数字均来自 Colab 运行时，未取回本地）**：(1) 老大定义「大罚参」为与 $\epsilon$ 有关，即 $\rho=1/\epsilon=10^{5}$；按此取法 linearized ALM、LRALM、Fast LRALM 在 15000 次内都没有进展（stat 约 3.6，obj 约 14），上一条「大 $\rho$ 更快」只对中等的 $\rho\in[10,100]$ 成立。(2) 老大的方案是 10 条线：linearized ALM（大 $\rho$、变动 $\rho$），LRALM 与 Fast LRALM 各做（固定或大 $\rho$）×（固定或大 $s$）。$\sigma_{\min}=10^{-2}$ 单初始点结果：固定 $\rho=1$、$s=10^{2}$ 时两者 viol 都停在 1.44e-2；固定 $\rho$、大 $s$ 时 Fast LRALM 到 1e-3/1e-4/1e-5 用 544/1203/2960 次，LRALM 只到 1e-3（1415 次）；$\rho=1/\epsilon$、$s=10^{2}$ 时两者发散（$\tau/s=250$）；变动 $\rho_k=(k+1)^{1/3}$ 的 linearized ALM 用 107/721/1840 次，在这个实例上快于 Fast LRALM，另两个实例上（单初始点）为 3468、3143 次，慢于 Fast LRALM 的 2513、1470 次。(3) 按 r7 口径给 linearized ALM 选参（$\rho\in\{0.03,\dots,100\}$，步长常数同 r7，$\tau=\rho$，5 个初始点）：viol 指标选中 $\rho=100$，到 $\epsilon$ 的调用数为 3895、5515、6215，Fast LRALM 为 2989、2513、1470；最终 viol 是 linearized ALM 更低，最终 stat 在 $10^{-3}$、$10^{-4}$ 两个实例上 Fast LRALM 更低。结果文件名 `illcond_{σ}_r7lalm_{metric}`。(4) Codex astra 审查见 `memory/notes/codex-review-r8-mech-20261129.md`：没有压低或抬高某方法的代码，r7 到 r8 的复制逐字成立，六条线独立复现；指出 L3、L5 沿用 L6 的参数（各自选参后 viol 好 2.7 到 4 倍，仍高于 1e-5），Fast LRALM 在 $\rho\ge10$ 的失稳是外推与步长组合的局部不稳定（谱半径大于 1），实验参数不满足 Theorem 的步长条件。(5) 老大提出放宽 $\epsilon$ 使 $s$ 变小，计划已给出，未执行。
- **下一轮提速方案**：(1) 每个运行时只领一个任务（一个 σ 或一个数据集），用一个参数格指定，多个运行时并行；(2) `_select_and_run` 把 5 个初始点放进同一批（B=5）一起跑，轨迹记录改为批量版本，代替逐个初始点串行运行。
- **基线选参（GPT Pro 11-24）**：两个 GDA 基线共用 Fast LRALM 选出的 $\alpha$ 是最强质疑，r7 应给基线单独搜索 $\alpha$；正文写明实验参数在 Theorem 4.1 充分条件之外、Waterbirds 不满足 Jacobian 全局有界。
- **文件**：`experiments/ill/` 和 `experiments/water/` 各有 `colab_runner_r6.ipynb`、`plot.py` 和 `results/`。各实例的 `_r6.npz`、运行后生成的参数 JSON 和单组图归入各自的 `results/`；跨实例合图保留在 `experiments/results/`。原 r6 notebook 归档于 `memory/archive/experiments-r6-original/`。r1–r5 notebook、MNIST notebook 和 r6 之前的旧结果已移到 `memory/archive/experiments-r1-r5/`；r5 的定理常数失败记录是正文「定理常数是充分条件、实验按网格选取」的依据。

### 4.4 证明核查

1. **附录 B**：11-27 完成结构核查（只读）：四个分支覆盖 $[0,1]^2$，问题类成员关系与 $\mathcal{S}_0$ 论证齐全，$c_1$ 与 $c_2$ 只依赖 $(\gamma,\eta,\tau,\Delta)$，没有缺失标签。逐行代数未验算，由老大核对。表述小问题、rotation 分支改用非零初值的取舍和待决事项见 `core/handoff/appB-lowerbound.md`。
2. **附录 C**：`lem:ub-reduction` 到 Li26 v2 §4.2 (4.19)–(4.23) 的常数换算尚未逐行核对。
3. **第 4 节**：乘子有界性改用 Lyapunov 证明后，未见用户复核记录。
4. **Fast LRALM 初值推广到 $\mathcal{S}_0(\mathbf{C})$（11-24 已通过 Codex 复核）**：`memory/notes/codex-review-init-patch-20261124.md`（`gpt-6.2-astra` high）确认 A/B/D 全 PASS，Lemmas 4.1–4.6、Theorem 4.1、附录依赖与 L909 同口径分离均成立；C 仅查出 Remark 4.1 L167 恢复经典 linearized ALM 缺少 $\mathbf{z}^0=\mathbf{x}^0$，已当场补齐。

### 4.5 叙事与零散项

- **Fast LRALM 紧性 Proposition 暂缓（11-28 老大定）**：导师要的弱版本，放在 `thm:b2-prime-complexity` 的 Remark 之后。陈述为在 `eq:b2-prime-stepsizes`、$s=c_s/\epsilon$ 下，Fast LRALM 在 `ex:plateau` 上从 $\mathbf{u}^0=\mathbf{0}$ 出发满足 $T_\epsilon\gt\frac{\Delta}{16\gamma c_\alpha}\sqrt{c_s/\tau}\,\epsilon^{-5/2}$，条件为 $\epsilon\le\min\{1/2,\sqrt{\Delta}/2,c_s/(4\tau)\}$ 且 $\epsilon^2\le\Delta/(16\gamma)$。证明已核对可行：$\mathcal{A}\equiv0$ 使对偶恒为零，$\eta=\gamma$ 时迭代与 $\mathrm{LRALM}_{\theta,\alpha,\beta}$ 一致，直接用 `lem:main-plateau` 后代入 $\alpha=c_\alpha/\sqrt{\kappa}$。Fast LRALM 没有 $T_\epsilon$ 记号，需要在陈述中注明按 `def:complexity-measure` 定义；附录不改时证明写在正文。表 1 中 Fast LRALM 的 $\Theta$ 要等这个命题写入后才能改。
- **引言（11-29 现状，以磁盘为准；所有 agent 必读）**：卖点与引言口径见 `core/定位.md`。本条与 `定位.md` 同本节下方 11-24、11-25 的引言条目冲突时，以本条和 `定位.md` 为准。未完成项见 `core/handoff/intro.md`。
  - 小节顺序：`Motivating examples` → `Related work`（文献与缺口，到中心问题框止）→ `Main contributions`（中心问题之后的做法与结果）→ Organization / Notation。
  - 动机段逐层：多循环（Kong–Monteiro 在 (P) 的 minimax 改写上已 $\epsilon^{-5/2}$）→ 单循环 $\epsilon^{-3}$ 靠参数增长 → 常数罚在线性约束下已实现（Zhang–Luo）→ (P) 非线性复合，常数罚方法需 LICQ 或精确 prox-linear，正交约束仍 $\epsilon^{-3}$ → 缺口 → 下界判断不了 $\epsilon^{-3}$ 能否改进 → 中心问题框（单循环、常数罚、越过 $\epsilon^{-3}$、问题 (P)）。
  - Main contributions 首段：$\mathcal{L}$ 改写（已删 $\Phi$）→ nonconvex-linear 方法与一般光滑 NC-C 方法的 $\epsilon^{-4}$ / $\epsilon^{-3}$ → 共同局限（总有参数随精度变化）→ 正则的成功 → 引入 $\mathcal{P}_s$ 并作为一个族分析 → (Q1) 文字提问。老大已亲手改过 Q1 前文字。
  - Q1 现措辞：With a constant penalty $\rho$, can a linearized ALM attain $O(\epsilon^{-3})$ complexity for Problem (P) without growing the dual regularization parameter $s$, and can growing $s$ alone improve on $O(\epsilon^{-3})$? 与 §3 答案段已统一为 `improve on`。
  - Q2 答案段：证明新意（`a tailored Lyapunov construction`、原始跟踪误差、外推乘子无投影有界）；"first" 带四限定词。
  - Algorithm 1（`alg:lralm`）位于 `LRALMFamily.tex` §3，已展开为与 Algorithm 2 一致的可执行形式，全稿 9 处 `eq:splalm-updates` 均迁移为 `Algorithm~\ref{alg:lralm}`；正文 13 处与附录 B 1 处引用定位号已清理并合并未合并引用。全稿已无 "fixed penalty"。
  - 引言待办：(1) 表 1 重做，由 table1-redesign 子对话负责，先给删减清单与渲染稿，老大同意后写入；Fast LRALM 的 $\Theta$ 只有在 `Acceleration.tex` 已有紧性 Proposition 时才写。(2) 表 1、图 1 与中心问题框所在页未做渲染检查。(3) `pan2021efficient`、`he2024approximation` 的对偶正则机制未核原文。
  - intro-5edits 的交接笔记：`side-session-notes/local_10b1cc25-c132-49d8-86d0-c77f67d58bca/handoff-intro-5edits.md`。
- **摘要（11-29 已落盘）**：按 `core/定位.md` 精简至约 210 词写入 `main.tex`（对齐 `across constant center-update rules` 与 $\Theta(\epsilon^{-1})$ 对偶正则，删去无投影表述）。
- **§3–§4 文献溯源与框架区别（11-29，待老大批准写入 `.tex`）**：定稿在 `~/Library/Application Support/Claude/side-session-notes/local_b0885a45-dd69-4449-9e11-f125b12044b0/draft-attribution-checked.md`（Gemini 起草、Claude 核对），来源对话为 Claude「§3–§4：分析技术与已有工作的区别」。11-29 01:12 磁盘核对结果如下。
  - 未写入：§3 的 U1（乘子留在半径 $L_h$ 的球内，Li26 投影不起作用）、L1（沿用 Mah22 Thm 5.1；本文实例轨迹有界、残差不衰减，Mah22 靠发散）、L2（模 1 模态覆盖阈值以上全部 $\alpha$，Li26 对单个方法用慢收缩模态）、L5（as in Li26 §5.1）；§4 的 A3（外推系数 $1+\omega\gt 1$ 使凸组合界失效，乘子满足二阶递推）、A6+A4（势函数补引 LZS25、DS-GDA，并与 MC-EGM、AGP 的能量对照）、A1（`Acceleration.tex` 第 414 行仍写 "main difficulty specific to the single-loop analysis"，改为沿用 MC-EGM Thm 4.1）；Q1-a（§3 第 319 行改为对 (Q1) 第一问作否定回答）、Q1-b（§3 第 377 行改为 growing $s$ alone does not go beyond $\epsilon^{-3}$）。L3、L4、L6 已定不修改。
  - 已落盘：R1（Remark (i) 多循环引用已含 `kong2021accelerated`、`ke2026efficient`、`pan2026optimal`）。
  - 待老大定：(Q1) 第二问的问法是一般性的，定理只覆盖 $s=c_s/\epsilon$。二选一：正文第 377 行的回答限定在这条路径（当前稿），或由 Intro 会话把 (Q1) 收窄。
- **§3.1（11-24 重写，蓝字）待定**：方法定位段按「图已标位置，正文只留引用与成员结论」压成一句（压缩版见 11-24 对话）；节首 "existing GDA methods" 改 "existing single-loop methods"（含线性化 ALM）。（已核实：`zheng2023universal` NeurIPS 2023 原文 Algorithm 1 p.4 与 Prop. 1 p.5 表明，DS-GDA 作用在无约束 $\mathcal{D}_\rho$ 上时与 (3.1) 逐行一致且满足 $0<\eta\le\gamma,0<\tau\le s$，是 $\mathcal{C}_\theta$ 中 $(\alpha,\beta)\in(0,1)^2$ 的严格成员，其 $r_2\ge 2L_y$ 对应 $s\le\rho/2$ 落入 $\Theta(\epsilon^{-4})$ 档位，可与其他方法同列。）
- **卖点与引言（11-24 定）**：族内与加速的联系落在原始中心步长上限，族内 $\alpha\le B\epsilon$（radial 实例）对 Fast LRALM $\alpha=\Theta(\epsilon^{1/2})$（$\kappa^{-1/2}$ 收缩裕量）；不写「族内收缩率 $1-\kappa^{-1}$」。$\Theta(\epsilon^{-3})$ 上界只对 Proposition 3.2 的 $c_s$ 成立，引言需注明。中心步是包络上的非精确梯度步这一观点 Zhang–Xu–So v2 式 (4.5)（及包络下降 (4.33)）已写，不作创新点。
- **GPT Pro 审稿（11-24）未处理项**：Remark 3.2 限定为族内最佳最坏复杂度；§5 对两条 GDA 曲线重合的理论解释删去；p.4 两句（固定零对偶中心、已有同阶方法全依赖嵌套循环）；p.13「$f$ 有下界」改为 $F$；p.26 without convexity；Lemma 4.1 补 $\eta\le\gamma$。

- 摘要、引言贡献段与新标题对齐：标题突出加速与固定罚参数，贡献段需同时交代族的两组 $\Theta$ 结果。**摘要（11-25）**：替换稿已定结构（固定罚核心问题 → 族给机制 → 机制引出 Nesterov → 「first」带四限定词，见 `core/定位.md` → 实验句），待老大确认后写入 `main.tex`；机制句「乘子更新是光滑强凹对偶目标上的非精确梯度上升步」需对照 §3、§4 核实。
- §5 实验节缺与理论对照的收束句；lint 提示 12 处缩写首次出现无全称（LSALM、NR-LALM、CQ 等）。
- 标签仍用旧名：`splalm` 出现在 `Acceleration.tex`、`LRALMFamily.tex` 与两个附录中（共 10 处）；`eq:x-weak-convexity-modulus` 名不副实。改名需同步全部引用。
- LRALM 尚未做重名检索。
- **定稿阶段再做，平时不提醒（11-28 老大定）**：核对 Codex 把 PZL26 的 $K=1$ 困难实例归约到 (P) 的四步论证，即 resisting-oracle 扩展、(A1)–(A4) 常数、oracle 模拟、$\epsilon$-KKT 蕴含 GS。四步都成立，才能把「$\epsilon^{-5/2}$ 对 (P) 阶最优」写成本文命题；在此之前只写 best known。依据见 `memory/notes/project/novelty-eps52-20261128.md` 第 1 节「下界」。
- `xie2021proximal`（Intro 第 64 行）的 proximal 项作用在原始变量上，引用措辞需与原文一致。
- 附录 A 前三个子节已注释，确认是否删除或恢复。

## 5. 材料使用规则

- 当前定位和任务只在本文件维护。完成任务时更新对应条目，不在文件末尾追加与正文冲突的"最新状态"。
- 历史交接、旧任务表、白板与已完成提示词在 `memory/archive/`，其中的旧标题、章节号和任务不能自动恢复为当前要求。
- `memory/notes/gpt-proofs/` 保存证明来源；`memory/notes/project/` 下的 `literature.md`、`lower-bound-references.md` 分别用于文献总表和下界参考；英文表达在 `core/writing-phrasebook.md`。
- 已撤回判断：不能由任意 oracle 下界推断本文的参数区域下界会被替代；同一问题类与度量下的 oracle 下界能向子族转移，但不增加下界的阶。

## 6. 同步范围

本地论文入口为 `overleaf/main.tex`。`origin` 是 Overleaf，`github` 是 GitHub（`luxuan846-oss/3_FastLRALM`），不能混用。推送前用 Git 查询远端实时状态，不沿用历史提交号。

## 7. 项目要点（2026-11-24 从 Claude 记忆迁入，三个 agent 共用）

### 7.1 Fast LRALM 一节的叙述顺序（老大要求牢记，2026-11-19）

- **构造按自顶向下讲**：先给 keynote $\min_z \max_\lambda \min_x P_s(x,\lambda;z)$，其中 $P_s = \mathcal{D}_\rho + \lVert x-z\rVert^2/(2\gamma) - \lVert\lambda\rVert^2/(2s)$。
  1. $z$ 更新：$p_s$ 上的非精确梯度步，即 $\varphi_s$ 上的非精确松弛近端点步；PPA 段落和 `eq:minimax-equality` 放在这里。Remark 1：复杂度 $\epsilon^{-2}\sqrt{\kappa}=\epsilon^{-5/2}$，warm start（Catalyst、zhang2021complexity、zhang2026matching 的中心移动拆分、Lin–Jin–Jordan）。
  2. $\lambda$ 更新：只在病态的一层（$\kappa=s/\tau$）对 $d_s$ 做 Nesterov 加速。Remark 2：只加速对偶；$\omega\gt 0$ 是相对 $\mathcal{C}_\theta$ 的唯一改动。
  3. $x$ 更新：一步梯度跟踪 $x_s(\bar\lambda^k;z^k)$。Remark 3：更新顺序和 oracle 计数（与 $\mathcal{C}_\theta$ 相同）。
  4. 四行迭代按执行顺序 $\bar\lambda\to x\to\lambda\to z$，$z$ 放最后，与 `eq:splalm-updates` 和 li2026smoothing 一致。Remark 4：ALM 与 perturbed ALM 的视角；带慢速移动中心的原始近端项不可缺少。
- **四行之前的衔接句**：“Each step uses the estimate produced by the level below it, so each iteration executes them from the innermost level outward:”
- **分析同样自顶向下**：「Iteration complexity analysis」开头一句把 `eq:b2-prime-decomposition` 的三项依次对应到 `lem:b2-prime-z-step-p`、`lem:b2-prime-fixed-center-contraction`（$\lambda$ 与 $x$ 合并处理）、`lem:b2-prime-center-error`。
- 任何改写都保持这个顺序，不把 $z$ 移到最前，不重新编号。

### 7.2 引言动机：精度与步长的权衡

两条文献线都因同一个矛盾停在 $\mathcal{O}(\epsilon^{-3})$：一个参数同时控制精度和步长，方向相反，平衡点在 $\epsilon^{-1}$。

- ALM：可行性误差不超过 $2L_h/\rho$，精度要求 $\rho$ 大；原始步长 $\eta\le 1/L_x(\rho)$ 且 $L_x(\rho)=\Theta(\rho)$，速度要求 $\rho$ 小；因此 $\rho=\Theta(\epsilon^{-1})$，得到 $\mathcal{O}(\epsilon^{-3})$（Lu ’22）。
- GDA 类（Li et al. ’26，arXiv:2602.14185）：对偶扰动 $1/s$ 使对偶梯度偏差 $\mathcal{O}(D_Y/s)$（§2.1），精度要求 $1/s$ 小；带扰动时中心步长可取 $\epsilon/(l D_Y)$，不带扰动的 Smoothed GDA 只能取 $\epsilon^2/(l D_Y^2)$（Remark 3.3(iii)），速度要求 $1/s$ 大；因此 $1/s=\Theta(\epsilon)$。
- 已核对的 $\kappa$ 形式：Lin et al. ’20 Thm 4.4（GDA，NC-SC）为 $\mathcal{O}(\kappa^2 l\Delta\epsilon^{-2})$；Yang et al. ’22（Smoothed AGDA，NC-PL）为 $\mathcal{O}(\kappa\epsilon^{-2})$。用 $\kappa=ls$ 改写 Li ’26 是本文的改写，原文没有这样写。
- 写法：两边各陈述事实再给平衡点，不写 “must”（必要性由本文定理给出）。

### 7.3 Pan–Zheng–Li v2（arXiv:2609.14235v2）

- 光滑 NC-C、紧对偶域、任意确定性一阶算法：OS 度量 Thm 3.1（下界）与 Thm 3.3（Tracked-FOAM 上界），主项 $\ell^2 D_Y\Delta\epsilon^{-3}$；GS 度量 Thm 3.2（下界）与 Thm 3.4（上界），主项为 $\epsilon^{-5/2}$ 阶。
- 本地 `memory/literature/complexity_2026-09_to_2026-10-03/raw/2609.14235v1.txt` 是 v1，只有 OS 下界；不能据此得出「没有 GS 下界」。
- 其他已核对事实：Li et al. NeurIPS 2021 只给 NC-SC 下界，没有算法；Lin–Jin–Jordan 的 NC-C GS 为 $\mathcal{O}(\epsilon^{-5/2}\log^2(1/\epsilon))$（Cor. 13）；Li–Nagarajan–Pan–Zhang 的 Perturbed Smoothed FOAM 带 $\log(1/\epsilon)$。
- 声称 $\epsilon^{-5/2}$ 最优时引 v2 并写定理号；NC-C 下界能否迁移到问题 (P) 是另一个问题。

### 7.4 第 5 节实验的实例判据（2026-11-22）

实例只需属于问题类 $\mathcal{I}(C,\Delta)$：$h$ 凸且 Lipschitz，$f$ 和 $\mathcal{A}$ 的梯度和 Jacobian 全局 Lipschitz 且有界，$\Delta$ 有限。老大原话「只要在我们问题类里就行」。不因展示效果排除实例；Jacobian 关于 $x$ 无界的 phase retrieval 不满足。

### 7.5 后续研究线（2026-10-25）

完整计划在 `memory/notes/project/next-lines-plan-20261025.md`。

- 线 1（先投 COLT 2027，之后加随机版本和 Cooper 实验投 NeurIPS）：固定 $\rho$、$s=c/\epsilon$，单步 ALM 达到 $\epsilon^{-5/2}$ 时外推（PDHG 型对偶步）是否充分且必要。
- 线 2（期刊，与 Radu Ioan Boț 合作）：把 $1/s_k\to 0$ 看作逐渐消失的 Tikhonov 对偶正则，研究最小范数乘子和 $s_k$ 的增长律。Boț 关注渐近性和单调包含，老大关注复杂度。
- 范围：问题类、结论、对比文献和读者都按 ALM 和约束优化定位；minimax、GDA 和单调算子作为分析工具使用。单独的 $\epsilon^{-5/2}$ 不构成新意（Li et al. AISTATS 2021、Zhang–Xu 2026 已有）。

### 7.6 minmax 论文全文位置

- `memory/literature/minmax_papers/` 有 7 篇全文 txt，来自 Zotero 的 minmax 集合，文件名含 Zotero key：Lin–Jin–Jordan COLT 2020、Ke–Mei–Zhang 2026、Zhang et al. UAI 2021、Li–Tian–Zhang–Jadbabaie NeurIPS 2021、Pan–Zheng–Li 2026、Zhang–Xu 2026、Li–Nagarajan–Pan–Zhang 2026。
- 含附录的全文在 `memory/literature/readings/`：`arxiv-2210.09382/`（Mah22，紧性证明在 A.3、B.3、C）和 `arxiv-2609.14233/`（Wu–Gu–Yang，hard instance 在 §3，性质证明在 A.3–A.5）。
- Zotero 接口取到的全文只有前约 10 页，以这些 txt 为准。按需 grep 定位后读相关行段，不整篇载入。

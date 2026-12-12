# 交接：Alacaoglu–Wright Open Question 定位（2026-11-29）

读者：接手的 chat。本文件可独立阅读。

## 1. AW 的 open question

Alacaoglu & Wright, AISTATS 2024 (PMLR v238), §5 第 1 条：
"An important open question is to analyze ALM with constant penalty parameters (independent of target accuracy ε) and large dual step sizes for deterministic, nonlinearly constrained nonconvex problems and obtain the best-known O(ε⁻³) complexity."

- 问题类：等式约束 c(x)=0，需 CQ（他们的 (A5) 是 ν 型条件）
- 本文问题类 (P) 不含等式约束（h 有限且 Lipschitz ≠ δ_{0}），两者不直接包含
- NR-LALM (arXiv:2608.19847) 在局部 LICQ 下声称 "affirmative answer, within the linearized ALM framework"，O(ε⁻²)

## 2. 本文的定位：partial progress

口径：本文在复合问题 (P) 上，用 constant ρ 和 τ（都与 ε 无关）达到了 Θ(ε⁻³)（C_θ）和 O(ε⁻⁵ʹ²)（Fast LRALM），为 AW 的 open question 在相关问题类上提供 partial progress。

partial 的两重原因：
1. (P) 不含等式约束，问题类不同
2. 对偶更新通过 s=Θ(ε⁻¹) 引入 ε 级阻尼（τ/s → 0），不是 AW 要的 "large dual steps"

不能写的：
- "回答了"、"解决了"、"超过目标"
- "不需要 CQ" 当卖点（定位.md 列为不作卖点）
- "s 的 ε 依赖反映问题类内在困难"（无依据，下界只对 C_θ 成立）
- "等式约束是 (P) 的实例"（δ_{0} 不满足 Lipschitz）
- "Lipschitz h 比 LICQ 弱"（不可比，约束不同对象）

## 3. 已写入磁盘的改动（4 个文件）

### Introduction.tex
1. **L90–96（Related work）**：点出 AW open question 内容——constant penalty + large dual stepsizes → ε⁻³，deterministic nonlinearly constrained nonconvex problems。
2. **L393–397（Contributions 末尾）**："These results also provide partial progress toward the open question of [AW] in this composite setting; see Remark (ii) for a detailed comparison."

### LRALMFamily.tex
3. **§3 Remark (ii) 末尾**：已写入三句 AW 对照段（Prop upper-beta0 的 ρ/τ 独立于 ε + s 增长必要 + while AW targets... these tight bounds show...）。
   **待改**：正文 L359 和 Remark 有重复。计划把 "ρ and τ remain independent of ε" 移入正文 L359，Remark 只留一句 AW 桥接。最终 Remark 措辞：

   > In Proposition 3.2, the penalty ρ and dual stepsize τ are both independent of ε; the ε-dependence in the dual update enters through the regularizer s=Θ(ε⁻¹), which is necessary within C_θ to surpass Θ(ε⁻⁴). While the open question of [AW] targets deterministic nonlinearly constrained problems, these bounds show that a constant penalty with growing dual regularization attains Θ(ε⁻³) on the composite Problem (P).

### Acceleration.tex
4. **§4 Remark (iii) 末尾**：待写入一句——"Within the linearized ALM framework with a constant penalty, this goes beyond O(ε⁻³) for Problem (P)."

### Conclusion.tex
5. **已写入**：AW 呼应句 + 新 future work 两个方向（nonconvex composite class 最优阶 + extending constant-penalty ALM to nonlinearly constrained problems as posed in [AW]）。

## 4. 未写入磁盘的待办

1. 正文 L359：加 "while the penalty ρ and dual stepsize τ remain independent of ε" + "This growth cannot be removed: accuracy-independent (ρ,s) yield only Θ(ε⁻⁴) by Theorem 3.1"。同时把 §3 Remark 已写入的三句缩成上面第 3 条的最终措辞。
2. §4 Remark (iii) 末尾加一句。
3. §3 正文 L121–128（β 的过渡段）：Antigravity 的改写稿已确认，待写入。
4. Q2 段技术细节压缩（4 句 → 2 句）：Antigravity 的方案已确认，待写入。
5. Moreau envelope 式子：Antigravity 的方案已确认（M_{1/ρ}^h 记号，放在 eq:reduced-al 处），待写入。
6. 表格 Notes 删 "LRALM and Fast LRALM require none"（违反定位.md）。
7. §4 Remark 4.1 拆成 (i)(ii) 两个 item。
8. §4 Remark 4.2 (i)+(ii) 合并改写（利用 D_ρ 结构的叙事）。

## 5. 核实过的事实

- τ 是常数，不衰减（Prop upper-beta1 要求 τ ≤ c̄(η/γ)²/ℓ，不依赖 ε）
- ε 依赖进入 s 和 α（α=c_α ε 在 Prop 3.2），不只是 s
- NR-LALM 的 LICQ 是局部的（覆盖迭代轨迹的开集，Assumption 2.1(iii) + 2.5）
- NR-LALM 每步解一个 n×n 对称正定线性系统
- AW 的 open question 只有一个目标，不分两层
- Θ(ε⁻³) 只对 s=c_s/ε、c_s 充分大成立

**(a) 审计结论。** 未发现人为压低某方法成绩或错误计算 KKT 的代码。六条线的达标结果均可独立复现。主要偏差来自选参：L3、L5 沿用 L6 的参数，表现确实变差；高 penalty 下 Fast LRALM 失稳也是真实的参数效应。

**(b) 编号发现**

1. **[major｜有利于 L6 相对 L3、L5] 共用参数适合检验外推的作用，不适合比较各方法的最佳表现。** [r8 cell 5，`_base` 与 `LINE_DEFS`](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/colab_runner_r8_mech.ipynb:414) 把 `gamma=eta=0.5, tau=0.25, alpha=0.5` 同时给 L3–L6；[r7 的实际选参输出](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/colab_runner_r7.ipynb:1093) 确认，这组参数来自 L6 在同一实例、seed 0 上按最终 `viol` 筛选的 4096 个候选。即使固定 `alpha=0.5`，L3、L5 自己选出的也是 `gamma=eta=0.25, tau=0.5`：两条线的五初值平均 `viol` 从 r8 的约 `1.02e-4` 降到 `3.78e-5`、`3.79e-5`，改善 **约 2.7 倍**；允许自选 `alpha` 后降到 `2.57e-5`、`2.58e-5`，改善 **约 4 倍**。这些值仍高于 `1e-5`。因此，**L5 对 L6 是有效的同参数外推对照；两条曲线的差距不能直接解释为各自调优后的性能差距。**

2. **[major｜“Penalty”面板有利于 L1、L2 相对 L3；L1 自身也未用最快的已测 penalty] 第一列同时改变了三个因素。** [作图脚本 `COLUMNS`](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/plot_r8_mech.py:30) 将 L1、L2、L3 放在同一列。L1、L2 是 classical linearized ALM，`alpha=1, tau/rho=1`；L3 使用 moving primal center，`alpha=0.5, tau/rho=0.25`。所以 **L1 对 L2** 能比较同一算法的两种 penalty 策略；**它们对 L3** 的差距不能只归因于 penalty。独立复算 seed 0，classical 方法在 `rho=1,10,100` 时分别用 **13432、1706、2177** calls：`rho=10` 比 `rho=1` 快约 **7.9 倍**，也比 L1 的 `rho=100` 快。保持 L3、L5 的 `tau/rho=0.25, alpha=0.5`，按 `_base` 重算步长，在 `rho=10` 时两者分别用 **4987、4990** calls，在 `rho=100` 时用 **4242、4240** calls。把两者限定在 `rho=1`，足以把这个初值的结论从“预算内达标”变为“未达标”。

3. **[major｜L6 使用经验调出的外推；高 penalty 诊断不利于沿用这组步长的 L6] 更新式正确，但参数不等于论文 Algorithm `b2-prime` 的规定值。** [r8 cell 4，`fast_lralm_run`](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/colab_runner_r8_mech.ipynb:294) 只在 `omega=None` 时按 `kappa=s/tau` 计算外推系数；传入 `0.95` 时，`kappa` **不参与**外推系数的计算。[论文算法](/Users/liluxuan/Documents/My_Papers/3_DDLALM/overleaf/sections/Acceleration.tex:79) 在 `rho=1,10,100` 时规定的系数分别约为 **0.999695、0.999035、0.996952**。[定理步长条件](/Users/liluxuan/Documents/My_Papers/3_DDLALM/overleaf/sections/Acceleration.tex:440) 中，`eta=gamma`、`tau=rho/4` 和 `s` 的下界都满足；但 `gamma·L_Dx=1`，上限是 `0.1`；`14·gamma·tau·G_A²` 分别为 **1.75、3.18、3.47**，上限是 `1`；`alpha=0.5` 也远高于三者各自的上限 **0.0000254、0.0000804、0.000254**。五个随机初值也不属于定理原坐标中要求 `x⁰=0` 的初始化集合。

   **这里有比“违反充分条件”更直接的失稳证据。** 我独立求出了该实例对应的 zero-center fixed point，并对状态 `(x,z,lam,lam_prev)` 的一步更新计算了 Jacobian，用中心差分核对其作用。在 `omega=0.95` 时，`rho=1,10,100` 对应的 spectral radius（特征值模的最大值）分别为 **0.99948、1.03791、1.05254**。后两者大于 1，说明该 fixed point 有局部不稳定方向。在 `rho=10,100` 下只把 `omega` 设为零，两者分别降到 **0.99974、0.99758**；只把 `omega` 换成论文公式，仍为 **1.05699、1.07014**。因此，补充实验的失败有明确的局部机制：**外推与当前 primal、dual、center 步长组合后产生不稳定方向。** 单独归因于 `kappa` 或 `tau=rho/4` 都不准确。

4. **[minor｜L1 的论文参数标签；无可见数值劣势] `s=1` 不满足 family 的形式条件，但不改变 classical 更新。** [r8 cell 5，L1 配置](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/colab_runner_r8_mech.ipynb:423) 写 `s=1, tau=100`；[论文 Algorithm LRALM](/Users/liluxuan/Documents/My_Papers/3_DDLALM/overleaf/sections/LRALMFamily.tex:29) 要求 `tau<=s`。本实验从 `mu=lam=0` 出发，`beta=1` 使两个乘子同步，正则项在数学上恒为零。故 **L1 确实实现 classical linearized ALM**；若要将实际参数也列为满足论文定义的 family 成员，给这项无效参数取 `s>=100` 即可。L2 是逐步改变 penalty 的 classical 方法，不属于单个固定参数组的 family 成员。

5. **[minor｜部分初值失败时，作图表格的 calls 均值有利于有失败的方法] 两处“平均达标次数”的分母不同。** [r8 cell 6，`calls_to_eps`](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/colab_runner_r8_mech.ipynb:486) 给未达标的初值记 `inf`，因此只要有一次失败，JSON 的五初值均值就是 `inf`；[作图脚本 `hits = ... if np.isfinite(v)`](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/plot_r8_mech.py:107) 只对成功的初值取平均，并标出成功数。**本次没有混合情况，不影响六条线的排名。** 同一 cell 的 `fin["kkt"]` 记录历史最小 KKT，`fin["stat"]`、`fin["viol"]`、`fin["obj"]` 记录末步，不能把前者也读成末步结果。

6. **[minor｜不固定偏向某算法] 自检有用，但有共同盲点；旧结果也可能被复用。** [r8 cell 5，`_close`](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/colab_runner_r8_mech.ipynb:448) 对一个初值、前 299 次更新逐步比较 `stat, viol, obj`。常数 schedule 对照能检查 classical 更新，`omega=0` 对照能检查 Fast 是否退回 L5；两者共用 `_kkt_batch`，所以发现不了共同的指标错误，也测不到非常数 schedule 的索引或正外推的历史状态错误。[cell 6 的跳过条件](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/colab_runner_r8_mech.ipynb:475) 只检查 NPZ、JSON 是否存在，不核对配置；同名重跑时可能混入旧结果。[作图脚本 `np.clip`](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/plot_r8_mech.py:58) 在求均值前把每条曲线截到 `[1e-17,1e6]`，会把非有限残差画成有限高度；它不改变表格或达标计数。

**(c) 已核实正确**

- **r7 → r8 的复制声明成立。** 我对解码后的 notebook 源码逐函数做了文本 diff：[r8 `IllCondL1`](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/colab_runner_r8_mech.ipynb:99) 与 r7 完全相同；`lralm_run`、`fast_lralm_run` 的唯一差异都是在 trace 返回值新增 `lam_norm=float(lam.norm())`。`_kkt_batch` 也完全相同。
- **六条线的更新顺序正确。** L1 的两个 center 跟随新迭代值；L3 只消去 dual 正则项，primal center 仍按 `alpha=0.5` 移动；L4、L5 从零初始化并固定 dual center，两者只差 `s`；L6 先形成 `lb`，再依次更新 `x`、`lam`、`z`，使用 `eta=gamma`。对 [L2 `lalm_sched_run`](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/colab_runner_r8_mech.ipynb:362)，第一次更新取 `k=0, rho=1`，同一步的 primal 更新、`gamma_k`、输出 residual 和 `lam=q` 全部使用同一个 `rho_k`，之后才 `k+=1`。**没有 off-by-one。**
- **KKT 指标可比，`lb` 没有给 L6 额外优惠。** 令 `a` 为本步输入乘子：L1–L5 用旧 `lam`，L6 用 `lb`。在新 `x` 处，代码取 `q=clip(a+rho*A,-1,1)`；真正进入 `stat` 的乘子六条线都是 **`q`**。[论文的 proximal multiplier 恒等式](/Users/liluxuan/Documents/My_Papers/3_DDLALM/overleaf/sections/Preliminaries.tex:114) 给出 `q∈∂h(y)`、`(q-a)/rho=A(x)-y`，所以 `viol` 是当前输出三元组的真实 split feasibility。大 `rho` 能通过改变 `y` 压低这个分量，**不能**靠除法同时压低 `stat`，也不证明 `x` 已达到全局最优。我另用显式 soft-threshold 算 `y`；甚至把 `viol` 换成这个实例的 `‖Bx-c‖` 交叉检查，六条线、五个初值的首次达标调用数均未改变。L1、L2 的达标不是分母造成的假象。
- **计数、初值和主要数值都能复现。** `P.seed` 只影响 `init_x()`，问题数据始终由独立的 seed 0 产生。各方法每次重新初始化状态，同一 seed 得到相同初值。初始 `P.oracle(x)` 计 1 call，第一次可报告的算法输出计第 2 call，15000 calls 对应 14999 次更新；六条线口径相同。这里的 calls 指 `P.oracle`，不含每步两次 projection 和记录 objective 的诊断计算。独立 NumPy 实现得到：

| 方法 | 达标初值 | 平均首次达标 calls | 末步结果交叉核对 |
|---|---:|---:|---|
| L1 classical，常数 `rho` | 5/5 | 2165.4 | `obj=0.251585`，`‖lam‖=2.32263` |
| L2 classical，递增 `rho` | 5/5 | 1848.2 | 同一 objective 和 multiplier norm；残差达到浮点精度 |
| L3 moving center | 0/5 | 未达标 | `viol=1.02286e-4` |
| L4 zero center，`s=100` | 0/5 | 未达标 | `viol=0.0144232`，与 fixed point 关系 `‖lam‖/s=1.44232/100` 一致 |
| L5 zero center，大 `s` | 0/5 | 未达标 | `viol=1.02319e-4`；`tau/s≈2.33e-8`，与 L3 接近合理 |
| L6 Fast，大 `s` | 5/5 | 2988.8 | `stat=1.48e-9`，`viol=2.163e-7`；与已保存的 [r7 原始 trace](/Users/liluxuan/Documents/My_Papers/3_DDLALM/experiments/ill/results/illcond_1e-02_r7_viol.npz) 一致 |

**(d) 未能验证的部分**

仓库没有六条线的 r8 原始 NPZ/JSON，r8 notebook 也未保存运行输出。因此我验证了**当前源码能产生所报结果**，无法鉴定那次 Colab 实际读取的文件版本。补充诊断中，独立实现复现了所有达标调用数，以及高 penalty 的四组 Fast 均未达标；这四组的末步 `stat` 在我的计算中约为 **0.52–1.00**，未逐项复现所报的 **0.3–0.7**。局部不稳定性已通过 Jacobian 验证，但它不能确定未保存轨迹的最后一步数值。本次未修改任何文件。
# 论文与原仓库的定理对照

各行直接链接到固定版本的源码行号。斜体中间变量与稿件各节的局部编号可能不同，论文英文证明是供人阅读的重写。链接仅对应原始声明，不是独立 Lean 复跑证书。

| 项目 | 边界 | 声明（固定源码行） |
|---|---|---|
|§28|一维区间|[`line_uniform_extendedVariance_sharp_iff`](https://github.com/YOUTH368/wowii-solved-problems/blob/e1c5c5b7ebe4a0e426d2e387aac4384ddfef48ef/steinerberger-28-shell/Steinerberger28LineExtended.lean#L828)|
|§28|二维圆盘|[`planar_area_evariance_sharp_iff`](https://github.com/YOUTH368/wowii-solved-problems/blob/e1c5c5b7ebe4a0e426d2e387aac4384ddfef48ef/steinerberger-28-planar/Steinerberger28Planar.lean#L5545)|
|§28|三维球|[`three_finite_volume_set_sharp_evariance`](https://github.com/YOUTH368/wowii-solved-problems/blob/e1c5c5b7ebe4a0e426d2e387aac4384ddfef48ef/steinerberger-28-dim3/Steinerberger28Dim3.lean#L4667)|
|§28|四维球与锐常数|[`explicit_sharp_evariance_four`](https://github.com/YOUTH368/wowii-solved-problems/blob/e1c5c5b7ebe4a0e426d2e387aac4384ddfef48ef/steinerberger-28-dim4/Steinerberger28Dim4.lean#L8429)|
|§28|至少四维，有限矩球壳分类|[`prescribed_volume_shell_minimizer_and_all_optima`](https://github.com/YOUTH368/wowii-solved-problems/blob/e1c5c5b7ebe4a0e426d2e387aac4384ddfef48ef/steinerberger-28-shell/Steinerberger28Shell.lean#L4278)|
|§28|至少五维，扩展方差与正内半径|[`prescribed_volume_dim_ge_five_positive_hole_evariance_minimizer_and_all_optima`](https://github.com/YOUTH368/wowii-solved-problems/blob/e1c5c5b7ebe4a0e426d2e387aac4384ddfef48ef/steinerberger-28-positive-hole/PositiveHoleEvariance.leanpart#L108)|
|超图|12 点实例|[`rules_out_three_switch_connectivity`](https://github.com/YOUTH368/wowii-solved-problems/blob/0d6b8b91b09f56895334922b3291e06530b723c3/regs-hypergraph-switches/RegsHyperSwitch.lean#L345)|
|超图|三均匀单圈的两个实现|[`only_two_realizations`](https://github.com/YOUTH368/wowii-solved-problems/blob/0d6b8b91b09f56895334922b3291e06530b723c3/regs-hypergraph-switches/RegsHyperSwitchFamily.lean#L517)|
|超图|任意均匀度带标号|[`every_fixed_uniformity`](https://github.com/YOUTH368/wowii-solved-problems/blob/0d6b8b91b09f56895334922b3291e06530b723c3/regs-hypergraph-switches/RegsHyperSwitchFamily.lean#L820)|
|超图|原顶点度互异|[`distinct_degrees`](https://github.com/YOUTH368/wowii-solved-problems/blob/0d6b8b91b09f56895334922b3291e06530b723c3/regs-hypergraph-switches/RegsHyperSwitchFamily.lean#L1076)|
|超图|每步重标号定义|[`UnlabelledStep`](https://github.com/YOUTH368/wowii-solved-problems/blob/0d6b8b91b09f56895334922b3291e06530b723c3/regs-hypergraph-switches/RegsHyperSwitchFamily.lean#L1298)|
|超图|任意固定均匀度的无标号结论|[`every_fixed_uniformity_unlabelled`](https://github.com/YOUTH368/wowii-solved-problems/blob/0d6b8b91b09f56895334922b3291e06530b723c3/regs-hypergraph-switches/RegsHyperSwitchFamily.lean#L1444)|
|毛毛虫树|孪生子树的定义|[`hasTwins`](https://github.com/YOUTH368/wowii-solved-problems/blob/0d6b8b91b09f56895334922b3291e06530b723c3/regs-caterpillar-twins/REGSCaterpillarTwins.lean#L286)|
|毛毛虫树|毛毛虫树定义|[`isCaterpillar`](https://github.com/YOUTH368/wowii-solved-problems/blob/0d6b8b91b09f56895334922b3291e06530b723c3/regs-caterpillar-twins/REGSCaterpillarTwins.lean#L1220)|
|毛毛虫树|72 下界|[`universal_lower_threshold`](https://github.com/YOUTH368/wowii-solved-problems/blob/0d6b8b91b09f56895334922b3291e06530b723c3/regs-caterpillar-twins/REGSCaterpillarTwins.lean#L1224)|
|毛毛虫树|5832 上界|[`existential_upper_threshold`](https://github.com/YOUTH368/wowii-solved-problems/blob/0d6b8b91b09f56895334922b3291e06530b723c3/regs-caterpillar-twins/REGSCaterpillarTwins.lean#L1242)|

## 不应混用的范围

- §28 的 Lean 集合以相应空间的 MeasurableSet 为条件。论文的 Lebesgue 可测版本可取几乎处处相同的 Borel 代表。扩展方差按对常实数位移取最小平方误差理解。请保留“几乎处处”的表述。原球壳定理不提供高维半径唯一性。补充文件已证明一元公式和必要的接触方程，五、七和至少三十三维的后续独立证明见 Lean-review.md。
- 超图的无标号交换仍要求一次换边逐顶点保度。单圈长至少四的原定理不覆盖稿件新增的全部结论。多圈加权立方体、预算推论、抵消阶以及固定三部的讨论单独审核。
- 毛毛虫树以每份边数计，允许共顶点。论文中的新渐近常数、近极值推论未包含在 72 和 5832 的形式化端点中。补充工程另有 TreesLimits 和 TreesReal。

## 复核

在解压后的总目录运行 `python records/check.py`。脚本使用 Python 3.10 及以上版本的标准库验证交付文件散列、快照内散列、固定声明行号和算例，不能代替 Lean 或数学证明。改动论文后交付校验会失败，建议保留原目录另开工作副本。完整 Lean 复跑须使用各项目 README 中指定的命令和工具链。

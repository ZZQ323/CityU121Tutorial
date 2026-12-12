# 08 Notebook 蓝图与验收清单

> 这份文件回答两个问题：**每一格应该输出什么**、**什么算通过**。
> 时间估算以 T4 + Kaggle 70/15/15 为主；CPU 会由 `plan_training` 自动降级。

---

## 1. Cell 蓝图

| Cell | 作用 | 你应该看到 | GPU 估算 | CPU 估算 |
|---|---|---|---|---|
| L1 | 核心 + 数据 + 预算 + 模型/训练/评估函数 | 无输出（定义） | 0 | 0 |
| L2 | 模型、优化、训练 | 无输出（定义） | 0 | 0 |
| L3 | 评估、Grad-CAM、报告 | 无输出（定义） | 0 | 0 |
| C1 | 标题/方法/AI 声明 | Markdown | 0 | 0 |
| C2 | Config + 环境 | 版本、Device、Seed | 1–2 min | 1–2 min |
| C3 | 数据 + 审计 | `source`、`counts`、`classes=102` | 1–3 min | 2–3 min |
| C4 | EDA | 类别分布图、尺寸图、样本图 | 2–3 min | 3 min |
| C5 | 训练计划 | `TRAINING PLAN`、estimated/available | 1–2 min | 1–2 min |
| C6 | 冒烟 + baseline | `[SMOKE] ok=True`、baseline F1 | 2–4 min | 3–5 min |
| C7 | 两阶段训练 | `[STAGE1]`、`[STAGE2]`、best val F1 | 6–12 min | 10–16 min |
| C8 | 曲线 | 3 张子图 | 0.5 min | 0.5 min |
| C9 | test 一次 | acc、macro-F1、top-5、95% CI | 1–2 min | 3–6 min |
| C10 | 误差分析 | 6 张误分类、Grad-CAM、鲁棒性表 | 2–4 min | 3–5 min |
| C11 | 完整性 + RESULTS | `ALL_PASS`、JSON | 0.5 min | 0.5 min |
| C12 | Method Discussion | 4 个小节 + 反思表 | 0 | 0 |

> 总时长由 C5 的计划控制；如果 C7 实际比预估慢，训练循环会在预算保护点提前停。

---

## 2. 每格验收点（逐条打勾）

### C2
- [ ] 打印 `flowers_lib` 版本、Python/torch/torchvision、Device、Seed。
- [ ] 没有报错；没有 `!pip install`。
- [ ] `cfg.num_workers` 在 GPU 上是 2，在 CPU 上是 0。

### C3
- [ ] `source` 是 `local(...)` / `kaggle(...)` / `torchvision(official)` 之一。
- [ ] `counts` 的 train/val/test 都是正数；total 为 8189（或 8190 的 WARN）。
- [ ] `num_classes=102`。
- [ ] `[AUDIT] class_ok=True`，缺失类别数为 0。

### C4
- [ ] 类别分布图：102 根柱子，能看到长尾。
- [ ] 图像尺寸散点：宽高有变化（说明 resize 有必要）。
- [ ] 样本图：12 张，标题是类别名。
- [ ] `imbalance_ratio` 打印出来（完整数据约 6.45x）。

### C5
- [ ] `TRAINING PLAN` 打印 model/img/bs/stage1/stage2/subset。
- [ ] `estimated_total_min <= available_min`，或 `notes` 明确说明会提前停。
- [ ] 计划器选择的模型与设备匹配：GPU→ResNet50，CPU→MobileNetV3。

### C6
- [ ] `[SMOKE] ok=True`，loss 有限。
- [ ] baseline 打印 val acc 与 macro-F1。
- [ ] baseline 不应接近 100%（如果异常高，检查是否 test 泄漏/标签错位）。

### C7
- [ ] `[STAGE1]` 有 1–2 行；`[STAGE2]` 有多行。
- [ ] val macro-F1 总体上升；stage 2 不应突然崩到 0。
- [ ] `[SAVE] checkpoint -> ...`。
- [ ] `[TRAIN] best val macro-F1=...`。

### C8
- [ ] train loss 下降。
- [ ] train/val accuracy 上升并逐渐接近。
- [ ] val macro-F1 曲线；raw/EMA 两条虚线可选。

### C9
- [ ] 只运行一次；`test_eval_count=1`。
- [ ] `accuracy`、`macro_f1`、`weighted_f1`、`top5`、95% CI 全部打印。
- [ ] `worst classes by F1` 表出现。

### C10
- [ ] 至少 3 张误分类图（默认 6 张），标题含 true/pred/confidence。
- [ ] Grad-CAM 图有热力图；如果全黑，检查 target layer。
- [ ] 鲁棒性表有 6 行（clean/bright/dark/low_contrast/blur/rotate），或明确打印 skipped。

### C11
- [ ] `INTEGRITY CHECKLIST` 没有 FAIL；允许 WARN（total/overlap/runtime）。
- [ ] `ALL_PASS=True`。
- [ ] `RESULTS_JSON_BEGIN ... RESULTS_JSON_END` 完整。
- [ ] `runtime_min` ≤ 30（目标 28）。

### C12
- [ ] 四个小节齐全：Advantages / Limitations / Generalization / AI-Agent Reflection。
- [ ] 每个论点至少引用一个 RESULTS 数字或图。
- [ ] Limitations 点名了 worst_classes 和 top_confusions。
- [ ] Generalization 区分“已测的鲁棒性探针”和“未测的真实 OOD”。
- [ ] 反思表至少一条“agent 说错了/需要修正”。

---

## 3. 必输出物 → 评分点映射

| 作业要求 | 对应输出 |
|---|---|
| dataset split and class-imbalance summary | C3 的 counts + C4 的类别分布/不平衡比 |
| training and validation loss/accuracy curves | C8 |
| final test accuracy and macro-F1 | C9 + C11 的 RESULTS |
| sample predictions incl. ≥3 misclassified | C10 |
| complete Method Discussion | C12 |
| baseline vs improved | C6 vs C7/C9 |
| ≥3 techniques | 增强/不平衡、迁移学习、正则化、Grad-CAM（四个都覆盖） |
| no leakage / no hardcode | C3 hash audit + C9 只一次 + C11 完整性检查 |
| AI-agent reflection | C12 表格 + `09_AI日志与错误对照.md` |

---

## 4. 时间预算与降级

### GPU（T4）
ResNet50@224，bs 64，stage1 2 epoch，stage2 12 epoch，全量训练集。典型总时长 14–20 分钟。

### CPU
计划器自动选择：
- 大训练集（>4000）：MobileNetV3-Small@128，stage2 4 epoch，full train；
- 小训练集：MobileNetV3-Large@160，stage2 5 epoch，full train；
- 关闭 TTA。

如果实测仍超预算，按顺序降级：

1. 关闭 TTA；
2. stage2 epoch 降到 2；
3. 分辨率 160 → 144 → 128；
4. 训练集分层子采样 100% → 50% → 30%；
5. MobileNetV3-Large → Small；
6. 仍超时：20% 子集 + 2 epoch，并在 `notes` 里明确写“CPU 降级”。

**永不**：子采样 test、跳过 per-class/混淆矩阵、跳过讨论。

---

## 5. 常见“看起来不对”但正常的情况

- `total=8190` 而不是 8189：Kaggle 重打包可能多/少 1 张；C3 会给 WARN，不崩溃。
- baseline 只有 10–30%：正常；TinyCNN 从零训练在 102 类小数据上很弱。
- stage1（frozen linear probe）已经 80%+：正常；ImageNet 特征很强。
- stage2 前几个 epoch 比 stage1 略低：正常；解冻后需要重新适应。
- CPU 上 `model=mobilenet_v3_small`：正常，计划器为了预算做的降级。
- `robustness` 为 `null`：预算不足时 C10 会跳过；C12 里写“未测”即可。

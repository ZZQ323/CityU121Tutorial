# 99 例题走通示范 —— Oxford Flowers 102（决策树的测试用例）

> **用法**：这是把例题 `in_class_assignment_oxford_flowers.pdf` 沿决策树走一遍的完整记录。考试当天遇到图片分类题就照这条路径走；换数据集（水果/鸟类/车辆/传感器图像）同样适用，只改数据源。每个【贴给豆包】块照旧整段粘贴到同一个豆包对话。

## 适用场景（什么时候用本文件）

- 考试遇到**图片数据集分类 / 深度学习图像分类**题——即 `00_route.md` 读题判断表第 1 行命中的情况；或你要拿例题实测整套决策树时。
- 本文件就是把通用的「读数据→清洗→建模→评估→调优」问题→解决方案流程，映射到 `../prepared/` 包的具体执行步骤上：换数据集时映射不变，只换数据源。

## 第 0 步｜读数据（=读题面抓要素）

从例题原文抓出（贴给豆包前自己先确认这 5 点都读到了）：

- **数据**：Oxford Flowers 102——8,189 张图、102 个花卉种、每类 40–258 张（类别不均衡；尺度/姿态/光照变化大；fine-grained：类间差异小、类内差异大）。
- **平台**：Google Colab notebook，必须从顶到底干净跑通。
- **交付物**：EDA（类计数/不均衡/样本可视化）；baseline vs improved 两个深度学习方法并论证；定量评估（accuracy、macro-F1、confusion matrix/每类错误）；Method Discussion（Advantages / Limitations / Generalization / **AI-Agent Reflection**）。
- **必含 ≥3 项技术**（四选三）：预处理与数据增强（变分辨率+类不均衡）、迁移学习微调（ResNet/EfficientNet/ConvNeXt/ViT）、训练与正则化（lr 调度、label smoothing、类权重、dropout）、可解释性与错误分析（Grad-CAM、错例检查）。
- **红线**：不 hardcode 测试标签、不泄漏验证/测试数据进训练、不挑结果；**评分明确包含「AI 对话日志的真实性」**。

> 【贴给豆包】（00_route.md 的通用读题块，原样使用）我在参加机器学习课程（EE8403）的期末考试：开卷、允许用你、代码在 Google Colab 运行、不考数学推导。下面是题目原文：'''（把例题原文贴进来）'''。请只做三件事：1) 一句话判断任务类型；2) 列出全部交付物；3) 建议先做哪一步。先不要写代码。
> 预期回答：深度学习图像分类；交付物清单同上；先做数据加载与 EDA。

## 第 1 步｜查 00_route.md 读题判断表

题面特征「图片数据集要分类 + CNN/迁移学习/Grad-CAM/confusion matrix」→ 命中**第 1 行**：任务类型 = 深度学习图像分类 → 去 `../prepared/`（按其 `README.md` 的 5 步执行）。本文件不重写代码——prepared/ 包已过 py_compile 语法校验。

## 第 2 步｜按 prepared/README.md 的「最稳用法（5 步）」执行

1. 打开 Google Colab，新建 notebook。
2. 从 prepared/ 的 `04_代码模板_L1_核心与数据.md`、`05_代码模板_L2_模型与训练.md`、`06_代码模板_L3_评估与报告.md` 各复制一个 python 代码块，依次粘贴为 **L1/L2/L3** 三个 code cell 并运行（只定义函数，正常无输出；若 L1 报 `ModuleNotFoundError: torch` → Runtime → Restart session）。
3. 从 `07_胶水单元格.md` 把 **C1→C12** 依次粘贴为新 cell 运行（C1 是 Markdown cell；**C9 只能运行一次**）。
4. C11 打印 `RESULTS_JSON_BEGIN ... RESULTS_JSON_END` → 复制整段 JSON。
5. 把 `01_主提示词.md` 正文 + RESULTS 贴给豆包：「代码已经按模板跑完，下面是 RESULTS。请只写 C12 的 Method Discussion，不要写代码，不要编造数字。」→ 把豆包写的 C12 粘回 notebook；用 `09_AI日志与错误对照.md` 的模板补 AI-Agent Reflection。

补充口径（prepared/README.md §4-§6）：数据源 `Config(source="auto", prefer_kaggle=True)` 自动回退 torchvision 官方 split（两个 split 都合法，报告写清用哪个）；时间目标 ≤28 分钟，超时先降 epoch 再降分辨率；第一次先跑最小冒烟 L1→L2→L3→C2→C3→C4。

## 第 3 步｜五阶段映射（本决策树的通用流程在 prepared/ 里落在哪）

| 通用阶段 | 在 prepared/ 流程中的位置 |
|---|---|
| 读数据 | L1（Config/数据加载/split 审计）+ C2（版本/Device/Seed）+ C3（102 类与 split 计数）+ C4（类分布图与样本图——就是题目要的 EDA） |
| 清洗 | L1 的 split 审计（`total != 8189` 是 WARN 不是崩溃）；类不均衡的处理在训练阶段（增强/类权重） |
| 建模 | L2：TinyCNN 基线 vs ResNet50/MobileNetV3 迁移学习（EMA、AMP、两阶段训练）——题目要求的 baseline vs improved 就在这 |
| 评估 | L3 + C6-C11：指标、bootstrap CI、混淆矩阵、Grad-CAM、错例检查、RESULTS JSON（accuracy/macro-F1/训练曲线） |
| 调优 | C5 的 plan_training 实测吞吐自动选档（GPU：ResNet50@224，stage1 2 epoch + stage2 12 epoch；CPU：MobileNetV3@128/160，关 TTA）；超时自动降 epoch→降分辨率 |

## 第 4 步｜交付物清单（对着题目逐项勾）

- notebook 从顶到底干净跑通 ✔（先做 §6 最小冒烟：L1→L2→L3→C2→C3→C4）
- dataset split 与类不均衡 summary ✔ C3 的 `[AUDIT]` + C4 分布图
- 训练/验证 loss 与 accuracy 曲线 ✔ C11（`/content/results/training_curves.png`）
- 最终 test accuracy + macro-F1 ✔ RESULTS JSON
- ≥3 个错例 + 简析 ✔ `misclassified.png`（例题明确要 at least 3 misclassified failure cases）
- Method Discussion 四段 ✔ C12（豆包写，数字只引用 RESULTS）+ `09_AI日志与错误对照.md` 的 AI-Agent Reflection 模板
- **AI 对话日志** ✔ 全程同一个豆包对话 + 09 的 prompt_log / verification_notes 模板；考试结束导出完整记录——评分项写明要看对话真实性

## 第 5 步｜变体提示（考试换题怎么办）

- 换数据集（水果/鸟类/传感器图像）：路由表第 1 行仍然命中；只改 prepared/ 的 Config 数据源（README.md §4），Kaggle 源不可用会自动回退官方 split，报告写清即可。
- 任何数据集都先跑冒烟（C2-C4 通过再训练）——别等 40 分钟训练完才发现数据没读对。
- 若考的不是图片分类：回 `00_route.md` 查读题判断表重新路由——本文件只是第 1 行的展开示范，你拿这道例题实测时就能验证整条链路。

> 依据：`in_class_assignment_oxford_flowers.pdf`（例题原文）与 `../prepared/README.md`（既有包，只读引用）｜生成：2026-12-03

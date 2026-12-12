# Oxford Flowers 102：提示词 + 代码片段包（md 版）

> 这个包只包含 **Markdown 文件**：提示词、代码片段、验收清单、排错表。
> 不需要在你的电脑上安装 Python、PyTorch 或任何包；所有代码都在 **Google Colab** 里运行。
> 代码库只做语法校验（`py_compile` 通过），没有在本机安装 torch 跑训练；Colab 的 C2/C3 就是第一次冒烟。

---

## 1. 文件清单

| 文件 | 用途 |
|---|---|
| `01_主提示词.md` | 贴给 DeepSeek / 豆包的总契约：环境、数据、预算、API、输出协议、红线 |
| `02_分轮脚本.md` | 按 R0–R8 一轮一轮生成、运行、验收的对话脚本 |
| `03_报错修复与审查.md` | 静态审查提示词、traceback 修复提示词、20 条常见错误对照 |
| `04_代码模板_L1_核心与数据.md` | 库 cell 1：Config、环境、预算、数据加载、split 审计、EDA |
| `05_代码模板_L2_模型与训练.md` | 库 cell 2：TinyCNN、ResNet50/MobileNetV3、EMA、AMP、两阶段训练、计划器 |
| `06_代码模板_L3_评估与报告.md` | 库 cell 3：指标、bootstrap CI、混淆矩阵、Grad-CAM、鲁棒性、RESULTS |
| `07_胶水单元格.md` | C1–C12 的可直接粘贴代码；最可靠的使用方式 |
| `08_Notebook蓝图与验收.md` | 每格预期输出、时间预算、降级阶梯、必输出物映射 |
| `09_AI日志与错误对照.md` | prompt log、verification notes、AI-Agent Reflection 模板 |

---

## 2. 最稳的用法（5 步，不需要模型写代码）

1. 打开 [Google Colab](https://colab.research.google.com/)，新建 notebook。
2. 从 `04`、`05`、`06` 里各复制一个 python 代码块，依次粘贴为 **L1 / L2 / L3** 三个 code cell，按顺序运行。
   - 三格都只定义函数，正常情况**没有输出**。
   - 如果 L1 报 `ModuleNotFoundError: torch`，说明 runtime 没初始化：`Runtime → Restart session`。
3. 从 `07_胶水单元格.md` 里把 C1–C11 依次粘贴为新的 cell；C1 是 Markdown cell，C2–C11 是 code cell。
   - 按 C1 → C2 → C3 → … → C11 运行。
   - C9 只能运行一次。
4. C11 会打印 `RESULTS_JSON_BEGIN ... RESULTS_JSON_END`。复制整段 JSON。
5. 打开 DeepSeek / 豆包，贴 `01_主提示词.md` 的正文 + 下面这句话：
   ```text
   代码已经按模板跑完，下面是 RESULTS。请只写 C12 的 Method Discussion，
   不要写代码，不要编造数字。
   （粘贴 RESULTS JSON）
   ```
   把模型写的 C12 粘回 notebook；用 `09` 的表格补 AI-Agent Reflection。

> 这条路径里，模型只负责 C1、C12 的文字和少量 Config 解释；代码是预置的，最不容易出错。

---

## 3. 想让模型自己生成胶水（可选）

1. 同样先把 L1/L2/L3 粘进 Colab 并运行。
2. 把 `01_主提示词.md` 的正文贴给模型，等它复述契约。
3. 按 `02_分轮脚本.md` 的 R1–R8 一轮一轮要代码；每轮先跑再继续。
4. 出错时用 `03_报错修复与审查.md` 的修复提示词，不要让它重构。

---

## 4. 数据源说明（重要）

`Config(source="auto", prefer_kaggle=True)` 的顺序：

1. 本地 `train/valid/test` 目录（如果你已经上传/解压）；
2. Kaggle `waseemalastal/the-oxford-flowers-102-dataset`（仅当 Colab 环境里**已经有** `kagglehub`）；
3. torchvision 官方 Flowers102（1020/1020/6149）。

**不会自动 pip 安装任何东西。** 如果 Colab 没有 `kagglehub`，会自动回退官方 split，notebook 仍然能跑。

- 想要 Kaggle 的 70/15/15 split：在 Colab 里手动运行一次 `%pip install -q kagglehub`，再重跑 C3。这是 Colab 里的操作，不影响你的电脑。
- 两个 split 都合法；报告里写清楚用的是哪个即可。Kaggle split 训练数据更多，官方 split 更接近 benchmark。

---

## 5. 时间预算

- 目标：整个 notebook ≤ 28 分钟（硬上限 30，轻微超时允许）。
- C5 的 `plan_training` 会实测吞吐，自动选：
  - GPU：ResNet50@224，stage1 2 epoch + stage2 12 epoch；
  - CPU：MobileNetV3-Small@128 或 Large@160，stage2 4–5 epoch，关闭 TTA。
- 如果估算超过剩余时间，会先降 epoch，再降分辨率，再分层子采样训练集；**不会**子采样 test。
- 实际耗时看 C5 的 `[PLAN]` 和 C11 的 `RUNTIME SUMMARY`。

---

## 6. 第一次跑建议先做“最小冒烟”

只跑 L1 → L2 → L3 → C2 → C3 → C4：

- C2 打印版本/Device/Seed；
- C3 打印 `102` 类和 split 计数；
- C4 出类别分布图和样本图。

这三步通过，说明库、数据、matplotlib 都正常；再继续 C5 以后的训练。

---

## 7. 出问题看哪里

- 先看 `03_报错修复与审查.md` 的“常见错误对照表”。
- `NameError` 多半是 L1/L2/L3 或 C2 没运行。
- `CUDA out of memory` 库会自动降 batch；仍失败看 C5 的 `notes`。
- `total != 8189` 是 WARN，不是崩溃；看 C3 的 `[AUDIT]`。
- 数据下载失败：库会自动回退；两个源都失败时，按 C3 报错里的“Manual fallback”上传目录。

---

## 8. 交付/提交建议

- notebook 里保留 C1 的 AI 使用声明、C12 的反思表。
- 单独提交 `09` 填好的 `prompt_log.md` / `verification_notes.md`（或作为附录）。
- 图表保存在 `/content/results`：`eda_class_distribution.png`、`training_curves.png`、`misclassified.png`、`gradcam.png`、`results.json`。
- 如果只要交 PDF：Colab `File → Print → Save as PDF`，确保图表和 RESULTS 都在。

# 00 读题路由 —— EE8403 期末决策树入口

> **用法**：考场第一件事——把下面「通用读题块」连同题目原文贴给豆包让它归类，再查读题判断表跳到对应指南文件。两种用法任选：①逐块粘贴（推荐，最可控）；②登录豆包后把整个指南文件上传，对它说「按这个文件的步骤逐步执行」。全程只用**同一个豆包对话**（考试要提交完整 AI 对话日志，别开新会话、别删记录）。指南文件里每个【贴给豆包】块都是自包含提示词，整段复制即可。

## 考场时间轴（2 小时）

| 时间 | 动作 |
|---|---|
| 0–10 min | 读题 → 贴「通用读题块」让豆包归类 → 查下表定文件 |
| 10–20 min | 打开对应指南文件，把步骤A/B 的块贴给豆包；Colab 新建 notebook，数据读进来 |
| 20–90 min | 按步骤C/D 逐块拿代码、逐格运行；报错→把报错原文+所在格代码发回豆包：「修复，只改必要处」 |
| 90–105 min | 步骤E 调优 + 补齐题目要求的图表 |
| 105–120 min | 写 Method Discussion（各指南文件末尾「考点速记」可当素材）+ 导出完整 AI 对话日志 |

## 通用读题块（每场考试第一步）

> 【贴给豆包】我在参加机器学习课程（EE8403 机器学习在信号处理中的应用）的期末考试：开卷、允许用你、代码在 Google Colab 运行、不考数学推导。下面是题目原文：'''（把题目完整贴进来）'''。请只做三件事：1) 一句话判断任务类型（分类/聚类/回归/时间序列预测/降维可视化/序列标注HMM/语言模型/深度学习图像分类/概念论述）；2) 列出题目要求的所有交付物（图表、指标、讨论段落等）；3) 建议先做哪一步。先不要写代码。

## 读题判断表（题面特征 → 任务类型 → 指南文件）

| 题面出现这些特征 | 任务类型 | 去这个文件 |
|---|---|---|
| 图片数据集要分类；CNN/迁移学习/ResNet/数据增强/Grad-CAM/confusion matrix | 深度学习图像分类 | `../prepared/`（按 `../prepared/README.md` 的 5 步执行；全程示范见 `99_oxford_flowers.md`） |
| 带时间戳的数据要预测未来值（负荷/发电量/价格/需求/forecast） | 时间序列预测 | 先 `11_timeseries_stat.md` 出统计基线；题目要求 ML/深度学习、或基线不够好 → `12_timeseries_ml_dl.md` |
| 明说 平稳性/季节性/ACF/PACF/ARIMA/Holt-Winters/指数平滑 | 时间序列（统计） | `11_timeseries_stat.md` |
| 明说 特征工程/Lasso/SVR/XGBoost/LSTM/TCN/Seq2Seq | 时间序列（ML/DL） | `12_timeseries_ml_dl.md` |
| Markov/隐状态/HMM/Viterbi/后验概率/基因序列/掷硬币 | 概率序列模型 | `13_hmm_markov.md` |
| 语言模型/N-gram/注意力/Transformer/GPT/文本语料 | 语言模型 | `14_lm_transformer.md` |
| 没有标签、要分组/分群；k-means/层次聚类/基因表达分群/异常检测 | 聚类 | `15_clustering.md`（配 `16_dim_reduction.md` 画图） |
| 高维数据要压缩或可视化；PCA/t-SNE/UMAP/NMF | 降维与可视化 | `16_dim_reduction.md` |
| 表格数据预测数值（房价式例子）；给特征列要拟合/loss function | 回归 | `10_regression.md` |
| 表格数据做分类但不是图片；Logistic Regression | 分类（经典） | `10_regression.md`（步骤C 的 Logistic 部分） |
| 题面指名 决策树/随机森林/XGBoost/集成/GBDT/树模型 | 树模型 | `17_tree_ensemble.md` |
| SVD/奇异值/梯度泄露/联邦学习/隐私保护 | SVD 与联邦防御 | `18_svd_federated.md` |
| 天线/逆向设计/代理模型/学习率与 batch size 超参数 | 回归+CNN 或概念问答 | 代码 → `10_regression.md`（步骤C 的 CNN 变体块）；论述 → `70_concept_essay.md` |
| 开放式问答/深入分析/比较分析（无线通信/AIoT/电池/电力/智能电网），无代码要求 | 概念问答 | `70_concept_essay.md` |
| 都不像/看不懂 | 未归类 | 把豆包对「通用读题块」的回答发回来对照上表，走最接近的一行；再不行直接问豆包「这类题最稳妥的通用流程是什么」 |

## 文件清单（doubao_guide/）

| 文件 | 是什么 |
|---|---|
| `00_route.md` | 本文件：路由入口 |
| `01_coverage.md` | 覆盖表：12 份课件提取文本里的全部考点、出处与优先级 |
| `10_regression.md` | 线性/Logistic 回归全流程（含 CNN 代理模型变体） |
| `11_timeseries_stat.md` | 统计时间序列（平稳性/ARIMA/Holt-Winters） |
| `12_timeseries_ml_dl.md` | 时间序列 ML/DL（特征工程/Lasso/SVR/XGBoost/LSTM/TCN/Seq2Seq） |
| `13_hmm_markov.md` | Markov/HMM/Viterbi |
| `14_lm_transformer.md` | N-gram/注意力/Transformer |
| `15_clustering.md` | k-means/层次聚类 |
| `16_dim_reduction.md` | PCA/t-SNE/UMAP/NMF |
| `17_tree_ensemble.md` | 决策树/随机森林/XGBoost（点名补充的兜底） |
| `18_svd_federated.md` | SVD/Truncated SVD/联邦学习防御 |
| `70_concept_essay.md` | 概念问答模块（无线/AIoT/电池/电力/电网） |
| `99_oxford_flowers.md` | 例题走通示范（Oxford Flowers，检验本决策树的测试用例） |

> 深度学习图像分类不设单独指南文件——直接用 `../prepared/` 整包（主提示词、分轮脚本、预置代码 L1-L3、胶水单元格 C1-C12、报错对照、AI 日志模板，代码已过语法校验）。

> 依据：`cityU/EE8403/extracted_texts/`（12 份课件提取文本）与例题 `in_class_assignment_oxford_flowers.pdf`｜生成：2026-12-03

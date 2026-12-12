# 01 覆盖表 —— 12 份课件文本的考点清单与优先级

> **用法**：考前扫一遍确认没盲区；考场只当字典（干活去 `00_route.md` 跳转的指南文件）。「出处」的行号来自 `cityU/EE8403/extracted_texts/` 的提取文本，可回原文核对；讲次主题依据 `README_EE8403课程总结.md`。

## A. 考点家族 × 文件映射

| # | 考点家族 | 出处（提取文本:行号） | 频率 | 指南文件 |
|---|---|---|---|---|
| 1 | 线性回归与损失函数（平方误差、闭式解 w=(XᵀX)⁻¹Xᵀy、train/val/test 三划分） | L01:81-210（房价例子、Sum-of-Squares、推导、三划分） | 🔴 高（L01 大篇幅+例题要求 baseline） | `10_regression.md` |
| 2 | Logistic Regression 与多分类 | L01:336-438（Logistic、Multi-class、Ordinal 提及） | 🔴 高（经典分类代表） | `10_regression.md` |
| 3 | 回归评估指标 R²/RMSE/MAE | L06:269（案例值 R²=0.94、RMSE、MAE）；Week09:963-970（RMSE/MAE 公式） | 🔴 高（各任务通用） | `10_regression.md` |
| 4 | 时间序列统计方法（平稳性、季节性、ACF/PACF、ARIMA(p,d,q)、Holt-Winters、指数平滑、分解） | L02:41-108（Seasonality、Stationary、ARIMA 记号）；Week09:23-160（方法阶梯：指数平滑→Holt→Holt-Winters→ARIMA） | 🔴 高（两讲+Kaggle 项目一） | `11_timeseries_stat.md` |
| 5 | 时间序列 ML/DL（特征工程、Lasso、SVR、XGBoost/CART、LSTM、TCN、Seq2Seq+Quantile） | Week09:197-209（特征工程清单）、918-925（课程原 sklearn 接口）、200-258（XGBoost 逐轮加树）、289-540/828-898（TCN/Seq2Seq/LSTM 代码级内容）；L02:116-390（RNN/LSTM/GRU/Bi-LSTM/self-attention） | 🔴 高（Week09 有代码级内容） | `12_timeseries_ml_dl.md` |
| 6 | Markov/HMM/Viterbi/后验概率/CpG 岛 | L03:15-19、310-381（CpG 岛案例：dinucleotide 计数估 16 个条件概率）、675-698（哪个模型更好）、159（Bayes）、1019-1023（HMM 定义）、1275（硬币例子）、1752-2244（Viterbi，课程自带 Python 代码） | 🔴 高（L03 主体；你的 hw1 就是 Viterbi） | `13_hmm_markov.md` |
| 7 | 语言模型（N-gram/Markov 假设）、RNN 局限、self-attention/Transformer/GPT | L04-part1:17-87（N-gram 原理与「够吗」之问）、1118-1171（N-gram 类型/公式）；L02:520-737（self-attention 推导）、116-171（RNN 与梯度流） | 🟡 中高 | `14_lm_transformer.md` |
| 8 | 聚类（k-means、层次聚类、inter/intra-cluster、簇数歧义、离群/异常） | L04-part2:15-26、37-138（定义与 k 歧义）、141（anomaly detection）、200（Clusters & Outliers）；L01:85-89；L03:1049（无监督 binning） | 🔴 高（无监督核心+Kaggle 项目三基因表达） | `15_clustering.md` |
| 9 | 降维/可视化（PCA、t-SNE、UMAP、NMF） | L04-part2:21-28、536-538（分工口径：PCA 预处理、t-SNE/UMAP 可视化）、1080-1097（单细胞 PCA 案例）、8/1089（NMF parts-based）；L07:501-503（raw→PSD→spectrogram→t-SNE/PCA） | 🔴 高（与聚类/EDA 连用） | `16_dim_reduction.md` |
| 10 | 树模型（XGBoost/CART、GradientBoostingRegressor；决策树/随机森林为点名补充） | Week09:200-258（XGBoost 逐轮加树）、918-925（接口）、949（明示「不是 random forest」） | 🟡 中（课程正式内容是 XGBoost；决策树/随机森林是你点名的兜底） | `17_tree_ensemble.md` |
| 11 | SVD/Truncated SVD、梯度反转攻击、联邦学习防御（SVDefense/PriMask） | L08:82（gradient inversion）、898-917（SVD 定义与 truncated 式 W′=U′Σ′V′ᵀ）、924-987（SVDefense 流程）、1034（奇异值熵自适应阈值）、1173-1180（总结） | 🟡 中（概念为主，可能出小计算/论述） | `18_svd_federated.md` |
| 12 | CNN 代理模型/天线逆向设计（学习率分段衰减、batch=512、MSE、R²=0.94、BPSO/GA/SA、25 倍加速） | L05:753（Antenna Inverse Design 提及）；L06:181-330（CNN 架构 10×10→S11、超参数研究、Inverse Design Framework、优化算法对比） | 🟡 中（案例型；代码≈回归 CNN 变体，论述→概念模块） | `10_regression.md`（CNN 变体）+ `70_concept_essay.md` |
| 13 | 深度学习图像分类（EDA、baseline vs improved、迁移学习、数据增强、正则化、Grad-CAM、macro-F1、混淆矩阵、Method Discussion、AI 日志真实性） | 例题 `in_class_assignment_oxford_flowers.pdf` 全文；L01:718（Object Detection as Regression）；L06:181-186（CNN 定义） | 🔴 高（例题方向；期末若沿例题形态出，整场就是它） | `../prepared/`（整包）+ `99_oxford_flowers.md` |
| 14 | 概念问答模块（无线通信 ML、AIoT 感知 3C 挑战/自监督、AIoT 安全/联邦、电池运营 quantile RL/投标、电力系统稳定） | L05/L06（无线与天线）；L07:431-540（声学回声 SLAM、自监督 loop closure、t-SNE/PCA 流水线）；L08:82-1424（梯度反泄、联邦、SVDefense）；Week10:317-344（EBITDA 79.3%）、889-1224（quantile/actor-critic）；L11:1-50（50Hz/三相/同步稳定） | 🟡 中高（README 期末方案=每模块开放题；若真改代码考则退居次位） | `70_concept_essay.md` |

## B. 逐讲映射（12 份提取文本 → 考点家族）

| 提取文本 | 讲次主题 | 覆盖考点（A 表编号） |
|---|---|---|
| `EE8403-L01.txt` | 课程介绍与 ML 基础 | 1、2、8（聚类/嵌入入门）、13（检测/嵌入提及） |
| `EE8403-L02.txt` | 时间序列预测基础 + RNN | 4、5（RNN/LSTM/GRU/Bi-LSTM）、7（self-attention） |
| `EE8403-L03.txt` | 概率模型与生物信息学 | 6（Markov/CpG/HMM/Viterbi/Bayes）、8（无监督 binning）、7（Transformer 提及） |
| `EE8403-L04-part1.txt` | 语言模型 | 7 |
| `EE8403-L04-part2.txt` | 无监督学习 | 8、9 |
| `EE8403-L05.txt` | 无线通信中的 ML（上） | 12（天线逆向设计提及）、14 |
| `EE8403-L06.txt` | 无线通信中的 ML（下） | 3、12（CNN 代理模型主体） |
| `EE8403_L07.txt` | AIoT 感知与适应 | 9（t-SNE/PCA 特征流水线）、14（自监督/回声 SLAM） |
| `EE8403_L08.txt` | AIoT 安全、可靠性与隐私 | 11、14 |
| `Week 09 Time Series Forecasting in Smart Grid.txt` | 智能电网时间序列预测 | 3、4、5、10 |
| `Week 10 Revenue Streams Analysis....txt` | 智能电池运营收益流 | 14（quantile RL/市场机制） |
| `EE8403_L11.txt` | 电力系统稳定与控制 | 14 |

## C. 边界与实话（防编造，答题口径以证据为准）

- **KNN 在 12 份文本中零出现**（已逐词 grep 核实）。考试真考 KNN 时走 `10_regression.md` 的流程，让豆包把模型换成 `KNeighborsClassifier` 即可；但别在论述里说课程讲过 KNN。
- **决策树/随机森林**：课程文本中只有 Week09 的 XGBoost/CART 与 `GradientBoostingRegressor` 痕迹，且 949 行明确写着那不是 random forest。`17_tree_ensemble.md` 是你点名准备的通用兜底。
- **perplexity 等未核实的指标词**：12 份文本里没有检索到，`14_lm_transformer.md` 因此改用「top-1 命中率+对数似然」，别在答案里硬造课程没讲的指标。
- **深度学习唯一成套代码资产是 `../prepared/`**（已过 py_compile）：主提示词、分轮脚本 R0-R8、L1-L3 代码模板、C1-C12 胶水单元格、报错对照、AI 日志模板——图像分类路线直接用它，本决策树不重写。
- 优先级推测依据：`README_EE8403课程总结.md` 记载的期末方案（每模块一开放题、深入一个或比较两个、交完整 AI 日志）+ 例题形态（AI 辅助 Colab 代码考）+ 各讲篇幅与 Kaggle 三个项目选项（太阳能预测/传感器行为检测/基因表达）。

> 生成：2026-12-03｜行号以 `extracted_texts/` 当前版本为准

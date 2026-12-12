# 16 降维与可视化（PCA/t-SNE/UMAP/NMF）—— 考场流程

> **用法**：按步骤顺序把每个【贴给豆包】块整段复制到**同一个豆包对话**；代码贴进 Google Colab 逐格运行；报错→报错原文+所在格代码发回豆包：「修复，只改必要的地方」。全程保留对话记录（考试要交 AI 对话日志）。

## 适用场景（什么时候用本文件）

- 题面：高维数据要**压缩、去冗余或可视化**；关键词 PCA、t-SNE、UMAP、NMF、dimensionality reduction、embedding 可视化；或聚类/分类任务要求先压缩特征。
- 课程出处：L04-part2:21-28（PCA=线性降维、t-SNE/UMAP=非线性可视化、NMF=parts-based decomposition）；L04-part2:536-538（分工口径原文：**PCA for preprocessing，UMAP / t-SNE for visualization**）；L04-part2:1080-1097（单细胞案例：PCA 把细胞谱投到 2 维按基因表达着色）；L04-part2:8、1089（NMF 分析基因表达谱、non-negative factors）；L07:501-503（AIoT 特征流水线：raw data → PSD → spectrogram → t-SNE/PCA）。
- 不适用：有监督预测（→ `10_regression.md`）；要分组但没要求压缩（→ `15_clustering.md`，通常先 15 后 16）。

## 问题→解决方案流程

### 步骤A｜读数据
判断：高维矩阵（样本×特征）；检查是否非负（决定能不能用 NMF）。

> 【贴给豆包】我在 Google Colab 做考试题：高维数据的降维与可视化。数据 __（文件/路径），约 __样本×__特征。请给我一个单元格：读成 numpy 数组/df，打印 shape、缺失统计、每列 min/max（判断是否全非负）。只要代码。

### 步骤B｜清洗
判断：PCA 前必须标准化；NMF 要保留非负的原始数据副本。

> 【贴给豆包】接上。请给我一个单元格：1) 删/填缺失；2) StandardScaler 标准化（PCA 前必须，否则大方差特征主导主成分）；3) 打印标准化后均值≈0、方差≈1 的验证；4) 另存一份**未标准化的非负原始矩阵**副本（若全非负，NMF 用它——课程 L04-part2 的基因表达就是非负数据）。

### 步骤C｜建模（model.fit）
判断：按课程口径分工——PCA 做预处理压缩，t-SNE/UMAP 做可视化。

> 【贴给豆包】接上。请给我三个单元格：单元格1：sklearn PCA fit 到较多主成分，画 explained_variance_ratio_ 累计曲线，打印保留 80% 与 90% 方差所需的主成分数（课程口径：PCA for preprocessing）；单元格2：t-SNE 投 2 维并画散点图（perplexity=30，注明它只用于可视化）；单元格3：UMAP 投 2 维并画散点图（先在 Colab 运行 %pip install -q umap-learn，再 from umap import UMAP）。

### 步骤D｜评估
判断：PCA 看解释方差；t-SNE/UMAP 看簇结构是否可分。

> 【贴给豆包】接上。请给我一个单元格：1) 打印 PCA 前 2 个主成分的解释方差占比；2) 把 PCA / t-SNE / UMAP 三张 2D 散点并排画：有标签列就按 __ 着色，没有标签就用 `15_clustering.md` 得到的簇标签着色；3) 三行 markdown：三种方法各展示了什么结构、线性与非线性方法的差异原因、本题交付选哪种图。

### 步骤E｜调优
判断：先动 PCA 的主成分数（下游任务受益），再调 t-SNE 的 perplexity；非负数据可上 NMF。

> 【贴给豆包】接上。请给我改进：1) perplexity 取 5/30/50 三档对比 t-SNE 形态；2) 用 PCA 前 k 个主成分作为新特征接一个下游模型/聚类，对比原始特征的效果（体现「PCA for preprocessing」）；3) 若数据非负：sklearn NMF（n_components=k）分解，components_ 当「部件」，打印每个部件的 top 特征（课程口径：parts-based decomposition，基因表达谱分组就用它）；一次只给一个改进的完整代码。

## 考点速记（写 Method Discussion 用）

- 分工口径（L04-part2:536-538，可直接引用）：PCA 用于预处理（线性、解释方差、去冗余），UMAP/t-SNE 用于可视化（非线性、保留邻域结构）。
- PCA：找方差最大的正交方向；主成分数用累计解释方差（80%/90%）定；PCA 前要标准化。
- t-SNE：把高维中的「邻居关系」映射到 2D，适合展示簇结构；perplexity 大致是「考虑的邻居数」，影响形态。
- NMF：非负矩阵分解，因子非负、可解释为「部件」（L04-part2:27-28、1089）；基因表达数据天然非负，是课程的典型用例。
- 课程流水线案例（L07:501-503）：raw data → PSD → spectrogram → t-SNE/PCA——AIoT 里用降维可视化证明「不同位置的回声特征可分」。
- 与聚类连用的叙事：先 `15_clustering.md` 得到簇标签，再降维画图验证分群合理性——两文件配合就是完整的无监督分析故事。

> 依据：`cityU/EE8403/extracted_texts/`（L04-part2、L07，行号见 `01_coverage.md`）｜生成：2026-12-03

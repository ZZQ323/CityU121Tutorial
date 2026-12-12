# 15 聚类（k-means/层次聚类）—— 考场流程

> **用法**：按步骤顺序把每个【贴给豆包】块整段复制到**同一个豆包对话**；代码贴进 Google Colab 逐格运行；报错→报错原文+所在格代码发回豆包：「修复，只改必要的地方」。全程保留对话记录（考试要交 AI 对话日志）。

## 适用场景（什么时候用本文件）

- 题面给**没有标签**的数据，要**分组/分群/发现结构**：基因表达分群、单细胞转录组分群、新闻分组、异常检测（离群点）。
- 出现关键词：clustering、unsupervised、k-means、hierarchical clustering、分群、组数未知。
- 课程出处：L01:85-89（Clustering Data/News、Embedding 入门）；L04-part2:37-138（聚类问题定义：簇内成员相近、簇间不相似；inter-cluster 距离最大化、intra-cluster 最小化；「该分几簇」本身有歧义——Four/Two/Six Clusters；目标函数与图聚类视角）；L04-part2:15-26（k-means、hierarchical clustering、基因 heatmap 聚类、单细胞簇可视化）；L04-part2:141（anomaly detection）、200（Clusters & Outliers）；L03:1049（无监督 contig binning）；L07（对回声特征做 clustering 清洗 loop closure 候选）。Kaggle 课程项目三（基因表达生物信息学）就是聚类+降维任务。
- 不适用：有标签的预测（→ `10_regression.md`）；只要求压缩/可视化（→ `16_dim_reduction.md`，两者常连用：先聚类标签、再降维画图）。

## 问题→解决方案流程

### 步骤A｜读数据
判断：确认是「样本×特征」矩阵（基因表达：行=样本/细胞，列=基因）。

> 【贴给豆包】我在 Google Colab 做考试题：无监督聚类。数据 __（文件/路径），是样本×特征的矩阵（如基因表达表）。请给我一个单元格：读成 df，打印 shape、head()、各列缺失数与方差概况；对数值列画 boxplot 看量纲差异。只要代码。

### 步骤B｜清洗
判断：聚类前必须标准化，否则大量纲特征会主导距离——这是常见追问点。

> 【贴给豆包】接上。请给我一个单元格：1) 删除全空行/列，缺失值用列中位数填充；2) 类别列按题目要求 one-hot 或删除；3) StandardScaler 标准化全部特征；4) 打印标准化后的 shape 与前 3 行。

### 步骤C｜建模（model.fit）
判断：课程 L04-part2 的两条主线就是 k-means 与 hierarchical clustering；k 用肘部法 + silhouette 定参考值。

> 【贴给豆包】接上。请给我两个单元格：单元格1：sklearn KMeans 对 k=2..10 逐个 fit，记录 inertia 与 silhouette_score，画肘部图和 silhouette 曲线，打印建议的 k；单元格2：用建议的 k 重建 KMeans 并输出每个样本的簇标签；再用 AgglomerativeClustering（层次聚类）跑同一个 k，输出标签，并计算两种方法标签的一致性（adjusted rand score）。

### 步骤D｜评估
判断：无标签任务没有 accuracy，用 silhouette + 结构可视化 + 簇画像。

> 【贴给豆包】接上。请给我一个单元格：1) 两个模型的 silhouette_score 对比；2) 用 PCA 把数据投到 2 维画散点、按簇着色（两个模型的标签各画一张）；3) 每个簇打印：样本数、各特征均值的 top/bottom 项（簇画像）；4) 三行 markdown：划分依据、两法是否一致、离群样本在哪里（课程 L04-part2 专门有 Clusters & Outliers 一页）。

### 步骤E｜调优
判断：先动 k 和距离/连接方式，再考虑换算法（DBSCAN 找离群）。

> 【贴给豆包】接上。请给我改进：1) k 加减 1 对比 silhouette；2) 层次聚类换 linkage（ward/average/complete）对比；3) 若题目提异常检测，用 DBSCAN 或「到最近质心距离 top 1%」标出离群样本并画图；4) 一次只给一个改进的完整代码。

## 考点速记（写 Method Discussion 用）

- 聚类定义（L04-part2:53-66，可直接引用）：簇内成员相互接近（intra-cluster 距离最小化），簇间成员不相似（inter-cluster 距离最大化）。
- 「该分几簇」是固有的歧义问题（L04-part2:67-75：同一份数据 Two/Four/Six Clusters 都成立）→ 肘部法与 silhouette 只是参考，最终 k 要结合业务含义（比如基因的功能分组）说明。
- 课程应用案例：基因表达 heatmap 聚类、单细胞免疫细胞群发现（L04-part2:20-26）、无监督 contig binning（L03:1049）、AIoT 回声特征聚类清洗候选（L07）。
- 聚类前标准化的理由：k-means 用欧氏距离，量纲大的特征会主导结果。
- 层次聚类的优势：不需要预设 k、能看树状结构（dendrogram）；劣势：大数据量慢。

> 依据：`cityU/EE8403/extracted_texts/`（L04-part2、L01、L03、L07，行号见 `01_coverage.md`）｜生成：2026-12-03

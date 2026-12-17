# 17 树模型（决策树/随机森林/XGBoost）—— 考场流程

> **用法**：按步骤顺序把每个【贴给豆包】块整段复制到**同一个豆包对话**；代码贴进 Google Colab 逐格运行；报错→报错原文+所在格代码发回豆包：「修复，只改必要的地方」。全程保留对话记录（考试要交 AI 对话日志）。

## 适用场景（什么时候用本文件）

- 题面**指名**：决策树（Decision Tree）、随机森林（Random Forest）、XGBoost、Gradient Boosting、GBDT、集成学习（ensemble）、feature importance；或表格数据上想要一个比线性模型更强的「improved model」来和基线对比。
- 课程出处（如实标注）：12 份课件文本中，树模型的正式内容集中在 Week09——XGBoost（200-258 行：**每轮新增一棵 CART 回归树、学习率 γ 控制增量、多树累加**）与 sklearn 接口 `GradientBoostingRegressor`（918-925 行，课程原 import）；Week09:949 还特意写明「rfc 只是变量名，这里装的是 LassoCV，**不是 random forest**」。
- ⚠️ 诚实提醒：**决策树/随机森林在课程文本里没有正式讲授**（上面那处甚至是「不是随机森林」的反例）。本文件是你点名准备的 sklearn 通用兜底——作为「improved model」完全可用，但答题/写讨论时别把它们说成课程重点，课程正统口径是 XGBoost。
- 不适用：课程正统路线优先——时间序列（→ `11`/`12`）、图片（→ `../prepared/`）、纯线性回归题（→ `10_regression.md`）。

## 问题→解决方案流程

### 步骤A｜读数据
判断：表格数据（分类或回归目标）。

> 【贴给豆包】我在 Google Colab 做考试题：表格数据的树模型任务。数据 __，目标列 __，任务类型是【分类/回归】。请给我一个单元格：读成 df，打印 shape、head()、dtypes、缺失统计。只要代码。

### 步骤B｜清洗
判断：树模型对量纲不敏感（不用标准化），但缺失和类别列要处理。

> 【贴给豆包】接上。请给我一个单元格：1) 数值列缺失用中位数、类别列用众数填充；2) 类别列 one-hot（pd.get_dummies）；3) 按 60/20/20 划分 train/val/test（random_state=42）并打印 shape。树模型不需要标准化，别加 StandardScaler。

### 步骤C｜建模（model.fit）
判断：从单棵决策树到集成，正好构成「基线 → 改进」的对比故事。

> 【贴给豆包】接上。请给我三个单元格，每个跑一个模型并在验证集打印指标（分类：accuracy/macro-F1；回归：R²/RMSE）：单元格1：DecisionTreeClassifier 或 DecisionTreeRegressor（max_depth=5）——单棵决策树基线；单元格2：RandomForestClassifier 或 RandomForestRegressor（n_estimators=200, random_state=42）——bagging 集成；单元格3：GradientBoostingClassifier 或 GradientBoostingRegressor——课程 Week09 用的就是这家的 sklearn 接口；若 Colab 里 %pip install -q xgboost 成功，再跑 XGBClassifier/XGBRegressor 对比。

### 步骤D｜评估
判断：指标排名 + 特征重要性 + 与线性基线对比（若做过 `10_regression.md`）。

> 【贴给豆包】接上。请给我一个单元格：1) 各模型在测试集的最终指标并排名；2) 画随机森林 feature_importances_ 的 top 15 条形图；3) 用 sklearn plot_tree 画决策树前 3 层；4) 三行 markdown：哪个模型最好、重要特征是否合理、树模型相对线性基线的优势（能抓非线性交互、可解释 feature importance）。

### 步骤E｜调优
判断：小网格即可，考场时间宝贵。

> 【贴给豆包】接上。最好指标是 __（贴运行输出）。请给我改进：1) 对 max_depth（3/5/10）、n_estimators（100/200/400）、learning_rate（0.05/0.1/0.2）做小网格，5 折交叉验证选优；2) 若题目问「XGBoost/GBDT 怎么工作」，请帮我按课程 Week09 的口径写两句：每轮新增一棵 CART 回归树修正上一轮预测，学习率控制每步增量，多树累加得最终输出；3) 一次只给一个改进的完整代码。

## 考点速记（写 Method Discussion 用）

- 课程正统口径（Week09:200-258，可直接引用）：XGBoost 逐轮加树——ŷ⁽ᵐ⁾ = ŷ⁽ᵐ⁻¹⁾ + γ·fₘ(x)，fₘ 是该轮新增的 CART 回归树，γ 是学习率（控制增量），最终输出是多树累加。
- 课程代码接口（Week09:918-925）：`from sklearn.ensemble.gradient_boosting import GradientBoostingRegressor`（课程还提醒：注意实际库版本的 import 路径）。
- 决策树：按特征阈值递归切分空间；max_depth 控制复杂度、防过拟合。
- 随机森林：多棵树 + 随机特征子集（bagging），抗过拟合；feature_importances_ 提供可解释性。
- 诚实定位：文本证据表明课程没有正式讲随机森林（Week09:949 明确「不是 random forest」）；把它写成「通用 sklearn 集成方法」，把 XGB/GBDT 写成「课程 Week09 用于负荷预测的方法」。

> 依据：`cityU/EE8403/extracted_texts/`（Week09，行号见 `01_coverage.md`）｜生成：2026-12-03

# 12 时间序列 ML/DL（特征工程/Lasso/SVR/XGBoost/LSTM/TCN/Seq2Seq）—— 考场流程

> **用法**：按步骤顺序把每个【贴给豆包】块整段复制到**同一个豆包对话**；代码贴进 Google Colab 逐格运行；报错→报错原文+所在格代码发回豆包：「修复，只改必要的地方」。全程保留对话记录（考试要交 AI 对话日志）。

## 适用场景（什么时候用本文件）

- 题面是时间序列预测，但**指名要求**机器学习（特征工程、Lasso、SVR、XGBoost）或深度学习（RNN/LSTM/TCN/Seq2Seq）；或统计模型（`11_timeseries_stat.md`）效果不够、数据量大、需要外部特征（天气、日历等）。
- 课程出处：Week09:197-209（特征工程：滞后值/窗口统计/季节特征/类别编码）、918-925（课程原代码接口：`from sklearn.linear_model import LassoCV`、`from sklearn.svm import SVR`、`GradientBoostingRegressor`）、200-258（XGBoost：每轮加一棵 CART 回归树、学习率控制增量）、289-540 与 828-898（TCN 因果卷积/膨胀卷积/残差、Seq2Seq+Quantile、LSTM 对比）；L02:116-390（RNN、LSTM 门控、GRU、Bi-LSTM、为什么用 RNN 做时间序列）。
- 不适用：纯统计题（ARIMA/Holt-Winters → `11_timeseries_stat.md`）；非时序表格（→ `10_regression.md`）。

## 问题→解决方案流程

### 步骤A｜读数据
判断：同统计路线，先读进来画图。

> 【贴给豆包】我在 Google Colab 做考试题：时间序列预测（数据文件 __，时间列 __，目标列 __，外部特征列有 __）。请给我一个单元格：pandas 读取、时间列 parse_dates 并 set_index、按时间排序；打印 df.head()、df.shape、采样频率；把目标列整条画出来。只要代码。

### 步骤B｜清洗与特征工程
判断：ML 做时间序列的核心就是特征工程——把「历史」变成「每行特征」（课程 Week09 的原话清单：lag 值与窗口统计、季节特征、滞后特征、类别编码）。

> 【贴给豆包】接上。请给我一个单元格做「特征工程」（课程 Week09 的做法）：1) 滞后特征 lag1、lag24（或按数据频率的 lag __）；2) 滚动窗口统计：窗口均值、窗口标准差；3) 时间特征：小时、星期几、月份（从 index 提取）；4) 有外部特征列就一并保留，类别列 one-hot；5) 每行特征对齐「未来第 h 步的目标值」，删除对不齐的行；6) 打印特征表 shape 与列名。按时间顺序前 80/后 20 切分，不许 shuffle，特征用 StandardScaler（只在训练集 fit）。

### 步骤C｜建模（model.fit）
判断：先跑 ML 三件套（课程原接口），快且稳；题目要深度学习再上 LSTM/TCN 块。深度学习训练控制在 20 epoch 内。

> 【贴给豆包】接上。请给我一个单元格：用课程 Week09 同款 sklearn 接口跑三个模型并对比：LassoCV()、SVR()、GradientBoostingRegressor()，各自 fit 后在测试集打印 RMSE/MAE 并排名。代码可直接跑。

> 【贴给豆包】（题目要求深度学习时用）接上。请给我 PyTorch 代码：1) 用滑动窗口把序列切成 (样本数, 窗口长, 特征数) 的 3D 张量（训练/测试按时间切分后再开窗口，避免泄漏）；2) LSTM 模型（1-2 层，hidden_size=64）；3) Adam(lr=0.001)，最多 20 epoch，每 epoch 打印 train/val loss；4) 测试集打印 RMSE/MAE，并与 sklearn 最好的结果做一行对比。若题目指名 TCN（课程 Week09：因果卷积不看未来、膨胀卷积扩大感受野、残差连接），把模型换成 3-6 层 TemporalBlock 风格的 TCN（kernel=2、dropout=0.2、dilation 按 2 的幂），其余不变。

### 步骤D｜评估
判断：RMSE/MAE；题目若要多个预测尺度（日/周），分别评估列表——「多尺度聚合级别的负荷预测」是 Week09 的应用点。

> 【贴给豆包】接上。请给我一个单元格：1) 测试集真值与最好模型预测画同一张图（后 20% 区域放大一张小图）；2) 打印 RMSE、MAE；若题目要求多个时间尺度（如 day-ahead / week-ahead），按尺度分别打印指标并列表；3) 三行 markdown：哪个模型最好、误差集中在什么时段、可能原因。

### 步骤E｜调优
判断：优先修特征，其次调模型；深度学习用早停。

> 【贴给豆包】接上。当前最好 RMSE 是 __（贴输出）。请给我改进：1) 增/删滞后特征或窗口长度；2) 早停（EarlyStopping，patience=3）；3) 学习率调度（ReduceLROnPlateau）；4) XGBoost 话术检查：它每轮新增一棵 CART 回归树、用学习率控制增量修正，若题目问「XGBoost 怎么工作」请帮我按这个口径写两句解释。一次只给一个改进的完整代码。

## 考点速记（写 Method Discussion 用）

- ML 做时间序列的关键是特征工程（Week09:197-209）：滞后值、窗口统计、季节特征（小时/星期/月份）、类别编码——模型本身反而是常规回归。
- 课程原接口（Week09:918-925）：LassoCV（带交叉验证的 Lasso）、SVR（ε 带内不罚）、GradientBoostingRegressor（梯度提升回归）。
- XGBoost（Week09:200-258）：预测 = 上一轮预测 + γ·新树(x)，逐轮加 CART 回归树修正，学习率 γ 控制每步增量。
- LSTM（L02:190-202）：门控单元解决 vanilla RNN 的梯度消失，适合长序列；GRU 是更少门的替代（L02:347-356）；Bi-LSTM 前后双向（L02:330）。
- TCN（Week09:393-446）：因果卷积（只用过去）+膨胀卷积（感受野指数扩大）+残差连接；课程代码默认 6 个 TemporalBlock、kernel=2、dropout=0.2（Week09:881-898）。
- Seq2Seq + Quantile（Week09:498）：编码器-解码器输出分位数，给出预测分布而非单点。
- ML 方法的优点/局限（Week09「Advantages and limitations」）：能吃更多数据和人工特征、部分结构可解释；但依赖特征工程、缺失时序关系，复杂依赖要上深度学习。

> 依据：`cityU/EE8403/extracted_texts/`（Week09、L02，行号见 `01_coverage.md`）｜生成：2026-12-03

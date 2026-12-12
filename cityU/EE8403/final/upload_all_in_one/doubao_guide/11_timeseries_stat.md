# 11 统计时间序列（平稳性/ARIMA/Holt-Winters）—— 考场流程

> **用法**：按步骤顺序把每个【贴给豆包】块整段复制到**同一个豆包对话**；代码贴进 Google Colab 逐格运行；报错→报错原文+所在格代码发回豆包：「修复，只改必要的地方」。全程保留对话记录（考试要交 AI 对话日志）。

## 适用场景（什么时候用本文件）

- 题面给**按时间排序的观测值**（带时间戳的 CSV），要**预测未来的数值**：负荷预测、光伏输出预测、发电量、价格、需求。
- 出现关键词：forecast、时间序列、平稳性（Stationary）、季节性（Seasonality）、Trend、ACF/PACF、ARIMA(p,d,q)、Holt-Winters、指数平滑、分解（decomposition）。
- 课程出处：L02:41-108（Seasonality/Trend+Seasonality 定义、Stationary Series、为什么关心平稳性、ARIMA(p,d,q) 记号）；Week09:23-160（季节性/平稳性识别、简单指数平滑→Holt→Holt-Winters→ARIMA 的方法阶梯）。
- 什么时候升级到 `12_timeseries_ml_dl.md`：题目明说用 ML（Lasso/SVR/XGBoost）或深度学习（LSTM/TCN/Seq2Seq）；数据量大、有外部特征（天气等）；或统计基线效果不够且时间允许。

## 问题→解决方案流程

### 步骤A｜读数据
判断：确认时间列和目标列；必须按时间排序。

> 【贴给豆包】我在 Google Colab 做考试题：时间序列预测。数据文件 __，时间列 __，目标列 __。请给我一个单元格：1) pandas 读取，时间列 parse_dates 并 set_index，按时间排序；2) 打印 df.head()、df.shape、起止时间与采样频率；3) matplotlib 把整条序列画出来（标题注明单位和频率）。只要代码。

### 步骤B｜清洗与诊断（平稳性/季节性）
判断：先看图再定量；诊断结论直接决定 ARIMA 的 p/d/q。

> 【贴给豆包】接上。请给我一个单元格做「平稳性与季节性诊断」：1) 画滚动均值和滚动标准差（窗口取一个周期，如 24）；2) 用 statsmodels 的 seasonal_decompose 分解 trend/seasonal/residual 并画图；3) 用 plot_acf、plot_pacf 画 ACF/PACF（lags=40）；4) 打印结论模板：数据【有/无】明显趋势、【有/无】周期（约 __），差分阶数 d 初判 __（PACF 截尾阶数→p，ACF 截尾阶数→q）。代码可直接跑。

### 步骤C｜建模（先基线，再主模型）
判断：时间序列**禁止随机打乱**，必须按时间前 80% 训练、后 20% 测试；先跑一个 naive 基线，再上主模型——「baseline vs improved」正是例题评分点。

> 【贴给豆包】接上。时间序列按时间顺序前 80% 训练、后 20% 测试，不许 shuffle。请给我两个单元格：单元格1=基线：季节性 naive（预测值=上一个周期同位置的值）或简单指数平滑 SimpleExpSmoothing；单元格2=主模型，按诊断结果二选一：有明显趋势+季节→Holt-Winters（statsmodels ExponentialSmoothing，additive seasonal，季节周期 m=__）；否则 ARIMA(p,d,q)（statsmodels ARIMA，p/q 用诊断结论）。都在测试集上做预测，打印前 5 个预测值对照真值。

### 步骤D｜评估
判断：课程 Week09 的误差指标就是 RMSE 和 MAE，直接对齐。

> 【贴给豆包】接上。请给我一个单元格：1) 把测试集真值与基线、主模型预测画在同一张图；2) 打印两个模型的 RMSE、MAE（课程 Week09 的预测误差指标就是这两个）；3) 打印主模型相对基线的提升百分比；4) 三行 markdown 总结：趋势/季节捕捉情况、哪个模型好、为什么。

### 步骤E｜调优
判断：小步改参数，用同一测试集对比。

> 【贴给豆包】接上。当前最好 RMSE 是 __（贴运行输出）。请给我改进：1) 对 ARIMA 尝试 (p±1, d, q±1) 小网格，按测试集前的最后一段验证窗口选优；2) 若季节性强，改用 SARIMAX 加季节项；3) 一次只给一个最优先改的完整代码，跑完我贴结果回来。

## 考点速记（写 Method Discussion 用）

- 平稳性 Stationary Series：均值和方差恒定（L02:59-71）；很多模型要求平稳，不平稳就差分。
- 季节性 Seasonality：固定间隔重复出现的成分；Trend + Seasonality 叠加是常见形态（L02:41-52）。
- ARIMA(p,d,q)：p=自回归阶、d=差分阶、q=滑动平均阶（L02:108）；ACF/PACF 帮助定阶。
- 方法阶梯（Week09:81-96）：简单指数平滑（近期权重高）→ Holt（加趋势）→ Holt-Winters（加季节项）→ ARIMA。
- 统计方法的优点/局限（Week09「Advantages and Limitations」原文）：结构直观、仅靠历史序列就能建线性基线；但难以纳入丰富外部特征与非线性关系，长期预测依赖趋势/季节假设。
- 切分纪律：时间序列不能 shuffle，只能按时间前后切——写进 Method Discussion 是加分点。
- 若被问「为什么先做基线」：例题评分就要求 baseline 与 improved 对比并解释差异。

> 依据：`cityU/EE8403/extracted_texts/`（L02、Week09，行号见 `01_coverage.md`）｜生成：2026-12-03

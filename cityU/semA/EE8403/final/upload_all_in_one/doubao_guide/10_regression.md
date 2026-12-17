# 10 回归与经典分类 —— 考场流程

> **用法**：考场时按步骤顺序，把每个【贴给豆包】块整段复制到**同一个豆包对话**；豆包给的代码贴进 Google Colab 逐格运行；报错就把红色报错原文+所在格代码发回豆包：「修复这个错误，只改必要的地方」。全程保留对话记录（考试要交 AI 对话日志）。

## 适用场景（什么时候用本文件）

- 题面给**表格数据**（CSV/Excel、若干特征列），要**预测一个数值**（房价式：Living area + bedrooms → price），或要**分类但不是图片**（垃圾邮件过滤、传感器行为检测式）。
- 出现关键词：Regression、Linear Regression、Logistic Regression、loss function、R²/RMSE/MAE、baseline、过拟合/正则化、validation set。
- 课程出处：L01:81-210（回归动机、平方误差损失、闭式解 w=(XᵀX)⁻¹Xᵀy、train/val/test 三划分）、L01:336-438（Logistic Regression 与 multi-class）；指标见 L06:269（R²=0.94/RMSE/MAE 案例）与 Week09:963-970（RMSE/MAE 公式）。
- 变体适用：题面要**用 CNN/深度学习从结构矩阵预测性能向量**（课程 L06 天线逆向设计：10×10 几何矩阵→S11 向量），步骤A/B 照常，步骤C 换「CNN 变体」贴块。
- 不适用：带时间戳要预测未来（→ `11_timeseries_stat.md` / `12_timeseries_ml_dl.md`）；图片分类（→ `../prepared/`）；无标签分组（→ `15_clustering.md`）。

## 问题→解决方案流程

### 步骤A｜读数据
判断：数据在哪——本地 CSV/Excel 上传到 Colab、题目内嵌小表、还是外部链接。

> 【贴给豆包】我在 Google Colab 做考试题：表格数据的回归/分类任务。数据文件是 __（文件名或 Colab 里的路径，如 /content/xxx.csv）__。请给我一个可直接运行的单元格：1) 用 pandas 读成 df；2) 依次打印 df.shape、df.head()、df.dtypes、df.isna().sum()；3) 用 matplotlib 对目标列 __（列名）__ 画直方图。只要代码和简短注释，不要长篇解释。

### 步骤B｜清洗
判断：有没有缺失、类别列、量纲差异；划分 train/val/test（L01 的三划分本身就是考点：训练学参数、验证选模型、测试做最终估计）。

> 【贴给豆包】接上一题。请给我一个单元格：1) 打印各列缺失统计；缺失少的数值列用中位数填充、类别列用众数填充，缺失超过一半的列直接删除并打印删了哪些；2) 对类别型（object）列做 one-hot 编码（pd.get_dummies）；3) 按 60/20/20 划分 train/validation/test（random_state=42），打印三份 shape；4) 用 StandardScaler 标准化特征（scaler 只在训练集上 fit，再 transform 验证/测试集）。给完整代码。

### 步骤C｜建模（model.fit）
判断：回归→LinearRegression 基线；分类→LogisticRegression 基线；题目指名深度学习/CNN 代理模型→用下面的 CNN 变体块。先跑基线，再谈改进。

> 【贴给豆包】接上。任务是【回归：预测 __ ／ 分类：判断 __】。请给我一个单元格：用 sklearn 建基线模型并 fit——回归用 LinearRegression，分类用 LogisticRegression(max_iter=1000)；在验证集上预测并打印指标：回归打印 R²、RMSE、MAE；分类打印 accuracy 和 classification_report。代码要能直接跑。

> 【贴给豆包】（仅当题目要求深度学习/CNN 代理模型时用）接上。题目要求用深度学习替代线性模型（类似课程天线逆向设计案例：输入结构矩阵、输出性能向量，CNN 用小卷积核捕捉局部模式）。请给我 PyTorch 代码：2-3 个卷积层（BatchNorm+ReLU）+1-2 个全连接层，MSE 损失，Adam 优化器；学习率分段衰减 0.01→0.001→0.0005（课程 L06 的超参数结论：太大震荡、太小收敛慢）；batch_size=512（课程结论：太小噪声大、太大易陷局部最优）；训练不超过 30 个 epoch，每 epoch 打印训练/验证损失；最后在验证集打印 R²/RMSE/MAE。数据假设为 numpy 数组 X（N×H×W）和 y（N×输出维）。可直接运行。

### 步骤D｜评估
判断：题目要什么指标就打什么指标；图表（散点/残差/混淆矩阵）尽量都出。

> 【贴给豆包】接上。请给我一个单元格：1) 在测试集上重新评估并打印最终指标（回归：R²/RMSE/MAE；分类：accuracy/macro-F1/classification_report）；2) 回归画「预测值 vs 真实值」散点图和残差图；分类画混淆矩阵热力图，类别多就另取错误最多的前 5 类单独分析；3) 用三行 markdown 总结：指标是多少、哪些样本错得最多、可能原因。不要编造数字，一切以代码输出为准。

### 步骤E｜调优
判断：时间还多才做；一次只改一处，改完重跑对比。

> 【贴给豆包】接上。当前基线指标是 __（把运行输出原样贴回）__。请按优先级给我改进：1) 特征工程（多项式特征/交互项/删除低方差列）；2) 正则化对比（Ridge / Lasso——Lasso 的 L1 惩罚会把部分系数压成 0，对应课程 Week09 的稀疏系数概念，答题可以引用）；3) 5 折交叉验证选模型。一次只给一个改进的完整代码，跑完我把结果贴回来再决定下一步。

## 考点速记（写 Method Discussion 用）

- 损失函数：平方误差 Sum-of-Squares Error（L01），拟合=最小化损失；闭式解 w=(XᵀX)⁻¹Xᵀy（L01 推导，认识即可，不考手推）。
- 三划分（L01:100-116）：Training 学参数 / Validation 选模型与正则强度 / Test 最终无偏估计，测试集估计通常比验证集差。
- Logistic Regression（L01:336-438）：分类版线性模型；multi-class logistic regression 处理多类。
- 指标口径：R² 越接近 1 越好，RMSE/MAE 越小越好（L06:269 的案例值 R²=0.94、RMSE=0.35dB、MAE=0.28dB 可作量级参照）。
- 过拟合→正则化：L1(Lasso) 产生稀疏解、L2(Ridge) 缩小系数（Week09:217）。
- 超参数话术（L06:231-268）：学习率过大在最优值附近震荡、过小收敛慢→分段衰减折中；batch_size 过小统计特征不稳、过大易陷局部最优→取 512。
- AI-Agent Reflection 素材：豆包给的基线先验证 shape 与缺失值，再谈改进；每次只改一处、用同一测试集对比，这本身就是「verification notes」。

> 依据：`cityU/EE8403/extracted_texts/`（L01/L06/Week09，行号见 `01_coverage.md`）｜生成：2026-12-03

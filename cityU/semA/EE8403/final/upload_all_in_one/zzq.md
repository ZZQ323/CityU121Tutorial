# 节点

轮: R0
让 AI 产出: 计划（无代码）
Prompt 要点: "Here is the assignment: <贴题>. Classify the task; list ALL deliverables as a checklist; list dataset risks BEFORE coding. Do not write code yet."
你的验收点: 清单对题逐条勾；有没有提前指出数据陷阱

轮: R1
让 AI 产出: §0 Setup
Prompt 要点: "Write only the setup cell: install timm/kagglehub, fix seed 42, select device."
你的验收点: 跑通，device=cuda

轮: R2
让 AI 产出: §1 数据+验证
Prompt 要点: "Download the dataset; decide programmatically whether test/ is labeled (subfolders) or flat — if flat with Oxford filenames, recover labels from official imagelabels.mat. Map classes via class_to_idx (ImageFolder sorts lexicographically!). Add a filename-overlap assert."
你的验收点: split provenance 打印出走了哪条分支；泄漏 assert 通过

轮: R3
让 AI 产出: §2 EDA
Prompt 要点: "Per-class counts + imbalance ratio, 16-sample grid, resolution histograms; end with a markdown cell listing the facts that will justify preprocessing."
你的验收点: 图全渲染；markdown 每个数字都能在输出里找到

轮: R4
让 AI 产出: §3 管道
Prompt 要点: "Train augmentation, deterministic eval transform, ImageNet normalization, class weights from TRAIN only — each choice justified by a specific EDA fact above."
你的验收点: train/eval transform 分开；eval 无随机

轮: R5
让 AI 产出: §4 设施+baseline
Prompt 要点: "Reusable utilities first (AMP loop, evaluate() with acc+macro-F1, best checkpoint by val macro-F1), then a ~1M-param CNN from scratch, 12 epochs; state your expected accuracy range and why."
你的验收点: 训练循环是通用的（§5 要复用）；test 只最后评一次

轮: R6
让 AI 产出: §5 improved
Prompt 要点: "EfficientNet-B0 two-phase fine-tune: freeze backbone, train head 3 ep @1e-3; then unfreeze with backbone 1e-4 / head 1e-3 for 10 ep; reuse your utilities; produce the baseline-vs-improved table."
你的验收点: 参数组方向对（backbone 慢、head 快）；两边评估方式一致

轮: R7
让 AI 产出: §6–7 误差分析
Prompt 要点: "Cache test predictions ONCE; log-scale confusion matrix, top confused pairs, worst-10 classes by F1, top-6 most confident errors with true/pred/conf."
你的验收点: 预测只算一次；错例图信息完整

轮: R8
让 AI 产出: §8 Grad-CAM
Prompt 要点: "Implement Grad-CAM from scratch (forward hook on final conv stage, gradient-GAP channel weights, ReLU, upsample). Show 2 correct + 2 failures + one markdown cell with the math."
你的验收点: 正确例热区落在花上

轮: R9
让 AI 产出: §9+日志
Prompt 要点: "Write Method Discussion (Advantages/Limitations/Generalization/AI-Agent Reflection) citing ONLY numbers actually printed above; Appendix summarizing our real prompt sequence; final summary cell."
你的验收点: 逐个数字对着上方输出核对——AI 最爱在这一步编"符合直觉"的假数字

# 须知

核心一句：每题的套路都是「baseline vs improved 讲对比」，你不用感觉数字好不好，只要对比讲得清。

- 回归：R² 越接近 1 越好，0.98 = 极好；关键看两个模型差距，差距小就讲「提升在简洁性」。
- RMSE：单位跟目标一样（°C 就是度）；比目标波动范围小一个量级就算好。
- 残差：最大残差 ≈ 2–3×RMSE 是正常尾巴（你 Q2 的 ±0.7 就是这个），不算异常；|r|>0.3 才叫有系统性。
- 分类：先算瞎猜线 = 1/类数（Q1 三态=0.33，Q3 四类=0.25）。过线就有信息量，0.7+ 算能用。
- 时序：先看 naive（拿上个月/去年同月当预测）；改进打不过 naive 等于白做。
- 聚类：没有对错，silhouette>0.3 算结构清晰；elbow 是「选 k 的证据」不是「k 正确」的证据。
- 图像（你真考的主路径，已实测过）：few-shot 类多时 0.3 左右正常，微调后 0.8–0.98 正常；卡住先查泄漏和学习率，不是加 epoch。
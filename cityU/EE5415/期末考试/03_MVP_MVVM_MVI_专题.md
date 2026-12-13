# MVP / MVVM / MVI 专题（打印版·可直接抄进考场）

> 老师邮件原话："design questions with **pseudo code (mvp mvvm etc)**"；announcement 点名 **MVP, MVVM, MVI** 是 final exam 评估重点。
> 本文所有内容出自 L04 AppArch 讲义（页码标注）+ 老师预告，无讲义外私货。
> **分工**：MVP/MVVM/MVI 的完整答案、代码骨架、对比表与折叠屏答案已并入 `05_考点问答全集.md` §3–§7；本文件只留 05 没有的扩展（架构动机素材、设计题答题模板、场景对号入座、答题格式提醒）。

---

## 1. 为什么要架构（开场白素材）[L04 p9-15]

- **Technical debt**：赶工期的临时设计（ad-hoc hacks）会让 app 越来越难维护，需要平衡按期交付与长期维护
- **坏味道四例**：针对特定设备写死、复制粘贴代码、**所有业务逻辑塞进 activity**、硬编码用户可见字符串 [p10]
- **God Activity 问题**：画按钮 + 管调度 + 存设置 + 发命令全在一个 MainActivity 里 → 团队改同一份代码互相冲突 [p14]
- **Separation of Concerns**：UI（显示+捕获交互）/ Application Logic（规则+协调）/ Data Access（设备+存储）三层各司其职，**约定接口支持并行开发**；换设备品牌只需加 adapter，UI 和规则不动 [p12-15]
- 好架构的收益：逻辑有归属、好协作、**可测试**、复用已解决问题、省时间降技术债 [p11]

---

## 2. MVP — Model-View-Presenter [L04 p16-24]

→ 见 05 §3（MVP 组件职责 + 双向数据流 + 伪代码骨架 + 优缺点）。

---

## 3. MVVM — Model-View-ViewModel（Reactive）[L04 p26-37]

→ 见 05 §4（MVVM 组件职责 + LiveData/Observer + 伪代码骨架 + 优缺点）。

---

## 4. MVI — Model-View-Intent（UDF）[L04 p38-47]

→ 见 05 §5（MVI 组件职责 + UDF + 伪代码骨架 + 优缺点）。

---

## 5. 三者对比表（考试直接抄）[L04 p46-48]

→ 见 05 §6（三者对比表 + 结题金句）。

---

## 6. 设计题答题模板（英文骨架）

**Q 形如 "Design X using pattern Y" / "Which architecture would you choose for X and why, express with pseudocode"**：

```
## Choice: <MVP/MVVM/MVI> — because <one reason tied to the scenario>

### Components
- Model: <data + business logic, e.g. Room repository / web service>
- View: <Activity/Fragment, renders UI, captures user actions>
- <Presenter / ViewModel / Intent+State>: <its job in one line>

### Data flow
1. User taps <button> in the View
2. View forwards it as <method call / LiveData trigger / Intent>
3. <Presenter/ViewModel/Reducer> asks the Model for data
4. Result comes back; <Presenter calls view.showX() /
   ViewModel updates LiveData / a NEW immutable State is emitted>
5. View updates itself

### Pseudocode
<贴 05 §3–§5 的骨架（或 05 §53 F 组），改掉类名和字段>

### Trade-offs
- Pros: <2 items>    Cons: <1-2 items>
```

**场景对号入座**（老师爱考的选择理由）：
- 小工具 app、逻辑少、想要最直接 → **MVP**
- 数据驱动、要活过屏幕旋转、配 DataBinding → **MVVM**
- 状态复杂、多输入源、要求可预测可追溯 → **MVI**
- 无论选哪个：**Separation of Concerns + 可测试性**是共同出发点（结题回到 SE 原则，呼应"core software engineering principles"）

---

## 7. 折叠屏设计题专题（老师预告原题）[L09 p2-4]

→ 见 05 §7（折叠屏：发生什么 / 问题 / 六层解决方案 / 伪代码）。

---

## 8. 答题格式提醒（每题都适用）

- 每题一个文件 `60209978_Q<n>.md`，**英文作答**
- `##` 分节：每个 mechanism/pattern 一节，节内 **How it works / Example** 两个要点
- 伪代码用 ``` 围栏块；不要求可运行，讲清**数据流**即可
- 结尾有 trade-offs / "no universally best architecture" 之类的收束句，呼应 SE principles

---

**最后更新**：2026-12-13 · 内容来源：L04 讲义全文、L09 p2-4 预告、L8/T04/RV 相关页；页码 = 打印页码
**作者**：Qwen Code（与庄展铨一对一协作）

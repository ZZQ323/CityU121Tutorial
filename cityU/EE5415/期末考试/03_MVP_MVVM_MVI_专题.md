# MVP / MVVM / MVI 专题（打印版·可直接抄进考场）

> 老师邮件原话："design questions with **pseudo code (mvp mvvm etc)**"；announcement 点名 **MVP, MVVM, MVI** 是 final exam 评估重点。
> 本文所有内容出自 L04 AppArch 讲义（页码标注）+ 老师预告，无讲义外私货。

---

## 1. 为什么要架构（开场白素材）[L04 p9-15]

- **Technical debt**：赶工期的临时设计（ad-hoc hacks）会让 app 越来越难维护，需要平衡按期交付与长期维护
- **坏味道四例**：针对特定设备写死、复制粘贴代码、**所有业务逻辑塞进 activity**、硬编码用户可见字符串 [p10]
- **God Activity 问题**：画按钮 + 管调度 + 存设置 + 发命令全在一个 MainActivity 里 → 团队改同一份代码互相冲突 [p14]
- **Separation of Concerns**：UI（显示+捕获交互）/ Application Logic（规则+协调）/ Data Access（设备+存储）三层各司其职，**约定接口支持并行开发**；换设备品牌只需加 adapter，UI 和规则不动 [p12-15]
- 好架构的收益：逻辑有归属、好协作、**可测试**、复用已解决问题、省时间降技术债 [p11]

---

## 2. MVP — Model-View-Presenter [L04 p16-24]

**组件职责**（答题先写这个）：
- **Model**：数据 + 业务逻辑层（webservice / database）
- **View**：UI 层；展示数据；把用户动作（按钮点击）转告 Presenter。View **依赖** Presenter 决定「显示什么、如何响应用户动作」
- **Presenter**：从 Model 取数据来更新 View；处理用户动作来更新 Model。**持有 View 接口和 Model 的引用**，是数据/UI 加工逻辑所在

**关键特征**：View 与 Model 解耦；**View ↔ Presenter 双向通信**（View 实现 View 接口传给 Presenter，Presenter 反过来调 View 接口方法）[p20-24]

**代码骨架（伪代码，考场直接写）**：

```kotlin
// View 接口（Activity/Fragment 实现）
interface UserView {
    fun showUser(user: User)
    fun showError(msg: String)
}

// Presenter（持有 View 和 Model）
class UserPresenter(private var view: UserView, private val model: UserModel) {
    fun onLoadClick(id: Int) {              // 接收 View 转发的用户动作
        val user = model.getUser(id)         // 从 Model 取数（可后台）
        view.showUser(user)                  // Presenter 主动更新 View
    }
}

// View 实现（在 Activity/Fragment 里）
class MainActivity : AppCompatActivity(), UserView {
    private lateinit var presenter: UserPresenter
    override fun onCreate(...) {
        presenter = UserPresenter(this, UserModel())
        binding.loadBtn.setOnClickListener { presenter.onLoadClick(1) }  // 只转发，不处理
    }
    override fun showUser(user: User) { binding.name.text = user.name }
}
```

**优点**：View/Model 解耦、逻辑清晰、**可测试性好**、适合中小项目
**缺点**：复杂度上去后 **Presenter 越来越胖**；**生命周期要手工管理** [p24]

---

## 3. MVVM — Model-View-ViewModel（Reactive）[L04 p26-37]

**组件职责**：
- **Model**：数据存储 + 业务逻辑，把处理好的数据暴露给 ViewModel
- **View**：显示数据；把用户动作主动通知 ViewModel；**观察（observe）ViewModel 的变化、响应式地更新 UI**
- **ViewModel**：为 View 持有 UI 相关数据并加工；处理用户动作、与 Model 交互；**把数据以可观察流（LiveData）暴露给 View**

**核心思想：Reactive vs Imperative**——响应式=数据变化触发 UI 更新；命令式=开发者手动指挥每一步 UI 怎么变 [p27]

**支撑机制**：
- **Observer 模式**：subject 维护 observer 列表，状态变化就 notify [p28-29]
- **LiveData**：lifecycle-aware 的可观察数据容器；`MutableLiveData`（VM 内私有，setValue/postValue）暴露为只读 `LiveData` 给 View observe [p30-31]
- **ViewModel 生命周期**：**survives UI recreation（配置变更如旋转屏幕不丢）**，由 ViewModelStoreOwner 决定存活期 [p32]

**代码骨架**：

```kotlin
class UserViewModel : ViewModel() {
    private val _user = MutableLiveData<User>()
    val user: LiveData<User> = _user          // 只暴露不可变 LiveData

    fun loadUser(id: Int) {
        viewModelScope.launch {               // 后台取数
            _user.value = repository.getUser(id)
        }
    }
}

// View：观察，而不是被 Presenter 推着走
viewModel.user.observe(this) { user ->
    binding.name.text = user.name
}
```

**MVP vs MVVM 一句话**：MVP 里 **Presenter 调 View 方法更新 UI**；MVVM 里 **View 主动 observe ViewModel、自己更新自己**。共同点：SoC + 可测试（Presenter/ViewModel 都能脱离 Android 库单测）[p36-37]

**优点**：响应式、ViewModel 与 Activity 生命周期解耦（配置变更活下来）、配 DataBinding 可全自动同步
**缺点**：状态管理设计不好时，**多个独立 observable 字段 → 数据流复杂、ViewModel 膨胀** [p48]

---

## 4. MVI — Model-View-Intent（UDF）[L04 p38-47]

**组件职责**：
- **Model**：**不可变（immutable）的 State 对象**；Model 变化=产生**新的 state**（不改旧的）
- **View**：按当前 state 渲染 UI；把用户交互**转换成 Intent**；是被动的 state 观察者
- **Intent**：表达用户在应用内的一次交互；**Model 响应 Intent 产生新 State**

**核心：Unidirectional Data Flow（单向数据流）**：

```
View --(Intent)--> Model/Reducer --(new State)--> View --(Intent)--> ...
```

数据只朝一个方向流动 → **可预测、一致性好、易测试** [p39]

**State 是 Single Source of Truth**（应用状态的唯一可信源，"UI 视角的 Model"）[p41]

**代码骨架**：

```kotlin
// Intent：一次用户交互一个 Intent
sealed class UserIntent { object LoadUser : UserIntent() }

// State：不可变数据类 = UI 的唯一事实源
data class UserState(
    val user: User? = null,
    val loading: Boolean = false,
    val error: String? = null
)

class UserViewModel : ViewModel() {
    private val _state = MutableLiveData(UserState())
    val state: LiveData<UserState> = _state

    fun dispatch(intent: UserIntent) {          // View 只调 dispatch
        when (intent) {
            is UserIntent.LoadUser -> {
                _state.value = _state.value!!.copy(loading = true)
                val user = model.getUser()       // 处理 Intent，产生新 State
                _state.value = _state.value!!.copy(user = user, loading = false)
            }
        }
    }
}

// View：观察唯一 State 渲染；把交互转成 Intent
viewModel.state.observe(this) { s -> render(s) }   // render: 按 s.user/s.loading 画 UI
binding.loadBtn.setOnClickListener { viewModel.dispatch(UserIntent.LoadUser) }
```

**优点**：状态转移可预测可追溯、一致性强
**缺点**：管理不可变 state + 一堆 Intent 类，**样板代码/复杂度更高** [p48]

---

## 5. 三者对比表（考试直接抄）[L04 p46-48]

| 维度 | MVP | MVVM | MVI |
|---|---|---|---|
| 谁更新 UI | **Presenter 调 View 接口方法** | **View observe ViewModel 的 LiveData** | View observe 唯一 **State** |
| 数据流 | View ↔ Presenter 双向 | View 单向观察（reactive） | **严格单向 UDF**：View→Intent→State→View |
| 状态持有 | 分散在 View/Presenter | 多个独立 observable 字段 | **单一 immutable State（SSOT）** |
| 配置变更 | Presenter 需手动保状态 | **ViewModel 自动存活** | ViewModel 持 State 存活 |
| 可测试 | 好 | 好 | 最好（状态转移纯函数化） |
| 主要缺点 | Presenter 膨胀、生命周期手动管 | 字段多了数据流复杂、VM 膨胀 | 样板多、复杂度高 |
| 适用 | 中小型、逻辑简单 | 数据驱动 UI、要活过配置变更 | 复杂状态、要求强一致性 |

**结题金句**："There is no universally best architecture — choose the approach that best manages your application's complexity and requirements." [p48]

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
<贴第 2/3/4 节对应骨架，改掉类名和字段>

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

> 讲义原话："We may have design questions (**Act & Fragment with Lifecycle Management**) in final exam related to Apps in terms of **Foldable Devices**."

**考点本质**：折叠/展开 = **configuration change**，和旋转屏幕同机制，但屏幕尺寸变化更大 → 考"生命周期怎么走 + 状态怎么保 + UI 怎么适配"。

### 答案骨架（英文）

**What happens on fold/unfold:**
- The system delivers a configuration change → by default the Activity is **destroyed and recreated**: `onPause() → onStop() → onDestroy() → onCreate() → onStart() → onResume()` [L02 p58 / L8 p24]
- Fragments hosted in the activity follow their own lifecycle through the recreation; the view hierarchy is re-inflated (`onCreateView` again)

**Problems:**
- Transient UI state (scroll position, text being typed) is **lost** unless saved
- Naive designs **restart background work** on every fold → wasted network/CPU
- Layout designed for the small (cover) screen breaks on the large (inner) screen

**Solutions (layered):**
1. **ViewModel** — holds UI state and **survives configuration changes**, so data is not re-fetched on fold [L04 p32]
2. **onSaveInstanceState(Bundle)** — minimal critical state for the case the process is killed; restore in `onCreate(bundle)` [L8 p25]（记得：只存最小数据）
3. **Fragments + FragmentTransaction** — single-activity design; detect the new screen size/configuration and dynamically `replace()` fragments to use the space (list+detail on the big screen, single flow on the small screen) [L8 p41-47]
4. **Alternative layouts / resources** — configuration qualifiers (`res/layout-land/` analog for folded vs unfolded), flexible ConstraintLayout with `match_constraint` [T04 p10-18, L03 p66-78]
5. **RecyclerView + GridLayoutManager** — switch span count for the larger display [RV p56-60]
6. **Keep async work out of the Activity** — coroutines in ViewModel scope (or Handler/Executor with `removeCallbacksAndMessages()` cleanup in onDestroy) so folding does not restart downloads and no leaked references to a destroyed Activity [L09 p39-43]

**Pseudocode sketch:**

```kotlin
class FoldableViewModel : ViewModel() {          // survives fold/unfold
    val uiState: LiveData<UiState>                  // state survives recreation
    fun load() { /* fetch once, not on every fold */ }
}

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // fragment-based adaptive UI
        val wide = resources.configuration.screenWidthDp >= 600
        supportFragmentManager.beginTransaction()
            .replace(R.id.container,
                if (wide) ListDetailFragment() else SingleFlowFragment())
            .commit()
    }
    override fun onSaveInstanceState(out: Bundle) {   // minimal fallback
        out.putString("draft", binding.input.text.toString())
        super.onSaveInstanceState(out)
    }
}
```

---

## 8. 答题格式提醒（每题都适用）

- 每题一个文件 `60209978_Q<n>.md`，**英文作答**
- `##` 分节：每个 mechanism/pattern 一节，节内 **How it works / Example** 两个要点
- 伪代码用 ``` 围栏块；不要求可运行，讲清**数据流**即可
- 结尾有 trade-offs / "no universally best architecture" 之类的收束句，呼应 SE principles

---

**最后更新**：2026-12-13 · 内容来源：L04 讲义全文、L09 p2-4 预告、L8/T04/RV 相关页；页码 = 打印页码
**作者**：Qwen Code（与庄展铨一对一协作）

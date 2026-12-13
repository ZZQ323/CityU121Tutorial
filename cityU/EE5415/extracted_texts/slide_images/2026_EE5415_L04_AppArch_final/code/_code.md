# L04 AppArch — code 图转写（MVP / MVVM / MVI）

> 来源：本目录 PNG（用户已筛出的 code 图）。转写方式：人工逐张看图转写，未使用 OCR。
> `page` = 该图所属 PDF 页码；slide 标题取自 `extracted_texts/2026_EE5415_L04_AppArch_final.txt` 同页文本。

---

## 1. `2026_EE5415_L04_AppArch_final-019-007.png` — page 19 · MVP code example: Model（Kotlin）

```kotlin
data class User(val name: String, val email: String)
```

- slide 要点：User entities can be stored in a local database or in remote cloud storage.
- 考点价值：Model 层 = 纯数据类（Kotlin `data class`）；MVP 的 M 不含任何 Android 依赖。

---

## 2. `2026_EE5415_L04_AppArch_final-020-008.png` — page 20 · MVP code example: View Interface（Kotlin）

```kotlin
interface UserView {
    fun showUserInfo(name: String, email: String)
    fun showError(message: String)
}
```

- slide 要点：Implementation of View Interface resides in Activity/Fragment files。
- 考点价值：MVP 的 View 是**接口**（契约），Activity/Fragment 去实现它；Presenter 只依赖接口，不依赖 Activity。

---

## 3. `2026_EE5415_L04_AppArch_final-021-011.png` — page 21 · MVP code example: Presenter（Kotlin）

```kotlin
class UserPresenter(private val userView: UserView) {
    private val userModel: UserModel = UserModel()

    // Fetch user info and pass it to the view
    fun loadUserInfo() {
        val user = userModel.fetchUserInfo()
        if (user != null) {
            userView.showUserInfo(user.name, user.email)
        } else {
            userView.showError("Failed to load user info.")
        }
    }
}
```

- slide 要点：Presenter holds reference of View & Model；Presenter contains the Data/UI processing logics。
- 考点价值：Presenter 构造时注入 View 接口（`private val userView: UserView`），持有 Model；Presenter 不碰任何 UI 控件，只调接口方法。

---

## 4. `2026_EE5415_L04_AppArch_final-023-013.png` — page 23 · MVP code example: View Implementation（Kotlin）

```kotlin
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity

class UserActivity : AppCompatActivity(), UserView {

    private lateinit var presenter: UserPresenter
    private lateinit var nameTextView: TextView
    private lateinit var emailTextView: TextView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_user)

        nameTextView = findViewById(R.id.nameTextView)
        emailTextView = findViewById(R.id.emailTextView)
        val loadUserButton: Button = findViewById(R.id.loadUserButton)

        presenter = UserPresenter(this)

        loadUserButton.setOnClickListener {
            presenter.loadUserInfo()
        }
    }

    override fun showUserInfo(name: String, email: String) {
        nameTextView.text = name
        emailTextView.text = email
    }

    override fun showError(message: String) {
        Toast.makeText(this, message, Toast.LENGTH_SHORT).show()
    }
}
```

- slide 要点：In Activity/Fragment we (1) implement the View interface (2) pass User Actions to presenter to process；Listen for user clicks。
- 考点价值：`class UserActivity : AppCompatActivity(), UserView` = **实现接口**；`presenter = UserPresenter(this)` = 把 Activity 当 View 注入；点击事件只转发给 presenter，自己不做业务。

---

## 5. `2026_EE5415_L04_AppArch_final-033-020.png` — page 33 · MVVM `GetUserInfo` example: ViewModel（Kotlin）

```kotlin
import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.ViewModel

class UserViewModel : ViewModel() {

    private val userLiveData = MutableLiveData<User>()
    private val userModel = UserModel()

    // Expose user LiveData
    fun getUser(): LiveData<User> = userLiveData

    // Fetch user info and post to LiveData
    fun loadUserInfo() {
        val user = userModel.fetchUserInfo()
        userLiveData.value = user
    }
}
```

- slide 要点：MutableLiveData as a private variable in the ViewModel；Expose an immutable `LiveData`。
- 考点价值：对外只暴露 `LiveData`（只读），内部用 `MutableLiveData` 写；`userLiveData.value = user`（主线程）/ `.postValue()`（后台线程）。

---

## 6. `2026_EE5415_L04_AppArch_final-035-022.png` — page 35 · MVVM code example: View（Kotlin）

```kotlin
class UserActivity : AppCompatActivity() {

    private lateinit var userViewModel: UserViewModel
    private lateinit var nameTextView: TextView
    private lateinit var emailTextView: TextView
    private lateinit var loadUserButton: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_user)

        // Initialize UI components
        nameTextView = findViewById(R.id.nameTextView)
        emailTextView = findViewById(R.id.emailTextView)
        loadUserButton = findViewById(R.id.loadUserButton)

        // Initialize ViewModel
        userViewModel = ViewModelProvider(this).get(UserViewModel::class.java)

        // Observe LiveData for user data
        userViewModel.getUser().observe(this, { user ->
            user?.let {
                nameTextView.text = it.name
                emailTextView.text = it.email
            }
        })

        // Load user info when button is clicked
        loadUserButton.setOnClickListener {
            userViewModel.loadUserInfo()
        }
    }
}
```

- slide 要点：Observe the changes。
- 考点价值：MVVM 的 View **不再实现接口**；`ViewModelProvider(this).get(UserViewModel::class.java)` 取 VM；`observe(this, {...})` 订阅数据变化自动刷 UI（数据驱动）；Activity 生命周期销毁时 LiveData 自动解绑。

---

## 7. `2026_EE5415_L04_AppArch_final-040-027.png` — page 40 · MVI code example (Intent)（Kotlin）

```kotlin
sealed class UserIntent {
    object LoadUser : UserIntent()
}
```

- slide 要点：Here we have one Intent `LoadUser`；We can have multiple Intents；Each represents specific user action。
- 考点价值：MVI 的 Intent = **用户动作的枚举/密封类**（不是 Android 的 `Intent`！），`sealed class` + `object` 单例。

---

## 8. `2026_EE5415_L04_AppArch_final-041-028.png` — page 41 · MVI code example (Model)（Java）

```java
public abstract class UserState {
    // Initial state
    public static class Idle extends UserState {}

    // Loading state while user info is being fetched
    public static class Loading extends UserState {}

    // Success state when user info is successfully loaded
    public static class UserLoaded extends UserState {
        public final User user;

        public UserLoaded(User user) {
            this.user = user;
        }
    }

    // Error state when there is an issue loading the user info
    public static class Error extends UserState {
        public final String errorMessage;

        public Error(String errorMessage) {
            this.errorMessage = errorMessage;
        }
    }
}
```

- slide 要点：In MVI we need carefully design `State` as it serves as the Single Source of Truth in our App；`State` is the 'UI perspective' of the Model。
- 考点价值：MVI 的 Model = **不可变 State**（Idle / Loading / UserLoaded / Error 四个子状态），字段 `final`；State 是 UI 视角的 Model，一个 state 决定整个界面。

---

## 9. `2026_EE5415_L04_AppArch_final-019-005.png` — page 19 · MVP code example: Model（Kotlin，UserModel）

```kotlin
class UserModel {
    // Simulate fetching user info from a data source
    fun fetchUserInfo(): User {
        return User("John Doe", "john.doe@example.com")
    }
}
```

- 同页另一张图（`-019-007`）是 `data class User(val name: String, val email: String)`，两者共同组成 MVP 的 Model。
- 考点价值：Model 只负责**取数据**（本地 DB / 远程 cloud 都行），不回调 View；MVP 三层职责：Model 取数 → Presenter 处理 → View 显示。

---

## 10. `2026_EE5415_L04_AppArch_final-041-029.png` — page 41 · MVI code example (Model)（Kotlin）

```kotlin
sealed class UserState {
    object Idle : UserState()
    object Loading : UserState()
    data class UserLoaded(val user: User) : UserState()
    data class Error(val errorMessage: String) : UserState()
}
```

- 与同页 Java 版（`-041-028`）一一对应：Java 用 `abstract class` + `static class`，Kotlin 用 `sealed class` + `object`/`data class`。
- 考点价值：**Kotlin `sealed class` = Java 抽象类 + 静态内部子类**；无参状态用 `object`（单例），带参状态用 `data class`。

---

## 11. `2026_EE5415_L04_AppArch_final-043-031.png` — page 43 · MVI code example (Model Kotlin)

```kotlin
import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.ViewModel

class UserViewModel : ViewModel() {

    private val stateLiveData = MutableLiveData<UserState>(UserState.Idle)
    private val userModel = UserModel()

    // Expose state as LiveData
    fun getState(): LiveData<UserState> = stateLiveData

    // Process user intent
    fun processIntent(intent: UserIntent) {
        when (intent) {
            is UserIntent.LoadUser -> loadUser()
        }
    }

    // Load user info from the model
    private fun loadUser() {
        stateLiveData.value = UserState.Loading
        try {
            val user = userModel.fetchUserInfo()
            stateLiveData.value = UserState.UserLoaded(user)
        } catch (e: Exception) {
            stateLiveData.value = UserState.Error("Failed to load user info")
        }
    }
}
```

- slide 要点：LiveData here is for Observer Pattern like in MVVM；New state issued after processing the intent。
- 考点价值：MVI 的 ViewModel 入口是 `processIntent(intent)`（不是直接 `loadXxx()`）；状态流转 `Idle → Loading → UserLoaded / Error`，每一步都是**新 State 对象**；`MutableLiveData<UserState>(UserState.Idle)` 带初始值。

---

## 12. `2026_EE5415_L04_AppArch_final-045-034.png` — page 45 · MVI code example (View)

```kotlin
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.ViewModelProvider

class UserActivity : AppCompatActivity() {

    private lateinit var viewModel: UserViewModel
    private lateinit var nameTextView: TextView
    private lateinit var emailTextView: TextView
    private lateinit var loadUserButton: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_user)

        nameTextView = findViewById(R.id.nameTextView)
        emailTextView = findViewById(R.id.emailTextView)
        loadUserButton = findViewById(R.id.loadUserButton)

        viewModel = ViewModelProvider(this).get(UserViewModel::class.java)

        viewModel.getState().observe(this, { state ->
            when (state) {
                is UserState.Loading -> Toast.makeText(this, "Loading...", Toast.LENGTH_SHORT).show()
                is UserState.Success -> {
                    nameTextView.text = state.user.name
                    emailTextView.text = state.user.email
                }
                is UserState.Error -> Toast.makeText(this, state.message, Toast.LENGTH_SHORT).show()
            }
        })

        loadUserButton.setOnClickListener {
            viewModel.processIntent(UserIntent.LoadUserIntent)
        }
    }
}
```

- slide 要点：Observe the new state and update accordingly；Transform user actions into Intents。
- ⚠️ **老师 slide 自身不一致**（答题时按 Model/Intent 两页的写法为准）：本页写 `UserState.Success` / `state.message` / `UserIntent.LoadUserIntent`，而 p40/p41 定义的是 `UserState.UserLoaded` / `errorMessage` / `UserIntent.LoadUser`。
- 考点价值：MVI 的 View 只做两件事——(1) 把用户动作转成 Intent 丢给 VM（`processIntent(...)`）；(2) `observe` State，用 `when (state)` 分支渲染整个界面。

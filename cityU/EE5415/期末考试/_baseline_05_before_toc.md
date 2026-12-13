# EE5415 Final Exam — Q&A Compendium (考点问答全集·打印主力)

> **用法（唯一中文段）**：每条 = 考点问法（英文原题风格）+ 可直接抄进考卷的英文回答 + 讲义页码。
> 页码 = 打印页码。🔴 = mock/邮件/老师预告点名的考区。冷门考点只给两三行。
> 配套：`02_知识框架与速查索引.md`（关键词→页码导航）、`03_MVP_MVVM_MVI_专题.md`（架构深挖）。

---

## 目录 (Table of Contents)

- **Part I 热区（先背这个）**
  - 1. Inter-app communication mechanisms (Mock Q1) 🔴
  - 2. Data persistence mechanisms (Mock Q2) 🔴
  - 3. MVP 🔴
  - 4. MVVM 🔴
  - 5. MVI 🔴
  - 6. Architecture comparison & selection 🔴
  - 7. Foldable device design question 🔴
  - 8. Kotlin syntax essentials 🔴
  - 9. BMI scenario pseudocode 🔴
- **Part II 生命周期**
  - 10. Activity lifecycle states & callbacks
  - 11. Typical callback sequences (memorize)
  - 12. Callback responsibilities (what goes where)
  - 13. Fragment: static vs dynamic
  - 14. Fragment lifecycle (10 callbacks)
  - 15. State saving: Bundle vs ViewModel
  - 16. Back stack & navigation
  - 17. Lifecycle-aware components
- **Part III 组件与通信**
  - 18. Four app components
  - 19. Service
  - 20. BroadcastReceiver
  - 21. ContentProvider
  - 22. Intent: explicit vs implicit
  - 23. Manifest & intent filters
- **Part IV 并发**
  - 24. UI thread & the two iron rules
  - 25. Update UI from a background thread
  - 26. AsyncTask & why deprecated
  - 27. Handler & lifecycle cleanup
  - 28. Executor & thread pool
  - 29. Coroutines & dispatchers
  - 30. Networking & HTTP clients
- **Part V 存储细节**
  - 31. SharedPreferences details
  - 32. Internal vs external storage
  - 33. SQLite & Room
  - 34. Repository pattern
- **Part VI UI**
  - 35. Rendering cycle, margin vs padding
  - 36. Layouts & selection
  - 37. dp / sp / px
  - 38. RecyclerView recycling
  - 39. DiffUtil & ListAdapter
  - 40. ViewBinding vs DataBinding
  - 41. Widgets & events
  - 42. Toast / Snackbar / Dialog
  - 43. Menus
  - 44. Multi-screen & localization
- **Part VII 平台（低频）**
  - 45. Android software stack
  - 46. Build chain: DEX / ART / APK
  - 47. Why architecture (SoC / God Activity)
  - 48. Event-driven programming
- **Part VIII 老师 PPT 提问与课堂演示（增量新增）**
  - 49. Teacher's "Question:" slides（6 问 / 7 页）🔴
  - 50. Question-form slide titles（技术类 23 条）🔴
  - 51. 课堂演示 / Lab demos（按课件 12 条）🔴
- **Part IX 考法-代码合体索引（增量新增）**
  - 52. 索引表：05 考点 ↔ 代码块 ↔ 考法 🔴
  - 53. 代码块（按考法分组 A–J，只留可挖空部分）🔴

---

# Part I — 热区 (Hot Zones)

## 1. Describe the different mechanisms that enable communication between Android applications. Explain how each works and give an example. 🔴 [Mock Q1 原题; L02 p62-67]

**Answer mould:** first enumerate ALL three — Implicit Intent, ContentProvider, Broadcast — then "how it works + when appropriate" for each. Missing one mechanism is the biggest mark loss.

**1) Implicit Intents.** An Intent is a message object used to request an action from another component. An *implicit* intent declares an action (e.g. `ACTION_VIEW`, `ACTION_SEND`) without naming a target; the system matches it against other apps' intent filters declared in their manifests, and starts the best-matching app. **Example:** viewing a webpage or sharing a photo — let the user's browser/messaging app handle it instead of reimplementing it.

**2) Content Providers.** A Content Provider manages access to a shared, structured data set and exposes a standard interface (`query()`, `insert()`, `update()`, `delete()`) addressed by a **Content URI**. Because Android's sandbox prevents one app from reading another app's files/databases directly, the owning app exposes a Content Provider and client apps call it through a ContentResolver. **Example:** reading the system Contacts database; sharing your app's data with other apps.

**3) Broadcasts.** A broadcast is a publish/subscribe event message. The sender calls `sendBroadcast(intent)`; any app that registered a `BroadcastReceiver` with a matching `IntentFilter` gets `onReceive()` called. **Example:** system-wide announcements such as charger connected / headset plugged in; a music app broadcasting a "play" command to its Service.

## 2. Describe the different mechanisms available for storing persistent data in Android. Explain how each works and give an example. 🔴 [Mock Q2 原题; ST p9-76]

**Answer mould:** first enumerate ALL — SharedPreferences, Files (internal/external), SQLite (+ Room) — then "how + when appropriate" each. Bonus: Repository, DataStore.

**1) SharedPreferences.** Key-value pairs of primitive types (String/Int/Boolean/Float/Long), persisted as an XML file in internal storage (`/data/data/<pkg>/shared_prefs/`). Get a handle via `getSharedPreferences(name, MODE_PRIVATE)`, write with an Editor (`putString`… then `apply()`), read with `getString(key, default)`. Not encrypted — don't store passwords. **Example:** user settings, app preferences, a game's high score.

**2) Files (internal / external storage).** Raw file I/O via `openFileOutput()` / `openFileInput()`. Internal storage (`/data/data/<pkg>/files/`) is app-private and needs no permission. External storage (`/storage/emulated/0/Android/data/<pkg>/`) is visible to the user and shareable; public media files must be shared through the **MediaStore** API, which requires runtime permissions (Android 10+/13+). Static read-only files can be packed into `res/raw/`. **Example:** logs, cached JSON/text, downloaded media.

**3) SQLite database (with the Room ORM).** A local relational database for structured data manipulated with SQL CRUD. Room is the recommended layer on top: `@Entity` (table mapping), `@Dao` (compile-time-verified queries), `@Database` (singleton holder). **Example:** structured records such as books, contacts, chat history that must be queried.

Bonus lines: use a **Repository** layer over multiple sources (DB + network) [ST p68-76]; **DataStore** is the modern replacement for SharedPreferences [ST p14].

## 3. MVP — Model-View-Presenter 🔴 [L04 p16-24]

**Q: Describe MVP. How does data flow? Write pseudocode.**

- **Model**: data + business logic (webservice / database).
- **View**: UI layer; displays data; forwards user actions (button clicks) to the Presenter.
- **Presenter**: fetches data from the Model to update the View, and handles user actions to update the Model. Holds references to **both the View interface and the Model** — it is where the data/UI processing logic lives.
- Key property: View and Model are decoupled; communication is **bidirectional** (View implements a View interface; the Presenter calls back through it).
- Pros: testable (Presenter has no Android dependency), clear separation. Cons: the Presenter grows fat as complexity rises; **lifecycle must be managed manually**.

```kotlin
interface UserView {                       // implemented by Activity/Fragment
    fun showUser(user: User)
    fun showError(msg: String)
}

class UserPresenter(private var view: UserView, private val model: UserModel) {
    fun onLoadClick(id: Int) {            // user action forwarded by View
        val user = model.getUser(id)      // fetch from Model (background ok)
        view.showUser(user)                // Presenter actively updates the View
    }
}

class MainActivity : AppCompatActivity(), UserView {
    private lateinit var presenter: UserPresenter
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        presenter = UserPresenter(this, UserModel())
        binding.loadBtn.setOnClickListener { presenter.onLoadClick(1) }  // just forwards
    }
    override fun showUser(user: User) { binding.name.text = user.name }
}
```

## 4. MVVM — Model-View-ViewModel 🔴 [L04 p26-37]

**Q: Describe MVVM. What roles do ViewModel and LiveData play?**

- **Model**: data storage + business logic; hands processed data to the ViewModel.
- **View**: displays data; notifies the ViewModel of user actions; **observes the ViewModel and updates the UI reactively**.
- **ViewModel**: holds UI-related data, handles user actions, interacts with the Model, and exposes data as **observable streams (LiveData)**.
- Core idea — **Reactive vs Imperative**: reactive = data changes trigger UI updates automatically; imperative = the developer manually directs every UI change.
- **LiveData**: a lifecycle-aware observable data holder. Keep `MutableLiveData` private inside the ViewModel; expose a read-only `LiveData` for the View to observe. Observers are only notified while STARTED/RESUMED and are removed automatically on destroy.
- **ViewModel survives configuration changes** (e.g. rotation): the ViewModelStore is retained while the Activity is recreated.
- Pros: reactive, ViewModel decoupled from Activity lifecycle, works with DataBinding. Cons: many independent observable fields make the data flow complex; ViewModel can bloat.

```kotlin
class UserViewModel : ViewModel() {
    private val _user = MutableLiveData<User>()
    val user: LiveData<User> = _user          // expose read-only LiveData

    fun loadUser(id: Int) {
        viewModelScope.launch {               // background fetch
            _user.value = repository.getUser(id)
        }
    }
}

// View observes — it is never pushed to
viewModel.user.observe(this) { user -> binding.name.text = user.name }
```

**MVP vs MVVM in one sentence:** in MVP the **Presenter calls View methods** to update the UI; in MVVM **the View observes the ViewModel and updates itself**. [L04 p36-37]

## 5. MVI — Model-View-Intent 🔴 [L04 p38-47]

**Q: Describe MVI. What is Unidirectional Data Flow?**

- **Model**: an **immutable State object**; a change means producing a **new State** (the old one is never mutated).
- **View**: renders UI from the current State; converts user interactions into Intents; a passive State observer.
- **Intent**: represents one user interaction inside the app; the Model responds to an Intent by producing a new State.
- **UDF — Unidirectional Data Flow**: `View --(Intent)--> Model/Reducer --(new State)--> View`. Data flows in one direction only → predictable, consistent, easy to test.
- **State is the Single Source of Truth** (the one authoritative snapshot of app/UI state).
- Pros: state transitions are predictable and traceable; single SSOT. Cons: lots of boilerplate (Intent classes + immutable States), higher complexity.

```kotlin
sealed class UserIntent { object LoadUser : UserIntent() }

data class UserState(                      // immutable = SSOT for the UI
    val user: User? = null, val loading: Boolean = false, val error: String? = null
)

class UserViewModel : ViewModel() {
    private val _state = MutableLiveData(UserState())
    val state: LiveData<UserState> = _state

    fun dispatch(intent: UserIntent) {     // the View only calls dispatch()
        when (intent) {
            is UserIntent.LoadUser -> {
                _state.value = _state.value!!.copy(loading = true)
                val user = model.getUser()  // handle Intent -> produce NEW state
                _state.value = _state.value!!.copy(user = user, loading = false)
            }
        }
    }
}

// View: observe the single State and render; send Intents
viewModel.state.observe(this) { s -> render(s) }
binding.loadBtn.setOnClickListener { viewModel.dispatch(UserIntent.LoadUser) }
```

## 6. Compare MVP, MVVM and MVI. Which would you choose for X? 🔴 [L04 p46-48]

| | MVP | MVVM | MVI |
|---|---|---|---|
| Who updates the UI | Presenter calls View interface methods | View observes ViewModel's LiveData | View observes a **single State** |
| Data flow | View ↔ Presenter (bidirectional) | View observes (reactive) | **strict UDF**: View→Intent→State→View |
| State holding | scattered (View/Presenter) | multiple observable fields | **one immutable State (SSOT)** |
| Config change | manual state saving | **ViewModel survives automatically** | ViewModel holds State, survives |
| Testability | good | good | best (pure state transitions) |
| Main weakness | fat Presenter, manual lifecycle | complex data flow with many fields | boilerplate, complexity |

**Closing quote (use it):** "There is **no universally best architecture** — choose the approach that best manages your application's complexity and requirements." Scenario mapping: small/simple app → **MVP**; data-driven UI, must survive rotation → **MVVM**; complex state, strong consistency/traceability → **MVI**. Whatever you choose, the shared foundation is **Separation of Concerns + testability**.

## 7. Design question: how should an app adapt to a Foldable Device? 🔴 [L09 p2-4 teacher hint: "design questions (Act & Fragment with Lifecycle Management) related to Foldable Devices"]

**What happens on fold/unfold:** folding/unfolding is a **configuration change** — same mechanism as rotating the screen. By default the Activity is **destroyed and recreated**: `onPause → onStop → onDestroy → onCreate → onStart → onResume`; hosted Fragments follow their own lifecycle through the recreation (`onCreateView` runs again).

**Problems:** transient UI state (scroll position, typed text) is lost; naive designs **restart background work** on every fold; layouts designed for the cover screen break on the big inner screen.

**Layered solutions:**
1. **ViewModel** — holds UI state and **survives configuration changes**, so data is not re-fetched on fold. [L04 p32]
2. **onSaveInstanceState(Bundle)** — save minimal critical state as a fallback for process death; restore in `onCreate(bundle)`. [L8 p25]
3. **Fragments + FragmentTransaction** — single-activity design; detect the new screen size and dynamically `replace()` fragments (list+detail on the large screen, single flow on the small one). [L8 p41-47]
4. **Alternative layouts / qualifiers** — flexible ConstraintLayout with `match_constraint`. [T04 p10-18, L03 p66-78]
5. **RecyclerView + GridLayoutManager** — switch span count for the larger display. [RV p56-60]
6. **Keep async work out of the Activity** — coroutines in viewModelScope (or Handler/Executor with `removeCallbacksAndMessages()` cleanup in onDestroy), so folding does not restart downloads and no destroyed Activity is leaked. [L09 p39-43]

```kotlin
class FoldableViewModel : ViewModel() {          // survives fold/unfold
    val uiState: LiveData<UiState>
    fun load() { /* fetch once, not on every fold */ }
}

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val wide = resources.configuration.screenWidthDp >= 600
        supportFragmentManager.beginTransaction()
            .replace(R.id.container, if (wide) ListDetailFragment() else SingleFlowFragment())
            .commit()
    }
    override fun onSaveInstanceState(outState: Bundle) {   // minimal fallback
        outState.putString("draft", binding.input.text.toString())
        super.onSaveInstanceState(outState)
    }
}
```

## 8. Kotlin syntax essentials 🔴 [L02 p15-47]

**Q: Why Kotlin?** Null safety, concise (less boilerplate), interoperable with Java (both compile to JVM bytecode → DEX, can mix in one project), supports higher-order functions, lambda expressions, **String Templates**, coroutines. Official Android language since 2017. [L02 p16-19]

**Q: Core syntax (with the FIVE basic concepts).** [L02 p26-47]

```kotlin
val name = "Peter"                    // read-only; var age = 24  (mutable)   [p27-28]
val s = "Hi $name"                   // string template
var t: String? = null                // nullable type -> NULL safety          [p29]
val len = t?.length ?: 0             // ?. safe call; ?: Elvis default; !! throws
val max = if (a > b) a else b        // if is an EXPRESSION                  [p32-33]
fun bmi(w: Double, h: Double): Double = w / (h * h)      // fun keyword      [p34]
when (bmi) {                         // when replaces switch                 [p37-38]
    in 18.5..24.9 -> "Normal"
    else -> "Check"
}
class Person(val name: String, var age: Int)            // class + constructor [p39-40]
val list = listOf(1, 2, 3)            // immutable; mutableListOf -> mutable   [p43-46]
for (i in 1..10) { }                 // ranges, for / while loops            [p35-36]
```

`lateinit var` — declare-now-initialize-later for non-null members (e.g. a TextView in an Activity). Collections: `listOf/setOf/mapOf` (immutable) vs `mutableListOf` etc. [L02 p41-46]

## 9. BMI scenario pseudocode (design-question drill) 🔴 [grounded in T02 p22-49, T3, L02 p53, ST p12-17]

**Q: Design a BMI app: the user enters height and weight, validate the input, compute the BMI on a second screen, and remember the last inputs. Write Kotlin pseudocode.**

```kotlin
// --- MainActivity: input + validation + navigation ---
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // 1) restore last inputs from SharedPreferences
        val prefs = getSharedPreferences("bmi", MODE_PRIVATE)
        binding.heightEdit.setText(prefs.getString("h", ""))
        binding.weightEdit.setText(prefs.getString("w", ""))

        binding.calcBtn.setOnClickListener {
            val h = binding.heightEdit.text.toString().toDoubleOrNull()
            val w = binding.weightEdit.text.toString().toDoubleOrNull()
            if (h == null || w == null || h <= 0.0 || w <= 0.0) {
                Toast.makeText(this, "Invalid input", Toast.LENGTH_SHORT).show()
                return@setOnClickListener            // validation first
            }
            // 2) save inputs, then navigate with an EXPLICIT Intent + extras
            prefs.edit().putString("h", h.toString()).putString("w", w.toString()).apply()
            val intent = Intent(this, ReportActivity::class.java)
            intent.putExtra("height", h); intent.putExtra("weight", w)
            startActivity(intent)
        }
    }
}

// --- ReportActivity: receive extras, compute, display ---
class ReportActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val h = intent.getDoubleExtra("height", 0.0)   // read the extras
        val w = intent.getDoubleExtra("weight", 0.0)
        val bmi = w / (h * h)
        val category = when {                          // business logic
            bmi < 18.5 -> "Underweight"; bmi < 24.9 -> "Normal"; else -> "Overweight"
        }
        binding.resultText.text = "BMI = %.1f (%s)".format(bmi, category)
    }
}
```

Talking points: validation with `toDoubleOrNull` + Toast [T02 p45-46]; explicit Intent + `putExtra`/`getExtra` [L02 p53, p66-67]; SharedPreferences `apply()` [ST p12-17]; the `when` expression is Kotlin's switch [L02 p37-38]. If asked for Room history: add an `@Entity` record + DAO insert on Save.

---

# Part II — 生命周期 (Lifecycle)

## 10. What are the Activity lifecycle states and callbacks? [L02 p54-58, L8 p9-24]

**Q: Name the states and callbacks.**

- **6 states**: Created → Started → Resumed (Running) → Paused → Stopped → Destroyed.
- **7 callbacks**: `onCreate()` → `onStart()` → `onResume()` → `onPause()` → `onStop()` → `onRestart()` → `onDestroy()`.
- Why so many states: a screen may be visible-but-unfocused (dialog on top), invisible (backgrounded), or destroyed by a configuration change; developers must balance user experience against system resources — keep resources while visible, release when not.

## 11. Typical callback sequences (memorize these 4) [L02 p58, L8 p24]

| Scenario | Sequence |
|---|---|
| First launch | `onCreate → onStart → onResume` |
| Open another Activity, then Back | `onPause → onStop →` (back) `onRestart → onStart → onResume` |
| **Rotate / fold (configuration change)** | `onPause → onStop → onDestroy → onCreate → onStart → onResume` (destroy-and-recreate!) |
| Press Home | `onPause → onStop` |

Judge any scenario on two axes first: **is it visible? does it have focus?** Visible without focus = Paused; not visible = Stopped; returning from Stopped always passes `onRestart`.

## 12. What does each callback do (what goes where)? [L8 p13-22]

- `onCreate` — runs once; initialize, inflate the UI (`setContentView`).
- `onStart` — becomes visible (every time); quick UI refresh.
- `onResume` — has focus, interactive; start camera/sensors/animations (e.g. QR scanner starts the camera).
- `onPause` — lost focus, still partly visible; **first place to release focus-bound resources** (camera lock). Don't run long work here.
- `onStop` — no longer visible; stop animations/refreshing, save drafts.
- `onDestroy` — final cleanup.

## 13. Fragment: static vs dynamic. Why use fragments? [L8 p26-47]

- A Fragment is a **"micro-activity"** — a reusable piece of UI that must live inside a host Activity and can be added/removed/replaced at runtime.
- Why: one Activity with switchable tabs, reuse across Activities, tablets/large screens (list+detail), landscape support.
- **Static**: `<fragment android:name="...">` in the Activity's layout XML — fixed, cannot swap at runtime.
- **Dynamic**: `supportFragmentManager.beginTransaction().replace(R.id.container, Fragment()).commit()` — can switch at runtime, `addToBackStack()` for back navigation.
- **Fragment ↔ Activity communication: interface callback** — the Fragment defines an interface, casts the host `context` to it in `onAttach()`, and calls it; the Activity implements it. Avoids holding hard references.

## 14. Fragment lifecycle (10 callbacks) [L8 p48-58]

`onAttach → onCreate → onCreateView → onViewCreated → onStart → onResume → … → onPause → onStop → onDestroyView → onDestroy → onDetach`

- `onAttach` — Fragment attached to its host Context (bind the communication interface here).
- `onCreateView` — **only inflates and returns the layout**.
- `onViewCreated` — the view hierarchy exists; find views, bind data, restore state.
- `onDestroyView` — the view is destroyed (the Fragment itself may survive, e.g. in the back stack).
- Fragment's Started/Resumed/Paused/Stopped run **in sync with the host Activity**, but its *view* can be destroyed independently.

## 15. State saving: Bundle vs ViewModel [L8 p25, L04 p32]

- `onSaveInstanceState(Bundle)` — save **minimal transient UI state** (scroll position, typed text); restored in `onCreate(bundle)`. Survives process death but is tiny and serialized.
- **ViewModel** — holds UI data in memory, **survives configuration changes** (rotation/fold) but NOT process death.
- Rule of thumb: ViewModel for data, Bundle as the minimal fallback; persistent data belongs to storage (Part V).

## 16. Back stack & navigation [L8 p64-75]

- Tasks and the **Back Stack** manage activities: a new Activity is pushed on top; Back pops and destroys it (LIFO). Example: Email → Compose → AttachFile; Back twice returns to Email.
- `onBackPressed()` can be overridden to customize behavior.
- Fragment transactions can join the back stack via `addToBackStack()`.
- Navigation component (self-learn): NavGraph + NavHost + NavController. [L8 p75]

## 17. Lifecycle-aware components [L8 p60-63]

- **LifecycleOwner** (Activity/Fragment) exposes its `Lifecycle`; **LifecycleObserver** reacts to lifecycle events.
- Value: components start/stop themselves — e.g. a location listener starts updates on ON_START and stops on ON_STOP to save power — instead of duplicating start/stop code in every Activity.
- **LiveData** is lifecycle-aware: only notifies active (STARTED/RESUMED) observers, removes them automatically on destroy.

---

# Part III — 组件与通信 (Components & Communication)

## 18. What are the four app components? [L02 p51-65]

- **Activity** — a single screen with UI the user interacts with; they start each other via Intents.
- **Service** — long-running background operations, no UI.
- **BroadcastReceiver** — subscribes to system/app-wide broadcast events (pub/sub subscriber).
- **ContentProvider** — shares structured data across apps via Content URIs.
- All components are declared in **AndroidManifest.xml**; an app = one process, one main thread by default. (Additional parts: Manifest, Fragments, Views, Layouts, Resources. [L02 p68-69])

## 19. Service [L02 p59-61]

- Runs long operations in the background **without UI**; started with `startService()`, stopped with `stopService()`.
- A **foreground Service** shows a notification so the user knows it runs (typical example: music playback) and is less likely to be killed.
- A bound Service (`bindService`) exposes an interface for clients to call. Note: a Service still runs on the main thread by default — heavy work needs its own thread.

## 20. 系统广播 BroadcastReceiver [L02 p62-63]

- Pub/sub: the sender calls `sendBroadcast(intent)`; receivers registered with a matching `IntentFilter` get `onReceive(context, intent)`.
- Typical events: system announcements (charger connected, headset plugged in), or app-custom commands (e.g. `ACTION_PLAY_MUSIC` from an Activity to a Service).
- `onReceive` runs on the main thread — only short work there.

## 21. App 通信 ContentProvider [L02 p64-65]

- The standard channel for **sharing structured data across apps**: addressed by a **Content URI** (`content://authority/path`), accessed through `ContentResolver` with `query/insert/update/delete`.
- The sandbox forbids directly reading another app's data; the provider is the controlled gate.
- System examples: Contacts, Calendar, MediaStore.

## 22. 组件通信 Intent: explicit vs implicit [L02 p66-67]

- **Explicit**: names the target component — used for navigation inside your own app.
- **Implicit**: declares only an action (e.g. `ACTION_VIEW`, `ACTION_SEND`); the system matches it against intent filters of installed apps — used to invoke other apps without knowing who handles it.
- An Intent can carry **extras** (key-value data) to the target. A brief answer on "communication between components" should mention: activities start each other via intents, services are started by intents, broadcasts are delivered as intents. [L02 p53]

## 23. AndroidManifest & intent filters [T02 p14-15, L02 p69]

- The Manifest declares every component (Activity/Service/Receiver/Provider), permissions (`uses-permission`), and app metadata; the system reads it at install time.
- **Intent filters** advertise what a component can handle. The classic entry point: `action MAIN` + `category LAUNCHER` marks the launch Activity.
- Networking requires `<uses-permission android:name="android.permission.INTERNET"/>` declared here. [L09 p60]

---

# Part IV — 并发 (Concurrency)

## 24. UI thread & the two iron rules [L09 p9-27]

- By default one app = one process with **one Main/UI thread** + worker threads; all components and lifecycle callbacks run on the main thread.
- The UI thread maintains a **MessageQueue** processed by a **Looper** (FIFO); clicks, lifecycle callbacks and drawing requests are all messages.
- The UI toolkit is **not thread-safe**. **Two iron rules: (1) never block the UI thread; (2) never touch the UI from a non-UI thread.** Violating (2) throws "Only the original thread that created a view hierarchy can touch its views"; violating (1) freezes input and drawing → ANR (Application Not Responding).

## 25. Update UI from a background thread (3 ways) [L09 p27-28]

```kotlin
view.post { binding.text.text = result }                    // 1) View.post
runOnUiThread { binding.text.text = result }                // 2) Activity.runOnUiThread
Handler(Looper.getMainLooper()).post { binding.text.text = result }  // 3) Handler
```

**When to use which:** you already hold a View reference → `view.post`; you are inside an Activity → `runOnUiThread`; posting from a helper/non-Activity class → `Handler(Looper.getMainLooper())`.

## 26. AsyncTask & why deprecated [L09 p30-37]

- Generic class `AsyncTask<Params, Progress, Result>` with four steps: `onPreExecute` (UI) → `doInBackground` (background, may `publishProgress`) → `onProgressUpdate` (UI) → `onPostExecute` (UI).
- **Deprecated in Android 11** because it is **not lifecycle-aware**: the Activity may be destroyed while the task runs → callbacks touch dead views → NPE / memory leaks; configuration changes orphan the old task from the new UI.
- Modern replacements: Executor + Handler, **Coroutines**, WorkManager for deferrable long work.
- **When to use which:** simple one-off background work → Executor + Handler; lifecycle-aware async that cancels automatically → **Coroutines** (`viewModelScope`); deferrable work that must survive app exit (uploads/syncs) → WorkManager.

## 27. Handler & lifecycle cleanup [L09 p39-40]

- A `Handler` posts messages/Runnables to a thread's message queue — typically used to send results **back to the main thread** from a background worker.
- Explicit lifecycle management: call `handler.removeCallbacksAndMessages(null)` in `onDestroy()` so pending messages referencing a destroyed Activity are dropped (leak/NPE prevention).

## 28. Executor & thread pool [L09 p41-43]

- Creating a `Thread` per task is expensive; an **Executor reuses a pool of threads** — tasks are queued and picked up by pooled workers; concurrency is controlled.
- Classic combo: submit heavy work to the Executor, post the result back to the main thread with a Handler; Room DB instances and app-wide pools are good **Singletons**.

## 29. Coroutines & dispatchers [L09 p44-54]

- A coroutine is a **lightweight concurrency unit — not a thread**: it can **suspend** (yield the thread) and **resume**, even on a different thread; thousands can run on a few threads.
- Builders: `launch` (fire-and-forget, returns a Job), `async` (returns a `Deferred`, `await()` the result), `runBlocking` (blocks the current thread — tests only).
- **Dispatchers**: `Main` = UI; `IO` = network/file/DB; `Default` = CPU-bound; `Unconfined` = not confined (testing).
- Use scopes tied to lifecycle (`viewModelScope`, `lifecycleScope`) so work cancels automatically — structured concurrency.

```kotlin
viewModelScope.launch {
    val user = withContext(Dispatchers.IO) { repository.getUser(id) }  // background
    _user.value = user                                                  // back on Main
}
```

## 30. Networking & HTTP clients [L09 p55-62, T09]

- An app **cannot connect directly to a remote database**; it goes through a **Web Service** (HTTP + JSON/XML), typically REST-style.
- Three required steps: **(1) declare `INTERNET` permission in the Manifest; (2) run the request on a background thread** (main-thread networking throws `NetworkOnMainThreadException`); (3) parse the JSON response and update the UI on the main thread.
- Client ladder: `Socket` (lowest level, raw response incl. headers) → `HttpURLConnection` (standard library HTTP) → OkHttp (connection pool, interceptors) → **Retrofit** (declarative interface, recommended).
- **When to use which:** typical REST API → **Retrofit** (recommended, declarative); need low-level control / interceptors → OkHttp; no third-party library allowed → HttpURLConnection; custom binary protocol → Socket.
- JSON: key-value pairs, `{}` objects, `[]` arrays; parse with `JSONObject`/`JSONArray` or Gson. [T09 p35-39]

---

# Part V — 存储细节 (Storage Details)

## 31. SharedPreferences details [ST p12-17]

- **Use for:** small key-value settings/preferences (user name, theme flag, high score) — NOT structured or sensitive data. Structured → SQLite/Room [ST p44]; sensitive → EncryptedSharedPreferences / DataStore.
- Only primitive key-value types; XML file at `/data/data/<pkg>/shared_prefs/`; app-private.
- `MODE_PRIVATE` = only this app can read/write (the MODE_WORLD_* flags are deprecated).
- `apply()` writes to memory immediately and to disk **asynchronously** (preferred on the main thread); `commit()` writes synchronously and returns a boolean (only when you must confirm the write).
- **Not encrypted — never store passwords/tokens**; EncryptedSharedPreferences or DataStore for sensitive values. Clearing app data wipes it.

## 32. Internal vs external storage [ST p33-43]

| | Internal | External (app-specific) | Public media |
|---|---|---|---|
| Path | `/data/data/<pkg>/files/` | `/storage/emulated/0/Android/data/<pkg>/files/` | shared collections |
| API | `openFileOutput` / `getFilesDir` | `getExternalFilesDir()` | **MediaStore** |
| Visible to user/other apps | no | yes (via file manager) | yes |
| Permission | none | none | `READ_MEDIA_*` runtime (Android 13+) |

**Use for:** internal → files only this app needs (private, no permission); external app-specific → files the user / other apps may inspect (still no permission); MediaStore → public media shared across apps (runtime permission).

`res/raw/` = read-only files shipped inside the APK, read with `openRawResource()`. [ST p43]

## 33. SQLite & Room [ST p44-67]

- **Use when:** structured records that must be queried (books, contacts, chat history). Small settings → SharedPreferences; raw/unstructured files → file I/O.
- SQLite: embedded relational database inside the app; plain SQL CRUD via `SQLiteOpenHelper` — boilerplate-heavy and SQL errors only surface at runtime.
- **Room (the recommended ORM layer)**: `@Entity` maps a data class to a table; `@Dao` declares queries **verified at compile time**; `@Database` is the singleton holder.

```kotlin
@Entity data class Book(@PrimaryKey val id: Int, val title: String, val pagesRead: Int)

@Dao interface BookDao {
    @Query("SELECT * FROM Book") fun getAll(): LiveData<List<Book>>
    @Insert fun insert(book: Book)
}

@Database(entities = [Book::class], version = 1)
abstract class AppDatabase : RoomDatabase() { abstract fun bookDao(): BookDao }
```

- Make the DB instance a **Singleton**; DAO methods can return `LiveData`/suspend functions so the UI refreshes automatically.

## 34. Repository pattern [ST p68-76]

- Sits between the ViewModel and the data sources, presenting **one clean interface over multiple sources** (Room + network + prefs).
- Typical strategy: **serve the cached Room data first (fast), refresh from the network in the background, write results back to Room** — the LiveData/Flow chain pushes updates to the UI; offline-first and testable (swap in a fake repository in tests).

---

# Part VI — UI

## 35. Rendering cycle, margin vs padding [L03 p43-45]

- The UI is drawn in **three passes: Measure → Layout → Draw** (fast, back-to-back).
- Whatever the shape, a View draws within a **rectangular** boundary. **margin** = space between the View's outer rectangle and neighbours/parent (outside); **padding** = space between the rectangle and its content (inside).
- Size options: `wrap_content`, `match_parent`, fixed dp, and `0dp/match_constraint` in ConstraintLayout. Deeply nested ViewGroups trigger repeated measure passes → jank; keep the hierarchy flat.

## 36. Layouts & selection [L03 p59-78]

- **FrameLayout** — single child stacked; use for one overlay/placeholder view or the **Fragment container**.
- **LinearLayout** — one direction; `layout_weight` distributes leftover space; use for simple rows/columns of widgets.
- **TableLayout** — rows and columns; use for form-like grids.
- **RelativeLayout** — position relative to parent/siblings; legacy, largely superseded by ConstraintLayout.
- **ConstraintLayout** — constraint-based, the **recommended default**: flat hierarchy, `match_constraint`, bias/chains/guidelines; use for complex/adaptive screens.
- Selection answer: prefer ConstraintLayout for complex/adaptive screens; LinearLayout for simple rows; avoid deep nesting (performance).

## 37. dp / sp / px [L03 p37-42, T04 p7-8]

- **dp** (density-independent pixel): 1dp = 1px on a 160dpi screen; scales with density. `px = dp × dpi / 160`.
- **sp**: like dp but also scales with the user's font-size setting — **use for text**.
- **px/pt/mm/in** are fixed physical units that do not adapt to density.
- Screen basics: size (diagonal inches), resolution (px), density buckets mdpi=160 (baseline) … xxxhdpi=640.

## 38. RecyclerView recycling [RV p20-31]

- The replacement for ListView for large lists. Three collaborators: **LayoutManager** (Linear/Grid/Staggered) decides arrangement; **Adapter** binds data; **ViewHolder** holds the item's view references; RecyclerView owns the **recycling pool**.
- Adapter's three overrides: `getItemCount()`, `onCreateViewHolder(parent, viewType)` (inflate the item layout), `onBindViewHolder(holder, position)` (bind data into a recycled holder).
- **Vending-machine metaphor**: only the visible handful of ViewHolders exist; views scrolled out are recycled into the pool, rebound with new data and reinserted — 1000 items need ~a dozen views.

## 39. DiffUtil & ListAdapter [RV p32-40]

- `notifyDataSetChanged()` rebinds everything and loses animations. **ListAdapter + DiffUtil** computes the diff **on a background thread** and refreshes only changed items.
- Implement `areItemsTheSame` (same item identity — compare ids) and `areContentsTheSame` (same content — compare fields).

## 40. ViewBinding vs DataBinding [RV p7-19]

- **ViewBinding**: at compile time a binding class is generated per layout XML (`activity_main.xml` → `ActivityMainBinding`), replacing `findViewById` with type-safe, null-safe access (`binding.nameText`). You still set values manually.
- **DataBinding**: layout wrapped in `<layout>` with `<data>` variables; `@{user.name}` expressions bind data so **the UI updates automatically when data changes** (observer pattern; fits MVVM). `@={}` is **two-way binding** (input writes back) — convenient for forms but can break MVI's unidirectional flow.
- Choose: only need view access → ViewBinding; data-driven UI → DataBinding.

## 41. Widgets & events [T3 p3-20]

- Common widgets: Button/ImageButton, EditText, CheckBox, ToggleButton, RadioGroup+RadioButton (mutually exclusive), RatingBar, Spinner.
- Shared attributes: id, layout_width/height (wrap_content / match_parent), weight, gravity, padding/margin.
- Events: listener interfaces — `OnClickListener`, `OnLongClickListener`, `OnFocusChangeListener`, `OnKeyListener` — set with `setOnClickListener { }` in code or the XML `android:onClick` attribute.

## 42. Toast / Snackbar / Dialog [T3 p21-32]

- **Toast**: lightweight, non-blocking, auto-dismisses; no interaction.
- **Snackbar**: Material bottom bar, may carry one action button, swipeable (e.g. "UNDO").
- **Dialog**: modal — blocks until the user handles it (e.g. About / confirm-delete).
- Choose by "does the user need to act?": no → Toast; optional undo → Snackbar; must confirm → Dialog.

## 43. Menus [T04 p34-48]

- **Options Menu**: Action Bar / overflow menu — page-level operations; inflate in `onCreateOptionsMenu`, handle in `onOptionsItemSelected`.
- **Context Menu**: long-press on a view — item-level operations (copy/delete); `registerForContextMenu`.
- Side navigation: DrawerLayout + NavigationView.

## 44. Multi-screen & localization [T04 p3-33, L03 p66-78]

- Never hard-code sizes: use dp/sp, wrap_content/match_parent/0dp, flexible ConstraintLayout, alternative density bitmaps, test on several emulators.
- **Configuration qualifiers**: `res/layout-land/` (landscape layout), `values-zh/` (Chinese strings); the system picks the best match and falls back to the default.
- **i18n** = designing the app to be adaptable to languages/regions; **l10n** = the actual translation. Extract user-visible strings into `strings.xml`; fallback chain e.g. values-zh-rCN → values-zh → values.

---

# Part VII — 平台 (Low Frequency)

## 45. Android software stack [L01 p26-32]

Four layers, top-down: **System Apps** (Home, Contacts, Browser — replaceable) → **Java API Framework** (Activity Manager, Window Manager, View System, Content Providers, Package/Resource Manager) → **Native C/C++ Libraries + Android Runtime (ART + core libs)** (SQLite, OpenGL, WebKit, Media) → **Linux Kernel** (drivers, power, memory, Binder IPC). Upper layers depend on lower ones; lower layers hide implementation details.

## 46. Build chain: DEX / ART / APK [L01 p35-48]

- Java/Kotlin source →(javac/kotlinc)→ **JVM bytecode** →(DEX compiler)→ **DEX** → executed by **ART**.
- **Dalvik** was pure JIT; **ART** (Android 5+) = **AOT + JIT** hybrid; since Android 7 only a small set is AOT-compiled at install, the rest is JIT-compiled at runtime guided by usage profiles.
- JVM bytecode and DEX are **not machine code** — the VM produces the final machine code.
- **APK** = dex + resources + native libs + Manifest, packaged and **signed** before installation.

## 47. Why architecture? SoC / God Activity [L04 p9-15]

- Shipping ad-hoc hacks under deadline pressure accumulates **technical debt**; smells include copy-paste code and **stuffing all business logic into one Activity**.
- A **God Activity** draws buttons + applies scheduling rules + saves settings + sends device commands: one file every change touches, team conflicts, untestable.
- **Separation of Concerns**: UI (display + capture interaction) / Application logic (rules + coordination) / Data access (devices + storage) — agree on interfaces so teams work in parallel; swap the data source without touching the UI or rules.

## 48. Event-driven programming [L02 p49-50]

- Procedural code runs top-to-bottom; **event-driven** code is invoked when something happens: user actions (click/tap/type), system events (rotation, lifecycle changes), external input (sensors).
- Pattern: **Event → Listener/Callback → your code**; the system calls registered listeners instead of the app polling. Lifecycle methods ARE system callbacks.

---

# Part VIII — 老师 PPT 提问与课堂演示 (Teacher's in-PPT Questions & Demos)

> **为什么单独成 Part**：老师 PPT 上的 **Question: 幻灯片** 与 **课堂演示** 是最直接的出题证据；本 Part 全部按课件实证补齐，不凭印象猜重点。
> **来源锚点**：`extracted_texts/<deck>.txt:<行号>`（逐行定位）。⚠️ 行首 `\f` = PDF 换页首行，所以 `^Why` 这类 grep 会漏，必须容忍 `\f`。
> **图片里的代码**（IDE 截图等）文本层未识别 → 全量抽图在 `期末考试/slide_images/<deck>/`，清单 `slide_images/manifest.md`（本次 1461 张，其中 `cand=YES` 候选代码图 544 张）。

## 49. Teacher's "Question:" slides — 6 问 / 7 页 🔴

**Q1 — "Question: Why need configure JDK in Android Studio?"** [L02_AppComponent_final.txt:164]
- **Answer:** Android apps are written in **Java or Kotlin, and both are JVM (Java Virtual Machine) languages**; their source code is compiled by the Java/Kotlin compiler into JVM bytecode, which is then compiled to **Dalvik bytecode (DEX)** and executed on the **ART VM**. Android Studio therefore needs a **JDK** to supply that Java toolchain (`javac` + the JVM) used to compile the app and to run the build. The tutorial deck states the same requirement directly: "**Before installing Android Studio, your system needs to have Java Development Kit (JDK) from Oracle**" (T01, "Android Studio Setup" slide).
- 中文：JDK = javac/JVM 工具链；Java/Kotlin → JVM bytecode → DEX → ART。→ 关联 §46、§50-21

**Q2 — "Question: Which layer does Google Mobile Services Framework (GMS) lie in ?"** [L01_Intro_final.txt:601]
- **Answer:** GMS spans the **top two layers** of the stack: its core apps (Play Store, Maps, …) sit in the **System Apps** layer, while **Google Play Services** provides essential APIs (push notifications, location, authentication, …) that apps call through the **Java/Android API Framework** layer. GMS is **not part of AOSP** — it belongs to the proprietary **Service Ecosystem**: "**Android = AOSP + Vendor Specific Components + Service Ecosystem**" (L01, "Android Open Source Project" slide).
- 中文：GMS = 系统应用层 + API 框架层；属 Service Ecosystem，不属 AOSP。→ 关联 §45

**Q3 — "Question: Which layer(s) does the above optimization may take place in?"**（2 页：Xiaomi Hyper OS 3 / OPPO Color OS）[L01_Intro_final.txt:762, 768]
- **Answer:** Vendor optimizations can take place in **any layer of the software stack** — the deck's own conclusion is "**Vendors may extend Android across the entire software stack. New hardware → Driver → HAL → Framework/API → Application**". Concretely: **Linux Kernel** (drivers, scheduling, memory/power), **Native C/C++ libs + HAL + ART** (hardware abstraction, runtime), **Java API Framework** (APIs, system services), **System Apps / UI** (vendor UI such as One UI / MIUI / ColorOS).
- ⚠️ 两页优化的具体条目本身是**图片**（文本层无内容）→ 见 `slide_images/2026_EE5415_L01_Intro_final/`。

**Q4 — "Question: UI components are not thread-safe, how should we handle this?"** [L09_Thread.txt:380]
- **Answer:** The UI toolkit (Views, ViewGroups) is **not thread-safe**, so: **(1) run long operations on a background thread**; **(2) never access the UI toolkit from a non-UI thread** — post the result back to the UI thread with one of the three guaranteed methods: `View.post(Runnable)`, `activity.runOnUiThread(Runnable)`, `new Handler(Looper.getMainLooper()).post(Runnable)`. Blocking the UI thread hurts responsiveness (ANR); touching views from another thread throws "Only the original thread that created a view hierarchy can touch its views".
- → 关联 §24（两条铁律）、§25（三招）

**Q5 — "Question: Where to put?"**（A bank app placed in the background for a certain period will require the user to re-login.）[L8_Fragment.txt:242]
- **Answer:** Put the session-timeout / re-login check in **`onStart()`** — it is called **every time the Activity becomes visible to the user (including the first time)**, so it fires on first launch *and* every time the app returns from the background. `onRestart()` also fires when returning from Stopped but **not on first launch**; `onCreate()` is for time-consuming setup and pre-verifications, not per-return checks.
- → 关联 §11、§12

**Q6 — "Question: Change from English to Chinese?"** [L8_Fragment.txt:313]
- **Answer:** Switching the system language is a **configuration change**, exactly like rotating the screen: the Activity is **destroyed and recreated** — `onPause → onStop → onDestroy → onCreate → onStart → onResume`. UI state is lost unless saved in `onSaveInstanceState()` (Bundle) and restored in `onCreate(bundle)`; **only a minimal amount of data** belongs in the Bundle. (The recreation is also what makes the new language's resources take effect.)
- → 关联 §11、§15、§44

## 50. Question-form slide titles（技术类 23 条）🔴

| # | 标题（PPT 原文） | 来源 file:line | 可抄英文答案 / 处置 |
|---|---|---|---|
| 1 | Where to put?（MOBA game app / Map app） | L8_Fragment.txt:165 | **`onStart()`** — "Every time the Activity gets visible to User (including the first time)"; quick/small UI updates that may change when re-enter (battlefield map, location cursor). `onCreate()` = time-consuming setup + pre-verifications. |
| 2 | Where to put?（QR code scan?） | L8_Fragment.txt:181-182 | **`onResume()`** — the Activity gains input focus and the user can interact; start camera/sensors/animations here and release in `onPause()` ("First time to consider releasing resources (e.g., release lock on Camera)"). |
| 3 | What is a Fragment? | L8_Fragment.txt:335 | "Represents a behavior or portion of the UI in an activity (microactivity)"; must be hosted in an activity; lifecycle tied to the host activity; can be added or removed at runtime. → 已并入 §13 |
| 4 | Why do you need Fragments? | L8_Fragment.txt:353 | Switch several UI views in a single Activity (tabs); reuse the same Fragment across several Activities; make better use of larger screen space on tablets; support different layouts for portrait/landscape. → 已并入 §13 |
| 5 | How to make a Fragment? | L8_Fragment.txt:377 | Extend `Fragment`; provide appearance in XML; override `onCreateView` to link the appearance; use the Fragment in XML (static) or in runtime code (dynamic). → 已并入 §13 |
| 6 | How to make a Fragment Programmatically? | L8_Fragment.txt:525 | Same three steps + get a `FragmentManager` reference → `beginTransaction()` → add/remove/replace → `commit()`; the container in XML is a `FrameLayout` (not a `<fragment>` tag). → 已并入 §13 |
| 7 | Think: why interface here? | L8_Fragment.txt:438 | The Fragment must not hold a hard reference to its host Activity (the host can be destroyed/recreated; the Fragment should stay reusable). The Fragment declares `interface OnItemSelectedListener`, the Activity implements it, and `onAttach()` casts the `Context` → decoupled, no leak, explicit `ClassCastException` guard. → 已并入 §13 |
| 8 | Why need Architecture Design | L04_AppArch_final.txt:88 | Avoid short-term hacks / ad-hoc fixes; external factors (tight deadlines) lead to poor decisions about app design and structure; **technical debt** makes the app harder to maintain long-term; balance on-time delivery against future maintenance burden. → 已并入 §47 |
| 9 | Where should each responsibility belong? | L04_AppArch_final.txt:157 | **Separation of Concerns**: UI (displaying data + capturing user interactions) / Application logic (processing the data) / Data access (local database, webservice). Smart-Home growth (more rooms, automation, unreliable Wi-Fi, several devices) must not all live in `MainActivity`. → 已并入 §47 |
| 10 | Why need so many lifecycle states? | L04_AppArch_final.txt:330 / L02_AppComponent_final.txt:695 | PPT 原话："Mobile interaction changes quickly. A screen can remain visible after losing focus, disappear temporarily, or require recreation. A good mobile app developer need balance a smooth user experience with efficient use of system resources." → 已并入 §10 |
| 11 | Why learn Kotlin | L02_AppComponent_final.txt:309 | Complete null safety; use all Java libraries in Kotlin too; Kotlin has coroutines (multi-threading); less code. → 已并入 §8 |
| 12 | Is it meant to Replace Java? | L02_AppComponent_final.txt:292 | "Not 100%, but Google expect most of the Android apps to be developed by Kotlin in the future"; Kotlin is "just more flexible Java", a more powerful language, supports lightweight coroutines; apps can be built on Kotlin along with Java and C++ alongside; in this course you may stick to Java to reduce the learning burden. → 已并入 §8 |
| 13 | nullable variable is declared by the <type>? | L02_AppComponent_final.txt:390 | The `?` after the type: `val name: String? = null`; `name?.length` = safe call (null); `name!!.length` = non-null assertion (error); `name?.length ?: 0` = Elvis default. → 已并入 §8 |
| 14 | What are Events in Android ? | L02_AppComponent_final.txt:603 | An event is "a signal indicating that something has happened and may require the app to respond"; triggered by **user interactions** (tap/swipe/type), **system events** (rotation, permission results, connectivity, lifecycle changes), **external inputs** (sensors, location, Bluetooth, notifications); apps register a listener/callback instead of polling. → 已并入 §48 |
| 15 | What is XML? / Why XML? | L03_UI_final.txt:630, 646 | XML = **Extensible Markup Language**; a markup language encloses data within tags. **Why:** interoperable (platform- and technology-independent — Android/iOS/Linux/Windows, Java/Kotlin/PHP/C/C++/.NET all read it); used to transfer information between technologies; usable as a **textual database** (no database software required); used as **deployment descriptor** (e.g. `AndroidManifest.xml`); often used as a **configuration file**. Android uses **XSD** to define the rules for `AndroidManifest.xml` and layout XML. |
| 16 | What is a Thread? | L09_Thread.txt:120, 135 | Multi-thread conceptual view: **parallel computation running in a process**; each thread has its own **program counter and stack**, while **heap and static areas are shared** with other threads. "An Android app <=> One process: **One main thread / UI thread, multiple other threads**." → 已并入 §24 |
| 17 | Why thread management ? | L09_Thread.txt:495 | Since Android 3.0 multiple AsyncTasks are executed **sequentially**; need to dynamically adjust the number of concurrent threads based on the device's current workload and power state; multiple threads accessing shared data can lead to inconsistency → must ensure **thread safety**; **reusing threads improves efficiency**; other considerations: resource management, performance optimization. → 补充 §28 |
| 18 | Why Networking? | L09_Thread.txt:660 / T09_HKDConvertor.txt:11 | There should not be a limit for storing the data; data can be accessed from anywhere in the world; Android devices have great mobility and connectivity; many applications use data and services via the Internet. **HTTP** = Hyper Text Transfer Protocol; **URL** = Uniform Resource Locator. → 补充 §30 |
| 19 | How to access SharedPreferences? | Storage.txt:226 | One preferences file tied to one activity → `getPreferences(int mode)`; several files shared across app components → `getSharedPreferences(String filename, int mode)`, e.g. `getSharedPreferences("BMI", MODE_PRIVATE)`. `MODE_PRIVATE` (value 0) = only your app can access the file (currently the only allowed option); `MODE_WORLD_READABLE` / `MODE_WORLD_WRITEABLE` abandoned since Android 7. → 已并入 §31 |
| 20 | What is a database? | Storage.txt:526 | A database is organized as **tables → rows → columns** (example: `person(_id, name, age, email)`, `car(_id, make, model, year)`); **SQL** is used to access and modify a relational database. → 已并入 §33 |
| 21 | What is Android Studio? / What is Android? | T01_AS_final.txt:67 / L01_Intro_final.txt:115, 119 | Android Studio = **the official IDE** for Android development (since Dec 2014), based on **IntelliJ IDEA Community Edition** (free); ships with the IDE, Android SDK tools, Android Platform and emulator system images; **needs a JDK** installed first. Android (comprehensive answer) = **a software stack**: operating system (Linux, manages CPU/memory/disk) + middleware (highly abstracted application framework) + key applications (Phone/Contacts/Messages/Mail). → 已并入 §45 |
| 22 | Why we use mipmap instead of drawable to store Launcher icons? | T04_Menu_final.txt:130-131 | A large number of Android devices use **higher-resolution launcher icons**, so **all mipmap density variants are kept in the APK** (`res/mipmap-mdpi … xxxhdpi/ic_launcher.png`); for `drawable`, only the default `drawable` and `drawable-xhdpi` files are kept to **reduce the size of the APK**. |
| 23 | Why need it? Think of it.（`executePendingBindings()`） | EE5415_RecycleView.txt:838 | By default the data sync occurs **in bulk later** on the Main/UI thread's MessageQueue; `binding.executePendingBindings()` makes sure the pending updates **take effect immediately**. |

**排除（非技术 / 非考点标题）**：`Why Humans Dominate the Earth?`（L03:182，书摘）、`Why you doing something is more important than How and What.`（L03:231，TED 引用）、`pain points?` / `What's lacking in existing solutions?` / `How does it improve users' lives or work?` / `communities, or the market?` / `solution?`（L03:213-220, 425，项目 pitch 模板）、`Who is this cat?` / `Where did "Mochi" go ?` / `taken to a vet?` / `together?`（L03:345-364，校园猫设计思维场景）、`what is the main idea of the app?` / `problems that your app intends to address?`（L01:1075, 1077，项目 pitch）、`Fancier UI/UX design?` / `Different level of difficulties?` / `Record System?` / `AI players ?`（L02:103-111，游戏项目点子清单）。

## 51. 课堂演示 / Lab demos（按课件 12 条）🔴

| 课件 | 演示内容 | 关键 API / 机制 | 考点角度 | 05 已有 |
|---|---|---|---|---|
| T01 AS | "My Calendar" 第一个 app：装 Android Studio + SDK API 33 + 建 AVD 并跑起来 | 项目结构（"where should each file go?"）、AVD、SDK、需先装 JDK | 环境 / 项目结构题 | §45、§50-21 |
| T02 BMI | 输入身高体重 → 校验 → 第二屏算 BMI | `EditText`、`toDoubleOrNull`、显式 Intent + `putExtra`/`getExtra`、Toast | 设计题伪代码首选场景 | §9 ✅ |
| T3 BMI enhanced | 布局 + 控件 + 横屏 + "About BMI" 对话框 | Linear/Constraint/TableLayout、ImageButton/EditText/CheckBox/RadioButton/ToggleButton/RatingBar、landscape 布局、Dialog | 布局 / 控件 / 横屏适配 | §36 §41 §42 §44 |
| T04 Menu | Options/Context 菜单 + 多语言 + launcher icon + Lab04「Localize the BMI App」 | `onCreateOptionsMenu`/`onOptionsItemSelected`、`registerForContextMenu`、`values-en-rUS`/`values-es-rVE`、mipmap vs drawable | 菜单 + 本地化 + mipmap | §43 §44、§50-22 |
| T09 HKDConvertor | 联网换算 app | Web Service(HTTP+JSON)、`java.net`/HttpURLConnection/OkHttp/Retrofit、后台线程 + 回主线程 | 联网三步 + 客户端梯队 | §30、§50-18 |
| 2627A ProgrammingTest | Personal Library App（已考，25%） | Main/Add/Summary Activity + Intent extras + 校验 + SQLite + SharedPreferences + Options Menu | 老师「通信 + 存储 + 生命周期」三板斧的实证 | §1 §2 §31 §33 |
| Storage | Setting Demo App（PreferenceFragment）+ Highest Score App | `androidx.preference`（`preference` / `preference-ktx`）、`res/xml/settings.xml`、`res/values/arrays.xml`、`startActivityForResult()`、`showUserSettings()`、SharedPreferences 存最高分 | 偏好设置 + 资源文件结构 | §31（补 PreferenceFragment） |
| L09 Thread | Threading ViewPost（Java/Kotlin）、Handler 生命周期、Ask AI 练习 | `View.post` / `runOnUiThread` / `Handler.post`、`removeCallbacksAndMessages(null)` | 并发三招 + 清理 | §25 §27（⚠️ 代码在图片里） |
| L8 Fragment | Fragment 静态布局示例（`activity_main.xml` + `ItemListFragment.java`） | `<fragment>` + `onCreateView` + 接口回调 | Fragment 静态/动态 + 通信 | §13 §14 |
| L04 AppArch | Smart Home App / God Activity 演示 | SoC 三层、Presenter/ViewModel/Intent | 架构动机 | §47 §3-§6 |
| L02 AppComponent | Kotlin 语法演示（Kotlin REPL、Java→Kotlin 自动转换） | `val/var`、null safety、`when`、集合 | Kotlin 语法题 | §8 |
| RecycleView | RecyclerMultiViewDemo、多 view type | `getItemViewType` + 多个 ViewHolder | 多类型列表 | §38 §39 |
| L01 Intro | 软件栈 + 厂商优化页 | — | 见 §49 Q2/Q3 | §45 |
| L03 UI | 校园猫 Mochi 设计思维 | — | 非考点 | 排除 |

### 逐份课件条目数（14 份，允许为 0）

| 课件 | Question: 幻灯片（行） | 提问式标题（幻灯片） | 演示 | 小计 |
|---|---|---|---|---|
| 2026_EE5415_L01_Intro_final | 3（601 / 762 / 768） | 2（115 / 119） | 0 | 5 |
| 2026_EE5415_L02_AppComponent_final | 1（164） | 5（292 / 309 / 390 / 603 / 695） | 1 | 7 |
| 2026_EE5415_L03_UI_final | 0 | 2（630 / 646） | 0 | 2 |
| 2026_EE5415_L04_AppArch_final | 0 | 3（88 / 157 / 330） | 1 | 4 |
| 2026_EE5415_L8_Fragment | 2（242 / 313） | 7（165 / 181 / 335 / 353 / 377 / 438 / 525） | 1 | 10 |
| 2026_EE5415_L09_Thread | 1（380） | 4（120 / 135 / 495 / 660） | 1 | 6 |
| 2026_EE5415_Storage | 0 | 2（226 / 526） | 1 | 3 |
| EE5415_RecycleView | 0 | 1（838） | 1 | 2 |
| 2026_EE5415_T01_AS_final | 0 | 1（67） | 1 | 2 |
| 2026_EE5415_T02_BMI-final | 0 | 0 | 1 | 1 |
| 2026_EE5415_T3_BMI_enhanced_final | 0 | 0 | 1 | 1 |
| 2026_EE5415_T04_Menu_final | 0 | 1（130-131） | 1 | 2 |
| 2026_EE5415_T09_HKDConvertor | 0 | 1（11） | 1 | 2 |
| 2627A-ProgrammingTest | 0 | 0 | 1 | 1 |
| **合计** | **7 行 → §49 共 6 条** | **29 → §50 共 23 行** | **12** | **48** |

**Java 对照（用户只会 Java）**：本 Part 未新增代码块；提到的 Kotlin 写法 → `toDoubleOrNull()` ≈ `Double.parseDouble()` + try/catch；`when` ≈ `switch`；`binding.executePendingBindings()` / `Handler.post()` / `runOnUiThread()` 在 Java 中同名可用。

---

# Part IX — 考法-代码合体索引 (Exam-Angle ↔ Code)

> **来源**：`slide_images/<deck>/code/_code.md` —— 用户筛出的 **118 张 code 图已逐张人工看图转写**（未用 OCR），本 Part 只挑其中**能出成"填空 1–2 行 / 列常数 / 概念对比 / 伪代码骨架"**的片段，不是全量代码。
> **为什么只挑这些**：期末是 PC 机考、无编辑器、每题上传 `.md` → 只会考伪代码、常数概念、挖空补一两行；且机考（`机考/2627A-ProgrammingTest.pdf`）已完整考过"布局 + 事件 + 跳转 + SQLite 增删查 + Options Menu + SharedPreferences"，所以那类代码降权（见 §53 J 组）。
> **全量转写位置**（要查原文时去这里）：`slide_images/2026_EE5415_L02_AppComponent_final/code/_code.md`（Intent 五种）、`L03_UI`（lateinit/Compose/XML/XSD）、`L04_AppArch`（MVP·MVVM·MVI）、`L09_Thread`（Thread/AsyncTask/Handler/Executor/Coroutine/权限）、`Storage`（SharedPreferences/PreferenceFragment/Room）、`T02_BMI`（布局/MainActivity/ReportActivity/Manifest/校验）、`T04_Menu`（Options+Context Menu）、`T09_HKDConvertor`（Socket/HttpURLConnection/JSON）、`EE5415_RecycleView`（DataBinding/多 viewType/Graphics/动画）。

## 52. 索引表：05 考点 ↔ 代码块 ↔ 考法（先查这张表）🔴

| 05 § | 考点 | 代码块 | 来源 deck / page | 考法 | 优先级 |
|---|---|---|---|---|---|
| §22 | Intent 显式 vs 隐式 | **A1–A5** 五种跳转写法 | L02 p67 | 常数 + 填空 | 🔴 |
| §20 | BroadcastReceiver | **B1** 发广播 / **B2** action 命名 | L02 p67 | 常数 | 🔴 |
| §43 | Menus（Options / Context） | **C1–C6** | T04 p39–44 | 填空 + 对比表 | 🔴 |
| §31 | SharedPreferences | **D1** 写 / **D2** 读 / **D3** PreferenceFragment | ST p15–16, p28–32；T02 p48–49 | 填空 + 概念 | 🔴 |
| §32 | 文件 / 图片解码 | **D4** BitmapFactory 三个 decode | L09 p22/p39；T09 p32 | 概念 | 🟡 |
| §33 | SQLite & Room | **D5** `@Dao/@Insert/@Query` | ST p75 | 填空 | 🔴 |
| §34 | Repository pattern | **D6** Repository 骨架 | ST p75 | 伪代码 | 🔴 |
| §23 | Manifest & intent filters | **G1** activity 登记 / **G2** MAIN+LAUNCHER | T02 p42 | 填空 | 🔴 |
| §30 | 联网权限 | **G3** uses-permission | L09 p60 | 填空 | 🟡 |
| §24–25 | UI 线程 / 回 UI 三写法 | **E1** | L09 p28–29, p39, p41 | 填空 | 🔴 |
| §26 | AsyncTask（已废弃） | **E2** 四回调 + 三泛型 | L09 p35–36 | 填空 | 🟡 |
| §27 | Handler & 生命周期清理 | **E3** | L09 p39 | 填空 | 🔴 |
| §28 | Executor 线程池 | **E4** | L09 p41 | 填空 | 🟡 |
| §29 | Coroutines & dispatchers | **E5** | L09 p47, p53 | 填空 | 🔴 |
| §3–§6 | MVP / MVVM / MVI | **F1–F3** 三套骨架 | L04 p19–45 | 伪代码 | 🔴 |
| §8 | Kotlin 语法 | **H1–H6** Java↔Kotlin 对照 | L02 / T02 / L09 / T09 | 填空 | 🔴 |
| §36 | 图形 drawable / 动画 | **I1–I4** 标签与常数 | RV p76–106 | 常数 | 🟡 |
| §41–42 | 事件 / Toast / Snackbar | **J**（机考已覆盖） | T02 / T3 | — | ⚪ 不背 |

## 53. 代码块（按考法分组 A–J；A–E、G–I 只留可挖空的关键行，F 为三套架构骨架）🔴

### A. 跳转的几种写法（§22）— 最高频：写出来 / 判断类型 [L02 p67]

```kotlin
// A1 显式 · 同应用 Activity
val intent = Intent(this, DetailActivity::class.java); startActivity(intent)
// A2 广播 · 自定义 action 字符串
val intent = Intent("com.example.MY_BROADCAST"); sendBroadcast(intent)
// A3 显式 · 跨应用（包名 + 全限定类名）
val intent = Intent(); intent.setClassName("com.other.app", "com.other.app.TargetActivity"); startActivity(intent)
// A4 隐式 · action 常数 + data
val intent = Intent(Intent.ACTION_VIEW); intent.data = Uri.parse("https://www.google.com"); startActivity(intent)
// A5 显式 · 启动 Service（触发方法不同！）
val intent = Intent(this, MyService::class.java); startService(intent)
```

**Java 对照**：`Intent(this, DetailActivity::class.java)` → `new Intent(this, DetailActivity.class)`；`intent.data = ...` → `intent.setData(...)`；`::class.java` → `.class`。
**挖空点**：`startActivity` / `startService` / `sendBroadcast` 三个触发方法**不能混**；`setClassName(pkg, className)` 两个参数；`Intent.ACTION_VIEW` 是系统常量；隐式 = 只给 action + data，由系统匹配 `<intent-filter>`。
**§22 配套**：显式 = 指定目标；隐式 = 系统选默认 App。

### B. 广播常数（§20）[L02 p67 + manifest]

```java
Intent intent = new Intent("com.example.MY_BROADCAST");  // action 命名惯例：包名.大写动作名
sendBroadcast(intent);                                   // 发送
```

- 接收端：`BroadcastReceiver` 的 `onReceive()`；注册两种 —— **静态**（Manifest `<receiver>` + `<intent-filter>`）/ **动态**（`registerReceiver(receiver, filter)` + `unregisterReceiver`）[L02 p62-63]。
- 系统 action 常数（Manifest 里写全串）：`android.intent.action.MAIN` + `android.intent.category.LAUNCHER`（**两个都要**才算启动入口）[T02 p42]。

### C. Menu 三件套（§43）[T04 p39–44]

```java
// C1 加载 Options Menu（返回 true = 要显示）
@Override public boolean onCreateOptionsMenu(Menu menu) {
    getMenuInflater().inflate(R.menu.menu_options, menu); return true; }
// C2 响应点击（处理了 return true，没匹配 return false）
@Override public boolean onOptionsItemSelected(MenuItem item) {
    switch (item.getItemId()) { case R.id.action_settings: /*...*/ return true; }
    return false; }
// C3 Context Menu 注册（长按触发）
registerForContextMenu(mOutEditText);
// C4 Context Menu 加载（三个参数，返回 void）
@Override public void onCreateContextMenu(ContextMenu menu, View v, ContextMenu.ContextMenuInfo menuInfo) {
    super.onCreateContextMenu(menu, v, menuInfo);
    getMenuInflater().inflate(R.menu.menu_context, menu); }
// C5 Context Menu 点击
@Override public boolean onContextItemSelected(MenuItem item) { /* switch (item.getItemId()) */ }
```

```xml
<!-- C6 菜单资源（Options 与 Context 结构完全一样） -->
<menu xmlns:android="http://schemas.android.com/apk/res/android" >
    <item android:id="@+id/menuItemWelcome" android:title="Welcome to Context Menu!!" />
</menu>
```

**Options vs Context 对比（必背）**：触发 = 点 MENU/action bar vs **长按 View**；注册 = 不需要 vs `registerForContextMenu(view)`；加载回调 = `onCreateOptionsMenu(Menu)` vs `onCreateContextMenu(ContextMenu, View, ContextMenu.ContextMenuInfo)`；点击回调 = `onOptionsItemSelected(MenuItem)` vs `onContextItemSelected(MenuItem)`。
**Kotlin 版**：`when (item.itemId) { R.id.x -> { ...; return true } else -> return super.onContextItemSelected(item) }`；`menuInflater` 是属性（Java 是 `getMenuInflater()`）。

### D. 存储：SharedPreferences / 文件 / 数据库（§31–§34）[ST p15–16, p28–32, p75；T02 p48–49]

```java
// D1 写（三步：拿对象 → edit() → putXxx + apply()）
SharedPreferences pref = getSharedPreferences("BMI", MODE_PRIVATE);
pref.edit().putString("height", h).apply();
// D2 读（第二个参数 = 找不到时的默认值）
vHeight.setText(pref.getString("height", "0"));
// D3 PreferenceFragment（设置界面不用自己写读写）
public static class UserPreferenceFragment extends PreferenceFragment {
    @Override public void onCreate(Bundle b) { super.onCreate(b); addPreferencesFromResource(R.xml.settings); } }
```

```xml
<!-- D3b res/xml/settings.xml -->
<PreferenceScreen xmlns:android="http://schemas.android.com/apk/res/android">
  <PreferenceCategory android:title="User Profile">
    <EditTextPreference android:title="Set username" android:summary="Set your username" android:key="prefUsername"/>
  </PreferenceCategory>
  <PreferenceCategory android:title="Update Settings">
    <CheckBoxPreference android:defaultValue="false" android:key="prefSendReport" android:title="Send crash reports"/>
    <ListPreference android:key="prefSyncFrequency" android:entries="@array/syncFrequency"
                    android:entryValues="@array/syncFrequencyValues" android:title="Sync frequency"/>
  </PreferenceCategory>
</PreferenceScreen>
```

```java
// D5 Room DAO（三个注解）
@Dao public interface ColorDao {
    @Insert void insert(Color color);
    @Query("SELECT * FROM Color") List<Color> getAllColors(); }
// D6 Repository（本地优先、远程兜底；写操作必须异步）
public void insert(Color color) { executorService.execute(() -> colorDao.insert(color)); }
public List<Color> getColors() {
    List<Color> colors = colorDao.getAllColors();
    if (colors == null || colors.isEmpty()) { colors = remoteDataSource.fetchColorsFromApi(); for (Color c : colors) insert(c); }
    return colors; }
```

**挖空点 / 概念**：
- `getSharedPreferences("文件名", MODE_PRIVATE)` vs `getPreferences(int mode)`（单文件）；`PreferenceManager.getDefaultSharedPreferences(this)` = **默认文件** `/data/data/<pkg>/shared_prefs/<pkg>_preferences.xml`。
- **`apply()` 异步**（推荐）vs `commit()` 同步返回 boolean；`getString(key, default)` 的默认值。
- `android:key` = 存进 SharedPreferences 的键（与 `getString("prefUsername", ...)` 一一对应）；`ListPreference` 的 `entries`（显示文字）vs `entryValues`（实际存的值）按下标对应。
- `<fragment class="...$UserPreferenceFragment">` 里的 **`$` = Java 内部类路径**。
- `D4` 图片解码三兄弟（§32 文件操作概念）：`BitmapFactory.decodeResource(getResources(), R.drawable.x)`（资源）/ `decodeFile("/path/...")`（本地文件）/ `decodeStream(inStream)`（网络流）。
- Room 注解：`@Entity`（表）+ `@Dao`（接口）+ `@Database`（抽象类，`getXxxDao()`）；**主线程不能做 DB 操作**（用 `executorService.execute(...)`）。

### E. 线程与回 UI 线程（§24–§29）[L09 p28–29, p35–36, p39, p41, p47, p53]

```java
// E1 回 UI 线程三种写法（必背）
mImageView.post(new Runnable() { public void run() { mImageView.setImageBitmap(mBitmap); } });   // View.post
runOnUiThread(new Runnable() { public void run() { /*...*/ } });                                // Activity 方法
Handler handler = new Handler(Looper.getMainLooper()); handler.post(runnable);                  // Handler + 主 Looper
// E2 AsyncTask<Params, Progress, Result>：只有 doInBackground 在后台
class LoadIconTask extends AsyncTask<Integer, Integer, Bitmap> {
    protected void onPreExecute() { /* UI 线程：开进度条 */ }
    protected Bitmap doInBackground(Integer... resId) { /* 后台线程；publishProgress(i*10) */ return tmp; }
    protected void onProgressUpdate(Integer... values) { /* UI 线程 */ }
    protected void onPostExecute(Bitmap result) { /* UI 线程：刷 UI */ } }
// E3 Handler 生命周期清理
@Override protected void onDestroy() { super.onDestroy(); handler.removeCallbacksAndMessages(null); }
// E4 Executor 线程池
ExecutorService executorService = Executors.newSingleThreadExecutor();
executorService.execute(() -> colorDao.insert(color));
```

```kotlin
// E5 Coroutines：IO 干重活、Main 动 UI
GlobalScope.launch(Dispatchers.IO) {
    val bitmap = BitmapFactory.decodeResource(resources, R.drawable.hongkong)
    launch(Dispatchers.Main) { mImageView.setImageBitmap(bitmap) }
}
suspend fun getUser(): String { delay(500); return "Alice" }        // suspend + delay（不阻塞线程）
val userDeferred = async { getUser() }; val user = userDeferred.await()   // async + await 并发
```

**挖空点**：报错原句 **"Only the original thread (UI thread) that created a view hierarchy can touch its views."**；`removeCallbacksAndMessages(null)`（null = 全部）；`Executors.newSingleThreadExecutor()`；`Dispatchers.IO` / `Dispatchers.Main`；`delay()` vs `Thread.sleep()`（前者非阻塞）；`publishProgress()` 触发 `onProgressUpdate`；AsyncTask **Deprecated since Android 11**。

### F. 架构骨架（§3–§6）[L04 p19–45]

```kotlin
// F1 MVP：Model 取数 / View 是接口 / Presenter 持有两者 / Activity 实现接口
data class User(val name: String, val email: String)
class UserModel { fun fetchUserInfo(): User = User("John Doe", "john.doe@example.com") }
interface UserView { fun showUserInfo(name: String, email: String); fun showError(message: String) }
class UserPresenter(private val userView: UserView) {
    private val userModel: UserModel = UserModel()
    fun loadUserInfo() { val user = userModel.fetchUserInfo()
        if (user != null) userView.showUserInfo(user.name, user.email) else userView.showError("Failed to load user info.") } }
class UserActivity : AppCompatActivity(), UserView {           // ← 实现接口 + 注入 presenter
    override fun onCreate(...) { presenter = UserPresenter(this)
        loadUserButton.setOnClickListener { presenter.loadUserInfo() } }   // 只转发，不做业务
```

```kotlin
// F2 MVVM：对外只暴露只读 LiveData，View observe
class UserViewModel : ViewModel() {
    private val userLiveData = MutableLiveData<User>()          // 私有可变
    fun getUser(): LiveData<User> = userLiveData                // 对外只读
    fun loadUserInfo() { userLiveData.value = userModel.fetchUserInfo() } }
// View：ViewModelProvider(this).get(UserViewModel::class.java) + observe(this) { user -> ... }
```

```kotlin
// F3 MVI：Intent = 用户动作；State = 唯一真相；VM 入口是 processIntent
sealed class UserIntent { object LoadUser : UserIntent() }
sealed class UserState { object Idle : UserState(); object Loading : UserState()
    data class UserLoaded(val user: User) : UserState(); data class Error(val errorMessage: String) : UserState() }
fun processIntent(intent: UserIntent) { when (intent) { is UserIntent.LoadUser -> loadUser() } }
// View：observe(getState()) { state -> when (state) { is Loading -> ...; is UserLoaded -> ...; is Error -> ... } }
//      loadUserButton.setOnClickListener { viewModel.processIntent(UserIntent.LoadUser) }
```

**挖空点**：MVP 的 View 是**接口**、Activity `implements` 它；MVVM 的 View **不实现接口**、靠 `observe`；MVI 的 State 是 **Single Source of Truth**、每步产生**新 State 对象**；`sealed class` + `object`（无参）/ `data class`（带参）= Java 的 `abstract class` + `static class`。
⚠️ 老师 slide 自身不一致（p45 写 `UserState.Success` / `state.message` / `UserIntent.LoadUserIntent`，p40–41 定义的是 `UserLoaded` / `errorMessage` / `LoadUser`）——答题按 p40–41。
**Java 对照（F 组，课件只有 Kotlin 版）**：
```java
// F1 MVP（Java）：View 仍是接口，Activity implements 它，Presenter 构造注入
public interface UserView { void showUserInfo(String name, String email); void showError(String message); }
public class UserPresenter {
    private final UserView userView; private final UserModel userModel = new UserModel();
    public UserPresenter(UserView userView) { this.userView = userView; }
    public void loadUserInfo() { User user = userModel.fetchUserInfo();
        if (user != null) userView.showUserInfo(user.name, user.email); else userView.showError("Failed to load user info."); } }
public class UserActivity extends AppCompatActivity implements UserView { /* presenter = new UserPresenter(this); */ }
// F2 MVVM（Java）：private MutableLiveData + public LiveData + ViewModelProvider(...).get(UserViewModel.class) + observe(this, user -> {...})
// F3 MVI（Java）：abstract class UserState { static class Idle extends UserState {} ... } + processIntent(UserIntent) + switch/instanceof 代替 when
```

### G. Manifest / 权限 / 带结果跳转（§23, §30）[T02 p42；L09 p60；ST p31]

```xml
<!-- G1 每个 Activity 都要登记（前导点 = 相对包名） -->
<activity android:name=".ReportActivity"></activity>
<!-- G2 启动入口：action + category 两个都要 -->
<activity android:name=".MainActivity">
    <intent-filter>
        <action android:name="android.intent.action.MAIN" />
        <category android:name="android.intent.category.LAUNCHER" />
    </intent-filter>
</activity>
<!-- G3 联网权限（普通权限，不需运行时申请） -->
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
```

```java
// 带结果跳转（"跳转的另一种写法"）
private static final int RESULT_SETTINGS = 1;                       // 自己定义 requestCode
startActivityForResult(i, RESULT_SETTINGS);                          // 发起
@Override protected void onActivityResult(int requestCode, int resultCode, Intent data) {
    super.onActivityResult(requestCode, resultCode, data);
    switch (requestCode) { case RESULT_SETTINGS: showUserSettings(); break; } }
```

**挖空点**：`requestCode` = 谁发起的、`resultCode` = 成败（`RESULT_OK`/`RESULT_CANCELED`）、`data` = 带回的 Intent；对方用 `setResult(RESULT_OK, intent)` + `finish()`。`android:usesCleartextTraffic="true"` = 允许明文 HTTP。

### H. Kotlin ↔ Java 对照（§8）[L02 / T02 / L09 / T09]

| Kotlin | Java | 出处 |
|---|---|---|
| `lateinit var heightET : EditText` | `private EditText heightET;` | T02 p36 |
| `val heightET by lazy { findViewById<EditText>(R.id.heightET)}` | —（首次访问才赋值） | T02 p37 |
| `findViewById(R.id.x)`（免强转） | `(EditText) findViewById(R.id.x)` | T02 p35–36 |
| `object : View.OnClickListener { override fun onClick(v: View?) {} }` | `new View.OnClickListener() { public void onClick(View v) {} }` | T02 p36 |
| `heightET.text.toString()` | `vHeight.getText().toString()` | T02 p35–36 |
| `Intent(applicationContext, ReportActivity::class.java)` | `new Intent(getApplicationContext(), ReportActivity.class)` | T02 p36 |
| `menuInflater.inflate(R.menu.x, menu)` | `getMenuInflater().inflate(R.menu.x, menu)` | T04 p39 |
| `when (item.itemId) { R.id.x -> {...} else -> ... }` | `switch (item.getItemId()) { case R.id.x: ... default: ... }` | T04 p40 |
| `pref = getSharedPreferences("BMI", Context.MODE_PRIVATE)` | `getSharedPreferences("BMI", MODE_PRIVATE)` | T02 p49 |
| `bundle!!.getString("height")!!` | `bundle.getString("height")` | T02 p41 |
| `urlConn.connectTimeout = 5000` | `urlConn.setConnectTimeout(5000)` | T09 p25/p29 |
| `mTextView.text = data` | `mTextView.setText(data)` | T09 p29 |
| ``readStream(`in`: InputStream)`` | `readStream(InputStream in)` | T09 p30 |
| `while (reader.readLine().also { line = it } != null)` | `while ((line = reader.readLine()) != null)` | T09 p30 |

**概念**：`lateinit`（手动延后初始化、不能可空/基本类型、忘了赋值会抛 `UninitializedPropertyAccessException`）vs `by lazy`（首次访问自动执行一次、`val`）；`!!` 非空断言、`?.` 安全调用、`?:` Elvis；`==` 是值相等、`===` 是引用相等；`in` 是关键字 → 参数名要写成 `` `in` ``。

### I. 图形 drawable / 动画常数（§36，低频）[RV p76–106]

```xml
<shape android:shape="oval"><solid android:color="#7F00ffff" /></shape>        <!-- I1 #AARRGGBB = alpha+RGB -->
<transition> <item android:drawable="@drawable/cyan_shape" android:right="125dp"/>
             <item android:drawable="@drawable/magenta_shape" android:left="125dp"/> </transition>   <!-- I2 -->
<animation-list android:oneshot="true">                                        <!-- I3 逐帧 -->
    <item android:drawable="@drawable/spark0" android:duration="200"/> </animation-list>
<set android:shareInterpolator="false">                                        <!-- I4 补间 -->
    <alpha android:duration="3000" android:fromAlpha="0.0" android:toAlpha="1.0"
           android:interpolator="@android:anim/linear_interpolator"/>
    <rotate android:duration="4000" android:fromDegrees="0" android:toDegrees="720"
            android:pivotX="50%" android:pivotY="50%" android:startOffset="3000"/>
    <translate android:fromXDelta="0" android:toXDelta="100" android:startOffset="7000"/>
    <scale android:fromXScale="1" android:toXScale="2" android:startOffset="10000"/> </set>
```

**常数**：四个根标签 `<shape>` / `<transition>` / `<animation-list>` / `<set>`；`android:shape` = `oval`/`rectangle`/`line`/`ring`；五个系统插值器 `linear` / `accelerate` / `decelerate` / `overshoot` / `anticipate`（代码里是 `new LinearInterpolator()` 等）；`duration` 与 `startOffset` **单位都是毫秒**；`android:oneshot="true"` = 只播一遍；`visibility` = `visible` / `invisible`（占位）/ `gone`（不占位）；Canvas 四个绘制 API `drawLine` / `drawCircle` / `drawBitmap` / `drawText`；颜色常数 `Color.CYAN` / `MAGENTA` / `GRAY` / `RED` 与 `Color.argb(255, 0, 100, 200)`。
**加载方式**：`AnimationUtils.loadAnimation(this, R.anim.view_animation)`（**`R.anim`**，不是 `R.drawable`）+ `view.startAnimation(mAnim)`；逐帧是 `(AnimationDrawable) imageView.getBackground()` + `mAnim.start()`；两者都要放在 `onWindowFocusChanged` + `if (hasFocus)` 里，停止放 `onPause()`。

### J. 机考已覆盖（⚪ 知道即可，不建议再花时间默写）[机考 2627A-ProgrammingTest]

- 完整布局 XML（`match_parent` / `wrap_content` / `orientation` / `gravity` vs `layout_gravity` / `padding` vs `margin` / `dp` vs `sp`）；`findViewById` 绑定 + `setOnClickListener` 匿名内部类；`Bundle` + `putString` + `intent.putExtras(bundle)` + `startActivity` 传数据、`getIntent().getExtras().getString(...)` 收数据；`Double.parseDouble` + `DecimalFormat("0.00")`；数据校验 `height.equals("")` + `Toast` / `Snackbar`；RecyclerView 基础列表；SQLite 建表 + 增删改查；Options Menu + SharedPreferences 存整数。
- **为什么降权**：这些正是机考 1–5 题的评分点（Main Activity 列表 25 / Add Book 20 / Summary 20 / SQLite 20 / Menu+Settings 15），期末再出大段默写的概率低；**概念/常数层面**（如 `MODE_PRIVATE`、`MAIN`+`LAUNCHER`、Menu 回调方法名）仍在本 Part 的 A–I 组里保留。

**Java 对照（用户只会 Java）**：A 组、B 组、C 组、D 组、E1–E4、G 组、H 组均给出 Java 写法或 Java↔Kotlin 对照；**F 组课件只有 Kotlin 版，已在上方补 Java 骨架**；**E5 协程在 Java 里没有对应 API**（Java 用 `AsyncTask` / `Executor` + `Handler`）。通用换算：`when` ≈ `switch`、`object : X {}` ≈ `new X() {}`、getter/setter 在 Kotlin 里变属性（`text` / `connectTimeout` / `itemId` / `extras` / `isConnected`）。

---

**最后更新**：2026-12-13 · Part I–VIII 的回答与页码锚点出自 `extracted_texts/` 提取文本（pdftotext 逐页校验）与两份理论提纲 docx 交叉核对；**Part IX（§52–53）为本次增量**，代码块全部转写自 `slide_images/<deck>/code/` 下用户筛出的 118 张 code 图（人工逐张看图转写，未用 OCR），逐张原文见各 deck 的 `code/_code.md`；英文表述可在考场直接抄写改写
**作者**：Qwen Code（与庄展铨一对一协作）

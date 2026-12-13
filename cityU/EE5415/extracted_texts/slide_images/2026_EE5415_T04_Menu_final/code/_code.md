# T04 Menu — code 图转写（Options Menu / Context Menu）

> 来源：本目录 PNG（用户已筛出的 code 图）。转写方式：人工逐张看图转写，未使用 OCR。
> `page` = 该图所属 PDF 页码；slide 标题取自 `extracted_texts/2026_EE5415_T04_Menu_final.txt` 同页文本。
> ⚠️ 考试相关性：**Menu 是用户点名的重点方向之一**（机考只考了"用 Options Menu + SharedPreferences 存一个整数"，期末更可能考**三种菜单的区别、XML 结构、回调方法名、返回值含义**）。所以下面每张图都标了"填空点"。
> 约定：IDE 灰色提示（`text:`）不是代码，转写时已剔除。

---

## 1. `2026_EE5415_T04_Menu_final-039-065.png` — page 39 · Inflating the option menu resource（Java）

```java
@Override
public boolean onCreateOptionsMenu(Menu menu) {
    // Inflate the menu; this adds items to the action bar if it is present
    getMenuInflater().inflate(R.menu.menu_options, menu);
    return true;
}
```

- slide 要点：Inflating a menu resource (`res/menu/menu_options.xml`) by adding `onCreateOptionsMenu(Menu menu)` in the main Activity；Menu items in `menu_options.xml` will appear when the user touches the MENU button。
- 填空点：方法签名 `public boolean onCreateOptionsMenu(Menu menu)`；`getMenuInflater().inflate(R.menu.menu_options, menu)`；**`return true`**（true = 要显示菜单）。

---

## 2. `2026_EE5415_T04_Menu_final-039-066.png` — page 39 · 同上（Kotlin）

```kotlin
override fun onCreateOptionsMenu(menu: Menu): Boolean {
    // Inflate the menu to use in the action bar
    val inflater = menuInflater
    inflater.inflate(R.menu.menu_options, menu)
    return super.onCreateOptionsMenu(menu)
}
```

- Java ↔ Kotlin 对照：`getMenuInflater()` → 属性 `menuInflater`；`return true` → 这里写成 `return super.onCreateOptionsMenu(menu)`（**两种写法都合法**，Kotlin 模板常用 super）。
- 填空点：返回类型 `: Boolean`；`inflate(R.menu.menu_options, menu)` 两个参数顺序不能反（**资源在前、menu 对象在后**）。

---

## 3. `2026_EE5415_T04_Menu_final-040-067.png` — page 40 · Response to user action（Java）

```java
@Override
public boolean onOptionsItemSelected(MenuItem item) {

    int id = item.getItemId();

    switch (id) {
        case R.id.action_settings:
            Toast.makeText(this, "Settings Button Clicked !",
                    Toast.LENGTH_LONG).show();
            return true;
        case R.id.menu_about:
            Toast.makeText(this, "About Button Clicked !",
                    Toast.LENGTH_LONG).show();
            return true;
        case R.id.menu_feedback:
            Toast.makeText(this, "Send Feedback Button Clicked !",
                    Toast.LENGTH_LONG).show();
            return true;
        case R.id.menu_exit:
            finish();
            return true;
    }

    return false;
}
```

- slide 要点：Response to menu click events by overriding `onOptionsItemSelected()` in the main Activity。
- 填空点（高频）：
  - 方法签名 `public boolean onOptionsItemSelected(MenuItem item)`；
  - `item.getItemId()` 拿 id → `switch (id)` → `case R.id.xxx`（**id 来自 menu XML 的 `android:id`**）；
  - **处理了返回 `true`（事件已消费），没匹配到返回 `false`（继续传给父类）**——这是返回值语义的核心；
  - `finish()` = 关闭当前 Activity（对应"Exit"菜单项）；
  - `Toast.makeText(context, text, Toast.LENGTH_LONG).show()` 三件套（**别忘 `.show()`**）。

---

## 4. `2026_EE5415_T04_Menu_final-040-068.png` — page 40 · 同上（Kotlin）

```kotlin
override fun onOptionsItemSelected(item: MenuItem): Boolean {
    // Handle presses on the action bar menu items
    when (item.itemId) {
        R.id.action_settings -> {
            Toast.makeText(applicationContext, "Settings Button Clicked !",
                Toast.LENGTH_LONG).show()
            return true
        }
        R.id.menu_about -> {
            Toast.makeText(applicationContext, "About Button Clicked !",
                Toast.LENGTH_LONG).show()
            return true
        }
        R.id.menu_feedback -> {
            Toast.makeText(applicationContext, "Send Feedback Button Clicked !",
                Toast.LENGTH_LONG).show()
            return true
        }
        R.id.menu_exit -> {
            finish()
            return true
        }
    }
    return super.onOptionsItemSelected(item)
}
```

- Java ↔ Kotlin 对照：`switch (id) { case X: ... }` → **`when (item.itemId) { X -> { ... } }`**；`item.getItemId()` → 属性 `item.itemId`；Toast 的 context 用 `applicationContext`；结尾 `return super.onOptionsItemSelected(item)`（Java 版是 `return false`）。
- 填空点：`when` 是 Kotlin 的 switch；分支箭头 `->` 后接 `{ ... }` 块。

---

## 5. `2026_EE5415_T04_Menu_final-041-069.png` — page 41 · res/menu/menu_context.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<menu xmlns:android="http://schemas.android.com/apk/res/android" >
    <item
        android:id="@+id/menuItemWelcome"
        android:title="Welcome to Context Menu!!" />
    <item
        android:id="@+id/menuItemAbout"
        android:title="About Context Menu!!" />
</menu>
```

- slide 要点：This context menu is registered for the EditText；Long press of the EditText, the context menu will appear。
- 填空点：**菜单资源根标签是 `<menu>`，每个条目是 `<item>`**；`android:id` + `android:title` 是最基本两个属性（与 Options Menu 的 menu XML **结构完全一样**，区别只在"怎么注册/怎么触发"）；菜单资源放在 `res/menu/` 下，引用名 `R.menu.menu_context`。

---

## 6. `2026_EE5415_T04_Menu_final-042-075.png` — page 42 · Register View for a context menu（Java）

```java
public class MainActivity extends AppCompatActivity {

    private EditText mOutEditText;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        mOutEditText = (EditText) findViewById(R.id.editText);
        registerForContextMenu(mOutEditText);
    }
}
```

- slide 要点：By calling `registerForContextMenu()` and passing it a View (an EditText in this example) you assign it a context menu；When this View (EditText) receives a long-press, it displays a context menu。
- 填空点：**`registerForContextMenu(view)`** 是 Context Menu 独有的注册步骤（Options Menu 不需要注册，整个 Activity 自动有）；触发方式是**长按（long-press）**。

---

## 7. `2026_EE5415_T04_Menu_final-042-078.png` — page 42 · 同上（Kotlin）

```kotlin
class MainActivity : AppCompatActivity() {

    lateinit var editText: EditText

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        editText = findViewById(R.id.editText)
        registerForContextMenu(editText);
    }
}
```

- Java ↔ Kotlin 对照：`private EditText mOutEditText;` → `lateinit var editText: EditText`；`(EditText) findViewById(...)` → `findViewById(...)`（免强转）；`registerForContextMenu` 两边同名同参。

---

## 8. `2026_EE5415_T04_Menu_final-043-081.png` — page 43 · Inflate and define the behavior of the context menu（Java）

```java
@Override
public void onCreateContextMenu(ContextMenu menu, View v,
                                ContextMenu.ContextMenuInfo menuInfo) {

    super.onCreateContextMenu(menu, v, menuInfo);
    MenuInflater inflater = getMenuInflater();
    inflater.inflate(R.menu.menu_context, menu);
}

@Override
public boolean onContextItemSelected(MenuItem item) {
    switch (item.getItemId()) {
        case R.id.menuItemWelcome:
            mOutEditText.setText( "Welcome to Context Menu!!" );
            return true;
        case R.id.menuItemAbout:
            mOutEditText.setText( "About Context Menu!!" );
            return true;
        default:
            return super.onContextItemSelected(item);
    }
}
```

- 填空点（**与 Options Menu 逐字对比，最容易混**）：
  | | Options Menu | Context Menu |
  |---|---|---|
  | 触发 | 点 MENU / action bar | **长按某个 View** |
  | 注册 | 不需要 | `registerForContextMenu(view)` |
  | 加载回调 | `onCreateOptionsMenu(Menu menu)` | **`onCreateContextMenu(ContextMenu menu, View v, ContextMenu.ContextMenuInfo menuInfo)`**（三个参数，返回 void） |
  | 点击回调 | `onOptionsItemSelected(MenuItem item)` | **`onContextItemSelected(MenuItem item)`** |
  | 兜底返回 | `return false` / `super.onOptionsItemSelected(item)` | **`default: return super.onContextItemSelected(item);`** |
  - `ContextMenu.ContextMenuInfo menuInfo` = 内部类类型的参数（写法要能认出来）；`super.onCreateContextMenu(menu, v, menuInfo)` 要先调。

---

## 9. `2026_EE5415_T04_Menu_final-044-082.png` — page 44 · 同上（Kotlin）

```kotlin
// --- Context Menu ---
override fun onCreateContextMenu(menu: ContextMenu?, v: View?, menuInfo: ContextMenu.ContextMenuInfo?) {
    val inflater = menuInflater
    inflater.inflate(R.menu.menu_context, menu)
    return super.onCreateContextMenu(menu, v, menuInfo)
}

override fun onContextItemSelected(item: MenuItem): Boolean {
    when (item.itemId) {
        R.id.menuItemWelcome -> {
            editText.setText("Welcome to Context Menu!!")
            return true
        }
        R.id.menuItemWebpage -> {
            openWebpage("http://developer.android.com", this)
            return true
        }
        else -> return super.onContextItemSelected(item)
    }
}
```

- Java ↔ Kotlin 对照：`switch` → `when`；`default:` → **`else ->`**；参数可空类型 `menu: ContextMenu?`、`v: View?`、`menuInfo: ContextMenu.ContextMenuInfo?`（Kotlin 平台类型写法）。
- ⚠️ **老师 slide 自身不一致**：Kotlin 版第二个分支是 `R.id.menuItemWebpage` + `openWebpage("http://developer.android.com", this)`，而 p41 的 `menu_context.xml` 与 p43 的 Java 版都是 `R.id.menuItemAbout`。答题写哪个都行，但**要能说出"菜单项 id 必须与 menu XML 里的 `android:id` 一致"**。
- 填空点：`else -> return super.onContextItemSelected(item)`（兜底交给父类）。

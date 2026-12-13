# T02 BMI — code 图转写（ConstraintLayout / MainActivity Java·Kotlin / ReportActivity / Manifest / 数据校验）

> 来源：本目录 PNG（用户已筛出的 code 图）。转写方式：人工逐张看图转写，未使用 OCR。
> `page` = 该图所属 PDF 页码；slide 标题取自 `extracted_texts/2026_EE5415_T02_BMI-final.txt` 同页文本。
> ⚠️ 考试相关性：机考（`机考/2627A-ProgrammingTest.pdf`）已经完整考过"布局 + 事件 + Intent 跳转 + 传数据 + 校验"，所以本 deck 属于**"常规代码"，不太可能再出大段默写**。真正要留意的填空点只有：
> ① `Bundle` / `putString` / `intent.putExtras(bundle)` 这条**传数据链**；② `getIntent().getExtras().getString(...)` 接收链；③ `lateinit` vs `by lazy` 两种 Kotlin 初始化；④ Manifest 里 `<activity>` 声明与 `intent-filter`；⑤ 数据校验的 `TextUtils.isEmpty()` + `setError()`。

---

## 1. `2026_EE5415_T02_BMI-final-033-066.png` — page 33 · activity_main.xml（Constraint Layout，旧 support 包写法）

```xml
<?xml version="1.0" encoding="utf-8"?>
<android.support.constraint.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".MainActivity">

    <ImageView
        android:id="@+id/imageView"
        android:layout_width="140dp"
        android:layout_height="140dp"
        android:layout_marginEnd="8dp"
        android:layout_marginStart="8dp"
        android:layout_marginTop="16dp"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent"
        app:srcCompat="@drawable/icon_128" />

    <TextView
        android:id="@+id/textView"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginStart="16dp"
        android:layout_marginTop="16dp"
        android:text="Height (cm)"
        android:textSize="20sp"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/imageView" />

    <EditText
        android:id="@+id/heightET"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_marginEnd="8dp"
        android:layout_marginStart="16dp"
        android:ems="10"
        android:inputType="number"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/textView" />

    <TextView
        android:id="@+id/textView2"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginStart="16dp"
        android:layout_marginTop="8dp"
        android:text="Weight (kg)"
        android:textSize="20sp"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/heightET" />
```

- 考点价值（**ConstraintLayout 四个约束属性 + 三个命名空间**）：
  - 根标签旧写法 `android.support.constraint.widget.ConstraintLayout`（新版是 `androidx.constraintlayout.widget.ConstraintLayout`，见 §2）；
  - 三个命名空间：`xmlns:android`（android 属性）、`xmlns:app`（**ConstraintLayout 的约束属性用 app**）、`xmlns:tools`（仅设计时预览，`tools:context` 不进 APK）；
  - 约束四件套：`app:layout_constraintTop_toTopOf="parent"`、`app:layout_constraintStart_toStartOf="parent"`、`app:layout_constraintEnd_toEndOf="parent"`、`app:layout_constraintTop_toBottomOf="@+id/xxx"`（**`@+id/` 引用别的控件**）；
  - `android:layout_width="0dp"` = **match_constraint**（宽度由左右约束撑开，不是 0 宽）；`android:inputType="number"` = 数字键盘；`android:ems="10"` = 宽度约 10 个字符；`app:srcCompat="@drawable/icon_128"` = 兼容包设置图片源。

---

## 2. `2026_EE5415_T02_BMI-final-034-093.png` — page 34 · activity_main.xml（Constraint Layout，androidx 版）

```xml
<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context="com.example.bmi.MainActivity">

    <ImageView
        android:id="@+id/imageView"
        android:layout_width="140dp"
        android:layout_height="140dp"
        android:layout_marginEnd="8dp"
        android:layout_marginStart="8dp"
        android:layout_marginTop="16dp"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent"
        app:srcCompat="@drawable/icon_128" />

    <TextView
        android:id="@+id/textView"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginStart="16dp"
        android:layout_marginTop="16dp"
        android:text="@string/bmi_height"
        android:textSize="20sp"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/imageView" />

    <EditText
        android:id="@+id/heightET"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_marginEnd="8dp"
        android:layout_marginStart="16dp"
        android:ems="10"
        android:inputType="number"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/textView" />
```

- 与 §1 的两处差别（**这两处正是老师想让你注意的**）：
  1. 根标签 `android.support.constraint...` → **`androidx.constraintlayout.widget.ConstraintLayout`**（AndroidX 迁移）；
  2. `android:text="Height (cm)"` 硬编码 → **`android:text="@string/bmi_height"`**（**字符串资源化**，值放在 `res/values/strings.xml`，多语言/i18n 与避免硬编码的规范）。
  - 另有 `tools:context=".MainActivity"` → `tools:context="com.example.bmi.MainActivity"`（完整包名）。

---

## 3. `2026_EE5415_T02_BMI-final-035-101.png` — page 35 · MainActivity.java（Edit the Java source file）

```java
package com.example.bmi;

import ...

public class MainActivity extends AppCompatActivity {

    EditText vHeight, vWeight;
    Button submitButton;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        //-- get views
        vHeight = (EditText) findViewById(R.id.heightET);
        vWeight = (EditText) findViewById(R.id.weightET);
        submitButton = (Button) findViewById(R.id.reportBtn);

        submitButton.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {

                String height = vHeight.getText().toString();
                String weight = vWeight.getText().toString();
                Intent intent = new Intent(getApplicationContext(), ReportActivity.class);

                Bundle bundle = new Bundle();
                bundle.putString("height", height);
                bundle.putString("weight", weight);
                intent.putExtras(bundle);
                startActivity(intent);
            }
        });
    }
}
```

- slide 要点：Declare two EditText view and one Button objects；Point to the two EditText views, Button and ImageView objects by `findViewById()` Method。
- 填空点（**"跳转 + 传数据"整条链，必背**）：
  ```java
  String height = vHeight.getText().toString();          // ① 取输入（必须 toString()）
  Intent intent = new Intent(getApplicationContext(), ReportActivity.class);  // ② 显式 Intent
  Bundle bundle = new Bundle();                          // ③ 造 Bundle
  bundle.putString("height", height);                    // ④ 按 key 装数据
  bundle.putString("weight", weight);
  intent.putExtras(bundle);                              // ⑤ 整包挂到 Intent 上（注意是 putExtras 带 s）
  startActivity(intent);                                 // ⑥ 启动
  ```
  - `getText()` 返回 `Editable`，**必须 `.toString()`** 才能当 String；`findViewById` 必须强转 `(EditText)`；匿名内部类 `new View.OnClickListener() { public void onClick(View v) {...} }`。

---

## 4. `2026_EE5415_T02_BMI-final-036-132.png` — page 36 · MainActivity.kt（lateinit）

```kotlin
package com.example.bmikotlin

import ...

class MainActivity : AppCompatActivity() {

    lateinit var heightET : EditText
    lateinit var weightET : EditText

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        heightET = findViewById(R.id.heightET)
        weightET = findViewById(R.id.weightET)

        val reportBtn : Button = findViewById<Button>(R.id.reportBtn)

        reportBtn.setOnClickListener(object : View.OnClickListener {
            override fun onClick(v: View?) {

                val height = heightET.text.toString()
                val weight = weightET.text.toString()

                val intent = Intent(applicationContext, ReportActivity::class.java)
                val bundle = Bundle()
                bundle.putString("height", height)
                bundle.putString("weight", weight)
                intent.putExtras(bundle)
                startActivity(intent)
            }
        })
    }
}
```

- slide 要点：Declare two EditText objects using `lateinit` without initialization；Point to the two EditText objects, and a local Button object by `findViewById()` Method。
- Java ↔ Kotlin 对照（**填空高频**）：
  - `EditText vHeight;` → `lateinit var heightET : EditText`（**lateinit = 延迟初始化，声明时不给值**）；
  - `(EditText) findViewById(R.id.heightET)` → `findViewById(R.id.heightET)`（免强转）；
  - `Button submitButton` 成员 → **`val reportBtn : Button = findViewById<Button>(R.id.reportBtn)`（局部变量 + 显式泛型）**；
  - `new View.OnClickListener() { public void onClick(View v) {...} }` → `object : View.OnClickListener { override fun onClick(v: View?) {...} }`；
  - `vHeight.getText().toString()` → **`heightET.text.toString()`**（getter 变属性）；
  - `new Intent(getApplicationContext(), ReportActivity.class)` → `Intent(applicationContext, ReportActivity::class.java)`。

---

## 5. `2026_EE5415_T02_BMI-final-037-165.png` — page 37 · MainActivity.kt（by lazy）

```kotlin
package com.example.bmikotlin

import ...

class MainActivity : AppCompatActivity() {

    val heightET by lazy { findViewById<EditText>(R.id.heightET)}
    val weightET by lazy { findViewById<EditText>(R.id.weightET)}

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        val reportBtn : Button = findViewById<Button>(R.id.reportBtn)

        reportBtn.setOnClickListener(object : View.OnClickListener {
            override fun onClick(v: View?) {

                val height = heightET.text.toString()
                val weight = weightET.text.toString()

                val intent = Intent(applicationContext, ReportActivity::class.java)
                val bundle = Bundle()
                bundle.putString("height", height)
                bundle.putString("weight", weight)
                intent.putExtras(bundle)
                startActivity(intent)
            }
        })
    }
}
```

- slide 要点：Declare two EditText objects using **lazy initialization** with `findViewByID()`。
- 考点价值（**`lateinit` vs `by lazy` 的区别，最爱考的简答**）：
  | | `lateinit var` | `val ... by lazy { }` |
  |---|---|---|
  | 关键字 | `var`（可变） | `val`（不可变） |
  | 何时赋值 | **手动**在 `onCreate` 里赋值 | **首次访问时自动**执行 lambda 一次 |
  | 类型限制 | 不能是基本类型（Int/Boolean 等）、不能可空 | 任意类型 |
  | 忘记赋值 | 运行时抛 `UninitializedPropertyAccessException` | 不会忘，访问时才算 |
  - 写法：`val heightET by lazy { findViewById<EditText>(R.id.heightET)}` —— **`by lazy` + 泛型 `findViewById<EditText>`**。
  - 其余部分（Bundle / putExtras / startActivity）与 §4 完全相同。

---

## 6. `2026_EE5415_T02_BMI-final-038-190.png` — page 38 · Create an Empty Activity（**非代码：Android Studio 菜单截图**）

- 图内容（IDE 菜单路径，不是代码）：
  - `File > New >`（New Project… / Import Project… / Project from Version Control… / New Module… / Java Class / Kotlin Class/File / Android Resource File / Android Resource Directory / File / Scratch File / Package / C++ Class / Image Asset / Vector Asset / Kotlin Script / Kotlin Worksheet / **Activity** / Fragment / Folder / Service / UiComponent / Automotive / XML）
  - `Activity >`（Gallery… / Android TV Blank Activity / Basic Activity / Bottom Navigation Activity / **Empty Activity**（当前高亮）/ Fragment + ViewModel）
- 考点价值：① 新建 Activity 的路径 = **File → New → Activity → Empty Activity**（老师演示用）；② Empty Activity 会自动生成 `activity_xxx.xml` + `XxxActivity.java/kt` + **在 AndroidManifest 里登记 `<activity>`**；③ 顺带认得 IDE 里 **Kotlin Class/File 与 Java Class 是两个菜单项**（Kotlin 混编 Java 项目）。

---

## 7. `2026_EE5415_T02_BMI-final-039-191.png` — page 39 · activity_report.xml（Linear Layout）

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:orientation="vertical"
    android:layout_width="fill_parent"
    android:layout_height="fill_parent"
    android:padding="@dimen/activity_vertical_margin">

    <ImageView android:layout_width="240dp"
        android:layout_height="240dp"
        android:layout_gravity="center_horizontal"
        android:paddingTop="40dp"
        android:paddingBottom="10dp"
        android:src="@drawable/bot_fit"
        android:id="@+id/report_image"/>

    <TextView android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="center_horizontal"
        android:paddingTop="10dp"
        android:paddingBottom="10dp"
        android:textSize="20sp"
        android:text="@string/bmi_result"
        android:id="@+id/report_result"/>

    <TextView android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="center_horizontal"
        android:paddingTop="10dp"
        android:paddingBottom="10dp"
        android:textSize="20sp"
        android:text="@string/advice_average"
        android:id="@+id/report_advice"/>
</LinearLayout>
```

- 考点价值（**LinearLayout vs ConstraintLayout 的区别，概念题常考**）：
  - `android:orientation="vertical"` = 纵向排列（LinearLayout 独有，ConstraintLayout 没有 orientation）；
  - `android:layout_gravity="center_horizontal"` = **子控件在自己格子里居中**（对比 `android:gravity` = 控件**内容**居中）——这两个 gravity 的区别是高频填空；
  - `fill_parent` 是 `match_parent` 的**旧写法**（API 8 前的名字，slide 里故意保留了这个旧值）；
  - `android:padding="@dimen/activity_vertical_margin"` = 引用 `res/values/dimens.xml` 里的尺寸资源（`@dimen/`）；`@string/bmi_result` / `@string/advice_average` = 字符串资源。

---

## 8. `2026_EE5415_T02_BMI-final-040-205.png` — page 40 · Create ReportActivity.java Class file

```java
import ...

public class ReportActivity extends AppCompatActivity {

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_report);
        Bundle bundle = getIntent().getExtras();
        double height = Double.parseDouble(bundle.getString("height")) / 100;
        double weight = Double.parseDouble(bundle.getString("weight"));
        double bmi = weight / (height * height);
        DecimalFormat nf = new DecimalFormat("0.00");
        TextView result = (TextView) findViewById(R.id.report_result);
        result.setText("Your BMI value is" + " " + nf.format(bmi));

        // Give health advice
        ImageView image = (ImageView) findViewById(R.id.report_image);
        TextView advice = (TextView) findViewById(R.id.report_advice);
        if (bmi > 25) {
            image.setImageResource(R.drawable.bot_fat);
            advice.setText("You should be on diet!");
        } else if (bmi < 20) {
            image.setImageResource(R.drawable.bot_thin);
            advice.setText("You need more calories!");
        } else {
            image.setImageResource(R.drawable.bot_fit);
            advice.setText("You look great!");
        }
    }
}
```

- 填空点（**"收数据"整条链，必背**）：
  ```java
  Bundle bundle = getIntent().getExtras();                 // ① 拿 Intent 的 extras
  double height = Double.parseDouble(bundle.getString("height")) / 100;  // ② String→double
  double weight = Double.parseDouble(bundle.getString("weight"));
  double bmi = weight / (height * height);                 // ③ BMI 公式
  DecimalFormat nf = new DecimalFormat("0.00");            // ④ 保留两位小数
  result.setText("Your BMI value is" + " " + nf.format(bmi));
  ```
  - key 必须与发送端 `bundle.putString("height", ...)` 的 key 完全一致；
  - `Double.parseDouble(String)` = 字符串转 double（与 `Integer.parseInt` 同族）；
  - `image.setImageResource(R.drawable.bot_fat)` = 代码里换图片（对比 XML 的 `android:src` / `app:srcCompat`）；
  - `if / else if / else` 三分支阈值：**> 25 胖、< 20 瘦、其余正常**。

---

## 9. `2026_EE5415_T02_BMI-final-041-208.png` — page 41 · Create ReportActivity.kt Class file

```kotlin
class ReportActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_report)

        val resultTv : TextView = findViewById<TextView>(R.id.resultTv)
        val adviceTv : TextView = findViewById<TextView>(R.id.adviceTv)
        val resultImage : ImageView = findViewById<ImageView>(R.id.resultImage)

        val bundle = intent.extras
        val height = java.lang.Double.parseDouble(bundle!!.getString("height")!!) / 100
        val weight = java.lang.Double.parseDouble(bundle.getString("weight")!!)
        val bmi = weight / (height * height)

        val nf = DecimalFormat("0.00")

        resultTv.text = "Your BMI value is" + " " + nf.format(bmi)

        if (bmi > 25) {
            resultImage.setImageResource(R.drawable.bot_fat)
            adviceTv.setText("You should be on diet!")
        } else if (bmi < 20) {
            resultImage.setImageResource(R.drawable.bot_thin)
            adviceTv.setText("You need more calories!")
        } else {
            resultImage.setImageResource(R.drawable.bot_fit)
            adviceTv.setText("You look great!")
        }
    }
}
```

- Java ↔ Kotlin 对照（**填空高频**）：
  - `getIntent().getExtras()` → **`intent.extras`**（getter 变属性）；
  - `bundle.getString("height")` → `bundle!!.getString("height")!!` —— **两个 `!!`**：第一个断言 bundle 非空，第二个断言返回值非 null（`getString` 在 Kotlin 里返回 `String?`）；
  - `Double.parseDouble(...)` → **`java.lang.Double.parseDouble(...)`**（Kotlin 里 `Double` 是自带类型，静态方法要写全限定名）；
  - `result.setText(...)` → `resultTv.text = ...`（**setter 变属性赋值**）；但 `adviceTv.setText(...)` 这里仍写了方法形式（**两种写法混用都合法**）。
- ⚠️ slide 不一致：本页的 id 是 `R.id.resultTv` / `R.id.adviceTv` / `R.id.resultImage`，而 p39 的 XML 与 p40 的 Java 版是 `report_result` / `report_advice` / `report_image` —— 答题时只要写"id 必须与布局 XML 一致"即可。

---

## 10. `2026_EE5415_T02_BMI-final-042-215.png` — page 42 · Edit AndroidManifest.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.bmi">

    <application
        android:allowBackup="true"
        android:icon="@drawable/icon_128"
        android:label="@string/app_name"
        android:roundIcon="@drawable/icon_128"
        android:supportsRtl="true"
        android:theme="@style/AppTheme">
        <activity android:name=".MainActivity">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
        <activity android:name=".ReportActivity"></activity>
    </application>

</manifest>
```

- slide 要点：Change the App's icon to use `icon_128.png`；This program contains two activities of `MainActivity.java` and `ReportActivity.java`；Use `Intent-filter` tag to specify which Activity to start when launching the app。
- 填空点（**Manifest 必背**）：
  - **每个 Activity 都要在 `<application>` 里登记** `<activity android:name=".XxxActivity">`（不登记 → `ActivityNotFoundException`）；`.` 前导点 = 相对 `package="com.example.bmi"`；
  - **启动入口 = `intent-filter` 里同时有 `<action android:name="android.intent.action.MAIN" />` 和 `<category android:name="android.intent.category.LAUNCHER" />`**（两个都要，缺一个就不是入口）；
  - `ReportActivity` 没有 `intent-filter` → 只能被显式 Intent 启动（正好对应 §3 的 `new Intent(..., ReportActivity.class)`）；
  - `<application>` 属性：`android:icon`（图标）、`android:label`（应用名）、`android:roundIcon`（圆形图标）、`android:theme`（主题）、`android:allowBackup`、`android:supportsRtl`；
  - `<manifest package="com.example.bmi">` = 应用包名（Java 包的根）。

---

## 11. `2026_EE5415_T02_BMI-final-045-246.png` — page 45 · Data Validation (Java)

```java
submitButton.setOnClickListener(new View.OnClickListener() {
    @Override
    public void onClick(View v) {

        String height = vHeight.getText().toString();
        String weight = vWeight.getText().toString();

        if (height.equals("") || weight.equals("")) {
            Toast.makeText(MainActivity.this, R.string.bmi_warning, Toast.LENGTH_LONG).show();
        } else {
            Intent intent = new Intent(getApplicationContext(), ReportActivity.class);

            Bundle bundle = new Bundle();
            bundle.putString("height", height);
            bundle.putString("weight", weight);
            intent.putExtras(bundle);
            startActivity(intent);
        }
    }
});
```

- slide 要点：a user may be able to submit empty values for calculation and it will cause an exception (force close) in your program。
- 填空点（**数据校验模板**）：
  - `if (height.equals("") || weight.equals(""))` —— Java 判空用 **`.equals("")`**（不能用 `==`，`==` 比的是引用）；
  - `Toast.makeText(MainActivity.this, R.string.bmi_warning, Toast.LENGTH_LONG).show()` —— **第二个参数可以直接传字符串资源 id**（`R.string.bmi_warning`），不必 `getString()`；
  - 校验通过才 `new Intent(...)` + `Bundle` + `startActivity`；**校验不通过就不跳转**（避免 ReportActivity 里 `Double.parseDouble("")` 抛 `NumberFormatException`）。

---

## 12. `2026_EE5415_T02_BMI-final-046-251.png` — page 46 · Data Validation (Kotlin)

```kotlin
reportBtn.setOnClickListener(object : View.OnClickListener {
    override fun onClick(v: View?) {

        val height = heightET.text.toString()
        val weight = weightET.text.toString()

        if (height == "" || weight == "" ||height == "0" || weight=="0") {
            //Toast.makeText(this@MainActivity, R.string.bmi_warning, Toast.LENGTH_LONG).show()
            Snackbar.make(findViewById(android.R.id.content),
                R.string.bmi_warning, Snackbar.LENGTH_SHORT).show()
        } else {
            val intent = Intent(applicationContext, ReportActivity::class.java)
            val bundle = Bundle()
            bundle.putString("height", height)
            bundle.putString("weight", weight)
            intent.putExtras(bundle)
            startActivity(intent)
        }
    }
})
```

- 填空点（**Toast vs Snackbar 的区别，简答常考**）：
  - `Toast.makeText(context, resId, Toast.LENGTH_LONG).show()` —— 底部弹出、不带交互、自动消失；
  - **`Snackbar.make(findViewById(android.R.id.content), R.string.bmi_warning, Snackbar.LENGTH_SHORT).show()`** —— 同样底部弹出，但**可滑动关闭、可带 action 按钮、挂在 `android.R.id.content`（根视图）上**；
  - slide 里把 Toast 注释掉、改用 Snackbar（`//Toast...` 一行就是老师"换一种写法"的演示）。
  - Java `.equals("")` → **Kotlin `== ""`**（Kotlin 的 `==` 就是值相等，等价于 `equals`；引用相等要用 `===`）。
  - Kotlin 版多校验了 `height == "0" || weight=="0"`（除数为 0 会得到 Infinity）。

---

## 13. `2026_EE5415_T02_BMI-final-048-257.png` — page 48 · (Java) 步骤 1：savePreferences / loadPreferences

> 图中带老师指令文字："**1. Open `MainActivity.java` and insert the following two methods to the class:**"

```java
public void savePreferences(String h, String w) {
    SharedPreferences pref = getSharedPreferences("BMI", MODE_PRIVATE);
    pref.edit().putString("height", h).apply();
    pref.edit().putString("weight", w).apply();
}

public void loadPreferences() {
    SharedPreferences pref = getSharedPreferences("BMI", MODE_PRIVATE);
    vHeight.setText(pref.getString("height", "0"));
    vWeight.setText(pref.getString("weight", "0"));
}
```

- 与 `2026_EE5415_Storage` deck 的 §1/§2 **完全同一段代码**（Storage 那份是 p15/p16，这里是 T02 的 p48）——两处互为印证，说明老师把 SharedPreferences 的写法重复讲了两次。
- 填空点：`getSharedPreferences("BMI", MODE_PRIVATE)` 的文件名 `"BMI"` + 模式；`pref.edit().putString(key, value).apply()` 链式；读 `pref.getString(key, "0")` 带默认值。

---

## 14. `2026_EE5415_T02_BMI-final-048-258.png` — page 48 · (Java) 步骤 2、3：保存 + `onStart()` 读回

> 图中指令文字：
> "**2. Insert this code at the end of the `submitButton.setOnClickListener()` method such that it will save the inputs when the button is clicked:**"
> "**3. Add the `onStart()` method with in the `MainActivity` class as shown below that calling the `loadPreferences()` method with the app start again every time.**"

```java
// 步骤 2（放在 onClick 里，点击时保存）
    savePreferences(height, weight);

// 步骤 3（放在 MainActivity 类里）
@Override
protected void onStart() {
    super.onStart();
    loadPreferences(); }
```

- 考点价值（**生命周期 + 持久化的组合，高频简答**）：
  - 写入时机 = **点击按钮时**（`savePreferences(height, weight)`）；
  - 读取时机 = **`onStart()`**（不是 `onCreate()`）——老师原话 "with the app start again every time"；`onStart()` 在 Activity 每次回到前台时都会调，所以**从后台切回来也能刷新**；
  - `protected void onStart()` 里**先 `super.onStart()` 再做自己的事**（Java 写法）；Kotlin 是 `override fun onStart() { super.onStart(); loadPreferences() }`。
  - ⚠️ slide 原文有拼写错误：`with in`（应为 within）。

---

## 15. `2026_EE5415_T02_BMI-final-049-259.png` — page 49 · (Kotlin) 步骤 1：savePreferences / loadPreferences

> 图中指令文字："**1. Open `MainActivity.kt` and insert the following two methods to the class:**"

```kotlin
fun savePreferences(h: String, w: String) {
    val pref = getSharedPreferences("BMI", Context.MODE_PRIVATE)
    pref.edit().putString("height", h).apply()
    pref.edit().putString("weight", w).apply()
}

fun loadPreferences() {
    val pref = getSharedPreferences("BMI", Context.MODE_PRIVATE)
    heightET.setText(pref.getString("height", "0"))
    weightET.setText(pref.getString("weight", "0"))
}
```

- Java ↔ Kotlin 对照（**填空高频**）：
  - `public void savePreferences(String h, String w)` → `fun savePreferences(h: String, w: String)`（**返回类型省略 = Unit**，参数类型后置）；
  - `SharedPreferences pref = ...` → `val pref = ...`（类型推断）；
  - `MODE_PRIVATE` → **`Context.MODE_PRIVATE`**（Kotlin 里常量要写全限定类名 `Context.`）；
  - `;` 分号在 Kotlin 里可省略。

---

## 16. `2026_EE5415_T02_BMI-final-049-260.png` — page 49 · (Kotlin) 步骤 2、3

> 图中指令文字与 Java 版同构（"Insert this code at the end of the `reportBtn.setOnClickListener()` method…" / "Add the `onStart()` method…"）。

```kotlin
// 步骤 2（放在 onClick 里）
    savePreferences(height, weight)

// 步骤 3（放在 MainActivity 类里）
override fun onStart() {
    super.onStart()
    loadPreferences()
}
```

- 考点价值：Kotlin 的 `override fun onStart()`（**`override` 关键字 + 没有 `protected`**，`onStart()` 在 Kotlin 里默认 public 覆写）；`super.onStart()` 与 Java 同理。

# L03 UI — code 图转写（lateinit / Compose / XML 布局 / XML+XSD）

> 来源：本目录 PNG（用户已筛出的 code 图）。转写方式：人工逐张看图转写，未使用 OCR。
> `page` = 该图所属 PDF 页码；slide 标题取自 `extracted_texts/2026_EE5415_L03_UI_final.txt` 同页文本。
> ⚠️ 考试相关性提示：机考（`机考/2627A-ProgrammingTest.pdf`）已经考过"布局 + 事件 + 跳转"，所以本页的**布局 XML / 按钮点击**属于"常规代码"，期末简答再出大段代码的概率低；真正值得背的是**概念**（Compose vs XML、DTD vs XSD、`lateinit` 语义）。

---

## 1. `2026_EE5415_L03_UI_final-008-008.png` — page 8 · BMI Projects in Java vs Kotlin using `lateinit`（Kotlin 侧）

```kotlin
class MainActivity : AppCompatActivity() {

    lateinit var heightET : EditText
    lateinit var weightET : EditText
    lateinit var reportBtn : Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        heightET = findViewById(R.id.heightET)
        weightET = findViewById(R.id.weightET)
        reportBtn= findViewById<Button>(R.id.reportBtn)
```

- 备注：原图下方被裁切（`onCreate` 未收尾）。同页左边是 Java 版本（`private EditText heightET;` + `heightET = (EditText) findViewById(R.id.heightET);`）。
- 考点价值（Java ↔ Kotlin 对照，填空常考）：
  - `lateinit var x : EditText` = **声明时不初始化，承诺之后一定赋值**（否则运行时 `UninitializedPropertyAccessException`）；对应 Java 的 `private EditText x;`（成员变量默认 null）。
  - Kotlin `findViewById(R.id.x)` 可**省略泛型**（编译器从变量类型推断）；也可用 `findViewById<Button>(R.id.reportBtn)` 显式写。
  - Java 必须强转：`(EditText) findViewById(R.id.heightET)`；Kotlin 不需要（`as` 可选）。
  - `savedInstanceState: Bundle?` = Java 的 `Bundle savedInstanceState`（Kotlin 类型后置 + `?` 可空）。

---

## 2. `2026_EE5415_L03_UI_final-047-042.png` — page 47 · Jetpack Compose: Button Click（Layout and Logic in same file）

```kotlin
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            DemoApp()
        }
    }
}

@Composable
fun DemoApp() {
    var text by remember { mutableStateOf("Hello World") }

    Column(
        modifier = Modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text(text = text)
        Spacer(modifier = Modifier.height(16.dp))
        Button(onClick = { text = "Hello Android" }) {
            Text("Click Me")
        }
    }
}
```

- 考点价值（**概念为主**）：
  - Compose 的 `MainActivity` 继承 **`ComponentActivity`**（不是 `AppCompatActivity`）；用 `setContent { ... }` 取代 `setContentView(R.layout.xxx)`。
  - **Layout and Logic in the same file**（对比下一页 XML：布局与逻辑分家）——这是老师 slide 上明写的对比点。
  - `@Composable` 注解 = 声明式 UI 函数；`remember { mutableStateOf("Hello World") }` = **状态**；`by` 委托语法让 `text` 读写自动触发**重组（recomposition）**。
  - `Column(...)` = 纵向容器（等价 LinearLayout vertical）；`Modifier.fillMaxSize()`、`Arrangement.Center`、`Alignment.CenterHorizontally` 是三个排版参数。
  - `Spacer(modifier = Modifier.height(16.dp))` = 16dp 间距；`dp` 是密度无关像素。

---

## 3. `2026_EE5415_L03_UI_final-048-043.png` — page 48 · XML: Button Click（Layout and Logic in diff places）

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:gravity="center"
    android:orientation="vertical">

    <TextView
        android:id="@+id/textView"
        android:text="Hello World"
        android:textSize="20sp"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"/>

    <Button
        android:id="@+id/button"
        android:text="Click Me"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"/>
</LinearLayout>
```

- 考点价值（概念 + 常数）：
  - **Layout and Logic in diff places**：布局在 `res/layout/*.xml`，逻辑在 `MainActivity.kt/java`（靠 `findViewById(R.id.xxx)` 绑定）——与 Compose 的"同一文件"正好相反。
  - XML 必背常数：`match_parent`（占满父容器）/ `wrap_content`（按内容自适应）；`android:orientation="vertical"`；`android:gravity="center"`；`android:textSize="20sp"`（**文字用 sp，尺寸用 dp**）。
  - `xmlns:android="http://schemas.android.com/apk/res/android"` = 命名空间声明；`@+id/xxx` = **新建** id（`@id/xxx` = 引用已存在的）。
  - 根标签 `<LinearLayout>` 只有一个子节点层级关系：`TextView` / `Button` 是它的 children。

---

## 4. `2026_EE5415_L03_UI_final-052-045.png` — page 52 · Define Your Own Rules for XML（XML 实例）

```xml
<?xml version="1.0" encoding="UTF-8"?>
<person xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:schemaLocation="http://example.com/person person.xsd"
        xmlns="http://example.com/person">
    <name>John Doe</name>
    <age>30</age>
    <email>johndoe@example.com</email>
</person>
```

- slide 要点：DTD and XSD are used to define your own rules for XML files；DTD = Document Type Definition → Old Approach；XSD = XML Schema Definition；**Android uses XSD** to define the rules for XML files such as AndroidManifest.xml and layout XML files。
- 考点价值：① XSD 是 **XML Schema Definition**（新做法），DTD 是旧做法；② Android 的 Manifest / layout XML 的规则由 **XSD** 定义；③ `xsi:schemaLocation` 指向 schema 文件；④ `xmlns="http://example.com/person"` 默认命名空间必须与 XSD 的 `targetNamespace` 一致（否则校验失败）。

---

## 5. `2026_EE5415_L03_UI_final-052-046.png` — page 52 · 对应的 XSD（person.xsd）

```xml
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"
           targetNamespace="http://example.com/person"
           xmlns="http://example.com/person"
           elementFormDefault="qualified">

    <xs:element name="person">
        <xs:complexType>
            <xs:sequence>
                <xs:element name="name" type="xs:string"/>
                <xs:element name="age" type="xs:int"/>
                <xs:element name="email" type="xs:string"/>
            </xs:sequence>
        </xs:complexType>
    </xs:element>

</xs:schema>
```

- 考点价值（填空/简答）：`xs:schema` 根元素；`targetNamespace` = 该 schema 约束的命名空间；`xs:element` 定义元素；`xs:complexType` = 含子元素的复合类型；`xs:sequence` = **顺序必须一致**（name → age → email）；内置类型 `xs:string` / `xs:int`；`elementFormDefault="qualified"` = 子元素也要带命名空间。

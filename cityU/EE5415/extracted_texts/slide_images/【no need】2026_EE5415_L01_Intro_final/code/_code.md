# 【no need】L01 Intro — code 图转写（3 张）

> ⚠️ 用户已把本 deck 目录改名为 `【no need】2026_EE5415_L01_Intro_final`（标记为"不需要"）。
> 本文件仅为**完整性**而转写：3 张图里 2 张与 L03 的 code 图**内容完全重复**，只有第 3 张是 L03 没收录的 Java 版按钮点击代码。
> 来源：本目录 PNG。转写方式：人工逐张看图转写，未使用 OCR。

---

## 1. `2026_EE5415_L01_Intro_final-015-008.png` — page 15 · Jetpack Compose: Button Click（**= L03 §2 重复**）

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

- 与 `2026_EE5415_L03_UI_final/code/2026_EE5415_L03_UI_final-047-042.png` 逐字相同（尺寸同为 1152x816）→ 见 L03 `_code.md` §2。

---

## 2. `2026_EE5415_L01_Intro_final-016-009.png` — page 16 · XML: Button Click（**= L03 §3 重复**）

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

- 与 `2026_EE5415_L03_UI_final/code/2026_EE5415_L03_UI_final-048-043.png` 逐字相同（尺寸同为 1238x654）→ 见 L03 `_code.md` §3。

---

## 3. `2026_EE5415_L01_Intro_final-016-010.png` — page 16 · XML 版按钮点击的 **Java** 实现（**L03 未收录，仅此一份**）

```java
public class MainActivity extends AppCompatActivity {

    private TextView textView;
    private Button button;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        textView = findViewById(R.id.textView);
        button = findViewById(R.id.button);

        textView.setText("Hello World");

        button.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                textView.setText("Hello Android");
            }
        });
    }
}
```

- 考点价值（**"XML 布局 + Java 逻辑"配对，与 L03 §3 的 XML 正好拼成完整一页**）：
  - `findViewById(R.id.textView)` **没有强转** —— API 26 起 `findViewById` 是泛型方法 `<T extends View> T findViewById(int)`，Java 可由赋值目标推断类型（老写法要 `(TextView) findViewById(...)`）；
  - 字段声明 `private TextView textView;` / `private Button button;` 与 XML 的 `android:id="@+id/textView"` / `@+id/button` **名字一一对应**；
  - 事件写法 = 匿名内部类 `new View.OnClickListener() { @Override public void onClick(View v) { ... } }`；
  - 逻辑极简：`textView.setText("Hello Android")`（对比 Compose 版是改 state 触发重组）——**同一功能两种范式**，正好用来说明 "Layout and Logic in diff places"（XML）vs "in the same file"（Compose）。

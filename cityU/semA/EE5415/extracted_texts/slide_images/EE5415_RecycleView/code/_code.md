# EE5415 RecycleView — code 图转写（DataBinding / RecyclerView 多类型 / Graphics 绘图 / 动画）

> 来源：本目录 PNG（用户已筛出的 code 图）。转写方式：人工逐张看图转写，未使用 OCR。
> `page` = 该图所属 PDF 页码；slide 标题取自 `extracted_texts/EE5415_RecycleView.txt` 同页文本。
> ⚠️ 考试相关性：本 deck 混了三块内容 —— ① **DataBinding + ViewModel/LiveData**（与 L04 MVVM 呼应，概念题常考）；② **RecyclerView 的 ViewHolder / 多 viewType**（机考第 1 题要用列表，但"多类型 + `getItemViewType`"属于可考设计点）；③ **Graphics（shape drawable / Canvas / 动画）**——纯 API 细节，简答概率低，但 `<shape android:shape="oval">`、`<transition>`、`<set>/<translate>` 这些 XML 标签属于"常数/概念"型考点。
> 约定：IDE 灰色提示（`theme:` / `key:` / `pattern:`）不是代码，转写时已剔除。

---

## 1. `EE5415_RecycleView-017-000.png` — page 17 · Data binding layout variables — ViewModel（Java）

```java
public class UserViewModel extends ViewModel {
    public MutableLiveData<String> name = new MutableLiveData<>("");
}
```

- 同页文本层（DataBinding 的布局写法）：
  ```xml
  <layout>
      <data>
          <variable name="viewModel" type="UserViewModel"/>
      </data>
      <androidx.constraintlayout.widget.ConstraintLayout>
          <TextView android:id="@+id/textView" ... />
  ```
- 考点价值：
  - **DataBinding 的布局根必须是 `<layout>`**，里面先放 **`<data>` + `<variable name="viewModel" type="UserViewModel"/>`** 声明变量，再放真正的布局根（`ConstraintLayout`）；这样 XML 里就能直接写 `android:text="@{viewModel.name}"`。
  - `public class UserViewModel extends ViewModel` + `public MutableLiveData<String> name = new MutableLiveData<>("")` —— **带初值的 MutableLiveData**（空字符串），与 L04 的 Kotlin 版 `private val userLiveData = MutableLiveData<User>()` 对照（这里 Java 版把字段写成 `public`，DataBinding 需要能直接访问）。

---

## 2. `EE5415_RecycleView-017-001.png` — page 17 · 观察 LiveData（Java lambda）

```java
viewModel.name.observe(this, value -> {
    textView.setText(value);
});
```

- 考点价值：**Java 8 lambda 写法**的观察者：`observe(LifecycleOwner, Observer)`，`this` = Activity（LifecycleOwner）；`value -> { ... }` 是 `Observer<T>` 的 `onChanged(T value)` 的 lambda 形式；**只有手动 `observe` 才会自动刷 UI**（DataBinding 的 `@{}` 是另一种自动绑定方式）。
- Java ↔ Kotlin：`observe(this, value -> { textView.setText(value); })` → `observe(this) { value -> textView.text = value }`（Kotlin 尾随 lambda + setter 变属性）。

---

## 3. `EE5415_RecycleView-055-029.png` — page 55 · Headers Example — `onCreateViewHolder`（Kotlin，多 viewType）

```kotlin
override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): RecyclerView.ViewHolder {
    val inflater = LayoutInflater.from(parent.context)

    return when (viewType) {
        VIEW_TYPE_HEADER -> {
            val binding = ItemHeaderBinding.inflate(inflater, parent, false)
            HeaderViewHolder(binding)
        }
        VIEW_TYPE_FOOD -> {
            val binding = ItemFoodBinding.inflate(inflater, parent, false)
            FoodViewHolder(binding)
        }
        else -> throw IllegalArgumentException("Invalid view type")
    }
}
```

- slide 要点：Headers Example；**2 item view types**（Entrees 表头 + Burger/Salad/Sandwich 条目）。
- 填空点（**RecyclerView 多类型列表，设计题高频**）：
  - `onCreateViewHolder(parent: ViewGroup, viewType: Int)` —— **第二个参数就是 viewType**（由 `getItemViewType(position)` 返回）；
  - `return when (viewType) { VIEW_TYPE_HEADER -> {...} VIEW_TYPE_FOOD -> {...} else -> throw IllegalArgumentException("Invalid view type") }` —— **按 viewType 分派到不同 ViewHolder**；
  - `LayoutInflater.from(parent.context)` 拿 inflater；`ItemHeaderBinding.inflate(inflater, parent, false)` —— **ViewBinding 生成的 Binding 类**（名字 = 布局文件名驼峰 + `Binding`），第三个参数 `false` = **不 attach 到 parent**（RecyclerView 自己会加）；
  - 返回类型写基类 `RecyclerView.ViewHolder`，实际返回子类 `HeaderViewHolder(binding)` / `FoodViewHolder(binding)`。

---

## 4. `EE5415_RecycleView-055-030.png` — page 55 · Headers Example — `MenuItem` 数据类（Kotlin）

```kotlin
data class MenuItem(
    val name: String,
    val price: Double? = null,
    val isHeader: Boolean = false
)
```

- 考点价值：
  - `data class` + **默认参数**：`price: Double? = null`（**可空 + 默认 null**）、`isHeader: Boolean = false`；
  - 配合 `getItemViewType(position)`：`if (items[position].isHeader) VIEW_TYPE_HEADER else VIEW_TYPE_FOOD` —— **用数据里的字段决定 viewType**；
  - 表头项没有价格（`price = null`），所以 `Double?` 必须可空 —— 这是"为什么要用可空类型"的现成例子。

---

## 5. `EE5415_RecycleView-072-043.png` — page 72 · GraphicsImageViewProgram — 代码里造 ImageView（Java）

```java
public class MainActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        RelativeLayout relativeLayout = (RelativeLayout) findViewById(R.id.frame);

        ImageView imageView = new ImageView(getApplicationContext());

        imageView.setImageDrawable(
                ResourcesCompat.getDrawable(getResources(), R.mipmap.ic_launcher_round, null));

        int width = (int) getResources().getDimension(R.dimen.image_width);
        int height = (int) getResources().getDimension(R.dimen.image_height);

        RelativeLayout.LayoutParams params = new RelativeLayout.LayoutParams(
                width, height);
        params.addRule(RelativeLayout.CENTER_IN_PARENT);

        imageView.setLayoutParams(params);

        relativeLayout.addView(imageView);
    }
}
```

- 考点价值（**"用代码加控件"五步，概念题**）：
  1. `new ImageView(getApplicationContext())` —— 用代码 new 一个控件（**必须给 Context**）；
  2. 设内容：`imageView.setImageDrawable(ResourcesCompat.getDrawable(getResources(), R.mipmap.ic_launcher_round, null))`（`ResourcesCompat` = 兼容包版本，第三个参数 `theme` 传 null）；
  3. 取尺寸：`getResources().getDimension(R.dimen.image_width)` —— 从 `res/values/dimens.xml` 读（**返回 float，要 `(int)` 强转**）；
  4. 设布局参数：`new RelativeLayout.LayoutParams(width, height)` + `params.addRule(RelativeLayout.CENTER_IN_PARENT)`（**RelativeLayout 特有的规则常量**）；
  5. `imageView.setLayoutParams(params)` → `relativeLayout.addView(imageView)` —— **先设 params 再 addView**（顺序反了会用默认参数）。
  - `R.mipmap.ic_launcher_round` = mipmap 目录（**应用图标放 mipmap，普通图放 drawable**）。

---

## 6. `EE5415_RecycleView-076-053.png` — page 76 · GraphicsShapeDrawXML (3) — res/drawable/cyan_shape.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="oval" >

    <solid android:color="#7F00ffff"  />

</shape>
```

- 考点价值（**shape drawable 三件套**）：
  - 根标签 **`<shape>`**，形状由 `android:shape` 决定：`oval`（椭圆/圆）、`rectangle`（矩形，默认）、`line`、`ring`；
  - `<solid android:color="#7F00ffff" />` = **填充色**；**`#AARRGGBB`** 顺序是 **alpha + R + G + B**（这里 `7F` = 半透明 alpha，`00ffff` = 青色）；
  - 同类子标签还有 `<stroke>`（描边）、`<corners>`（圆角）、`<size>`、`<gradient>`（渐变）；
  - 用法：`android:background="@drawable/cyan_shape"` 或 `view.setBackgroundResource(R.drawable.cyan_shape)`。

---

## 7. `EE5415_RecycleView-076-054.png` — page 76 · GraphicsShapeDrawXML (3) — res/drawable/magenta_shape.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="oval" >

    <solid android:color="#7Fff00ff" />

</shape>
```

- 与 §6（cyan）**只有颜色不同**：`#7F00ffff`（青）vs `#7Fff00ff`（品红）——再次印证 **`#AARRGGBB` = alpha + RGB**，alpha 都是 `7F`（半透明）。

---

## 8. `EE5415_RecycleView-077-055.png` — page 77 · GraphicsShapeDrawProgram (1) — MainActivity 头部

```java
public class MainActivity extends Activity {
    int alpha = 127;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        int width = (int) getResources().getDimension(R.dimen.image_width);
        int height = (int) getResources().getDimension(R.dimen.image_height);
        int padding = (int) getResources().getDimension(R.dimen.padding);

        // Get container View
        RelativeLayout rl = (RelativeLayout) findViewById(R.id.main_window);
```

- 考点价值：
  - `int alpha = 127;` —— **alpha 取值 0–255**（0 = 全透明，255 = 不透明），127 ≈ 半透明；
  - 三个尺寸都从 `res/values/dimens.xml` 读：`R.dimen.image_width` / `R.dimen.image_height` / `R.dimen.padding`，`getDimension()` 返回 float → `(int)` 强转；
  - 注意这里继承的是 **`Activity`**（不是 `AppCompatActivity`），说明"画图"这组例子用的是最基础的 Activity；
  - ⚠️ slide 不一致：这里取容器用 `R.id.main_window`，而 §9 的 XML 里写的是 `android:id="@+id/frame"`（同页两个 id 写法对不上）。

---

## 9. `EE5415_RecycleView-077-056.png` — page 77 · res/layout/activity_main.xml（空的 RelativeLayout 容器）

```xml
<?xml version="1.0" encoding="utf-8"?>
<RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"

    android:id="@+id/frame"
    android:layout_width="match_parent"
    android:layout_height="match_parent" >

</RelativeLayout>
```

- 考点价值：**"空容器 + 代码里 addView"** 的标准做法 —— XML 只放一个空的 `RelativeLayout`（`match_parent` × `match_parent`），所有子控件由 Java 代码 `addView` 进去（对比 §5 的做法）。`android:id="@+id/frame"` 让代码能 `findViewById` 到它。

---

## 10. `EE5415_RecycleView-078-057.png` — page 78 · GraphicsShapeDrawProgram (2) — 用代码画 Cyan 椭圆

```java
// Create Cyan Shape
ShapeDrawable cyanShape = new ShapeDrawable(new OvalShape());
cyanShape.getPaint().setColor(Color.CYAN);
cyanShape.setIntrinsicHeight(height);
cyanShape.setIntrinsicWidth(width);
cyanShape.setAlpha(alpha);

// Put Cyan Shape into an ImageView
ImageView cyanView = new ImageView(getApplicationContext());
cyanView.setImageDrawable(cyanShape);
cyanView.setPadding(padding, padding, padding, padding);

// Specify placement of ImageView within RelativeLayout
RelativeLayout.LayoutParams cyanViewLayoutParams = new RelativeLayout.LayoutParams(
        height, width);
cyanViewLayoutParams.addRule(RelativeLayout.CENTER_VERTICAL);
cyanViewLayoutParams.addRule(RelativeLayout.ALIGN_PARENT_LEFT);
cyanView.setLayoutParams(cyanViewLayoutParams);
rl.addView(cyanView);
```

- 考点价值（**"XML 画图 vs 代码画图"的对应关系**）：
  - XML 版：`<shape android:shape="oval"><solid android:color="..."/></shape>`；
  - 代码版：`new ShapeDrawable(new OvalShape())` + `getPaint().setColor(Color.CYAN)` + `setIntrinsicHeight/Width` + `setAlpha(alpha)` —— **四个 setter 正好对应 XML 的四个属性**（shape / solid color / size / alpha）；
  - `Color.CYAN` / `Color.MAGENTA` / `Color.GRAY` / `Color.RED` = **`android.graphics.Color` 的颜色常量**（填空点）；
  - `setPadding(l, t, r, b)` 四个参数顺序 = **左、上、右、下**；
  - `addRule(RelativeLayout.CENTER_VERTICAL)` + `addRule(RelativeLayout.ALIGN_PARENT_LEFT)` = **竖直居中 + 贴左边**（RelativeLayout 的规则常量）。
  - ⚠️ slide 参数顺序写反：`new RelativeLayout.LayoutParams(height, width)`（应为 `(width, height)`，对比 §5 的 `(width, height)`）。

---

## 11. `EE5415_RecycleView-079-058.png` — page 79 · GraphicsShapeDrawProgram (3) — 用代码画 Magenta 椭圆

```java
// Create Magenta Shape
ShapeDrawable magentaShape = new ShapeDrawable(new OvalShape());
magentaShape.getPaint().setColor(Color.MAGENTA);
magentaShape.setIntrinsicHeight(height);
magentaShape.setIntrinsicWidth(width);
magentaShape.setAlpha(alpha);

// Put Magenta Shape into an ImageView
ImageView magentaView = new ImageView(getApplicationContext());
magentaView.setImageDrawable(magentaShape);
magentaView.setPadding(padding, padding, padding, padding);

// Specify placement of ImageView within RelativeLayout
RelativeLayout.LayoutParams magentaViewLayoutParams = new RelativeLayout.LayoutParams(
        height, width);
magentaViewLayoutParams.addRule(RelativeLayout.CENTER_VERTICAL);
magentaViewLayoutParams.addRule(RelativeLayout.ALIGN_PARENT_RIGHT);

magentaView.setLayoutParams(magentaViewLayoutParams);

rl.addView(magentaView);
```

- 与 §10 **只差两处**：`Color.MAGENTA`（颜色）与 `ALIGN_PARENT_RIGHT`（贴右边）——两个圆一左一右，证明"同一模板 + 换常量"就能拼出对称布局。
- 填空点：`RelativeLayout.ALIGN_PARENT_RIGHT` vs `ALIGN_PARENT_LEFT`；`CENTER_VERTICAL`（竖直居中，注意不是 `CENTER_IN_PARENT`）。

---

## 12. `EE5415_RecycleView-085-060.png` — page 85 · 自定义 View + Canvas 绘图

```java
public class MainActivity extends Activity {

    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(new CustomView(this));
    }

    private class CustomView extends View {
        public CustomView(Context context) {
            super(context);
        }

        protected void onDraw(Canvas canvas) {
            int width = getWidth();
            int height = getHeight();

            Paint linePaint = new Paint();
            linePaint.setColor(Color.GRAY);
            linePaint.setStrokeWidth(2);
            for (int x = 0; x < width; x += width/5)
                canvas.drawLine(x, 0, x, height, linePaint);
            for (int y = 0; y < height; y += height/5)
                canvas.drawLine(0, y, width, y, linePaint);

            Paint circlePaint = new Paint();
            circlePaint.setColor(Color.argb(255, 0, 100, 200));
            canvas.drawCircle(width/2, height/2, width/4, circlePaint);

            Bitmap bitmap = BitmapFactory.decodeResource(getResources(),
                    R.drawable.ic_launcher);
            canvas.drawBitmap(bitmap, (width - bitmap.getWidth()) / 2, 80, null);

            Paint textPaint = new Paint();
            textPaint.setColor(Color.RED);
            textPaint.setTextSize(40);
            textPaint.setTextAlign(Paint.Align.CENTER);
            canvas.drawText("ANDROID", width/2, height*3/4, textPaint);
        }
    }
}
```

- 考点价值（**自定义 View 的三要素 + Canvas 四个绘制方法**）：
  - 自定义 View 三要素：**继承 `View`** → **构造器 `CustomView(Context context)` 里 `super(context)`** → **重写 `onDraw(Canvas canvas)`**；
  - `setContentView(new CustomView(this))` —— 直接把自定义 View 当内容视图（不需要 layout XML）；
  - `getWidth()` / `getHeight()` 拿当前 View 的宽高；
  - **Canvas 四个绘制 API（填空高频）**：`drawLine(x0, y0, x1, y1, paint)`（线）、`drawCircle(cx, cy, radius, paint)`（圆）、`drawBitmap(bitmap, left, top, paint)`（图）、`drawText(text, x, y, paint)`（字）；
  - `Paint` 的四个 setter：`setColor(...)`、`setStrokeWidth(2)`（线宽）、`setTextSize(40)`、`setTextAlign(Paint.Align.CENTER)`；
  - `Color.argb(255, 0, 100, 200)` = **用 ARB 四个整数指定颜色**（与 `#AARRGGBB` 十六进制写法等价）；
  - 网格画法：`for (int x = 0; x < width; x += width/5)` = 每 1/5 宽画一条竖线（横向同理）——**自定义 View 里"用循环画重复图形"的模板**。

---

## 13. `EE5415_RecycleView-091-063.png` — page 91 · GraphicsTransitionDrawable — res/drawable/shape_transition.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<transition xmlns:android="http://schemas.android.com/apk/res/android" >

    <item android:drawable="@drawable/cyan_shape"
        android:right="125dp"/>
    <item android:drawable="@drawable/magenta_shape"
        android:left="125dp"
        />

</transition>
```

- 考点价值（**三种 drawable 根标签要分清**）：
  - `<shape>` = 形状（§6/§7）；**`<transition>` = 两张图之间的过渡动画**；`<animation-list>` = 逐帧动画（§17/§18）；`<selector>` = 状态选择器（未在本 deck 出现）。
  - `<transition>` 里放 **两个 `<item>`**（起始 drawable + 结束 drawable），可带 `android:left` / `android:right` 偏移（本例各 125dp，让两个圆从左右两侧入场）。
  - 用法：`ResourcesCompat.getDrawable(getResources(), R.drawable.shape_transition, null)` → 强转 `(TransitionDrawable)`。

---

## 14. `EE5415_RecycleView-091-064.png` — page 91 · TransitionDrawable 的代码用法（Java）

```java
public class MainActivity extends AppCompatActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        setContentView(R.layout.activity_main);

        TransitionDrawable transition = (TransitionDrawable)
                ResourcesCompat.getDrawable(getResources(), R.drawable.shape_transition, null);

        transition.setCrossFadeEnabled(true);

        ((ImageView) findViewById(R.id.image_view)).setImageDrawable(transition);

        transition.startTransition(20000);
    }
}
```

- 考点价值（**TransitionDrawable 三步**）：
  1. 拿资源并强转：`TransitionDrawable transition = (TransitionDrawable) ResourcesCompat.getDrawable(getResources(), R.drawable.shape_transition, null)`；
  2. `transition.setCrossFadeEnabled(true)` = **交叉淡入淡出**（默认是滑动过渡）；
  3. `transition.startTransition(20000)` —— **参数单位是毫秒**，20000 = 20 秒；
  - 另外 `((ImageView) findViewById(R.id.image_view)).setImageDrawable(transition)` = 把过渡 drawable 塞进 ImageView（注意这里是 `image_view`，与 §15 的 `countdown_frame` 不是同一个控件）。

---

## 15. `EE5415_RecycleView-094-085.png` — page 94 · res/layout/activity_main.xml（逐帧动画的舞台）

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/frame"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical" >

    <ImageView
        android:id="@+id/countdown_frame"
        android:layout_width="300dp"
        android:layout_height="250dip"
        android:layout_gravity="center"
        android:layout_marginBottom="20dp"
        android:layout_marginTop="20dp"
        android:scaleType="centerCrop" />

</LinearLayout>
```

- 考点价值：
  - `android:layout_height="250dip"` —— **`dip` 是 `dp` 的旧别名**（slide 故意混用：`layout_width` 用 `300dp`、`layout_height` 用 `250dip`）；
  - `android:scaleType="centerCrop"` = **图片缩放方式**（居中裁剪，填满控件但不变形）；其他常见值：`fitXY`（拉伸变形）、`fitCenter`、`centerInside`；
  - `android:layout_marginTop` / `layout_marginBottom` = **外边距**（对比 `padding` 是内边距）；
  - 这个 `ImageView` 只有一个 id、没有 `android:src` —— 内容由代码 `setBackgroundResource(R.drawable.view_animation)` 给出（见 §16）。

---

## 16. `EE5415_RecycleView-095-086.png` — page 95 · MainActivity（AnimationDrawable + 生命周期控制）

```java
public class MainActivity extends Activity {
    private AnimationDrawable mAnim;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        ImageView imageView = (ImageView) findViewById(R.id.countdown_frame);

        imageView.setBackgroundResource(R.drawable.view_animation);

        mAnim = (AnimationDrawable) imageView.getBackground();
    }

    @Override
    protected void onPause() {
        super.onPause();
        if (mAnim.isRunning()) {
            mAnim.stop();
        }
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) {
            mAnim.start();
        }
    }
}
```

- 考点价值（**逐帧动画 + 生命周期，必背组合**）：
  - 三步：`imageView.setBackgroundResource(R.drawable.view_animation)` → `mAnim = (AnimationDrawable) imageView.getBackground()` → `mAnim.start()`；
  - **`start()` 放在 `onWindowFocusChanged(boolean hasFocus)` 里并判断 `if (hasFocus)`** —— 因为 AnimationDrawable 需要 View 已经 attach 且有焦点才能跑（放在 `onCreate` 里会不生效，这是官方文档的经典注意事项）；
  - **`stop()` 放在 `onPause()` 里并先 `if (mAnim.isRunning())`** —— Activity 不可见时停掉动画（省电、避免泄漏）；
  - 两个生命周期方法都要 **先调 `super.xxx()`**；
  - `onWindowFocusChanged` 的参数 `boolean hasFocus`（得到/失去焦点都会调）——与 `onResume()` 的区别是它在"真正拿到窗口焦点"时才触发。

---

## 17. `EE5415_RecycleView-096-087.png` — page 96 · res/drawable/view_animation.xml（**后半段**：spark10 → spark18）

```xml
    <item
        android:drawable="@drawable/spark10"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark11"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark12"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark13"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark14"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark15"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark16"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark17"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark18"
        android:duration="200"/>
</animation-list>
```

- 备注：本图是同一文件的**下半截**（开头被裁掉），与 §18 的上半截拼起来才是完整文件；结尾标签 `</animation-list>` 在本图里出现，说明根标签就是 `<animation-list>`。

---

## 18. `EE5415_RecycleView-096-088.png` — page 96 · res/drawable/view_animation.xml（**前半段**：black_background + spark0 → spark9）

```xml
<?xml version="1.0" encoding="utf-8"?>
<animation-list xmlns:android="http://schemas.android.com/apk/res/android"
    android:oneshot="true" >
    <item
        android:drawable="@drawable/black_background"
        android:duration="1000"/>
    <item
        android:drawable="@drawable/spark0"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark1"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark2"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark3"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark4"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark5"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark6"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark7"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark8"
        android:duration="200"/>
    <item
        android:drawable="@drawable/spark9"
        android:duration="200"/>
```

- 完整文件 = 本图 + §17：**black_background(1000ms) + spark0 … spark18（每帧 200ms）**，共 20 个 `<item>`，根标签 `<animation-list android:oneshot="true">`。
- 考点价值（**逐帧动画 XML 的两个属性**）：
  - 根标签 **`<animation-list>`**；**`android:oneshot="true"` = 只播一遍就停**（`false` = 循环播放）——与 §16 的 `mAnim.start()` / `stop()` 配合；
  - 每个 `<item>` 两个属性：**`android:drawable` = 这一帧用哪张图**；**`android:duration` = 这一帧停留多少毫秒**（1000 / 200）；
  - 帧数 = 图片张数，所以逐帧动画**适合少量帧**（帧多会占内存）；对比 Tween Animation（§19+）用 `<set>/<translate>/<alpha>` 描述"怎么动"。

---

## 19. `EE5415_RecycleView-099-090.png` — page 99 · GraphicsTweenAnimation (1) — res/layout/activity_main.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/frame"
    android:layout_width="fill_parent"
    android:layout_height="fill_parent"
    android:orientation="vertical" >

    <ImageView
        android:id="@+id/icon"
        android:layout_width="200dp"
        android:layout_height="200dp"
        android:src="@mipmap/ic_launcher_round"
        android:visibility="invisible"/>

</LinearLayout>
```

- 考点价值：
  - **`android:visibility="invisible"` = 先藏起来**（动画开始前不可见；与 `gone` 的区别：`invisible` **占位置**，`gone` **不占位置**，`visible` 可见）—— 三个值是填空高频；
  - `android:src="@mipmap/ic_launcher_round"` = 图片放 `mipmap` 目录（图标类资源）；
  - `fill_parent` 再次出现（`match_parent` 的旧写法，slide 里两种混用）。

---

## 20. `EE5415_RecycleView-100-091.png` — page 100 · GraphicsTweenAnimation (2) — MainActivity（补间动画）

```java
public class MainActivity extends Activity {

    private ImageView mImageView;
    private Animation mAnim;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        mImageView = (ImageView) findViewById(R.id.icon);

        mAnim = AnimationUtils.loadAnimation(this, R.anim.view_animation);
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) {
            mImageView.startAnimation(mAnim);
        }
    }
}
```

- 考点价值（**补间动画三步 + 资源目录**）：
  1. `mAnim = AnimationUtils.loadAnimation(this, R.anim.view_animation)` —— **从 `res/anim/` 目录加载**（`R.anim.xxx`，不是 `R.drawable`！）；
  2. `mImageView.startAnimation(mAnim)` —— 启动；
  3. 同样放在 `onWindowFocusChanged` + `if (hasFocus)` 里（与 §16 逐帧动画同一个套路）；
  - 字段类型是 **`Animation`**（补间动画的基类），逐帧动画是 `AnimationDrawable`（§16）——**两个类名要分清**。

---

## 21. `EE5415_RecycleView-101-092.png` — page 101 · res/anim/view_animation.xml（`<set>` 组合补间动画）

```xml
<?xml version="1.0" encoding="utf-8"?>
<set xmlns:android="http://schemas.android.com/apk/res/android"
    android:shareInterpolator="false" >
    <alpha
        android:duration="3000"
        android:fromAlpha="0.0"
        android:interpolator="@android:anim/linear_interpolator"
        android:toAlpha="1.0" />
    <rotate
        android:duration="4000"
        android:fromDegrees="0"
        android:interpolator="@android:anim/accelerate_interpolator"
        android:pivotX="50%"
        android:pivotY="50%"
        android:startOffset="3000"
        android:toDegrees="720" />
    <translate
        android:duration="3000"
        android:fromXDelta="0"
        android:fromYDelta="0"
        android:interpolator="@android:anim/overshoot_interpolator"
        android:startOffset="7000"
        android:toXDelta="100"
        android:toYDelta="100" />
    <scale
        android:duration="3000"
        android:fromXScale="1"
        android:fromYScale="1"
        android:interpolator="@android:anim/anticipate_interpolator"
        android:pivotX="50%"
        android:pivotY="50%"
        android:startOffset="10000"
        android:toXScale="2"
        android:toYScale="2" />
    <alpha
        android:duration="2000"
        android:fromAlpha="1.0"
        android:interpolator="@android:anim/decelerate_interpolator"
        android:startOffset="13000"
        android:toAlpha="0.0" />
</set>
```

- 考点价值（**四种补间动画标签 + 三个通用属性**）：
  - 根标签 **`<set>`**，属性 `android:shareInterpolator="false"` = **各子动画用自己的 interpolator**（不共享）；
  - **四种动画标签**：`<alpha>`（透明度，`fromAlpha`/`toAlpha` 0.0–1.0）、`<rotate>`（旋转，`fromDegrees`/`toDegrees` + 旋转中心 `pivotX`/`pivotY="50%"`）、`<translate>`（平移，`fromXDelta`/`toXDelta`）、`<scale>`（缩放，`fromXScale`/`toXScale`）；
  - **三个通用属性**：`android:duration`（**毫秒**）、`android:startOffset`（**延迟多久开始，毫秒** —— 3000/7000/10000/13000 让五个动画接力跑）、`android:interpolator`（插值器，引用系统自带 `@android:anim/xxx`）；
  - **五个系统插值器（常数，填空高频）**：`linear_interpolator`（匀速）、`accelerate_interpolator`（加速）、`decelerate_interpolator`（减速）、`overshoot_interpolator`（冲过头再回弹）、`anticipate_interpolator`（先反向再冲）；
  - 结尾又是一个 `<alpha>`（淡出，1.0 → 0.0），说明 `<set>` 里**同一个标签可以出现多次**。

---

## 22. `EE5415_RecycleView-104-095.png` — page 104 · GraphicsViewPropertyAnimator — res/layout/activity_main.xml（与 §19 完全相同）

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/frame"
    android:layout_width="fill_parent"
    android:layout_height="fill_parent"
    android:orientation="vertical" >

    <ImageView
        android:id="@+id/icon"
        android:layout_width="200dp"
        android:layout_height="200dp"
        android:src="@mipmap/ic_launcher_round"
        android:visibility="invisible"/>

</LinearLayout>
```

- 备注：与 §19 逐字节相同（同一份布局在 p99 与 p104 各出现一次）——p104 起换用 **ViewPropertyAnimator**（代码动画），布局不变。

---

## 23. `EE5415_RecycleView-105-096.png` — page 105 · MainActivity（ViewPropertyAnimator 版，上半部分）

```java
public class MainActivity extends Activity {

    private ImageView mImageView;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);

        mImageView = (ImageView) findViewById(R.id.icon);

        if (hasFocus) {
            fadeIn.run();
        }
    }
```

- 考点价值：**`fadeIn.run()`** —— 这里不是 `startAnimation`，而是**直接调用一个 `Runnable` 的 `run()`**（见 §24 的五个 Runnable）；配合 §24 的 `.withEndAction(next)` 形成"动画接力链"。
- 与 §20 的差别：补间动画用 `AnimationUtils.loadAnimation` + `startAnimation`；属性动画用 `view.animate()` 链式调用（§24）。

---

## 24. `EE5415_RecycleView-106-097.png` — page 106 · 五个 `Runnable`（ViewPropertyAnimator 接力链）

```java
Runnable fadeIn = new Runnable() {
    public void run() {
        mImageView.animate().setDuration(3000)
                .setInterpolator(new LinearInterpolator()).alpha(1.0f)
                .withEndAction(rotate);
    }
};

Runnable rotate = new Runnable() {
    public void run() {
        mImageView.animate().setDuration(4000)
                .setInterpolator(new AccelerateInterpolator())
                .rotationBy(720.0f).withEndAction(translate);
    }
};

Runnable translate = new Runnable() {
    public void run() {
        float translation = getResources()
                .getDimension(R.dimen.translation);
        mImageView.animate().setDuration(3000)
                .setInterpolator(new OvershootInterpolator())
                .translationXBy(translation).translationYBy(translation)
                .withEndAction(scale);
    }
};

Runnable scale = new Runnable() {
    public void run() {
        mImageView.animate().setDuration(3000)
                .setInterpolator(new AnticipateInterpolator())
                .scaleXBy(1.0f).scaleYBy(1.0f).withEndAction(fadeOut);
    }
};

Runnable fadeOut = new Runnable() {
    public void run() {
        mImageView.animate().setDuration(2000)
                .setInterpolator(new DecelerateInterpolator()).alpha(0.0f);
    }
};
```

- 考点价值（**属性动画 API 与补间动画的对应关系，设计/简答高频**）：
  - 入口：**`view.animate()`** 返回 `ViewPropertyAnimator`，后面**链式**调 `.setDuration(ms)`、`.setInterpolator(...)`、具体属性方法、`.withEndAction(Runnable)`；
  - 五个属性方法与 §21 的 XML 标签一一对应：`.alpha(1.0f)` ↔ `<alpha>`、`.rotationBy(720.0f)` ↔ `<rotate>`、`.translationXBy(...)` / `.translationYBy(...)` ↔ `<translate>`、`.scaleXBy(1.0f)` / `.scaleYBy(1.0f)` ↔ `<scale>`；
  - **五个插值器类**（代码里用 `new`，XML 里用 `@android:anim/...`）：`LinearInterpolator`、`AccelerateInterpolator`、`OvershootInterpolator`、`AnticipateInterpolator`、`DecelerateInterpolator`；
  - **`.withEndAction(next)` = 动画结束后接着跑下一个 Runnable** —— 五个 Runnable 串成一条链（fadeIn → rotate → translate → scale → fadeOut），等效于 §21 里用 `startOffset` 排队；
  - 浮点数字面量要带 **`f` 后缀**（`1.0f` / `720.0f` / `0.0f`），因为参数类型是 `float`；
  - `getResources().getDimension(R.dimen.translation)` 读尺寸资源（返回 float，**这里不用强转**，因为 `translation` 声明成 `float`）。

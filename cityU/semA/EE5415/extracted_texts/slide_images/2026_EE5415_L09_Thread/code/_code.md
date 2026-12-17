# L09 Thread — code 图转写（Thread / AsyncTask / Handler / Executor / Coroutine）

> 来源：本目录 PNG（用户已筛出的 code 图）。转写方式：人工逐张看图转写，未使用 OCR。
> `page` = 该图所属 PDF 页码；slide 标题取自 `extracted_texts/2026_EE5415_L09_Thread.txt` 同页文本。
> 约定：IDE 里的灰色提示（如 `it: View!`、`context:`、`text:`）是内联参数名提示，**不是代码**，转写时已剔除。

---

## 1. `2026_EE5415_L09_Thread-016-056.png` — page 16 · Basic Thread Use Case（Java）

```java
class MyThread extends Thread {
    public void run() {
        System.out.println("Running in new thread: " + Thread.currentThread().getName());
    }
}

public class Main {
    public static void main(String[] args) {
        MyThread thread = new MyThread();
        thread.start(); // 启动一个新线程，调用 run() 方法
    }
}
```

- slide 要点：Instantiate a `Thread` object by new command；Invoke the Thread's `start()` method；Thread's `run()` method get called。
- 考点价值：Java 线程三步 = **继承 Thread → 重写 run() → 调 start()**（不是调 run()！调 run() 只是普通方法调用，仍在当前线程）。`Thread.currentThread().getName()` 用来证明"确实换了线程"。

---

## 2. `2026_EE5415_L09_Thread-020-063.png` — page 20 · Java Non-threading（MainActivity）

```java
public class MainActivity extends AppCompatActivity {

    private Bitmap mBitmap;
    private ImageView mIView;
    private int mDelay = 5000;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        mIView = (ImageView) findViewById(R.id.imageView);

        final Button loadButton = (Button) findViewById(R.id.loadButton);
        loadButton.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                loadIcon();
                if (null != mBitmap)
                    mIView.setImageBitmap(mBitmap);
            }
        });

        final Button otherButton = (Button) findViewById(R.id.otherButton);
        otherButton.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                Toast.makeText(MainActivity.this, "The button is working", Toast.LENGTH_LONG).show();
            }
        });
    }
}
```

- 考点价值：反例模板——`loadIcon()` 里 `Thread.sleep(5000)` 直接跑在 **UI thread** 上，5 秒内 "Other Button" 点不动（ANR 的来源）。答题常写："loadIcon() runs in the same UI thread → UI is blocked → the Other Button cannot work until the image is loaded."

---

## 3. `2026_EE5415_L09_Thread-020-064.png` — page 20 · loadIcon()（Java）

```java
private void loadIcon() {
    try {
        Thread.sleep(mDelay);
    } catch (InterruptedException e) {
        e.printStackTrace();
    }
    mBitmap = BitmapFactory.decodeResource(getResources(), R.drawable.hongkong);
}
```

- 考点价值：`Thread.sleep()` 必须 try-catch `InterruptedException`（受检异常）；`BitmapFactory.decodeResource(getResources(), R.drawable.xxx)` 是从 drawable 解码图片的固定写法。

---

## 4. `2026_EE5415_L09_Thread-021-065.png` — page 21 · Kotlin Non-threading（MainActivity）

```kotlin
class MainActivity : AppCompatActivity() {
    lateinit var mBitmap: Bitmap
    lateinit var mIView: ImageView
    private val mDelay = 5000

    public override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        mIView = findViewById(R.id.imageView)

        val loadButton = findViewById<View>(R.id.loadButton) as Button
        loadButton.setOnClickListener {
            loadIcon()
            if (null != mBitmap) {
                mIView!!.setImageBitmap(mBitmap)
            }
        }

        val otherButton = findViewById<View>(R.id.otherButton) as Button
        otherButton.setOnClickListener {
            Toast.makeText(this@MainActivity, "The button is working", Toast.LENGTH_LONG).show()
        }
    }
}
```

- 考点价值（Java ↔ Kotlin 对照）：`lateinit var` = 声明时不初始化、承诺 later 赋值；`findViewById<View>(R.id.x) as Button` = Java 的强转；`setOnClickListener { ... }` = SAM 转换（Java 的匿名内部类）；`this@MainActivity` = Java 的 `MainActivity.this`；`mIView!!` = 非空断言（Java 里没有）。

---

## 5. `2026_EE5415_L09_Thread-021-066.png` — page 21 · loadIcon()（Kotlin）

```kotlin
private fun loadIcon() {
    try {
        Thread.sleep(mDelay.toLong())
    } catch (e: InterruptedException) {
        e.printStackTrace()
    }
    mBitmap = BitmapFactory.decodeResource(resources, R.drawable.hongkong)
}
```

- 考点价值：Kotlin 的 `Thread.sleep(mDelay.toLong())` 必须显式 `toLong()`（Java 隐式 int→long）；`getResources()` → Kotlin 属性 `resources`；catch 写法 `catch (e: Exception)`。

---

## 6. `2026_EE5415_L09_Thread-022-067.png` — page 22 · No Threading Example（Java loadIcon，与 #3 同图重复）

```java
private void loadIcon() {
    try {
        Thread.sleep(mDelay);
    } catch (InterruptedException e) {
        e.printStackTrace();
    }
    mBitmap = BitmapFactory.decodeResource(getResources(), R.drawable.hongkong);
}
```

- slide 要点：The "Other Button" cannot work until the image is loaded (sleep for 5s)；It is because the `loadIcon()` is running in the same UI thread。
- 备注：与 `-020-064` 内容完全相同（同一段代码在 p20/p22 各出现一次）。

---

## 7. `2026_EE5415_L09_Thread-022-070.png` — page 22 · No Threading Example（Kotlin loadIcon，与 #5 同图重复）

```kotlin
private fun loadIcon() {
    try {
        Thread.sleep(mDelay.toLong())
    } catch (e: InterruptedException) {
        e.printStackTrace()
    }
    mBitmap = BitmapFactory.decodeResource(resources, R.drawable.hongkong)
}
```

---

## 8. `2026_EE5415_L09_Thread-023-072.png` — page 23 · Simple Threading（Java，反例）

```java
private void loadIcon() {
    new Thread(new Runnable() {
        @Override
        public void run() {
            try {
                Thread.sleep(mDelay);
            } catch (InterruptedException e) {
                Log.e(TAG, e.toString());
            }
            mBitmap = BitmapFactory.decodeResource(getResources(),
                    R.drawable.hongkong);

            // This doesn't work in Android
            mIView.setImageBitmap(mBitmap);
        }
    }).start();
}
```

- slide 要点：The `loadIcon()` method runs as a new Thread；But the app crash when set the loaded image to the ImageView；Error Message: **Only the original thread (UI thread) that created a view hierarchy can touch its views.**
- 考点价值：① Java 线程第二种写法 = `new Thread(new Runnable(){...}).start()`（实现 Runnable 接口，**推荐**，可继承别的类）；② 报错原文是必背句子；③ 解决方案是把 `setImageBitmap` 放回 UI 线程（见 #10 的 `View.post`）。

---

## 9. `2026_EE5415_L09_Thread-024-079.png` — page 24 · Simple Threading Kotlin（反例）

```kotlin
private fun loadIcon() {
    Thread {
        try {
            Thread.sleep(mDelay.toLong())
        } catch (e: InterruptedException) {
            Log.e(TAG, e.toString())
        }
        mBitmap = BitmapFactory.decodeResource(
            resources,
            R.drawable.hongkong)

        // This doesn't work in Android
        mIView.setImageBitmap(mBitmap)
    }.start()
}
```

- 考点价值：Kotlin 里 `Thread { ... }.start()` 的 lambda 就是 `Runnable`（SAM 转换），不需要 `object : Runnable`；注释 `// This doesn't work in Android` 与 Java 版同义。
- 备注：原图右侧被裁切（`decodeResource(` 之后的参数换行显示）。

---

## 10. `2026_EE5415_L09_Thread-028-087.png` — page 28 · Threading ViewPost（Java）

```java
private void loadIcon() {
    new Thread(new Runnable() {
        @Override
        public void run() {
            try {
                Thread.sleep(mDelay);
            } catch (InterruptedException e) {
                e.printStackTrace();
            }

            mBitmap = BitmapFactory.decodeResource(getResources(),
                    R.drawable.hongkong);
            mImageView.post(new Runnable() {
                @Override
                public void run() {

                    mImageView.setImageBitmap(mBitmap);
                }
            });
        }
    }).start();
}
```

- 考点价值：**`View.post(Runnable)` = 把任务投递到 UI 线程**（内部是 `Handler` + 主线程 `MessageQueue`）。三种回 UI 线程写法里的第一种；后两种是 `Activity.runOnUiThread(...)` 与 `Handler(Looper.getMainLooper()).post(...)`。
- 注意：`decodeResource` 与 `post` 都在**后台线程**里执行，只有 `setImageBitmap` 被投递回 UI 线程。

---

## 11. `2026_EE5415_L09_Thread-029-091.png` — page 29 · Threading ViewPost Kotlin

```kotlin
private fun loadIcon() {
    Thread {
        try {
            Thread.sleep(mDelay.toLong())
        } catch (e: InterruptedException) {
            e.printStackTrace()
        }
        mBitmap = BitmapFactory.decodeResource(
            resources,
            R.drawable.hongkong
        )
        mImageView.post { mImageView.setImageBitmap(mBitmap) }
    }.start()
}
```

- 考点价值（Java ↔ Kotlin）：`view.post(new Runnable(){ public void run(){...} })` → `view.post { ... }`（lambda 即 Runnable）。`Thread { ... }.start()` 同理。

---

## 12. `2026_EE5415_L09_Thread-035-094.png` — page 35 · Threading AsyncTask Example（调用处）

```java
final Button button = (Button) findViewById(R.id.loadButton);
button.setOnClickListener(new View.OnClickListener() {
    public void onClick(View v) {
        new LoadIconTask().execute(R.drawable.hongkong);
    }
});
```

- 考点价值：AsyncTask 的用法只有一行——`new XxxTask().execute(参数...)`；参数类型 = 泛型第一个参数（`Params`）。

---

## 13. `2026_EE5415_L09_Thread-036-101.png` — page 36 · LoadIconTask（AsyncTask 四个回调）

```java
class LoadIconTask extends AsyncTask<Integer, Integer, Bitmap> {

    @Override
    protected void onPreExecute() {
        mProgressBar.setVisibility(ProgressBar.VISIBLE);
    }

    @Override
    protected Bitmap doInBackground(Integer... resId) {
        Bitmap tmp = BitmapFactory.decodeResource(getResources(), resId[0]);
        // simulating long-running operation
        for (int i = 1; i < 11; i++) {
            sleep();
            publishProgress(i * 10);
        }
        return tmp;
    }

    @Override
    protected void onProgressUpdate(Integer... values) {
        mProgressBar.setProgress(values[0]);
    }

    @Override
    protected void onPostExecute(Bitmap result) {
        mProgressBar.setVisibility(ProgressBar.INVISIBLE);
        mImageView.setImageBitmap(result);
    }

    private void sleep() {
        try {
            Thread.sleep(mDelay);
        } catch (InterruptedException e) {
            Log.e(TAG, e.toString());
        }
    }
}
```

- slide 要点：Pros: Easy to start with；Cons: Has limitations with lifecycle management and thread handling；**Deprecated since Android 11**。
- 考点价值（必背）：`AsyncTask<Params, Progress, Result>` 三个泛型 = `Integer, Integer, Bitmap`；四个回调的线程归属——`onPreExecute()` **UI 线程**（开进度条）、`doInBackground(...)` **后台线程**（唯一能跑耗时任务的）、`onProgressUpdate(...)` **UI 线程**（由 `publishProgress()` 触发）、`onPostExecute(result)` **UI 线程**（拿 `doInBackground` 的返回值刷 UI）。可变参数 `Integer... resId` 用 `resId[0]` 取第一个。

---

## 14. `2026_EE5415_L09_Thread-039-102.png` — page 39 · Handler: Lifecycle management（Java）

```java
// Assuming this is inside an Activity or Fragment
Button loadButton = findViewById(R.id.loadButton);
ImageView imageView = findViewById(R.id.imageView);

Handler handler = new Handler(Looper.getMainLooper());

loadButton.setOnClickListener(new View.OnClickListener() {
    @Override
    public void onClick(View v) {
        // Start a background thread to handle the delay
        new Thread(new Runnable() {
            @Override
            public void run() {
                try {
                    // Simulate loading by sleeping for 10 seconds
                    Thread.sleep(10000);

                    // After the delay, post a task to the main thread to update the ImageView
                    handler.post(new Runnable() {
                        @Override
                        public void run() {
                            // Load and display the image from local storage
                            Bitmap bitmap = BitmapFactory.decodeFile("/path/to/your/local/image");
                            imageView.setImageBitmap(bitmap);
                        }
                    });
                } catch (InterruptedException e) {
                    e.printStackTrace();
                }
            }
        }).start();
    }
});
```

- slide 要点：Actual task execution here: Do our background task；Update UI: `handler.post()` to put a task msg into the UI thread's MsgQueue (the main looper)；`removeCallbacksAndMessage()` to cancel all unfinished tasks when Act get destroyed；Handler provides explicit control to support lifecycle。
- 考点价值：`new Handler(Looper.getMainLooper())` = 绑到主线程；`handler.post(Runnable)` = 把消息塞进 UI 线程的 MessageQueue；`BitmapFactory.decodeFile("/path/...")` = 从**本地文件路径**解码（与 `decodeResource` 对应）。

---

## 15. `2026_EE5415_L09_Thread-039-103.png` — page 39 · Handler 生命周期清理

```java
@Override
protected void onDestroy() {
    super.onDestroy();
    handler.removeCallbacksAndMessages(null);
}
```

- 考点价值：Handler 的**防泄漏**写法——Activity 销毁时 `handler.removeCallbacksAndMessages(null)` 取消所有未完成任务（`null` = 全部 token）。

---

## 16. `2026_EE5415_L09_Thread-041-104.png` — page 41 · Executor: Thread management（Java）

```java
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

Button loadButton = findViewById(R.id.loadButton);
ImageView imageView = findViewById(R.id.imageView);

// Create a single-threaded executor for background tasks
ExecutorService executorService = Executors.newSingleThreadExecutor();

loadButton.setOnClickListener(new View.OnClickListener() {
    @Override
    public void onClick(View v) {
        // Execute the background task using the executor
        executorService.execute(new Runnable() {
            @Override
            public void run() {
                try {
                    // Simulate a long loading process by sleeping for 10 seconds
                    Thread.sleep(10000);

                    // Switch back to the main thread to update the ImageView
                    runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            // Load and display the image from local storage
                            Bitmap bitmap = BitmapFactory.decodeFile("/path/to/your/local/image");
                            imageView.setImageBitmap(bitmap);
                        }
                    });
                } catch (InterruptedException e) {
                    e.printStackTrace();
                }
            }
        });
    }
});
```

- slide 要点：Executor here can be a global singleton；Executor can reuse thread。
- 考点价值：① `Executors.newSingleThreadExecutor()` 造线程池，`executorService.execute(Runnable)` 提交任务；② **回 UI 线程的第二种写法 `runOnUiThread(Runnable)`**（Activity 方法，只能在 Activity 里用）；③ 与 Handler 的区别：Executor 管"谁来跑"（线程复用），Handler 管"跑完怎么回 UI"。

---

## 17. `2026_EE5415_L09_Thread-047-126.png` — page 47 · Kotlin Coroutine：`suspend` / `async` / `await`

```kotlin
suspend fun getUser(): String {
    delay(500) // simulate network
    return "Alice"
}

suspend fun getPosts(): List<String> {
    delay(800)
    return listOf("Hello", "World")
}

GlobalScope.launch {
    // run two suspend functions concurrently
    val userDeferred = async { getUser() }
    val postsDeferred = async { getPosts() }

    // suspend current coroutine until both are done
    val user = userDeferred.await()
    val posts = postsDeferred.await()

    println("User: $user, Posts: $posts")
}
```

- 考点价值：`suspend fun` = 挂起函数，只能在协程（或另一个 suspend 函数）里调；`delay(ms)` = 非阻塞的"睡"（对比 `Thread.sleep` 会阻塞线程）；`launch { }` = 启动协程（不返回结果）；`async { }` + `.await()` = 并发执行两个任务并拿结果（`Deferred<T>`）；`GlobalScope` = 全局作用域（生命周期不受 UI 约束，官方不推荐）。
- ⚠️ 注意本页**没有** `Dispatchers`、没有切回主线程——纯后台并发示例。

---

## 18. `2026_EE5415_L09_Thread-052-132.png` — page 52 · Kotlin Coroutines Load Image Example（点击处）

```kotlin
val button = findViewById(R.id.loadButton) as Button
button.setOnClickListener {
    mProgressBar.visibility = View.VISIBLE
    loadImageByCoroutines() }
```

- 考点价值：Kotlin 属性写法 `mProgressBar.visibility = View.VISIBLE`（Java 是 `setVisibility(View.VISIBLE)`）；`setOnClickListener { ... }` lambda 形式。

---

## 19. `2026_EE5415_L09_Thread-053-133.png` — page 53 · loadImageByCoroutines()（Kotlin）

```kotlin
private fun loadImageByCoroutines() {
    // Launch a coroutine in the background (IO thread)
    GlobalScope.launch(Dispatchers.IO) {

        // Simulate a long-running background operation
        for (i in 1..10) {
            delay(500)
            // Switch to Main thread to safely update the UI
            launch(Dispatchers.Main) {
                mProgressBar.progress = i * 10
            }
        }

        // Decode a bitmap in the background
        val bitmap = BitmapFactory.decodeResource(
            resources,
            R.drawable.hongkong
        )

        // Switch to Main thread again to update the ImageView
        launch(Dispatchers.Main) {
            mImageView.setImageBitmap(bitmap)
            println("Image loaded successfully!")
        }
    }
}
```

- 考点价值（必背）：**`Dispatchers.IO` = 后台/网络/文件线程；`Dispatchers.Main` = UI 线程**；切线程靠 `launch(Dispatchers.X)`，比 Handler 的 `post` 更简洁；`for (i in 1..10)` = 闭区间循环；`mProgressBar.progress = i * 10` 属性赋值。
- 备注：本页用了 `GlobalScope`（不推荐：Activity 销毁后协程还在跑）；生产写法是 `lifecycleScope.launch` 或 `viewModelScope.launch`。

---

## 20. `2026_EE5415_L09_Thread-060-148.png` — page 60 · Networking Permission（AndroidManifest.xml）

```xml
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>

<application
    android:allowBackup="true"
    android:icon="@mipmap/ic_launcher"
    android:label="HttpSockets"
    android:roundIcon="@mipmap/ic_launcher_round"
    android:supportsRtl="true"
    android:usesCleartextTraffic="true"
    android:theme="@style/Theme.HttpSockets">
    <activity android:name=".MainActivity">
        <intent-filter>
            <action android:name="android.intent.action.MAIN" />
            <category android:name="android.intent.category.LAUNCHER" />
        </intent-filter>
    </activity>
</application>
```

- 考点价值：① 联网必须在 Manifest 里声明 `<uses-permission android:name="android.permission.INTERNET" />`（**普通权限，不需要运行时申请**）；`ACCESS_NETWORK_STATE` 用来查网络状态；② `android:usesCleartextTraffic="true"` = 允许明文 HTTP；③ `<activity android:name=".MainActivity">` 里的**前导点 `.` = 相对包名**；④ `intent-filter` 里 `MAIN` + `LAUNCHER` 决定哪个 Activity 是启动入口（填空高频）。

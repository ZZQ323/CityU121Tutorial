# T09 HKDConvertor — code 图转写（Socket / HttpURLConnection / JSON）

> 来源：本目录 PNG（用户已筛出的 code 图）。转写方式：人工逐张看图转写，未使用 OCR。
> `page` = 该图所属 PDF 页码；slide 标题取自 `extracted_texts/2026_EE5415_T09_HKDConvertor.txt` 同页文本。
> ⚠️ 考试相关性：联网代码**很长**，期末"不会大片大片写代码"，所以这里只挑**填空点**：常量名（`HOST` / `HTTP_GET_COMMAND` / 端口 `80`）、`Socket(host, port)`、`PrintWriter` + `println`、`BufferedReader.readLine()` 循环、`try-catch-finally` 里 `close()`、`AsyncTask<String, Void, String>` 三个泛型、`mConnMgr.getActiveNetworkInfo()` + `networkInfo.isConnected()` 这对**判断是否有网**的固定写法、`Toast` 提示。
> 约定：IDE 灰色提示（`context:` / `text:` / `urls:`）不是代码，转写时已剔除。

---

## 1. `2026_EE5415_T09_HKDConvertor-017-023.png` — page 17 · Java NetworkSockets (2) — HttpGetTask 常量

```java
// The HttpGetTask Class to handle the network connection
private class HttpGetTask extends AsyncTask<Void, Void, String> {

    private static final String HOST = "www.floatrates.com";
    private static final String HTTP_GET_COMMAND = "GET /daily/hkd.json"
            + " HTTP/1.1"
            + "\n"
            + "Host: "
            + HOST
            + "\n"
            + "Connection: close" + "\n\n";
```

- slide 要点：Host: www.floatrates.com；`GET /ldaily/hkd.json HTTP/1.1`；`Connection: close`。
- 填空点：
  - `private class HttpGetTask extends AsyncTask<Void, Void, String>` —— 泛型 = `<Params, Progress, Result>` = `<Void, Void, String>`（**不传参、不更新进度、返回 String**）。
  - 手写 HTTP 请求行的三要素：**请求方法 + 路径 + HTTP 版本**（`GET /daily/hkd.json HTTP/1.1`），后面跟 `Host:` 头和 `Connection: close` 头，**头与头之间用 `\n`，请求结束用 `\n\n`**。
  - `private static final String` = 常量写法（`static final` 必须会）。

---

## 2. `2026_EE5415_T09_HKDConvertor-018-024.png` — page 18 · Java NetworkSockets (3) — doInBackground

```java
@Override
protected String doInBackground(Void... params) {
    Socket socket = null;
    String data = "";

    try {
        socket = new Socket(HOST, 80);
        PrintWriter pw = new PrintWriter(new OutputStreamWriter(
                socket.getOutputStream()), true);
        pw.println(HTTP_GET_COMMAND);

        data = readStream(socket.getInputStream());

    } catch (UnknownHostException exception) {
        exception.printStackTrace();
    } catch (IOException exception) {
        exception.printStackTrace();
    } finally {
        if (null != socket)
            try {
                socket.close();
            } catch (IOException e) {
                Log.e(TAG, "IOException");
            }
    }
    return data;
}
```

- 填空点（**Socket 版联网四步**）：
  1. `new Socket(HOST, 80)` —— **端口 80 = HTTP**（HTTPS 是 443）；
  2. 写：`new PrintWriter(new OutputStreamWriter(socket.getOutputStream()), true)`（第二个参数 `true` = autoFlush）→ `pw.println(HTTP_GET_COMMAND)` 把请求发出去；
  3. 读：`readStream(socket.getInputStream())`；
  4. `finally` 里 `if (null != socket) socket.close()` —— **必须关**（放在 finally 保证异常也关）。
  - 异常类型要认得：`UnknownHostException`（域名解析失败）、`IOException`（IO 失败）；多个 catch **子类在前、父类在后**。

---

## 3. `2026_EE5415_T09_HKDConvertor-019-025.png` — page 19 · Java NetworkSockets (4) — readStream + onPostExecute

```java
private String readStream(InputStream in) {
    BufferedReader reader = null;
    StringBuffer data = new StringBuffer();
    try {
        reader = new BufferedReader(new InputStreamReader(in));
        String line = "";
        while ((line = reader.readLine()) != null) {
            data.append(line);
        }
    } catch (IOException e) {
        Log.e(TAG, "IOException");
    } finally {
        if (reader != null) {
            try {
                reader.close();
            } catch (IOException e) {
                Log.e(TAG, "IOException");
            }
        }
    }
    return data.toString();
}

@Override
protected void onPostExecute(String result) {
    mTextView.setText(result);
}
```

- 填空点：
  - **"三层流"链条**：`InputStream` → `InputStreamReader`（字节→字符）→ `BufferedReader`（按行读）。
  - **按行读的标准循环**：`while ((line = reader.readLine()) != null) { data.append(line); }`（`readLine()` 返回 null 表示读完）。
  - `StringBuffer` + `append` + `toString()` 拼结果；`finally` 里 `reader.close()`。
  - `onPostExecute(String result)` 在 **UI 线程**，直接 `mTextView.setText(result)`（与 doInBackground 的后台线程分工）。

---

## 4. `2026_EE5415_T09_HKDConvertor-023-031.png` — page 23 · Java HttpURLConn Load JSON (2) — loadData

```java
public void loadData(View v) {

    //Website URL to which a network request will be sent
    String path = "http://www.floatrates.com/daily/hkd.json";

    //Bullet proofing test to make sure connection manager reference is not null
    if (mConnMgr != null) {
        //Get active network info
        NetworkInfo networkInfo = mConnMgr.getActiveNetworkInfo();
        //If any active network is available and internet connection is available
        if (networkInfo != null && networkInfo.isConnected()) {
            //Start to data download Async Task
            new DownloadDataTask().execute(path);
        } else {
            //If network is off or Internet is not available, inform the user
            Toast.makeText(this, "Network Not Available", Toast.LENGTH_LONG).show();
        }
    }
}
```

- 填空点（**"有没有网"的固定判断，必背两行**）：
  ```java
  NetworkInfo networkInfo = mConnMgr.getActiveNetworkInfo();
  if (networkInfo != null && networkInfo.isConnected()) { ... }
  ```
  - `mConnMgr` = `ConnectivityManager`（由 `getSystemService(Context.CONNECTIVITY_SERVICE)` 得到）；`NetworkInfo` 是它的返回类型。
  - `networkInfo != null && networkInfo.isConnected()` —— **两个条件都要**（null = 没有任何网络；isConnected = 当前网络真的连上）。
  - 没网就 `Toast.makeText(this, "Network Not Available", Toast.LENGTH_LONG).show()` 提示用户。
  - `public void loadData(View v)` —— **参数是 `View v` 的方法可以直接写在 XML 的 `android:onClick="loadData"` 上**（这是"按钮事件"的另一种写法，onClick 属性方式）。

---

## 5. `2026_EE5415_T09_HKDConvertor-024-032.png` — page 24 · Java HttpURLConn Load JSON (3) — DownloadDataTask

```java
private class DownloadDataTask extends AsyncTask<String, Void, String> {

    //doInBackground is executed on background thread
    @Override
    protected String doInBackground(String...urls) {
        return downloadData(urls[0]);
    }

    protected void onPostExecute(String data) {
        //Set the newly downloaded data to the text view on the activity
        if (mTextView != null) {
            mTextView.setText(data);
        }
    }
}
```

- 填空点：
  - `AsyncTask<String, Void, String>` —— **Params = String（传 URL）**，Progress = Void，Result = String。
  - `doInBackground(String...urls)` 的**可变参数** → 用 `urls[0]` 取第一个；**必须 `return`**（返回值会传给 `onPostExecute`）。
  - `onPostExecute(String data)` → `mTextView.setText(data)`（UI 线程）。
  - 注释原文：`doInBackground is executed on background thread` —— 老师自己写的分工说明，常考"哪个方法在哪个线程"。

---

## 6. `2026_EE5415_T09_HKDConvertor-025-033.png` — page 25 · Java HttpURLConn Load JSON (4) — downloadData

```java
public String downloadData(String path) {
    String data = null;
    InputStream inStream;

    try {
        //Create a URL Connection object and set its parameters
        URL url = new URL(path);
        HttpURLConnection urlConn = (HttpURLConnection) url.openConnection();
        //Set connection time out of 5 seconds
        urlConn.setConnectTimeout(5000);
        //Set read connection time out of 2.5 seconds
        urlConn.setReadTimeout(2500);
        //Set HTTP request method
        urlConn.setRequestMethod("GET");
        urlConn.setDoInput(true);

        //Perfrom network request
        urlConn.connect();

        //After the network response, retrieve the input stream
        inStream = urlConn.getInputStream();
        //Convert the input stream to String Bitmap
        data = readStream(inStream);

    } catch (MalformedURLException e) {
        e.printStackTrace();
    } catch (IOException e) {
        e.printStackTrace();
    }

    return data;
}
```

- 填空点（**HttpURLConnection 版联网七步，顺序必背**）：
  1. `URL url = new URL(path)`；
  2. `HttpURLConnection urlConn = (HttpURLConnection) url.openConnection()`（**必须强转**）；
  3. `urlConn.setConnectTimeout(5000)` —— **连接超时 5 秒**；
  4. `urlConn.setReadTimeout(2500)` —— **读超时 2.5 秒**；
  5. `urlConn.setRequestMethod("GET")` + `urlConn.setDoInput(true)`（允许读输入流）；
  6. `urlConn.connect()` —— **真正发请求**；
  7. `inStream = urlConn.getInputStream()` → `readStream(inStream)`。
  - 两个异常：`MalformedURLException`（URL 写错）在前，`IOException` 在后。
  - ⚠️ slide 注释有拼写错误 `Perfrom`（应为 Perform）。

---

## 7. `2026_EE5415_T09_HKDConvertor-026-034.png` — page 26 · Java HttpURLConn Load JSON (5) — readStream

```java
private String readStream(InputStream in) {
    BufferedReader reader = null;
    StringBuffer data = new StringBuffer("");
    try {
        reader = new BufferedReader(new InputStreamReader(in));
        String line = "";
        while ((line = reader.readLine()) != null) {
            data.append(line);
        }
    } catch (IOException e) {
        Log.e("HttpGetTask", "IOException");
    } finally {
        if (reader != null) {
            try {
                reader.close();
            } catch (IOException e) {
                e.printStackTrace();
            }
        }
    }
    return data.toString();
}
```

- 与 §3 的 readStream 几乎相同，差别：`new StringBuffer("")`（带初值）、`Log.e("HttpGetTask", "IOException")`（**TAG 直接写字符串字面量**，不是常量）。

---

## 8. `2026_EE5415_T09_HKDConvertor-027-035.png` — page 27 · Kotlin HttpURLConn Load JSON (1) — MainActivity

```kotlin
class MainActivity : AppCompatActivity() {
    //Connectivity Manager instance
    lateinit var mConnMgr: ConnectivityManager
    //Text View for displaying the downloaded JSON data
    lateinit var mTextView: TextView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        //Store the Connectivity Manager in the member variable
        mConnMgr = getSystemService(CONNECTIVITY_SERVICE) as ConnectivityManager

        //Image View reference to update the image later
        mTextView = findViewById(R.id.textView)
    }
}
```

- 填空点：**`getSystemService(CONNECTIVITY_SERVICE) as ConnectivityManager`** = 拿 ConnectivityManager 的固定写法（Java 版是 `(ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE)`）；`CONNECTIVITY_SERVICE` 是 `Context` 里的常量。
- ⚠️ slide 注释写错：最后一行注释说 "Image View reference"，但代码其实是 TextView。

---

## 9. `2026_EE5415_T09_HKDConvertor-028-036.png` — page 28 · Kotlin HttpURLConn Load JSON (2) — loadData

```kotlin
fun loadData(v: View?) {

    //Website URL to which a network request will be sent
    val path = "https://www.floatrates.com/daily/hkd.json"

    //Bullet proofing test to make sure connection manager reference is not null
    if (mConnMgr != null) {
        //Get active network info
        val networkInfo = mConnMgr!!.activeNetworkInfo
        //If any activie network is available and internet connection is available
        if (networkInfo != null && networkInfo.isConnected) {
            //Start to data download by Coroutine
            loadDataByCoroutines(path)
        } else {
            //If network is off of Internet is not available, inform the user
            Toast.makeText(this, "Network Not Avaialble", Toast.LENGTH_LONG)
        }
    }
}
```

- Java ↔ Kotlin 对照：`mConnMgr.getActiveNetworkInfo()` → **`mConnMgr!!.activeNetworkInfo`**（`!!` 非空断言 + 属性访问）；`networkInfo.isConnected()` → **`networkInfo.isConnected`**（Kotlin 把无参 getter 变成属性）；`new DownloadDataTask().execute(path)` → **`loadDataByCoroutines(path)`**（换用协程）。
- 填空点：`fun loadData(v: View?)` —— **参数 `View?` 是给 XML `android:onClick="loadData"` 用的**（与 §4 的 Java `public void loadData(View v)` 同一约定）。
- ⚠️ slide 自身问题：① 末行 Toast 被右边裁掉，**缺 `.show()`**（考试写 Toast 一定要补 `.show()`）；② 拼写错误 `activie` / `Avaialble`。

---

## 10. `2026_EE5415_T09_HKDConvertor-029-037.png` — page 29 · Kotlin HttpURLConn Load JSON (3) — loadDataByCoroutines

```kotlin
private fun loadDataByCoroutines(path:String) {
    GlobalScope.launch(Dispatchers.IO) {
        var data: String? = null
        val inStream: InputStream
        try {
            //Create a URL Connection object and set its parameters
            val url = URL(path)
            val urlConn = url.openConnection() as HttpURLConnection
            urlConn.connectTimeout = 5000
            urlConn.readTimeout = 2500
            //Set HTTP request method
            urlConn.requestMethod = "GET"
            urlConn.doInput = true
            //Perfrom network request
            urlConn.connect()
            //After the network response, retrieve the input stream
            inStream = urlConn.inputStream
            //Convert the input stream to String Bitmap
            data = readStream(inStream)
        } catch (e: MalformedURLException) {
            e.printStackTrace()
        } catch (e: IOException) {
            e.printStackTrace()
        }
        launch(Dispatchers.Main) {
            mTextView.text = data
        }
    }
}
```

- Java ↔ Kotlin 对照（**setter 变属性赋值**）：`urlConn.setConnectTimeout(5000)` → `urlConn.connectTimeout = 5000`；`setReadTimeout(2500)` → `readTimeout = 2500`；`setRequestMethod("GET")` → `requestMethod = "GET"`；`setDoInput(true)` → `doInput = true`；`urlConn.getInputStream()` → `urlConn.inputStream`；`mTextView.setText(data)` → `mTextView.text = data`。
- 填空点：**外层 `GlobalScope.launch(Dispatchers.IO)` 跑联网，内层 `launch(Dispatchers.Main)` 回来刷 UI** —— 与 L09 的 coroutine 图同一套路（IO 干重活、Main 动 UI）。
- 可空类型：`var data: String? = null`（**`?` = 可空**），所以 `data` 初值是 null。

---

## 11. `2026_EE5415_T09_HKDConvertor-030-038.png` — page 30 · Kotlin HttpURLConn Load JSON (4) — readStream

```kotlin
private fun readStream(`in`: InputStream): String {
    var reader: BufferedReader? = null
    val data = StringBuffer("")
    try {
        reader = BufferedReader(InputStreamReader(`in`))
        var line: String? = ""
        while (reader.readLine().also { line = it } != null) {
            data.append(line)
        }
    } catch (e: IOException) {
        Log.e("HttpGetTask", "IOException")
    } finally {
        if (reader != null) {
            try {
                reader.close()
            } catch (e: IOException) {
                e.printStackTrace()
            }
        }
    }
    return data.toString()
}
```

- 填空点（**Kotlin 特有的两个细节，最容易考**）：
  - `` `in` `` —— **反引号转义标识符**：`in` 是 Kotlin 关键字（for-in 用），当参数名必须叫 `in` 时要用反引号包起来。
  - `while (reader.readLine().also { line = it } != null)` —— 用 `.also { line = it }` **边读边赋值再判断**（Java 版是 `while ((line = reader.readLine()) != null)`，Kotlin 不能在条件里赋值，所以换 `.also`）。
  - `var reader: BufferedReader? = null`（可空）+ `val data = StringBuffer("")`（不可变引用）。

---

## 12. `2026_EE5415_T09_HKDConvertor-032-041.png` — page 32 · Java downloadImage（HttpURLConnection + BitmapFactory）

```java
public Bitmap downloadImage(String path) {
    Bitmap bitmap = null;
    InputStream inStream;

    try {
        //Create a URL Connection object and set its parameters
        URL url = new URL(path);
        HttpURLConnection urlConn = (HttpURLConnection) url.openConnection();
        //Set connection time out of 5 seconds
        urlConn.setConnectTimeout(5000);
        //Set read connection time out of 2.5 seconds
        urlConn.setReadTimeout(2500);
        //Set HTTP request method
        urlConn.setRequestMethod("GET");
        urlConn.setDoInput(true);

        //Perfrom network request
        urlConn.connect();

        //After the network response, retrieve the input stream
        inStream = urlConn.getInputStream();
        //Convert the input stream to Bitmap object
        bitmap = BitmapFactory.decodeStream(inStream);

    } catch (MalformedURLException e) {
        e.printStackTrace();
    } catch (IOException e) {
        e.printStackTrace();
    }

    return bitmap;
}
```

- 与 §6 的 `downloadData` **七步完全相同**，唯一差别在最后一步：下载文字用 `readStream(inStream)`（→ String），下载图片用 **`BitmapFactory.decodeStream(inStream)`**（→ Bitmap）。
- 填空点：`BitmapFactory` 的三个 decode 家族要分清 —— `decodeResource(getResources(), R.drawable.x)`（资源）、`decodeFile("/path/...")`（本地文件）、**`decodeStream(inStream)`（网络输入流）**。

---

## 13. `2026_EE5415_T09_HKDConvertor-034-044.png` — page 34 · Kotlin getImageByCoroutines

```kotlin
class MainActivity : AppCompatActivity() {

    lateinit var imageView: ImageView
    lateinit var button: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        imageView = findViewById(R.id.imageView)
        button = findViewById(R.id.button1)

        button.setOnClickListener(object : View.OnClickListener {
            override fun onClick(v: View?) {
                getImageByCoroutines()
            }
        })
    }

    private fun getImageByCoroutines() {

        GlobalScope.launch(Dispatchers.IO) {
            val myurl = URL("http://s.wsj.net/public/resources/images/BN-BH480_HKTOUR_EA_20140130030936.jpg")

            val httpURLConnection = myurl.openConnection() as HttpURLConnection
            httpURLConnection.connect()
            var bitmap = BitmapFactory.decodeStream(httpURLConnection.inputStream)
            launch(Dispatchers.Main) {
                imageView.setImageBitmap(bitmap)
                println("Hello")
            }
        }
    }
}
```

- 填空点：
  - `button.setOnClickListener(object : View.OnClickListener { override fun onClick(v: View?) { ... } })` —— **Kotlin 写匿名内部类的完整形式**（`object : 接口 { }`）；对比 lambda 简写 `setOnClickListener { ... }`（两者都能用，考试写哪种都算对）。
  - 外层 `GlobalScope.launch(Dispatchers.IO)` 下载图片，内层 `launch(Dispatchers.Main)` 里 `imageView.setImageBitmap(bitmap)` —— **IO 拿数据、Main 动 UI**（第三次出现同一套路）。
  - `myurl.openConnection() as HttpURLConnection`（Kotlin 强转用 `as`，Java 用 `(HttpURLConnection)`）。

---

## 14. `2026_EE5415_T09_HKDConvertor-039-046.png` — page 39 · Java HttpURLConn Parse JSON（onPostExecute）

```java
protected void onPostExecute(String data) {
    //.......Process JSON Data.........
    if(data !=null){
        try{
            // Get the full HTTP Data as JSONobject
            JSONObject reader = new JSONObject(data);
            JSONObject rateReader;
            String mapString, rateString;

            mTextView.setText("Exchange Rate for HKD\n\n");

            // Get the date of the USD Exchange Rate
            mapString = reader.getString("usd");
            rateReader = new JSONObject(mapString);
            rateString = rateReader.getString("inverseRate");
            mTextView.setText(mTextView.getText()+"USD : "+ rateString +"\n\n");

            // Get the date of the EUR Exchange Rate
            mapString = reader.getString("eur");
            rateReader = new JSONObject(mapString);
            rateString = rateReader.getString("inverseRate");
            mTextView.setText(mTextView.getText()+"EUR : "+ rateString +"\n\n");

            // Get the date of the JPY Exchange Rate
            mapString = reader.getString("jpy");
            rateReader = new JSONObject(mapString);
            rateString = rateReader.getString("inverseRate");
            mTextView.setText(mTextView.getText()+"JPY : "+ rateString +"\n\n");

            // process other data as this way...........

        }catch(JSONException e){
            e.printStackTrace();
        }
    } // if statement end
}
```

- 填空点（**JSON 解析两跳，模板级**）：
  - `JSONObject reader = new JSONObject(data)` —— 整个 HTTP 响应字符串 → 顶层 JSON 对象；
  - **第一跳**：`String mapString = reader.getString("usd")`（取出子对象，类型是 String）；
  - **第二跳**：`JSONObject rateReader = new JSONObject(mapString)` → `rateString = rateReader.getString("inverseRate")`；
  - 异常类型是 **`JSONException`**（不是 IOException）；先 `if(data != null)` 再解析。
  - 追加文字的写法：`mTextView.setText(mTextView.getText() + "USD : " + rateString + "\n\n")`（**读出原文字再拼**，所以能累加三行）。
  - 三个币种 `usd` / `eur` / `jpy` 只是重复同一模板（老师注释 "process other data as this way"）。

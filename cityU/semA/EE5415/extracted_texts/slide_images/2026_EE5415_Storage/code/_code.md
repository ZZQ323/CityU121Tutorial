# Storage — code 图转写（SharedPreferences / PreferenceFragment / startActivityForResult / Room）

> 来源：本目录 PNG（用户已筛出的 code 图）。转写方式：人工逐张看图转写，未使用 OCR。
> `page` = 该图所属 PDF 页码；slide 标题取自 `extracted_texts/2026_EE5415_Storage.txt` 同页文本。
> ⚠️ 考试相关性：机考第 5 题已经考过 Options Menu + SharedPreferences 存整数（reading goal），所以**"怎么写"**层面要会但不必背长代码；真正高频的是**概念/常数**：`MODE_PRIVATE`、默认文件路径、`getPreferences` vs `getSharedPreferences`、`apply()` vs `commit()`、`startActivityForResult` 的 requestCode 机制、`<fragment class=...>` 里 `$` 的含义、Room 的 `@Dao/@Insert/@Query`。

---

## 1. `2026_EE5415_Storage-015-016.png` — page 15 · Writing Shared Preferences（Java）

```java
public void savePreferences(String h, String w) {
    SharedPreferences pref = getSharedPreferences("BMI", MODE_PRIVATE);
    pref.edit().putString("height", h).apply();
    pref.edit().putString("weight", w).apply();
}
```

- slide 要点：1. Get a reference to the Preferences object（activity-level single file → `getPreferences(int mode)`；several files → `getSharedPreferences(String name, int mode)`）2. Call the editor method 3. Use the editor to add the data with a key（`putString()`, `putInt()`, etc.）。
- 考点价值（必背三步）：**`getSharedPreferences("文件名", MODE_PRIVATE)` → `.edit()` → `putXxx(key, value)` → `.apply()`**。
  - `"BMI"` = **preference 文件名**（同名的读写才能对上）；`MODE_PRIVATE` = 只有本应用可读写（默认模式）。
  - `apply()` = **异步**写盘（不阻塞 UI，推荐）；`commit()` = 同步写盘并返回 boolean。
  - 存的是 **key-value**，key 是字符串（`"height"` / `"weight"`）。

---

## 2. `2026_EE5415_Storage-016-018.png` — page 16 · Reading Shared Preferences（Java）

```java
public void loadPreferences() {
    SharedPreferences pref = getSharedPreferences("BMI", MODE_PRIVATE);
    vHeight.setText(pref.getString("height", "0"));
    vWeight.setText(pref.getString("weight", "0"));
}
```

- slide 要点：1. Get a reference 2. Use the key provided earlier to get data（`getString()`, `getInt()`, `getBoolean`, etc.）3. **Supply default values if the data is not found**。
- 考点价值：`getString(key, defaultValue)` 的**第二个参数 = 找不到时用的默认值**（这里 `"0"`）；读和写必须用**同一个文件名 + 同一个 key**；`getInt/getBoolean/getFloat/getLong/getString` 对应 `putInt/putBoolean/...`。

---

## 3. `2026_EE5415_Storage-027-044.png` — page 27 · MainActivity（Options Menu + startActivityForResult）

```java
public class MainActivity extends AppCompatActivity {

    private static final int RESULT_SETTINGS = 1;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        showUserSettings();
    }

    @Override
    public boolean onCreateOptionsMenu(Menu menu) {
        getMenuInflater().inflate(R.menu.menu_main, menu);
        return true;
    }

    @Override
    public boolean onOptionsItemSelected(MenuItem item) {
        switch (item.getItemId()) {

            case R.id.action_settings:
                Intent i = new Intent(this, UserSettingsActivity.class);
                startActivityForResult(i, RESULT_SETTINGS);
                break;
        }

        return true;
    }
}
```

- 考点价值：
  - `private static final int RESULT_SETTINGS = 1;` = **requestCode 常量**（自己定义，用来自认"是谁回来的结果"）。
  - `onCreateOptionsMenu(Menu menu)` + `getMenuInflater().inflate(R.menu.menu_main, menu)` + `return true`（**返回 true = 菜单要显示**）——Options Menu 的标准三行。
  - `onOptionsItemSelected(MenuItem item)` 用 `item.getItemId()` 与 `R.id.action_settings` 比对（`switch-case`）。
  - `startActivityForResult(i, RESULT_SETTINGS)` = **带结果返回的跳转**（旧 API，现已被 Activity Result API 取代，但课件用这个）；返回后在 `onActivityResult(int requestCode, int resultCode, Intent data)` 里判断 `requestCode == RESULT_SETTINGS && resultCode == RESULT_OK`。

---

## 4. `2026_EE5415_Storage-028-045.png` — page 28 · UserSettingsActivity.java（PreferenceFragment）

```java
public class UserSettingsActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_user_settings);
    }

    // Fragment that displays the username preference
    public static class UserPreferenceFragment extends PreferenceFragment {

        @Override
        public void onCreate(Bundle savedInstanceState) {
            super.onCreate(savedInstanceState);

            // Load the preferences from an XML resource
            addPreferencesFromResource(R.xml.settings);
        }
    }
}
```

- 考点价值：
  - 设置界面 = **`PreferenceFragment` 子类** + `addPreferencesFromResource(R.xml.settings)`（读 `res/xml/settings.xml`）；**不需要自己写布局、自己写读写 SharedPreferences**——框架自动存到默认 preference 文件。
  - `public static class` = **静态内部类**（Fragment 必须 static，否则持有外部 Activity 引用会内存泄漏）；`extends PreferenceFragment` 是关键继承关系。
  - 课件 p32 原文：Every App has a default SharedPreference file, stored in `/data/data/<package_name>/shared_prefs/<package_name>_preferences.xml`；When you use PreferenceFragment to create preference file, all data will be automatically saved in this default file。

---

## 5. `2026_EE5415_Storage-028-046.png` — page 28 · activity_user_settings.xml（`<fragment>` 标签）

```xml
<?xml version="1.0" encoding="utf-8"?>
<fragment
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/userPreferenceFragment"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    class="com.example.settings.UserSettingsActivity$UserPreferenceFragment"
    android:orientation="vertical" >

</fragment>
```

- 考点价值：
  - `<fragment>` 标签的 **`class` 属性**指定要加载的 Fragment 类（不是 `android:name`）；`$` = **Java 内部类的路径写法**（`外部类$内部类`）。
  - 必须写 `layout_width` / `layout_height`（Fragment 标签也要尺寸）。
  - 与 §4 配合：Activity 只 `setContentView(R.layout.activity_user_settings)`，真正的 UI 由 `<fragment>` 里那个 `PreferenceFragment` 提供。

---

## 6. `2026_EE5415_Storage-029-053.png` — page 29 · res/xml/settings.xml（PreferenceScreen）

```xml
<?xml version="1.0" encoding="utf-8"?>
<PreferenceScreen xmlns:android="http://schemas.android.com/apk/res/android" >

    <PreferenceCategory android:title="User Profile" >
        <EditTextPreference
            android:title="Set username"
            android:summary="Set your username"
            android:key="prefUsername"/>
    </PreferenceCategory>

    <PreferenceCategory android:title="Update Settings" >
        <CheckBoxPreference
            android:defaultValue="false"
            android:key="prefSendReport"
            android:summary="Helps to fix bugs"
            android:title="Send crash reports" >
        </CheckBoxPreference>

        <ListPreference
            android:key="prefSyncFrequency"
            android:entries="@array/syncFrequency"
            android:summary="Set the sync frequency"
            android:entryValues="@array/syncFrequencyValues"
            android:title="Sync frequency" />
    </PreferenceCategory>

</PreferenceScreen>
```

- 考点价值：
  - 根标签 **`<PreferenceScreen>`**；分组用 **`<PreferenceCategory android:title="...">`**。
  - 三种控件类型：`EditTextPreference`（输入框）、`CheckBoxPreference`（开关）、`ListPreference`（下拉单选）。
  - **`android:key` = 存进 SharedPreferences 的键**（与 §9 里 `getString("prefUsername", ...)` 的 key 一一对应）；`android:title` = 显示标题；`android:summary` = 副标题说明；`android:defaultValue` = 默认值。
  - `ListPreference` 的两个数组：`android:entries` = **显示给用户看的文字**；`android:entryValues` = **实际存的值**（二者下标一一对应）。引用写法 `@array/xxx` → 指向 `res/values/arrays.xml`。

---

## 7. `2026_EE5415_Storage-030-074.png` — page 30 · res/values/arrays.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<resources>

    <string-array name="syncFrequency">
        <item name="1">Once a day</item>
        <item name="7">Once a week</item>
        <item name="3">Once a year</item>
        <item name="0">Never (Update maually)</item>
    </string-array>
    <string-array name="syncFrequencyValues">
        <item name="1">1</item>
        <item name="7">7</item>
        <item name="3">30</item>
        <item name="0">0</item>
    </string-array>

</resources>
```

- 考点价值：`res/values/arrays.xml` 里用 **`<string-array name="...">` + `<item>`** 定义字符串数组；`@array/syncFrequency` 引用它。
- ⚠️ slide 原文有拼写错误：`Never (Update maually)`（应为 manually）；第三个值显示文字是 "Once a year" 而实际值是 `30`（**entries 与 entryValues 不必语义一致，按下标对应**）。

---

## 8. `2026_EE5415_Storage-031-077.png` — page 31 · StartActivityForResult()（发起 + 收回结果）

```java
@Override
public boolean onOptionsItemSelected(MenuItem item) {
    switch (item.getItemId()) {

        case R.id.action_settings:
            Intent i = new Intent(this, UserSettingsActivity.class);
            startActivityForResult(i, RESULT_SETTINGS);
            break;
    }
    return true;
}

@Override
protected void onActivityResult(int requestCode, int resultCode, Intent data) {
    super.onActivityResult(requestCode, resultCode, data);

    switch (requestCode) {
        case RESULT_SETTINGS:
            showUserSettings();
            break;
    }
}
```

- 考点价值（**"跳转的好几种写法"里的一种，必背**）：
  - 发起：`startActivityForResult(intent, requestCode)`；
  - 收回：重写 `onActivityResult(int requestCode, int resultCode, Intent data)`，先 `super.onActivityResult(...)`，再用 `switch (requestCode)` 认领；
  - 三个参数的含义：**`requestCode`** = 谁发起的（自己定义的常量 `RESULT_SETTINGS = 1`）；**`resultCode`** = 结果成败（`RESULT_OK` / `RESULT_CANCELED`）；**`data`** = 对方带回来的 Intent（`getIntent().getXxxExtra(...)` 取值）。
  - 对方 Activity 用 `setResult(RESULT_OK, intent)` + `finish()` 交回结果。

---

## 9. `2026_EE5415_Storage-032-078.png` — page 32 · showUserSettings()（读默认 preference 文件）

```java
private void showUserSettings() {
    SharedPreferences sharedPrefs = PreferenceManager
            .getDefaultSharedPreferences(this);

    StringBuilder builder = new StringBuilder();

    builder.append("\n Username: "
            + sharedPrefs.getString("prefUsername", "NULL"));

    builder.append("\n Send report:"
            + sharedPrefs.getBoolean("prefSendReport", false));

    builder.append("\n Sync Frequency: "
            + sharedPrefs.getString("prefSyncFrequency", "NULL"));

    TextView settingsTextView = (TextView) findViewById(R.id.textUserSettings);

    settingsTextView.setText(builder.toString());
}
```

- slide 要点：Every App has a default SharedPreference file, stored in `/data/data/<package_name>/shared_prefs/<package_name>_preferences.xml`；When you use PreferenceFragment to create preference file, all data will be automatically saved in this default file。
- 考点价值：
  - **`PreferenceManager.getDefaultSharedPreferences(this)`** = 拿"默认 preference 文件"（PreferenceFragment 存的就是它）；与 §1/§2 的 `getSharedPreferences("BMI", MODE_PRIVATE)`（自定义文件名）区分开——**一个默认、一个按名字**。
  - key 与 §6 的 `android:key` 一一对应：`prefUsername` / `prefSendReport` / `prefSyncFrequency`；默认值分别是 `"NULL"` / `false` / `"NULL"`。
  - `StringBuilder` + `builder.append(...)` + `builder.toString()` = 拼字符串（避免 `+` 反复创建对象）。

---

## 10. `2026_EE5415_Storage-075-097.png` — page 75 · Implement a repository class（Room + Repository）

```java
public class ColorRepository {

    private final ColorDao colorDao;
    private final RemoteColorDataSource remoteDataSource;
    private final ExecutorService executorService;

    public ColorRepository(Application application) {
        // Initialize local database and remote data source
        ColorDatabase db = ColorDatabase.getDatabase(application);
        colorDao = db.colorDao();
        remoteDataSource = new RemoteColorDataSource();
        executorService = Executors.newSingleThreadExecutor();
    }

    // Insert a color into the local database (asynchronously)
    public void insert(Color color) {
        executorService.execute(() -> colorDao.insert(color));
    }

    // Fetch all colors, trying local first, and falling back to remote
    public List<Color> getColors() {
        List<Color> colors = colorDao.getAllColors();

        if (colors == null || colors.isEmpty()) {
            // If local data is not available, fetch from remote
            colors = remoteDataSource.fetchColorsFromApi();

            // Save the fetched data to the local database
            for (Color color : colors) {
                insert(color);
            }
        }
        return colors;
    }
}
```

- 同页另一张图（文本层已抽出）是 DAO 接口：
  ```java
  @Dao
  public interface ColorDao {
      @Insert
      void insert(Color color);
      @Query("SELECT * FROM Color")
      List<Color> getAllColors();
  }
  ```
- 考点价值（**Repository 模式 + Room**，设计题常考）：
  - Repository 持有三样东西：`ColorDao`（本地 DB）、`RemoteColorDataSource`（远程 API）、`ExecutorService`（后台线程池）；三个字段都是 `private final`（构造时注入）。
  - `ColorDatabase.getDatabase(application)` → `db.colorDao()` 拿 DAO（**Room 的 Database 是单例**，`getDatabase` 内部 synchronized）。
  - **写操作必须异步**：`executorService.execute(() -> colorDao.insert(color))`（Room 默认不允许在主线程做 DB 操作，否则抛 `IllegalStateException`）。
  - 读策略 = **本地优先、远程兜底**：`getAllColors()` 空 → `fetchColorsFromApi()` → 再 `insert` 回本地（缓存）。
  - Room 三个注解：`@Dao`（接口）、`@Insert`（插入）、`@Query("SELECT * FROM Color")`（自定义 SQL）；配合 `@Entity`（表）、`@Database`（抽象类 + `getXxxDao()`）。

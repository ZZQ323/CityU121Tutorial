# L02 AppComponent — code 图转写（Intent 的五种用法）

> 来源：本目录 `intent1.png` ~ `intent5.png`（用户自行从课件截出的 code 图）。
> 转写方式：人工逐张看图转写，未使用 OCR。**全部为 Kotlin**（slide 上就是 Kotlin）。
> 归属：经 `manifest.md` 尺寸比对，五张图 = `2026_EE5415_L02_AppComponent_final` **page 67「Intents examples」** 上的五段代码
> （manifest #316–#320，尺寸 882x82 / 806x80 / 1130x106 / 854x98 / 856x70 完全一致）。
> 该页 slide 文字只有四组标签：**Intra-App communication / Broadcast / Inter-App communication / explicit / implicit**。
> 上一页（p66 Intents）定义：An intent is an Intent object with a message content used to pass message / execute actions between components；Intents can be explicit (specified target) or implicit (system default app)。

---

## 1. `intent1.png` — 同应用内跳转（Explicit，Intra-App）

```kotlin
val intent = Intent(this, DetailActivity::class.java)
startActivity(intent)
```

**Java 对照（考试写 Java 也可）：**
```java
Intent intent = new Intent(this, DetailActivity.class);
startActivity(intent);
```

- 分类：**Explicit Intent**（目标类名写死）→ **Intra-App communication**。
- 考点价值：最常见的一种；`Intent(Context, Class)` 构造器 = "从哪来 + 到哪去"；Kotlin 的 `DetailActivity::class.java` = Java 的 `DetailActivity.class`。
- 触发方式：`startActivity(intent)`。

---

## 2. `intent2.png` — 发广播（Broadcast）

```kotlin
val intent = Intent("com.example.MY_BROADCAST")
sendBroadcast(intent)
```

**Java 对照：**
```java
Intent intent = new Intent("com.example.MY_BROADCAST");
sendBroadcast(intent);
```

- 分类：**Broadcast**（自定义 action 字符串）。
- 考点价值：① 广播的 Intent 只带 **action 字符串**（`Intent(String action)` 构造器），不带目标类；② 发送用 `sendBroadcast(intent)`；③ 自定义 action 命名惯例 = `包名.大写动作名`（`com.example.MY_BROADCAST`）。
- 对应接收端（同一份课件 p798+）：`BroadcastReceiver` 里 `onReceive()` 收到后 `getAction()` 判断；注册分 **静态**（Manifest `<receiver>` + `<intent-filter>`）与 **动态**（`registerReceiver(receiver, filter)` + `unregisterReceiver`）。

---

## 3. `intent3.png` — 跨应用到指定 Activity（Explicit，Inter-App）

```kotlin
val intent = Intent()
intent.setClassName("com.other.app", "com.other.app.TargetActivity")
startActivity(intent)
```

**Java 对照：**
```java
Intent intent = new Intent();
intent.setClassName("com.other.app", "com.other.app.TargetActivity");
startActivity(intent);
```

- 分类：**Explicit Intent** → **Inter-App communication**（跨应用但目标写死）。
- 考点价值：`setClassName(String packageName, String className)` 两个参数 = **包名 + 完整类名**（全限定名，含包名）；这是"显式但跨应用"的写法，与 intent1 的区别是不用 `Class` 对象而用字符串。

---

## 4. `intent4.png` — 隐式跳转（Implicit，Inter-App）

```kotlin
val intent = Intent(Intent.ACTION_VIEW)
intent.data = Uri.parse("https://www.google.com")
startActivity(intent)
```

**Java 对照：**
```java
Intent intent = new Intent(Intent.ACTION_VIEW);
intent.setData(Uri.parse("https://www.google.com"));
startActivity(intent);
```

- 分类：**Implicit Intent** → **Inter-App communication**（系统挑默认 App，如浏览器）。
- 考点价值：① 隐式 Intent = **只给动作 + 数据，不给目标类**，由系统匹配 `<intent-filter>`；② `Intent.ACTION_VIEW` 是**系统常量**（值 `"android.intent.action.VIEW"`），常用常量还有 `ACTION_SEND`、`ACTION_DIAL`、`ACTION_MAIN`；③ `intent.data = Uri.parse(...)`（Kotlin 属性）= Java 的 `setData(Uri.parse(...))`；④ 结果由系统选择（可能弹选择框）。

---

## 5. `intent5.png` — 启动 Service（Explicit，Intra-App）

```kotlin
val intent = Intent(this, MyService::class.java)
startService(intent)
```

**Java 对照：**
```java
Intent intent = new Intent(this, MyService.class);
startService(intent);
```

- 分类：**Explicit Intent** → **Intra-App communication**，目标是 Service。
- 考点价值：**同样是 `Intent(this, Xxx::class.java)`，但触发方法不同** —— Activity 用 `startActivity(intent)`，Service 用 `startService(intent)`（还有 `bindService(intent, conn, flags)` 绑定），Broadcast 用 `sendBroadcast(intent)`。这一组"构造方式 + 触发方法"的对应关系是**填空/简答的高频点**。

---

## 附：五种写法速查（考法 = 写出来 / 判类型）

| # | 构造 | 触发 | 类型 | 通信范围 |
|---|---|---|---|---|
| 1 | `Intent(this, DetailActivity::class.java)` | `startActivity` | Explicit | Intra-App |
| 2 | `Intent("com.example.MY_BROADCAST")` | `sendBroadcast` | Broadcast（自定义 action） | — |
| 3 | `Intent()` + `setClassName(pkg, cls)` | `startActivity` | Explicit | Inter-App |
| 4 | `Intent(Intent.ACTION_VIEW)` + `data = Uri.parse(url)` | `startActivity` | Implicit | Inter-App |
| 5 | `Intent(this, MyService::class.java)` | `startService` | Explicit | Intra-App |

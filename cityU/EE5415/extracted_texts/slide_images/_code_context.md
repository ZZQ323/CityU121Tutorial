# code 图 → 所属 slide 文本上下文

> 由 `_build_context.py` 生成：每张 code 图的页码 → 该页 pdftotext 文本前若干非空行。

## 2026_EE5415_L02_AppComponent_final  (text=2026_EE5415_L02_AppComponent_final.txt, pages=70)

- `intent1.png`  (自定义文件名，无页码)
- `intent2.png`  (自定义文件名，无页码)
- `intent3.png`  (自定义文件名，无页码)
- `intent4.png`  (自定义文件名，无页码)
- `intent5.png`  (自定义文件名，无页码)

## 2026_EE5415_L03_UI_final  (text=2026_EE5415_L03_UI_final.txt, pages=79)

- `2026_EE5415_L03_UI_final-008-008.png` page=8
    | BMI Projects in Java vs Kotlin using lateinit
    | Java
    | Kotlin
- `2026_EE5415_L03_UI_final-047-042.png` page=47
    | Jecpack Compose: Botton Click
    | Layout and Logic in same file
- `2026_EE5415_L03_UI_final-048-043.png` page=48
    | XML: Botton Click
    | Layout and Logic in diff places
- `2026_EE5415_L03_UI_final-052-045.png` page=52
    | Define Your Own Rules for XML
    | • DTD and XSD are used to define your own rules for XML files.
    | ■ DTD : Document Type Definition => Old Approach
    | ■ XSD : XML Schema Definition
    | • Android uses XSD to define the rules for the XML files such as
    | AndroidManifest.xml and layout XML files
    | XSD
    | XML
- `2026_EE5415_L03_UI_final-052-046.png` page=52
    | Define Your Own Rules for XML
    | • DTD and XSD are used to define your own rules for XML files.
    | ■ DTD : Document Type Definition => Old Approach
    | ■ XSD : XML Schema Definition
    | • Android uses XSD to define the rules for the XML files such as
    | AndroidManifest.xml and layout XML files
    | XSD
    | XML

## 2026_EE5415_L04_AppArch_final  (text=2026_EE5415_L04_AppArch_final.txt, pages=49)

- `2026_EE5415_L04_AppArch_final-019-005.png` page=19
    | MVP code example: Model
    | Java
    | User entities can be stored
    | in a local database
    | or in remote cloud storage.
    | Kotlin
- `2026_EE5415_L04_AppArch_final-019-007.png` page=19
    | MVP code example: Model
    | Java
    | User entities can be stored
    | in a local database
    | or in remote cloud storage.
    | Kotlin
- `2026_EE5415_L04_AppArch_final-020-008.png` page=20
    | MVP code example: View Interface
    | Java
    | Kotlin
    | Implementation of View Interface resides in Activity/Fragment files
- `2026_EE5415_L04_AppArch_final-021-011.png` page=21
    | MVP code example: Presenter
    | Presenter holds reference of
    | View & Model
    | Java
    | Presenter contains the
    | Data/UI processing
    | logics
    | Java
- `2026_EE5415_L04_AppArch_final-023-013.png` page=23
    | MVP code example: View Implementation (Kotlin)
    | In Activity/Fragment
    | We…
    | 1. implement the View
    | interface
    | 2. pass User Actions to
    | presenter to process.
    | Listen for user clicks
- `2026_EE5415_L04_AppArch_final-033-020.png` page=33
    | MVVM `GetUserInfo` example: ViewModel
    | Java
    | MutableLiveData
    | as a private variable
    | in the
    | ViewModel
    | Expose an immutable
    | `LiveData`
- `2026_EE5415_L04_AppArch_final-035-022.png` page=35
    | MVVM code example: View
    | Observe the changes
    | Kotlin
- `2026_EE5415_L04_AppArch_final-040-027.png` page=40
    | MVI code example (Intent)
    | Java
    | Kotlin
    | • Here we have one Intent `LoadUser`
    | • We can have multiple Intents
    | • Each represents specific user action
- `2026_EE5415_L04_AppArch_final-041-028.png` page=41
    | MVI code example (Model)
    | In MVI we need carefully design
    | `State` as it serves as the
    | Single Source of Truth
    | in our App
    | `State` is the
    | ‘UI perspective’ of the Model
    | Java
- `2026_EE5415_L04_AppArch_final-041-029.png` page=41
    | MVI code example (Model)
    | In MVI we need carefully design
    | `State` as it serves as the
    | Single Source of Truth
    | in our App
    | `State` is the
    | ‘UI perspective’ of the Model
    | Java
- `2026_EE5415_L04_AppArch_final-043-031.png` page=43
    | MVI code example ( Model Kotlin)
    | LiveData here is for Observer
    | Pattern like in MVVM
    | New state issued after processing
    | the intent
    | Kotlin
- `2026_EE5415_L04_AppArch_final-045-034.png` page=45
    | MVI code example (View)
    | Observe the new state and update accordingly
    | Transform user actions into Intents
    | Kotlin

## 2026_EE5415_L09_Thread  (text=2026_EE5415_L09_Thread.txt, pages=63)

- `2026_EE5415_L09_Thread-016-056.png` page=16
    | app
    | thread
    | Basic Thread Use Case
    | • Instantiate a `Thread` object by
    | new command
    | • Invoke the Thread’s start() method
    | • Thread’s run() method get called
    | new
- `2026_EE5415_L09_Thread-020-063.png` page=20
    | Java
    | Non-threading
- `2026_EE5415_L09_Thread-020-064.png` page=20
    | Java
    | Non-threading
- `2026_EE5415_L09_Thread-021-065.png` page=21
    | Kotlin
    | Non-threading
- `2026_EE5415_L09_Thread-021-066.png` page=21
    | Kotlin
    | Non-threading
- `2026_EE5415_L09_Thread-022-067.png` page=22
    | No Threading Example
    | • The “Other Button” cannot work until the image is loaded
    | (sleep for 5s).
    | • It is because the loadIcon() is running in the same UI
    | thread
    | Java
    | Kotlin
- `2026_EE5415_L09_Thread-022-070.png` page=22
    | No Threading Example
    | • The “Other Button” cannot work until the image is loaded
    | (sleep for 5s).
    | • It is because the loadIcon() is running in the same UI
    | thread
    | Java
    | Kotlin
- `2026_EE5415_L09_Thread-023-072.png` page=23
    | Simple Threading
    | • The loadIcon() method runs as a new Thread.
    | • But the app crash when set the loaded image to the
    | ImageView
    | ■ Error Message: Only the original thread (UI thread)
    | that created a view hierarchy can touch its views.
    | Java
    | The bitmap cannot be
- `2026_EE5415_L09_Thread-024-079.png` page=24
    | Simple Threading Kotlin
    | • The loadIcon() method runs as a new Thread.
    | • But the app crash when set the loaded image to the
    | ImageView
    | ■ Error Message: Only the original thread (UI thread)
    | that created a view hierarchy can touch its views.
    | Kotlin
    | The bitmap cannot be
- `2026_EE5415_L09_Thread-028-087.png` page=28
    | Threading ViewPost
    | Java
- `2026_EE5415_L09_Thread-029-091.png` page=29
    | Threading ViewPost Kotlin
    | Kotlin
- `2026_EE5415_L09_Thread-035-094.png` page=35
    | Threading AsyncTask Example
    | AsyncTask
    | Progress
    | bar
- `2026_EE5415_L09_Thread-036-101.png` page=36
    | • Pros: Easy to start with
    | • Cons: Has limitations with
    | lifecycle management and thread
    | handling.
    | Deprecated since Android
    | 11
- `2026_EE5415_L09_Thread-039-102.png` page=39
    | Handler: Lifecyle management
    | Actual task execution here: Do our background task
    | (in this case, just sleep for example)
    | Update UI: handler.post() to put a task msg into the
    | UI thread’s MsgQueue (the main looper)
    | removeCallbacksAndMessage() to cancel all unfinished
    | tasks when Act get destroyed.
    | Handler provides explicit control to support lifecycle
- `2026_EE5415_L09_Thread-039-103.png` page=39
    | Handler: Lifecyle management
    | Actual task execution here: Do our background task
    | (in this case, just sleep for example)
    | Update UI: handler.post() to put a task msg into the
    | UI thread’s MsgQueue (the main looper)
    | removeCallbacksAndMessage() to cancel all unfinished
    | tasks when Act get destroyed.
    | Handler provides explicit control to support lifecycle
- `2026_EE5415_L09_Thread-041-104.png` page=41
    | Executor: Thread management
    | Executor here can be a global singleton
    | Executor can reuse thread
- `2026_EE5415_L09_Thread-047-126.png` page=47
- `2026_EE5415_L09_Thread-052-132.png` page=52
    | Kotlin Coroutines Load Image Example
    | Progress
    | bar
- `2026_EE5415_L09_Thread-053-133.png` page=53
- `2026_EE5415_L09_Thread-060-148.png` page=60
    | Networking Permission
    | AndroidManifest.xml
    | 50

## 2026_EE5415_Storage  (text=2026_EE5415_Storage.txt, pages=77)

- `2026_EE5415_Storage-015-016.png` page=15
    | Writing Shared Preferences
    | 1. Get a reference to the Preferences object
    | ■ For activity-level single file, call getPreferences(int mode)
    | ■ For several files, call getSharedPreferences(String name, int mode)
    | 2. Call the editor method
    | 3. Use the editor to add the data with a key by
    | ■
    | putString(), putInt(), etc.
- `2026_EE5415_Storage-016-018.png` page=16
    | Reading Shared Preferences
    | 1. Get a reference to the SharedPreferences object
    | ■ For a single file, call getPreferences(int mode)
    | ■ For several files, call getSharedPreferences(String name, int mode)
    | 2. Use the key provided earlier to get data
    | ■
    | getString(), getInt(), getBoolean, etc.
    | 3. Supply default values if the data is not found
- `2026_EE5415_Storage-027-044.png` page=27
    | 27
- `2026_EE5415_Storage-028-045.png` page=28
    | UserSettingsActivity.java
    | activity_user_settings.xml
- `2026_EE5415_Storage-028-046.png` page=28
    | UserSettingsActivity.java
    | activity_user_settings.xml
- `2026_EE5415_Storage-029-053.png` page=29
    | res/xml/settings.xml
    | 28
- `2026_EE5415_Storage-030-074.png` page=30
    | res/values/arrays.xml
- `2026_EE5415_Storage-031-077.png` page=31
    | StartActivityForResult()
- `2026_EE5415_Storage-032-078.png` page=32
    | showUserSettings()
    | Every App has a default SharedPreference file, stored in:
    | /data/data/<package_name>/shared_prefs/<package_name>_preferences.xml
    | 32
    | When you use PreferenceFragment to create preference file,
    | all data will be automatically saved in this default file.
- `2026_EE5415_Storage-075-097.png` page=75
    | Implement a repository class
    | @Dao
    | public interface ColorDao {
    | @Insert
    | void insert(Color color);
    | @Query("SELECT * FROM Color")
    | List<Color> getAllColors();
    | }

## 2026_EE5415_T02_BMI-final  (text=2026_EE5415_T02_BMI-final.txt, pages=56)

- `2026_EE5415_T02_BMI-final-033-066.png` page=33
    | activity_main.xml
    | (Constraint Layout)
- `2026_EE5415_T02_BMI-final-034-093.png` page=34
    | activity_main.xml (Constraint Layout)
- `2026_EE5415_T02_BMI-final-035-101.png` page=35
    | Edit the Java source file: MainActivity.java
    | Declare two EditText view and one Button
    | objects
    | Point to the two
    | EditText views, Button
    | and ImageView objects
    | by findViewById()
    | Method
- `2026_EE5415_T02_BMI-final-036-132.png` page=36
    | Edit the Kotlin source file: MainActivity.kt (lateinit)
    | Declare two EditText objects using
    | lateinit without initialization
    | Point to the two
    | EditText objects, and a
    | local Button object by
    | findViewById() Method
    | Button
- `2026_EE5415_T02_BMI-final-037-165.png` page=37
    | Edit the Kotlin source file: MainActivity.kt (lazy)
    | Declare two EditText objects
    | using lazy initialization with
    | findViewByID()
    | Button
    | OnClickListener:
    | Get the input values
    | from the two
- `2026_EE5415_T02_BMI-final-038-190.png` page=38
    | Create an Empty Activity
- `2026_EE5415_T02_BMI-final-039-191.png` page=39
    | activity_report.xml (Linear Layout)
- `2026_EE5415_T02_BMI-final-040-205.png` page=40
    | Create ActivityReport.java Class file
- `2026_EE5415_T02_BMI-final-041-208.png` page=41
    | Create ActivityReport.kt Class file
- `2026_EE5415_T02_BMI-final-042-215.png` page=42
    | Edit AndroidManifest.xml
    | Change the App’s icon to use
    | icon_128.png
    | This program contains two activities of
    | MainActivity.java and ReportActivity.java.
    | Use Intent-filter tag to specify which Activity to
    | start when the launching the app
    | 42
- `2026_EE5415_T02_BMI-final-045-246.png` page=45
    | Data Validation (Java)
    | • You now have a simple BMI calculator that can measure your body
    | weight. However a user may be able to submit empty values for
    | calculation and it will cause an exception (force close) in your program.
- `2026_EE5415_T02_BMI-final-046-251.png` page=46
    | Data Validation (Kotlin)
    | • You now have a simple BMI calculator that can measure your body
    | weight. However, a user may be able to submit empty values for
    | calculation and it will cause an exception (force close) in your program.
    | 45
- `2026_EE5415_T02_BMI-final-048-257.png` page=48
    | (Java)
- `2026_EE5415_T02_BMI-final-048-258.png` page=48
    | (Java)
- `2026_EE5415_T02_BMI-final-049-259.png` page=49
    | (Kotlin)
- `2026_EE5415_T02_BMI-final-049-260.png` page=49
    | (Kotlin)

## 2026_EE5415_T04_Menu_final  (text=2026_EE5415_T04_Menu_final.txt, pages=49)

- `2026_EE5415_T04_Menu_final-039-065.png` page=39
    | Inflating the option menu resource
    | • Inflating a menu resource (res/menu/menu_options.xml) by adding
    | onCreateOptionsMenu(Menu menu) in the main Activity.
    | • Menu items in menu_options.xml will appear when the user touches the MENU
    | button
    | Java
    | Kotlin
- `2026_EE5415_T04_Menu_final-039-066.png` page=39
    | Inflating the option menu resource
    | • Inflating a menu resource (res/menu/menu_options.xml) by adding
    | onCreateOptionsMenu(Menu menu) in the main Activity.
    | • Menu items in menu_options.xml will appear when the user touches the MENU
    | button
    | Java
    | Kotlin
- `2026_EE5415_T04_Menu_final-040-067.png` page=40
    | Response to user action
    | • Response to menu click events by overriding onOptionsItemSelected()
    | in the main Activity.
    | Java
    | Kotlin
- `2026_EE5415_T04_Menu_final-040-068.png` page=40
    | Response to user action
    | • Response to menu click events by overriding onOptionsItemSelected()
    | in the main Activity.
    | Java
    | Kotlin
- `2026_EE5415_T04_Menu_final-041-069.png` page=41
    | res/menu/menu_context.xml
    | • This context menu is registered for the
    | EditText
    | • Long press of the EditText, the context
    | menu will appear
- `2026_EE5415_T04_Menu_final-042-075.png` page=42
    | Register View for a context menu
    | • By calling registerForContextMenu() and passing it a View (an
    | EditText in this example) you assign it a context menu.
    | • When this View (EditText) receives a long-press, it displays a context
    | menu.
    | Java
    | Kotlin
- `2026_EE5415_T04_Menu_final-042-078.png` page=42
    | Register View for a context menu
    | • By calling registerForContextMenu() and passing it a View (an
    | EditText in this example) you assign it a context menu.
    | • When this View (EditText) receives a long-press, it displays a context
    | menu.
    | Java
    | Kotlin
- `2026_EE5415_T04_Menu_final-043-081.png` page=43
    | Inflate and define the behavior of the context
    | menu
    | Java
- `2026_EE5415_T04_Menu_final-044-082.png` page=44
    | Inflate and define the behavior of the context
    | menu
    | Kotlin

## 2026_EE5415_T09_HKDConvertor  (text=2026_EE5415_T09_HKDConvertor.txt, pages=40)

- `2026_EE5415_T09_HKDConvertor-017-023.png` page=17
    | Java NetworkSockets (2)
    | Host: www.floatrates.com
    | GET /ldaily/hdk.json HTTP/1.1
    | Connection: close
    | 60
- `2026_EE5415_T09_HKDConvertor-018-024.png` page=18
    | Java NetworkSockets (3)
    | 18
- `2026_EE5415_T09_HKDConvertor-019-025.png` page=19
    | Java NetworkSockets (4)
    | 19
- `2026_EE5415_T09_HKDConvertor-023-031.png` page=23
    | Java HttpURLConn Load JSON (2)
- `2026_EE5415_T09_HKDConvertor-024-032.png` page=24
    | Java HttpURLConn Load JSON (3)
- `2026_EE5415_T09_HKDConvertor-025-033.png` page=25
    | Java
    | HttpURLConn
    | Load JSON (4)
- `2026_EE5415_T09_HKDConvertor-026-034.png` page=26
    | Java HttpURLConn
    | Load JSON (5)
- `2026_EE5415_T09_HKDConvertor-027-035.png` page=27
    | Kotlin HttpURLConn Load JSON (1)
- `2026_EE5415_T09_HKDConvertor-028-036.png` page=28
    | Kotlin HttpURLConn Load JSON (2)
- `2026_EE5415_T09_HKDConvertor-029-037.png` page=29
    | Kotlin HttpURLConn Load JSON (3)
- `2026_EE5415_T09_HKDConvertor-030-038.png` page=30
    | Kotlin HttpURLConn Load JSON (4)
- `2026_EE5415_T09_HKDConvertor-032-041.png` page=32
- `2026_EE5415_T09_HKDConvertor-034-044.png` page=34
- `2026_EE5415_T09_HKDConvertor-039-046.png` page=39
    | Java
    | HttpURLConn
    | Parse JSON

## EE5415_RecycleView  (text=EE5415_RecycleView.txt, pages=108)

- `EE5415_RecycleView-017-000.png` page=17
    | Data binding layout variables
    | <layout>
    | <data>
    | <variable name="viewModel" type=”UserViewModel"/>
    | </data>
    | <androidx.constraintlayout.widget.ConstraintLayout>
    | <TextView
    | android:id="@+id/textView"
- `EE5415_RecycleView-017-001.png` page=17
    | Data binding layout variables
    | <layout>
    | <data>
    | <variable name="viewModel" type=”UserViewModel"/>
    | </data>
    | <androidx.constraintlayout.widget.ConstraintLayout>
    | <TextView
    | android:id="@+id/textView"
- `EE5415_RecycleView-055-029.png` page=55
    | Headers Example
    | ● 2 item view types:
    | Entrees
    | Burger
    | $5.00
    | Salad
    | $3.00
    | Sandwich
- `EE5415_RecycleView-055-030.png` page=55
    | Headers Example
    | ● 2 item view types:
    | Entrees
    | Burger
    | $5.00
    | Salad
    | $3.00
    | Sandwich
- `EE5415_RecycleView-072-043.png` page=72
    | GraphicsImageViewProgram
    | 72
- `EE5415_RecycleView-076-053.png` page=76
    | GraphicsShapeDrawXML (3)
    | res/drawable/cyan_shape.xml
    | res/drawable/magenta_shape.xml
    | 76
- `EE5415_RecycleView-076-054.png` page=76
    | GraphicsShapeDrawXML (3)
    | res/drawable/cyan_shape.xml
    | res/drawable/magenta_shape.xml
    | 76
- `EE5415_RecycleView-077-055.png` page=77
    | GraphicsShapeDrawProgram (1)
    | res/layout/activity_main.xml
    | 17
- `EE5415_RecycleView-077-056.png` page=77
    | GraphicsShapeDrawProgram (1)
    | res/layout/activity_main.xml
    | 17
- `EE5415_RecycleView-078-057.png` page=78
    | GraphicsShapeDrawProgram (2)
    | 78
- `EE5415_RecycleView-079-058.png` page=79
    | GraphicsShapeDrawProgram (3)
    | 79
- `EE5415_RecycleView-085-060.png` page=85
    | 85
- `EE5415_RecycleView-091-063.png` page=91
    | GraphicsTransitionDrawable
    | res/drawable/shape_transition.xml
    | 91
- `EE5415_RecycleView-091-064.png` page=91
    | GraphicsTransitionDrawable
    | res/drawable/shape_transition.xml
    | 91
- `EE5415_RecycleView-094-085.png` page=94
    | res/layout/activity_main.xml
    | 94
- `EE5415_RecycleView-095-086.png` page=95
    | MainActivity
    | 36
- `EE5415_RecycleView-096-087.png` page=96
    | res/drawable/view_animation.xml
    | 96
- `EE5415_RecycleView-096-088.png` page=96
    | res/drawable/view_animation.xml
    | 96
- `EE5415_RecycleView-099-090.png` page=99
    | GraphicsTweenAnimation (1)
    | 99
- `EE5415_RecycleView-100-091.png` page=100
    | GraphicsTweenAnimation (2)
    | 10
    | 0
- `EE5415_RecycleView-101-092.png` page=101
    | res/anim/view_animation.xml
    | 42
- `EE5415_RecycleView-104-095.png` page=104
    | GraphicsViewPropertyAnimator
    | 10
    | 4
- `EE5415_RecycleView-105-096.png` page=105
    | MainActivity
    | 10
    | 5
- `EE5415_RecycleView-106-097.png` page=106
    | 10
    | 6

## 【no need】2026_EE5415_L01_Intro_final  (text=2026_EE5415_L01_Intro_final.txt, pages=77)

- `2026_EE5415_L01_Intro_final-015-008.png` page=15
    | Jecpack Compose: Botton Click
    | Layout and Logic in same file
- `2026_EE5415_L01_Intro_final-016-009.png` page=16
    | XML: Botton Click
    | Layout and Logic in diff places
- `2026_EE5415_L01_Intro_final-016-010.png` page=16
    | XML: Botton Click
    | Layout and Logic in diff places

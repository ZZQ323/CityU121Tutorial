import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

p05 = r"D:\Projects\one2oneTutorial\cityU\EE5415\期末考试\05_考点问答全集.md"
p01 = r"D:\Projects\one2oneTutorial\cityU\EE5415\期末考试\01_复习方案与打印清单.md"
t = open(p05, encoding='utf-8').read()
t01 = open(p01, encoding='utf-8').read()

checks = [
    ("P1  software stack/DEX/ART",   r"Android software stack"),
    ("P1b build chain DEX/ART/APK",  r"Build chain: DEX / ART / APK"),
    ("P2  four app components",      r"four app components"),
    ("P3  Activity lifecycle",       r"Activity lifecycle states"),
    ("P4  Service",                  r"## 19\. Service"),
    ("P5  BroadcastReceiver",        r"## 20\. BroadcastReceiver"),
    ("P6  ContentProvider",          r"## 21\. ContentProvider"),
    ("P7  Intent explicit/implicit", r"explicit vs implicit"),
    ("P8  Mock Q1 inter-app comm",   r"communication between Android applications"),
    ("P9  Fragment static/dynamic",  r"static vs dynamic"),
    ("P10 Fragment lifecycle",       r"Fragment lifecycle \(10"),
    ("P11 Bundle vs ViewModel",      r"Bundle vs ViewModel"),
    ("P12 God Activity / SoC",      r"God Activity"),
    ("P13 MVP",                      r"## 3\. MVP"),
    ("P14 MVVM",                     r"## 4\. MVVM"),
    ("P15 MVI",                      r"## 5\. MVI"),
    ("P16 arch comparison",           r"Architecture comparison"),
    ("P17 Foldable design",          r"Foldable"),
    ("P18 SharedPreferences details", r"## 31\. SharedPreferences"),
    ("P19 internal/external storage", r"Internal vs external"),
    ("P20 SQLite & Room",            r"SQLite & Room"),
    ("P21 Repository pattern",       r"## 34\. Repository pattern"),
    ("P22 Mock Q2 persistence",      r"storing persistent data"),
    ("P23 UI thread rules",          r"two iron rules"),
    ("P24 Coroutines",               r"## 29\. Coroutines"),
    ("P25 networking/HTTP",          r"## 30\. Networking"),
    ("P26 RecyclerView recycling",   r"RecyclerView recycling"),
    ("P27 DiffUtil/ListAdapter",     r"## 39\. DiffUtil"),
    ("P28 VB vs DB binding",         r"ViewBinding vs DataBinding"),
    ("P29 layouts selection",       r"## 36\. Layouts"),
    ("P30 dp/sp/px",                 r"## 37\. dp / sp / px"),
    ("EX1 Kotlin syntax",            r"## 8\. Kotlin syntax essentials"),
    ("EX2 BMI scenario pseudocode",  r"## 9\. BMI scenario pseudocode"),
]
ok = 0
for name, pat in checks:
    hit = re.search(pat, t) is not None
    ok += hit
    print("%-32s %s" % (name, "OK" if hit else "** MISSING **"))
print("\nCOVERAGE: %d/%d" % (ok, len(checks)))

kt = t.count("```kotlin")
print("kotlin code blocks in 05: %d (need >= 5)" % kt)

head = t[:2500]
print("TOC in file head:", "OK" if ("Table of Contents" in head) else "MISSING")

for pat in [r"## 3\. MVP", r"## 4\. MVVM", r"## 5\. MVI"]:
    m = re.search(pat, t)
    print("section title: %s -> %r" % (pat, t[m.start():m.start()+20] if m else "MISSING"))

print("01 print-plan line:", "OK" if ("三件套" in t01 and "PPT 不打印" in t01) else "MISSING")

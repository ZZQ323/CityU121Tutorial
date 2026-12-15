# -*- coding: utf-8 -*-
"""One-shot patch for build_sheet_v3.py: landscape/TNR 7pt/0-gap layout + coverage blocks.
Every anchor must match exactly once; otherwise nothing is written."""
import io, sys

P = r"D:\Projects\one2oneTutorial\.qwen\tmp\build_sheet_v3.py"
src = io.open(P, encoding="utf-8").read()
R = []


def rep(old, new):
    R.append((old, new))


# ------------------------------------------------------------------ layout
rep(r'''Layout: A4 portrait, 1 sheet double-sided (2 pages), 5 columns,
7.5pt (六号) 微软雅黑/Arial, fixed line spacing 8pt, condensed 0.5pt,
margins 0.1 cm, column spacing 0.5 char.''',
    r'''Layout: A4 landscape, 1 sheet double-sided (hard cap 4 pages), 5 columns,
7pt Times New Roman (CJK 微软雅黑), fixed line spacing 8pt, condensed 0.5pt,
margins 0.1 cm, column spacing 0.''')
rep(r'SZ = 15          # half-points -> 7.5pt', r'SZ = 14          # half-points -> 7pt')
rep(r'''            rpr.append('<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1"/>')''',
    r'''            rpr.append('<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1" w:cs="Times New Roman"/>')''')
rep(r'''            rpr.append('<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1"/>')''',
    r'''            rpr.append('<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1" w:cs="Times New Roman"/>')''')
rep(r'add("title", "CS5285 期末考场速查 · A4 一页正反 · 六号字 5 栏")',
    r'add("title", "CS5285 期末考场速查 · A4 横向一页正反 · 7pt 5 栏")')
rep(r'''add("plain", "2 小时 100 分：Q1 25′ / Q2 30′ / Q3 25′ / Q4 20′ / Q5 10′，''',
    r'''add("plain", "闭卷 2 小时 100 分：Q1 25 / Q2 26 / Q3 20 / Q4 21 / Q5 8（annoucement.md），''')
rep(r'''<w:pgSz w:w="11906" w:h="16838"/>''',
    r'''<w:pgSz w:w="16838" w:h="11906" w:orient="landscape"/>''')
rep(r'''<w:cols w:num="5" w:space="75" w:equalWidth="1"/>''',
    r'''<w:cols w:num="5" w:space="0" w:equalWidth="1"/>''')
rep(r'''<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1" w:cs="Arial"/>''',
    r'''<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1" w:cs="Times New Roman"/>''')
rep(r'''<w:sz w:val="15"/><w:szCs w:val="15"/><w:spacing w:val="-10"/>''',
    r'''<w:sz w:val="14"/><w:szCs w:val="14"/><w:spacing w:val="-10"/>''')

# ------------------------------------------------------------------ Q1
A = r'''add("b", "ECB 两问题：相同明文块→相同密文块（模式可见）+ **块拼接不被察觉**；CTR 优于 CBC：并行、随机访问、无填充、密钥流可预计算")'''
rep(A, A + "\n" + r'''add("b", "只有单向函数 f(k,m)、没有 D（2020Q1e 低资源支付卡）→ **Mode 1 = CTR**：C_i = P_i ⊕ f(K, IV+i)，解密同一式，全程只正向调 f；Mode 2 = CBC 解密 P_i = D(K,C_i) ⊕ C_{i-1} 要 D → 卡上没有；Mode 3 解密也只用 E，但 C_{i-1} 进钥匙位、错传更差 → 仍选 Mode 1")''')

A = r'''add("b", "e=3 且 n ≡ 2 (mod 3) → {p,q} mod 3 = {1,2} → 3 | φ(n) → gcd(e,φ)=3 → **不存在 d**（这条是 0714 讲义点）")'''
rep(A, A + "\n" + r'''add("h", "K. 结构速记：Feistel / DES / AES / 古典密码（0102Q / 0708Q / 0809Q / 1112Q）")
add("b", "Feistel：L_i = R_{i−1}，R_i = L_{i−1} ⊕ f(R_{i−1}, K_i)；解密 = 同一结构反序代子密钥 → 加解密共用电路")
add("b", "DES：块 **64** bit、有效密钥 **56** bit（64 含 8 校验）、**16** 轮、**8** 个 S-box（6→4 bit）；3DES 密钥 168 bit（2-key 112）；AES(Rijndael)：块 **128** bit、密钥 128/192/256、轮数 **10/12/14**，四操作 **SubBytes→ShiftRows→MixColumns→AddRoundKey**（末轮无 MixColumns）")
add("b", "古典：Shift/Caesar「YMJ…」→ 先试 **−5**（Y→T、M→H、J→E = THE）；Vigenère C_i = (P_i + K_i) mod 26，解密相减；频率分析最常见 E .127 / T .091 / A .082 / O .075（L2 表）")''')

# ------------------------------------------------------------------ Q2
A = r'''add("b", "签名只依赖 M mod n → **M ± kn 同签名**；固定点 M ≡ 0/±1 (mod p 且 mod q) → 3×3 = **9 个（含 0）**")'''
rep(A, A + "\n" + r'''add("b", "n=15 列全部 (e,d)（2020Q2）：φ(15)=8 → 与 8 互质的 e ∈ {3,5,7}（+ 平凡的 1）；3²=9≡1、5²=25≡1、7²=49≡1 (mod 8) → 全部自逆 → **(3,3),(5,5),(7,7)** 外加 (1,1)")''')

A = r'''add("b", "64 位哈希签名不够用：单文档命中 2^−64；找碰撞 2^32 → **not adequate**")'''
rep(A, A + "\n" + r'''add("b", "weak = **second preimage**：给定 x 找 x′≠x 使 H(x′)=H(x) → 2^n；strong = **collision**：任意找一对 → 2^(n/2)（0708Q）")''')

# ------------------------------------------------------------------ Q3
A = r'''add("b", "第 3 法为什么合法：挑战被加密 → **只有持钥者能解密并回出 N**")'''
rep(A, A + "\n" + r'''add("h", "A2. 响应函数三例 + Novell 两防（0304Q3b,c）")
add("qa", "「say whether the authentication protocol is secure」: (i) 抗已知明文的 Feistel，回应 E_k(n) ｜ (ii) WEP 的 XOR，回应 k⊕n ｜ (iii) h(n‖k)")
add("b", "(i) **Secure** — 抗已知明文：观测 (n, E_k(n)) 不泄露 k，算不出未来挑战的回应 ｜ (ii) **Insecure** — XOR 线性：**k = response ⊕ n**，一次观测直接得钥匙 ｜ (iii) **Secure** — hash 单向：拿 n 与 h(n‖k) 既求不出 k、也算不出 h(n′‖k)")
add("b", "Novell X = h(h(pw)‖N)：**防窃听 ✓、防口令库泄露 ✗** — 库里存的 h(pw) 本身就是凭证，偷库者对任何 N 都能算 h(h(pw)‖N) 冒充；无盐 h(pw) 还可离线字典")''')

A = r'''add("b", "防反射（讲义原话）：**include an identifier which states who is being identified by whom** → MAC(K,R‖\"Alice\") ≠ MAC(K,R‖\"Bob\")")'''
rep(A, A + "\n" + r'''add("code", "反射攻击(对称+双向同型): S1-1. Bob→Trudy: R        (Trudy 算不出 MAC(K,R))\nS2-2. Trudy→Bob: R                (同一 R 当自己的挑战发给 Bob)\nS1-3. Bob→Trudy: MAC(K, R)        (Bob 自证时替她算了)\nS1-4. Trudy→Bob: MAC(K, R)        (当 \"Alice\" 的回应交上 → 通过；全程不知 K)\n修: MAC(K, R‖\"Alice\") ≠ MAC(K, R‖\"Bob\") → 反射回来的值对不上")
add("h", "D2. L6 设计矩阵：ENC / MAC / SIG × timestamp / nonce × 单向 / 互（Revision 原话「should be able to design similar protocols」）")
add("code", "单向(让 B 验 A, 挑战 R_B 由 B 出)  ENC: B→A: R_B | A→B: E(K, R_B‖\"B\")    MAC: A→B: MAC(K, R_B‖\"A\")\n                                   SIG: A→B: [R_B]_A\n时间戳版(免 nonce, 需同步时钟): A→B: E(K, T_A‖\"B\") / MAC(K, T_A‖\"B\") / [T_A]_A\n互认证模板: 1. A→B: R_A   2. B→A: R_B, f(K, R_A‖\"B\")   3. A→B: f(K, R_B‖\"A\")    f ∈ {E, MAC}; SIG 版各签对方 nonce\n串里写谁不重要, 两个方向必须不同；nonce 由验证方生成、声明者不能自创；timestamp 三件套 = 同步时钟 + 接受窗口 + 窗口内已收日志")''')

A = r'''add("b", "PFS 理由句(照抄): **later compromise of a long-term key reveals no past session key** — K 只由用完即弃的临时指数 a,b 导出；长期密钥只用来认证 DH 值，**绝不保护或传输会话密钥**")'''
rep(A, A + "\n" + r'''add("code", "1011Q6(a) 三消息公钥加密版 PFS: 1. A→B: {g^a}_B\n2. B→A: {g^b}_A, MAC(K, \"B\"‖msgs)    ← 能解 msg1 才知 K ⇒ 证明 B 持有 K\n3. A→B: MAC(K, \"A\"‖msgs)                ← 证明 A 解开了 msg2\nK = g^ab；日后两把解密私钥泄露只吐出 g^a,g^b，吐不出 g^ab ⇒ PFS（推导自 IKE pk 模式）")''')

A = r'''add("b", "子公司用别的 CA → **cross-certification**（互签，不用重发证书）；根自签证书 = 信任锚 → 装机必须带外验证")'''
rep(A, A + "\n" + r'''add("b", "0102Q3 PKI 运营：(a) CA 发证绑 ID↔公钥，服务器验签 + 有效期 + 撤销后**挑战持私钥证明**；RA 审身份、目录发布 ｜ (b) 根证书装机/更新走**带外验指纹**的受控通道（假根 = 恶意 CA 攻击全网生效） ｜ (d) critical extension：看不懂必须拒收 → 两家策略冲突互拒，先统一 policy OID")''')

A = r'''add("b", "R_A/R_B 可删：**g^a、g^b 每次随机 → 它们本身就是 nonce**")'''
rep(A, A + "\n" + r'''add("code", "IKE Phase 1 六变体(L9):        身份保护/匿名   可否认         协商 g,p   消息数\nsig main          ✓(ID 加密)      ✗(proof=签名)   ✓          6\nsig aggressive    ✗(ID 明文 msg1)  ✗               ✗          3\npk main           ✓               ✓(proof=MAC型)  ✓          6\npk aggressive     ✓               ✓               ✗          3\nsym main/aggr     ✗ / ✗           ✓ / ✓           ✓ / ✗      6 / 3\n匿名 = sig main, pk main, pk aggr ｜ 可否认 = 全部 pk 变体 ｜ 代价: 购物可抵赖(除非另签名) L9 p27-28")''')

rep(r'''KDC 标准五消息（2020Q3 设计题骨架）：''',
    r'''KDC 标准五消息（ISO 11770 mech 9 / ex07；2020Q3(d) 的非对称版见下方 J）：''')

A = r'''add("b", "密钥层级 master(保护)→KEK→session(数据)；**强度 = 分发它的那把**（56b DES 包 256b AES ⇒ 只有 **2^55**）；用得越勤换得越勤")'''
rep(A, A + "\n" + r'''add("h", "J. 2020Q3(d) 从零设计：TTP + 只许非对称 + 时间戳（10 分，按题面条件推导）")
add("qa", "「establish a new shared secret key K between Alice and Bob with the help of a third party … only asymmetric mechanisms and timestamps; mutual authentication A↔B; TTP↔Alice mutual, TTP→Bob unilateral; Alice must have key control; no explicit key authentication」")
add("code", "记号: {m}_X = 用 X 公钥加密(只有 X 能开) ｜ [m]_X = 用 X 私钥签名 ｜ T_X = X 的同步时间戳\n假设: 各方已知 PK_T; A、B 持 T 签发的 Cert_A/Cert_B; 时钟同步, 时间戳查窗口 + 记日志")
add("code", "1. A→T: \"A,B\", T_A, [A‖B‖T_A]_A      → T 验签+时间戳 ⇒ 认证 A\n2. T→A: [T_A‖T_T]_T, Cert_B              → A 用 PK_T 验签, 签的是 A 的新鲜 T_A ⇒ 认证 T（T↔A 互认证）\n3. T→B: [B‖T_T]_T, Cert_A                → B 用 PK_T 验签 ⇒ 认证 T（T→B 单向；T 不认证 B）")
add("code", "4. A→B: [A‖B‖T_A2‖{K}_B]_A              → B 验 Cert_A 后验签 ⇒ 认证 A；{K}_B 只有 B 能开；K 由 A 选 ⇒ key control = A\n5. B→A: [B‖A‖T_B‖T_A2]_B                → A 验签 ⇒ 认证 B（A↔B 互认证）；B 不证明持有 K ⇒ 无 explicit key auth")
add("b", "要点：A 选 K 再用 **B 公钥**封装 = **key transport**（control = A）；freshness 全靠时间戳；不用 nonce、不用对称密钥；T 只做签发与认证，不接触 K")''')

# ------------------------------------------------------------------ Q4
A = r'''add("b", "多网关：**内层永远是 1.1.1.23→8.8.8.72**；每过一台网关剥一层加一层")'''
rep(A, A + "\n" + r'''add("code", "嵌套隧道(1011Q): [IP_GW1][ESP][ [IP_GW2][ESP][ [IP_A→B][data] ] ] ]   ← 内层原包不动，每过一台网关包一层外层 IP + ESP")''')

A = r'''add("b", "salt 字典：公开 salt → 总表 = 密码空间 × 2^|s|；保密 salt → 表一样大，但**每次试一个候选要试全部 salt**（×2^|s|）")'''
rep(A, A + "\n" + r'''add("b", "为什么要 salt（0708Q / L8 / 2020Q5）：① 预计算表按用户作废（每个 salt 一张表）② 相同口令不同用户存值不同 → 看不出谁共用口令")''')

A = r'''add("b", "防钓鱼：**一次性凭据**（OTP / 挑战应答）+ 第二因素 HAVE；钓到的 OTP 重放时已过期；静态口令钓一次用一辈子")'''
rep(A, A + "\n" + r'''add("b", "L8 讨论点（Revision 点名，推导）：**partial password entry** = 每次只输入口令的随机子集（服务器预存各位置组合的哈希）→ 肩窥/键盘记录一次拿不到完整口令；**dual password** = 两组独立口令分开输入校验 → 单次钓鱼只骗到一组")''')

A = r'''add("b", "WEP = **RC4 + 静态 40 位手写密钥 + CRC-32**（线性可伪造）+ 24 位 IV 明文；2001 被破：IV 重复 → 同一密钥流，1st 明文字节恒为 0xAA")'''
rep(A, A + "\n" + r'''add("b", "WEP 共享密钥认证（0304Q）为何不安全：BS 发明文挑战 n，站回 **n ⊕ k** → 窃听一次即 **k = response ⊕ n**，之后可冒充")
add("b", "GSM 匿名（L9 p49）：IMSI 只在首次识别用 → 之后 TMSI，TMSI 频繁更换且加密发送 → **not a strong form of anonymity, but sufficient for most uses**；对 eavesdropper 基本成立，对 service provider 不成立（它持 Kc；L9 p48 提问，推导）")''')

# ------------------------------------------------------------------ apply
bad = [(i, old[:60]) for i, (old, new) in enumerate(R) if src.count(old) != 1]
if bad:
    print("PATCH_ABORT anchors not unique:", bad)
    sys.exit(2)
for old, new in R:
    src = src.replace(old, new, 1)
io.open(P, "w", encoding="utf-8", newline="\n").write(src)
print("PATCH_OK replacements=%d" % len(R))

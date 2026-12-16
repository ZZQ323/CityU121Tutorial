# -*- coding: utf-8 -*-
"""Build CS5285 final cheat sheet as a DOCX (raw OOXML, no deps).

Layout: A4 landscape, 1 sheet double-sided (hard cap 4 pages), 5 columns,
7pt Times New Roman (CJK 微软雅黑), fixed line spacing 8pt, condensed 0.5pt,
margins 0.1 cm, column spacing 0.

Content rule (2026-12-15): no standalone 句式/术语/数值 blocks.
Every formula, English template and terminology line lives INSIDE the
question section it belongs to.
"""
import zipfile, html, os, sys

OUT = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet\CS5285_期末考场速查_v3.3.docx"

SZ = 11          # half-points -> 5.5pt (matches the user's v3.2)
LINE = 160       # twentieths of a point -> 8pt exact
NAVY = "1A3D5C"
LBLUE = "D7E3EE"
YELLOW = "FFF6D8"
YBRD = "C9A93A"
GREY = "F2F4F6"
RED = "C00000"
BROWN = "8A4B00"
GREEN = "1E6B33"


def esc(t):
    return html.escape(t, quote=False)


def runs(text, base_sz=SZ, base_color=None, mono=False, bold_all=False,
         italic_all=False):
    """mini markup: **bold**, //italic//, ^^red^^"""
    out = []
    i = 0
    bold, color, ital = bold_all, base_color, italic_all
    buf = []

    def flush():
        if not buf:
            return
        rpr = ["<w:rPr>"]
        if mono:
            rpr.append('<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1" w:cs="Times New Roman"/>')
        else:
            rpr.append('<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1" w:cs="Times New Roman"/>')
        if bold:
            rpr.append("<w:b/>")
        if ital:
            rpr.append("<w:i/>")
        if color:
            rpr.append('<w:color w:val="%s"/>' % color)
        rpr.append('<w:sz w:val="%d"/><w:szCs w:val="%d"/>' % (base_sz, base_sz))
        rpr.append('<w:spacing w:val="%d"/>' % (-5 if ital else -10))
        rpr.append("</w:rPr>")
        out.append('<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % ("".join(rpr), esc("".join(buf))))
        del buf[:]

    while i < len(text):
        if text.startswith("**", i):
            flush(); bold = not bold; i += 2
        elif text.startswith("//", i):
            flush(); ital = not ital; i += 2
        elif text.startswith("^^", i):
            flush(); color = RED if not color else None; i += 2
        else:
            buf.append(text[i]); i += 1
    flush()
    return "".join(out)


def p(runs_xml, shd=None, line=LINE, left=0, hanging=0, before=0, after=0,
      bdr=None, keep_next=False, keep_lines=False):
    pr = ["<w:pPr>"]
    if keep_next:
        pr.append("<w:keepNext/>")
    if keep_lines:
        pr.append("<w:keepLines/>")
    pr.append('<w:spacing w:before="%d" w:after="%d" w:line="%d" w:lineRule="exact"/>' % (before, after, line))
    if left or hanging:
        pr.append('<w:ind w:left="%d" w:hanging="%d"/>' % (left, hanging))
    if bdr:
        pr.append(bdr)
    if shd:
        pr.append('<w:shd w:val="clear" w:color="auto" w:fill="%s"/>' % shd)
    pr.append('<w:jc w:val="left"/>')
    pr.append("</w:pPr>")
    return "<w:p>%s%s</w:p>" % ("".join(pr), runs_xml)


def bdr(color=YBRD, sz=4, left_sz=None, sides=("top", "left", "bottom", "right")):
    out = ["<w:pBdr>"]
    for s in sides:
        w = left_sz if (s == "left" and left_sz) else sz
        out.append('<w:%s w:val="single" w:sz="%d" w:space="1" w:color="%s"/>' % (s, w, color))
    out.append("</w:pBdr>")
    return "".join(out)


BLOCKS = []


def add(kind, text):
    BLOCKS.append((kind, text))


# ============================== 内容 ==============================
# 每块 = 一个「真题问法」：题干信号 -> 答题骨架 -> 可抄英文/公式 -> 易错点
add("title", "CS5285 期末考场速查 · A4 横向一页正反 · 5.5pt 5 栏")
add("plain", "**蓝条**=考题分区 ｜ **黄框**=答题骨架 ｜ **红字**=踩过的坑 ｜ **灰底**=照抄的英文 ｜ 中文=帮你推演，英文=抄进卷子")
add("plain", "闭卷 2 小时 100 分：Q1 25 / Q2 26 / Q3 20 / Q4 21 / Q5 8（annoucement.md），最后 10′ 只检查不新开题 ｜ **每问都答，空着 = 0 分** ｜ 先写结论再补理由 ｜ 术语按语境记：保密 confidentiality、完整性 integrity、认证 authentication、不可否认 non-repudiation、可用性 availability、新鲜性 freshness；重放 replay、反射 reflection、冒充 masquerade、中间人 MITM")

add("h", "题型 → 动作（先认题再动笔，题目换皮也走这张表）")
add("b", "「identify the flawed one / which is flawed」→ **组合方案两问**（M 发出没 / 认证值能重算吗）")
add("b", "「which is secure against (precomputed) dictionary attack」→ **剥盐三问**")
add("b", "「what is the probability」→ 先分**单次成功率 vs 总工作量**，再分**在线(有反馈) / 离线**")
add("b", "「modify this protocol」→ 协议**五步** + 指出破坏了什么 + 怎么修")
add("b", "「give the equations」→ 写**加密侧** + 说错误传播 + 说攻击谁赢")
add("b", "「explain why」→ 写**安全后果**（不写现象、不写性能）")
add("b", "「identify two problems」→ 服务（保密/完整性/认证/不可否认/新鲜性）+ 机制 + 攻击者能力")
add("b", "「compare / which is better」→ 先说**缺哪个服务**（多半是新鲜性）")
add("b", "「list which of the methods are secure」→ 先给判定标准，再逐条给理由")
add("b", "「what is the purpose of X」→ 一句定义 + 一个用途 + 一个为什么（例：SRES 的作用）")
add("b", "「draw a diagram」→ 画**带标签的框图**：明文/密文从左到右，密钥从上进 [E_K]/[D_K] 框，⊕ 节点写清哪两路进来；可套的图：CBC/CFB/CTR（Q1-A）、Feistel/DES/AES 一轮（Q1-K）、CBC-MAC/HMAC（Q1-F）、数字信封（Q3-I）、IPSec 封装（Q4-A）")

# ---------------- Q1 ----------------
add("bar", "Q1 · 对称加密（25 分）")
add("how", "**骨架**：**what**＝这是什么/干什么（一句定义）｜ **why**＝为什么安全或为什么不行（写**安全后果**，不写性能）｜ **how**＝方程/流程/步骤。本题顺序：写模式方程 → 错传播 → 攻击谁赢 → 要「推荐」再给模式并证明。")

add("h", "A. 三模式方程 + 错传播（2020Q1 / 0809Q1f）")
add("qa", "「Write down the equations for decrypting block P_i for each mode」+「A single bit error occurs in C_51. Explain the error propagation for each mode. Which mode is best?」")
add("code", "CTR: P_i = C_i ⊕ E(K, IV+i)\nCBC: P_i = D(K, C_i) ⊕ C_{i-1}\nM3 : P_i = C_i ⊕ E(K ⊕ C_{i-1}, IV+i)")
add("code", "CFB: C_i = P_i ⊕ E(K, C_{i-1}),  C_0 = IV   → P_i = C_i ⊕ E(K, C_{i-1})（加解密都用 E）\nOFB: S_i = E(K, S_{i-1}),  S_0 = IV;  C_i = P_i ⊕ S_i（密钥流反馈，与密文明文都无关）")
add("code", "ECB: C_i = E(K, P_i), P_i = D(K, C_i)   ｜  CBC 加密: C_i = E(K, P_i ⊕ C_{i-1}), C_0 = IV（IV 明文随密文先发, 不需保密）")
add("code", "CBC 图:  加密  P_i ──►(⊕)──►[E_K]──► C_i ──┬──► 发出\n               C_{i-1} ──►(⊕)               └──► 回送作下一块的 C_{i-1}（C_0 = IV）\n         解密  C_i ──►[D_K]───►(⊕)──► P_i   ← 解第 n 块只要 C_{n-1}, C_n, 1 次 D\n               C_{i-1} ────────►(⊕)")
add("code", "五模式速查(加密式 ｜ 解密用 ｜ 要填充? ｜ 翻 C_j 一位 ｜ 丢一块):\nECB: C_i=E(K,P_i) | D | 要 | P_j 整块乱 | 只丢该块\nCBC: C_i=E(K,P_i⊕C_{i-1}) | D | 要 | P_j 乱 + P_{j+1} 同位翻 | 丢 1 块 + 错 1 块后恢复\nCFB: C_i=P_i⊕E(K,C_{i-1}) | E | 否 | P_j 同位翻 + P_{j+1} 乱 | 丢 1 块 + 错 1 块后恢复\nOFB: C_i=P_i⊕S_i, S_i=E(K,S_{i-1}) | E | 否 | 只 P_j 同位翻 | 之后全错(失步)\nCTR: C_i=P_i⊕E(K,IV+i) | E | 否 | 只 P_j 同位翻 | 之后全错(失步)\n并行/随机访问: CTR ✓ ｜ OFB 可预生成 ✓ ｜ CBC / CFB 加密串行 ✗")
add("b", "CFB/OFB 错传播：CFB 翻 C_j 一位 → **P_j 同位翻 + P_{j+1} 整块乱**；OFB → 只 P_j 同位翻（同 CTR）。CBC/CFB 加密串行，OFB 可预生成，CTR 可并行")
add("b", "**丢一整块**（2023 期中 Q3c 解答原话）：链式型 **CBC / CFB** = missing block + **1 block error, then recovers**（下一块因缺 C_j 而错，再下一块用的 C_{j+1} 完好）；计数型 **OFB / CTR** = missing block + **everything after is wrong (desynchronised)**，直到重新对齐")
add("b", "**口诀**：C_i 在 XOR 位上 → 对应位翻；C_i 在 E/D 肚子里 → 整块乱")
add("b", "CTR 只翻 P_51 一位（best）；CBC → **P_51 整块乱 + P_52 对应位翻**；M3 → P_51 位翻 + **P_52 整块乱**")
add("b", "画图（0809Q1f）：CTR = [E_K]→⊕（计数器喂密钥流）｜ CBC = [D_K]→⊕（C_{i-1} 侧进）")
add("b", "答「best」句：**CTR is the best mode because a transmission error affects only one plaintext bit, and encryption and decryption can be performed in parallel.**")
add("b", "已知明文时的定向篡改：Mode 1 下翻密文第 j 位 → 明文第 j 位必翻（流密码**可塑性 malleability**）；换句话说 CTR 的完整性要靠 MAC，不能只靠密文")

add("h", "B. 只解第 n 块 / 改第 n 块 / CTR 插块（1112Q2b,c / 1314Q4b,c）")
add("qa", "「How many blocks of ciphertext do you actually need to decrypt? Which?」/「You want to modify the 50th block — how many re-encrypt?」/「insert one new block between the 79th and 80th block in CTR」")
add("b", "解第 n 块：只需 **C_{n-1} 与 C_n，1 次 D**（解密吃**密文链**，明文从不进链）→ 50 块那题答 2 块")
add("b", "改第 n 块：CBC → **C_n…C_end 全部重加密**（100 块改第 50 块 = **51 块**）；Mode3 型 = **1 + 2×(end−n)**（文件只存密文，明文中间值不在文件里）")
add("b", "CTR 插块：计数器**绑位置** → 第 80 块起全部位移 → 新块 + 21 块重算 = **22 块**")
add("b", "数块题先分清**改 / 插 / 删**三种动作再算")

add("h", "C. 自定义模式：解密式 + 两个弱点（1314Q4d）")
add("qa", "「Give the equations of the corresponding decryption, and identify two weaknesses」")
add("code", "C_1 = IV ⊕ E(K, P_1);  C_i = C_{i-1} ⊕ E(K, P_i)\nP_1 = D(K, C_1 ⊕ IV);  P_i = D(K, C_i ⊕ C_{i-1})")
add("b", "弱点1（C_i 进**两个** D 的肚子）→ 1 bit 错 → **P_i 与 P_{i+1} 整块乱**（比 CBC 还差一档）")
add("b", "弱点2 → **C_i ⊕ C_{i-1} = E(K, P_i) 人人可算** → 相同明文块给出相同值 = 裸 ECB 式模式泄露 + 白送已知明文对")
add("b", "^^弱点必须是**安全后果**，不能写「慢 / 不能并行」^^　先写 i=1 特例再写一般式")

add("h", "D. 加密 + 认证 组合方案：先跑两问（1112Q2a / 1314Q4a）")
add("qa", "「Identify the flawed one」+「Describe an attack against the flawed approach」（≤5 句）")
add("b", "**两问**：① M 真发出去了吗（Bob 能还原吗）② 认证值攻击者能重算吗")
add("b", "E(K,M‖H(M)) ✓ ｜ E(K,M)‖H(E(K,M)) ✗（H 无钥匙，人人重算）｜ E(K,H(M)) 单独发 ✗（M 根本没发出去）｜ E(K,M)‖E(K,H(M)) ✓（E 要钥匙，剥不掉）")
add("b", "攻击写法：flip bits in E(K,M) → 重算 H → Bob 校验通过 = **no message authentication**")
add("b", "^^1314 版与 1112 版互为镜像，先跑两问再下结论^^")

add("h", "E. 模式选择 / ECB 问题 / CTR 优点（0910Q2b / 1011Q3b / 0809Q1d,e）")
add("qa", "「identify the most suitable operation mode」+「explain why the other two are not desirable」/「two problems of ECB」/「one advantage of CTR over CBC」")
add("b", "MAC → **CBC**（链式使 tag 依赖整条消息；ECB 露重复块可剪切，CTR 可塑无认证）")
add("b", "CTR/CFB 为什么做不成 MAC（2023 期中 Q5c）：MAC 随明文一起发，而这两型末块 = **keystream ⊕ P_n** → 已知 (P_n, tag) 即得该位密钥流 → 改末块明文后**重算一个合法 tag**，不需要 K")
add("b", "磁盘任意改 → **CTR**（单块独立，改一块只重加密一块；CBC 从改处链到末尾；ECB 露模式）")
add("b", "单块小密钥低带宽 → **ECB**（不需 IV，单块无模式泄露）")
add("b", "ECB 两问题：相同明文块→相同密文块（模式可见）+ **块拼接不被察觉**；CTR 优于 CBC：并行、随机访问、无填充、密钥流可预计算")
add("b", "填充（PKCS#7）：ECB/CBC 不满一块要补——缺 k 字节就补 **k 个值为 k 的字节**（16 字节块、14 字节数据 → 02 02）；刚好对齐也要补**一整块**（16 个 0x10）→ 接收方才能无歧义去填充；CFB/OFB/CTR 是流式，**不需要填充**")
add("b", "只有单向函数 f(k,m)、没有 D（2020Q1e 低资源支付卡）→ **Mode 1 = CTR**：C_i = P_i ⊕ f(K, IV+i)，解密同一式，全程只正向调 f；Mode 2 = CBC 解密 P_i = D(K,C_i) ⊕ C_{i-1} 要 D → 卡上没有；Mode 3 解密也只用 E，但 C_{i-1} 进钥匙位、错传更差 → 仍选 Mode 1")

add("h", "F. MAC vs 签名 / CBC-MAC 图 / HMAC（0809Q1g / 0809Q2d / 0910Q4b / 1011Q5b）")
add("qa", "「Draw a diagram of an AES-CBC based MAC」/「other type of algorithm for message authentication」/「advantage of MAC」/「output length of HMAC with SHA-1」")
add("code", "CBC-MAC:  T = E(K, E(K, E(K, m1) ⊕ m2) ⊕ m3)   → 只输出最后一块")
add("code", "CBC-MAC 图: m1 ─►[E_K]─►⊕◄─ m2 ─►[E_K]─►⊕◄─ m3 ─►[E_K]─► T  (只输出 T；明文只进 ⊕，中间值不出)\nHMAC 图:   [ (K′⊕ipad) ‖ m ] ─►[H]─► 内层 h ─► [ (K′⊕opad) ‖ h ] ─►[H]─► tag")
add("b", "CBC-MAC 变长伪造（只对**定长**消息安全）：已知 (m1‖m2, T_A) 与 (m3, T_B) → 造 M = m1‖m2‖(m3 ⊕ T_A)，tag = E_K(T_A ⊕ m3 ⊕ T_A) = E_K(m3) = T_B → **不知 K 也得到合法对**；修：固定长度 / CMAC（最后一块换子密钥）")
add("b", "HMAC 构造：HMAC(K,m) = H((K′⊕opad) ‖ H((K′⊕ipad) ‖ m))，K′ = K 补零到分组长度，ipad = 0x36 重复、opad = 0x5c 重复；外层再哈希一次把**长度**锁住 → 挡 length extension")
add("b", "length extension：MD 型哈希（MD5/SHA-1/SHA-256）的输出 = 内部状态 → 知道 H(secret‖m) 与 secret 长度，就能**续算** H(secret‖m‖pad‖append) 而不知道 secret ⇒ MAC 不能写成 H(K‖m)（也不能只 H(m‖K)）→ 用 HMAC")
add("b", "分组密码直接拼不成哈希：① E_K 有逆 D_K → 不单向（要加 feedforward：输出再 ⊕ 回输入）② 没把消息长度编进去 → 可被续算")
add("b", "另一类认证算法 = **digital signature**（非对称）；MAC 优势 = **much faster and needs no public-key infrastructure**")
add("b", "两个具体 MAC：**HMAC**（HMAC-SHA-1 = **160 bit**）与 **CBC-MAC**；HMAC 更快（hash 比分组密码快）")
add("b", "签名给**不可否认性**，MAC 不给（双方都能造 MAC）；签名公开可验 → 签过的值会泄露 → 会话密钥必须 fresh **且** secret")

add("h", "G. 小消息空间 + IV 补救（0304Q4a）")
add("qa", "「describe a major weakness if the number of possible messages is small」+「remedy it using initialization vectors」")
add("b", "mic = h(m) 明文走 → 消息空间小 → 攻击者**一次预计算 h(m′) 全表** → 每条消息秒破（码本）")
add("b", "改法：**mic = h(IV ‖ m)**，协议 A → B: k(m), IV, mic；IV 每条新随机 → 预计算表作废（salt for the MIC）")

add("h", "H. 数值题：暴力破解 + 口令空间（1011Q3a / 0910Q1b,c / 0809Q5a / 1011Q2a,b）")
add("b", "worst = 空间 ÷ 速率；**avg = 空间 ÷ (2×速率)**；2^56 @10^9/s = **20,016 小时**；要求平均 > 100 年 → **最短 63 位**")
add("b", "DESX（0910Q1b）：**C = W2 ⊕ DES_K(P ⊕ W1)**；钥匙组 (K 56, W1 64, W2 64) 全组合 2^184 种 → avg 2^183 ÷ (5760×10^5 ≈ 2^29.1/s) ≈ **2^154 s**（推导；真出题先读题面给的钥长）")
add("b", "口令空间 = ∏每位可选；无反馈 avg = space/(2×rate) → 62^8 @10^6/s ≈ **1263 天**；逐字符反馈 avg = 长度×字符集/2 = 8×62/2 = **248 次**")
add("b", "口令熵（等概率可重复，N = A^L）：熵 = **L·log₂A** bit → 8 位数字 ≈ 26.6 bit、62^8 ≈ 47.6 bit；变长 m~L 位 → Σ A^i；人选口令有规律 → 实际熵远低于均匀上限")
add("b", "答案句：**the expected number of trials is space/(2×rate); with per-character feedback each position is searched independently.**")

add("h", "I. 短题速答（IV 翻转 / hash 构造）")
add("b", "IV 翻第一位 → **只翻 P_1 的第一位**（P_1 = D(K,C_1) ⊕ IV），块 2+ 不受影响（0102Q4a,b）")
add("b", "H(x)=g^x mod p 有周期 g^(p−1)=1 → H(x)=H(x+p−1) → 弱/强碰撞都**不抗**；找 ord(g) 用幂表（0910Q4c / 1314Q2b）")
add("h", "J. 换数就抄：三个计算范例")
add("code", "RSA: p=5,q=7 → n=35, φ=24; e=5 (gcd=1), d=5 (5×5=24+1)\n     M=2 → C=2^5 mod 35=32; 验: 32^5 mod 35=2 ✓\nElGamal: p=7, g=3, x=2 → y=2; M=4, r=3 → A=3³ mod 7=6, B=4×2³ mod 7=4\n     s=A^x=1; M=B·s⁻¹=4 ✓\nDH: p=7, g=3, a=2 → g^a=2; b=3 → g^b=6; K=g^ab=2³ mod 7=1")
add("b", "固定点（M ≡ 0/±1 mod p 且 mod q → 3×3 = 9 个含 0）：p=7,q=11 → {0,1,21,22,34,43,55,56,76}")
add("b", "e=3 且 n ≡ 2 (mod 3) → {p,q} mod 3 = {1,2} → 3 | φ(n) → gcd(e,φ)=3 → **不存在 d**（这条是 0714 讲义点）")
add("h", "K. 结构速记：Feistel / DES / AES / 古典密码（0102Q / 0708Q / 0809Q / 1112Q）")
add("b", "Feistel：L_i = R_{i−1}，R_i = L_{i−1} ⊕ f(R_{i−1}, K_i)；解密 = 同一结构反序代子密钥 → 加解密共用电路")
add("b", "DES：块 **64** bit、有效密钥 **56** bit（64 含 8 校验）、**16** 轮、**8** 个 S-box（6→4 bit）；3DES 密钥 168 bit（2-key 112），**有效强度 2-key ≈ 80 bit / 3-key ≈ 112 bit**（中途相遇 MITM，课件口径）；AES(Rijndael)：块 **128** bit、密钥 128/192/256、轮数 **10/12/14**，四操作 **SubBytes→ShiftRows→MixColumns→AddRoundKey**（末轮无 MixColumns）")
add("b", "古典：Shift/Caesar「YMJ…」→ 先试 **−5**（Y→T、M→H、J→E = THE）；Vigenère C_i = (P_i + K_i) mod 26，解密相减；频率分析最常见 E .127 / T .091 / A .082 / O .075（L2 表）")
add("code", "Feistel 一轮:  L_{i-1} ───────────────────►(⊕)────► R_i\n               R_{i-1} ──┬──►[ f(R_{i-1}, K_i) ]────►(⊕)\n                        └──────────────────────────────► L_i   (解密 = 同结构、子密钥倒序；f 不必可逆)")
add("code", "DES 一轮:  R_{i-1} ─►[E 扩展 32→48]─►⊕◄─ K_i(48) ─►[8 个 S 盒, 6→4 bit]─►[P 置换]─►⊕◄─ L_{i-1} ─► R_i\n整体: 64 bit ─►[IP]─► 16 轮 ─►[32 位交换]─►[IP⁻¹]─► 64 bit；  密钥: 64 ─►[PC-1]─► 56 ─►(循环左移 + PC-2)×16 ─► K_1…K_16\nS 盒 = 唯一非线性部件（DES 的安全性所在）")
add("b", "3DES EDE：C = E_K3(D_K2(E_K1(P)))（加-解-加 ⇒ K1=K2=K3 时退化成单 DES，兼容旧设备）；2-key 版 K3 = K1 → 112 位独立密钥位")
add("code", "AES 一轮(128 位): 状态 = 4×4 字节矩阵(按列填)   初始 AddRoundKey → 9×[SubBytes→ShiftRows→MixColumns→AddRoundKey] → 末轮 [SubBytes→ShiftRows→AddRoundKey]\nSubBytes: 每字节过 S 盒(唯一非线性 = 混淆) ｜ ShiftRows: 第 r 行左移 r 字节 ｜ MixColumns: 每列乘固定矩阵(GF(2^8) 乘 = 扩散) ｜ AddRoundKey: ⊕ 轮密钥\n两轮后 1 位变化扩散到全部 16 字节(雪崩)；轮密钥由 key schedule 从 128/192/256 位主密钥导出；AES 是 SPN 不是 Feistel（没有「一半不变」）")
add("b", "混淆 confusion = 密钥↔密文关系复杂（S 盒代换，非线性）｜扩散 diffusion = 明文↔密文关系复杂（置换/移位，1 位变 → 约半数位变）；攻击模型：唯密文 COA / 已知明文 KPA（拿到若干 (M, C) 对）/ 选择明文 CPA（能造任意 M 的 C）")
add("b", "Kerckhoffs 原则：算法公开、安全只取决于密钥（security through obscurity ≠ 安全）；古典：移位密钥空间 = 字母表大小（含 0 位移；26 字母 → 26，0809Q1a 给 36 字符表 → 36）、单表代换 26! ≈ 2^88 仍被频率分析破 → **密钥空间大 ≠ 安全**（保留统计规律）；换位只重排不改字母计数；常见分组密码任四：DES / 3DES / AES(Rijndael) / IDEA")
add("b", "流密码：C_i = P_i ⊕ KS_i（KS 伪随机，由 K + IV 生成）；三要求：密钥流伪随机 / **同一密钥流绝不重用**（重用 → C′⊕C″ = M′⊕M″）/ 密钥够长；流 vs 块：不需填充、1 bit 错只翻 1 bit，但一失步后面全错、无完整性")
add("b", "OTP：K 真随机、与 M 等长、只用一次 → perfect secrecy（任何 P′ 都配得出一把 K′ = C⊕P′ ⇒ 密文不泄露信息）；不实用 = 密钥分发 + 一次性")

# ---------------- Q2 ----------------
add("bar", "Q2 · 公钥密码与消息完整性（26 分）")
add("how", "**骨架**：**what**＝定义（建立在哪个困难问题上）｜ **why**＝完整性**级别**（检测 / 数据来源认证 / 不可否认）+ **谁能伪造**（谁都不行 / 持钥者 / 全体）｜ **how**＝公式与步骤。数学题：**先写前提再代数字，最后一句给结论**。")

add("h", "A. 三个困难问题 + 模长（0809Q2b / 0910Q3c / 1011Q4c / 2020Q2）")
add("qa", "「Name the number theoretic problem that the security is based on」+「at least how long should n or p be」")
add("b", "**RSA = integer factoring ｜ ElGamal = DLP ｜ DH = DLP**；n 或 p **≥ 1024 bit**（实际用 2048）")
add("b", "答「攻击者要会什么」：**an attacker who could solve the discrete logarithm problem (find x = log_g y) could compute s = A^x = g^(rx) = y^r and decrypt every ciphertext.**")

add("h", "B. 手撕 RSA 一条龙（0809Q2c / 1011Q7 / 0910Q1）")
add("qa", "「choose e, compute d, encrypt and verify」")
add("code", "φ(n) = (p−1)(q−1)\ne = min{e>1 : gcd(e,φ)=1};  d: e·d ≡ 1 (mod φ);  验算 e·d = k·φ+1\n加密 C = M^e mod n；解密 M = C^d mod n；签名 S = M^d mod n；验签 M = S^e mod n")
add("b", "求 d 的手算：小数字直接试 e·d ≡ 1 (mod φ)；大数字用**扩展欧几里得**——gcd(e,φ)=1 才有逆；解 e·x + φ·y = 1，x 为负则加 φ。例 7⁻¹ mod 20：20 = 2·7 + 6，7 = 6 + 1 → 1 = 3·7 − 20 ⇒ **3**（0809Q2c）")
add("b", "e = p? **No**（φ(n)=4pq，p | φ → gcd(e,φ)≠1 → d 不存在）")
add("b", "e = 3 且 M < n^(1/3) → **无模约简，直接开立方根**（M ≤ 320 bit、n = 1024 → 320 < 341）")
add("b", "签名只依赖 M mod n → **M ± kn 同签名**；固定点 M ≡ 0/±1 (mod p 且 mod q) → 3×3 = **9 个（含 0）**")
add("b", "能签多大的消息（2023 期中 Q5b）：直接签 ⇒ **cannot sign a message larger than n**；任意长度 ⇒ **hash the message and then sign the hash result**（固定长度、一次签完 → 更快；M ≥ n 先 mod n 会和别的消息同签名）")
add("b", "n=15 列全部 (e,d)（2020Q2）：φ(15)=8 → 与 8 互质的 e ∈ {3,5,7}（+ 平凡的 1）；3²=9≡1、5²=25≡1、7²=49≡1 (mod 8) → 全部自逆 → **(3,3),(5,5),(7,7)** 外加 (1,1)")
add("code", "φ(p)=p−1;  φ(p^e)=p^(e−1)(p−1);  φ(pq)=(p−1)(q−1)   例 φ(1210)=φ(2)·φ(5)·φ(11²)=1·4·110=440\n费马: a^(p−1)≡1 (mod p), p∤a  → 化指数: a^191 ≡ a^(191 mod 46)=a^7 (mod 47)   欧拉: a^φ(n)≡1 (mod n), gcd(a,n)=1")
add("b", "平方-乘计数（Ex4）：指数二进制 b 位、含 w 个 1 → **(b−1) 次平方 + (w−1) 次乘法**；255 = 11111111₂ → 7 + 7 = **14** 次，257 = 100000001₂ → 8 + 1 = **9** 次")
add("b", "RSA 正确性：ed = 1 + t·φ(n) → M^(ed) = M·(M^φ)^t ≡ M (mod p) 且 (mod q)（费马小定理；p | M 时两边同为 0）→ 中国剩余定理合并到 mod n；代表元 0 ≤ M < n：一个 RSA 块装 **⌊log₂ n⌋ 位**（n = 77 → 任意 6 位串装得下，7 位不保证）")

add("h", "C. ElGamal / DH 手算（0102Q1 / 2020Q2）")
add("code", "ElGamal 加密: r 随机, A = g^r, B = M·y^r → C = (A,B)\n解密: s = A^x mod p (= g^(rx) = y^r), M = B·s^(−1) mod p\nDH: K = g^(ab) = (g^b)^a = (g^a)^b mod p")
add("b", "DH 例（p=13,g=7,a=9,b=3）：ord(7)=12 → 7^27 ≡ 7^3 ≡ **5**；g=5 坏：5^4≡1 (mod 13) → 只有 4 种密钥，秒破")
add("b", "DH 的 MITM：Trudy 换掉两边值（与 A 共享 g^(au)、与 B 共享 g^(tb)）→ **根因 = DH 值无认证** → 修：签名/认证 DH 值")
add("qa", "「Describe the Diffie-Hellman key exchange and show how the man-in-the-middle attack works; specify the name of the attack」")
add("code", "DH 描述: p 大素数, g = Z_p* 生成元; A 发 g^a, B 发 g^b, 双方各算 K = g^(ab) = (g^b)^a = (g^a)^b mod p（K 不传输）\nMITM: 1. A→T: g^a  2. T→B: g^t（换成自己的）  3. B→T: g^b  4. T→A: g^u（换成自己的）\n      ⇒ A 与 T 共享 g^(au)，T 与 B 共享 g^(tb)；名称 = man-in-the-middle attack\n被动者: 只看到 g^a,g^b 明文，解不出 g^(ab)（要解离散对数）；主动者能替换 ⇒ 裸 DH 无认证")
add("b", "**自检**：写完攻击流逐行问「这一步攻击者改了哪个值？」若全部原样转发 ⇒ 双方仍得同一密钥 ⇒ 攻击不成立")
add("b", "ElGamal 每次必须用**新随机数 r**；DH 只能**协商**不能加密")
add("b", "验生成元：对 p−1 的每个素因子 q 检查 **g^((p−1)/q) mod p ≠ 1**（全满足 ⇒ 阶 = p−1）；ElGamal 随机化（r 随机）→ 同一 M 两次密文不同 = **语义安全 semantic security**（课件口径），但**只给保密、不给来源认证**")
add("b", "textbook RSA 是**确定性**的（同 M 同 C）且乘法同态 (M₁·M₂)^e = M₁^e·M₂^e → 实际必须加随机化填充（OAEP）；ElGamal 天生随机")

add("h", "D. 哈希与三级完整性（0809Q1g / 0304Q2a / 1314Q2c）")
add("qa", "「Name the three levels of integrity」/「probability that X signs a different document」/「is a 64-bit hash adequate」")
add("b", "三级：**检测**（偶然损坏）→ **数据来源认证**（MAC）→ **不可否认**（签名）")
add("b", "碰撞 2^(n/2)（MD5 128→2^64，SHA-1 160→2^80，256→2^128）；原像 2^n；**MAC tag t 位 → 伪造 2^(t/2)**（只由 tag 长度决定，与密钥无关）")
add("b", "SHA(MD5‖MD5‖MD5)：**内层 MD5 是瓶颈** → 撞一次 MD5 (2^64) → SHA 输入相同 → 必撞 → **2^64**（不是 2^192）")
add("b", "64 位哈希签名不够用：单文档命中 2^−64；找碰撞 2^32 → **not adequate**")
add("b", "weak = **second preimage**：给定 x 找 x′≠x 使 H(x′)=H(x) → 2^n；strong = **collision**：任意找一对 → 2^(n/2)（0708Q）")
add("b", "哈希性质五条：任意长输入 / 定长输出 / 易算 / 单向（抗原像）/ 抗第二原像 / 抗碰撞；蕴含链：**抗碰撞 ⇒ 抗第二原像 ⇒ 单向**（破碰撞 ≠ 能破单向）；Merkle–Damgård 迭代：h_0 = IV，h_i = f(h_{i−1}, M_i)，末轮吃长度/填充 → H(M) = h_t（见 Q1-F 的 length extension）")

add("h", "E. 容易混的四处（背一句即可）")
add("b", "MAC：对称、快、无 PKI、只有持钥者可验、**无不可否认性** ｜ 签名：非对称、慢、可公开验证、可不可否认")
add("b", "签过的值是公开的 → **永远别签必须保密的东西**（含会话密钥）")
add("b", "{X}_A 公钥加密**不证明发送者**（人人能加密）→ 挑战要封给响应者 {R_A}_B；没有认证的 DH → **MITM**")
add("b", "perfect secrecy（OTP：无界攻击者也学不到任何东西）vs computational security（AES：算力不可行）")
add("b", "加密 + MAC 三种顺序：**Encrypt-then-MAC**（最稳：先验 tag 再解密，对 padding oracle 免疫）｜ MAC-then-Encrypt（SSL 记录层的做法：tag 随密文一起加密，先解密再验 → 处理填充时尚未认证 = **padding oracle** 的根源）｜ MAC-and-Encrypt（IPSec）")
add("b", "签名 + 加密：常见**先签后加密** {[M]_A}_B（签名只给接收者看）；只加密不签 → 发送者可抵赖；只签不加密 → 签名公开会泄露 M")

# ---------------- Q3 ----------------
add("bar", "Q3 · 密钥管理与认证（20 分）")
add("how", "**骨架**：**what**＝协议提供什么（认证方向 / 会话密钥 / 新鲜性）｜ **why**＝破坏了什么（重放 / 反射 / 冒充 / 无不可否认）｜ **how**＝消息序列 + 每步谁持什么钥 + 每步为什么能防住。**每写完一条协议，最后补三句**：谁认证谁、防住了什么、怎么修。")

add("h", "A. 对称 C-R 四法（0809Q3a / 0910Q6b / 1011Q6b / 1314Q5d —— 四卷最高频）")
add("qa", "「describe four other methods using only symmetric key techniques」（让 Bob 认证 Alice / 不许用 timestamp）")
add("code", "1) B→A: N        A→B: MAC(K,N)\n2) B→A: N        A→B: E(K,N)\n3) B→A: E(K,N)   A→B: N        ← 题面给 D 就因为它\n4) B→A: N        A→B: MAC(K,N‖\"Alice\")")
add("b", "理由照抄：**the response covers the fresh N and can only be produced by a holder of K.**")
add("b", "题目若说「让 A 认证 B」→ **箭头镜像** + 身份串换 \"B\"；第 4 法就是防反射")
add("b", "第 3 法为什么合法：挑战被加密 → **只有持钥者能解密并回出 N**")
add("h", "A2. 响应函数三例 + Novell 两防（0304Q3b,c）")
add("qa", "「say whether the authentication protocol is secure」: (i) 抗已知明文的 Feistel，回应 E_k(n) ｜ (ii) WEP 的 XOR，回应 k⊕n ｜ (iii) h(n‖k)")
add("b", "(i) **Secure** — 抗已知明文：观测 (n, E_k(n)) 不泄露 k，算不出未来挑战的回应 ｜ (ii) **Insecure** — XOR 线性：**k = response ⊕ n**，一次观测直接得钥匙 ｜ (iii) **Secure** — hash 单向：拿 n 与 h(n‖k) 既求不出 k、也算不出 h(n′‖k)")
add("b", "Novell X = h(h(pw)‖N)：**防窃听 ✓、防口令库泄露 ✗** — 库里存的 h(pw) 本身就是凭证，偷库者对任何 N 都能算 h(h(pw)‖N) 冒充；无盐 h(pw) 还可离线字典")
add("code", "互认证可抄: 1. A→B: R_A\n2. B→A: R_B, MAC(K, R_A‖\"Bob\")\n3. A→B: MAC(K, R_B‖\"Alice\")\n理由: each side answers the other's fresh nonce under K ⇒ 双方互认证；身份串绑方向，防反射")

add("h", "B. 公钥 C-R 两法（1112Q4a）")
add("qa", "「Illustrate a signature-based challenge-and-response protocol for one-way authentication」")
add("code", "sig:     B→A: R      A→B: [R]_A\ndecrypt: B→A: {R}_A   A→B: R")
add("b", "都**抗反射**（反射是对称病）；{X}_A 不证明发送者 → 挑战要封给响应者")
add("b", "签名性质：**公开可验、零保密** → 签的值会泄露（R、K）→ 不能当会话密钥")

add("h", "C. 三消息公钥协议：方向 / 攻击 / 修复（2020Q3b）")
add("qa", "「which party is authenticated to which, by which message」+「show an attack」+「modify so that only the impersonated party can produce message 2」")
add("b", "认证方向只有 **A→B**（msg3：A 只有用私钥解 msg2 才拿得到 R_B）")
add("b", "攻击（**Bob 全程不出现**）：Trudy 用 **Alice 的公钥**自造 msg2 = {R_A+1, R_T} → Alice 以为在跟 Bob 说话")
add("b", "修复（不许加新机制）：msg1 改成 **{R_A}_B** → 只有 Bob 能开箱 → 只有 Bob 能造 msg2")

add("h", "D. 新鲜性 / 防重放 / 防反射 / 协议五步（L6 + 0809Q3b-d）")
add("b", "nonce（provider 唯一、无时钟）/ timestamp（时钟同步 + 窗口 + 日志）/ counter（n > N_AB，可 preplay）")
add("b", "死法三句：nonce 死于**可预测**（只保护生成方，互认证要两个）｜ timestamp 死于**窗口内重放**（10 s 窗、4 s 后重放仍通过 → 必须查 log）｜ counter 死于 **preplay**（下一值可预测，提前备好合法响应）；新鲜性数据本身要**完整性保护**——谁都能造时间戳")
add("b", "防反射（讲义原话）：**include an identifier which states who is being identified by whom** → MAC(K,R‖\"Alice\") ≠ MAC(K,R‖\"Bob\")")
add("code", "反射攻击(对称+双向同型): S1-1. Bob→Trudy: R        (Trudy 算不出 MAC(K,R))\nS2-2. Trudy→Bob: R                (同一 R 当自己的挑战发给 Bob)\nS1-3. Bob→Trudy: MAC(K, R)        (Bob 自证时替她算了)\nS1-4. Trudy→Bob: MAC(K, R)        (当 \"Alice\" 的回应交上 → 通过；全程不知 K)\n修: MAC(K, R‖\"Alice\") ≠ MAC(K, R‖\"Bob\") → 反射回来的值对不上")
add("h", "D2. L6 设计矩阵：ENC / MAC / SIG × timestamp / nonce × 单向 / 互（Revision 原话「should be able to design similar protocols」）")
add("code", "单向(让 B 验 A, 挑战 R_B 由 B 出)  ENC: B→A: R_B | A→B: E(K, R_B‖\"B\")    MAC: A→B: MAC(K, R_B‖\"A\")\n                                   SIG: A→B: [R_B]_A\n时间戳版(免 nonce, 需同步时钟): A→B: E(K, T_A‖\"B\") / MAC(K, T_A‖\"B\") / [T_A]_A\n互认证模板: 1. A→B: R_A   2. B→A: R_B, f(K, R_A‖\"B\")   3. A→B: f(K, R_B‖\"A\")    f ∈ {E, MAC}; SIG 版各签对方 nonce\n串里写谁不重要, 两个方向必须不同；nonce 由验证方生成、声明者不能自创；timestamp 三件套 = 同步时钟 + 接受窗口 + 窗口内已收日志")
add("b", "三攻击分诊：replay = 缺 freshness ｜ reflection = 缺方向绑定 ｜ masquerade = 缺来源认证")
add("b", "签名协议三问（0809Q3b-d）：msg2 = Bob 对 A 的 fresh R 的签名 → **能认证 Bob**；msg3 = A 对 R+1 与 K 的签名 → **能认证 A**；**不支持会话密钥**（K 公开泄露 → 大家都知道的值不能当秘密）")
add("b", "分析五步：每条消息问「nonce 是谁的 + 密钥运算是谁的」→ 定认证方向；**没有密钥运算 = 零认证**；会话密钥 = fresh **且** secret")
add("b", "实体认证两条件（最后一课原话）：① 消息**只有声明者能生成**（= 数据来源认证）② **新鲜性**；nonce 必须由**验证方**生成——A 自己产的 nonce 只能证明「有人现在在算」，不构成对 A 的新鲜性证明（2023 期中 Q6 口径）")
add("code", "三消息对称协议结论: 1. A→B: R_A | 2. B→A: E(K, R_A‖R_B) | 3. A→B: E(K, R_B)\n认证方向: msg2 = A 验 B；msg3 = B 验 A（各回对方 nonce）\n会话密钥: 没有 —— 只有 nonce + 长期共享 K，没有 fresh AND secret 的密钥材料\n中继: Trudy 只得到中间人位置（拿不到 K、解不开密文、没有会话密钥可听）")

add("h", "E. 五术语 + PFS + DH（2020Q3a / 1314Q5a,b）")
add("qa", "「Show key transport」/「Show key agreement」/「Who has key control?」/「two-message protocol achieving PFS」")
add("b", "establishment ｜ **control（谁定这个值）** ｜ agreement（共同决定 → control = **nobody**，DH）｜ transport（选方有 control）｜ confirmation（**对方**已持有）；implicit = K 没被用，explicit = K 出现在消息里")
add("code", "两方无 TTP（2020Q3a）: key transport — A 选 K_AB, A→B: {A‖K_AB}_B（只有 B 的私钥能开）⇒ control = A\n                        key agreement — A→B: g^a, B→A: g^b, K = g^ab ⇒ control = nobody（共同决定，谁也选不了）")
add("b", "**PFS ⇒ DH**：会话密钥 = 临时 a,b 算出的 g^(ab)（用完即弃）；**绝不能用长期密钥传会话密钥**；签名/加密只用来认证 DH 值")
add("code", "1314Q5(b) 改法: 1. A→B: \"I'm Alice\", R, g^a\n              2. B→A: [R, g^b]_Bob\n              3. A→B: [R+1, g^a]_Alice   → 会话密钥 g^(ab)，不引入新长期密钥")
add("b", "PFS 理由句(照抄): **later compromise of a long-term key reveals no past session key** — K 只由用完即弃的临时指数 a,b 导出；长期密钥只用来认证 DH 值，**绝不保护或传输会话密钥**")
add("code", "1011Q6(a) 三消息公钥加密版 PFS: 1. A→B: {g^a}_B\n2. B→A: {g^b}_A, MAC(K, \"B\"‖msgs)    ← 能解 msg1 才知 K ⇒ 证明 B 持有 K\n3. A→B: MAC(K, \"A\"‖msgs)                ← 证明 A 解开了 msg2\nK = g^ab；日后两把解密私钥泄露只吐出 g^a,g^b，吐不出 g^ab ⇒ PFS（推导自 IKE pk 模式）")
add("code", "STS 带签名的 DH (ex07Q3): 1. A→B: g^a\n2. B→A: g^b, { [g^a‖g^b]_Bob }_K      K = g^ab\n3. A→B: { [g^a‖g^b]_Alice }_K")
add("b", "STS：签名同时绑**两个** DH 值 → 防 MITM；签名被 K 加密 → 窃听者看不到身份（可匿名）；双方都用 K 加密过 ⇒ **显式**密钥确认")
add("b", "KDC vs KTC：**KTC** = A 生成、中心只转发 → transport，control 在 A；**KDC** = 中心生成 → control 在 TTP；每方只存 1 把长期密钥")
add("b", "为什么要有 KDC / PKI（L4 原话）：n 方两两通信，对称方案全系统要 **n(n−1)/2** 把密钥（每人自存 n−1 把）；在线密钥分发服务器 → **only n long-term secret keys**（每方与服务器 1 把）；公钥方案 → 每方 1 对钥 + 证书")
add("code", "密钥数量图(n=4):  两两共享  A──B        6 把 = n(n−1)/2, 每人自存 3 把\n                  │╳│\n                  C──D\n在线 KDC:  A  B  C  D 各与 KDC 1 把 → 共 4 把 = n；会话钥用时向 KDC 现要（见 Q3-I 五消息）")
add("b", "设计题三铁律：① **逐条满足约束**（禁 nonce 就全靠 timestamp，并写明 clocks synchronised）② 每条消息自问「发的人有这把钥匙吗」③ 新密钥 = 长期密钥下的新随机值 或 DH")

add("h", "F. 证书 / PKI / 撤销 / 信任模型（0809Q2e / 0304Q4b / 0910Q5a,c / 2020Q5）")
add("qa", "「List four items a certificate must contain」/「how to decide it is valid」/「can you be sure the presenter is Bob」/「two steps to revoke」/「which trust model」")
add("code", "Cert = (ID, PK, expiry, Sign_CA(...))\n验证: 签发者 CA 的公钥验签 → 查有效期 → 链到根 → 查撤销(CRL/OCSP)")
add("b", "证书是**公开的** → 任何人都能拿 Bob 的证书 → 出示者还要**证明持私钥**（签或解一个挑战）")
add("b", "撤销两步：把**序列号**加进 CRL → CA **签名并定期发布**；定期发布 = 让「过期」变成可检测事件（缺一期就出事）；CRL 空窗期 → 已撤销仍有效；**OCSP 实时但 CA 是瓶颈 + 单点故障**")
add("b", "信任模型：浏览器 = **Structured/Oligarchy**（多个 root，任一作恶全网遭殃）/ 小团体 = **Anarchy/PGP**（人人是 CA，不扩展）/ 封闭组织 = **Monopoly**（强制单一 CA，全押一个）")
add("b", "恶意 CA：拦截连接 → 当场给域名造证书用自己的钥签 → 在信任列表里 → 被接受 → 转发全部流量读明文；**根因 = 只看签发者不问身份**")
add("b", "PKI 实体流水线：**KGF**（生成密钥对）→ **RA**（核身份担保）→ **CA**（签发）→ **Directory**（发布）；一实体可兼多角")
add("b", "CA 五职责：① 签发前核验实体身份（或由 RA 担保）② 生成或核验用户密钥对 ③ 保证自身密钥对质量 ④ 对自己私钥保密 ⑤ 签发前确认用户持有对应私钥（possession proof）")
add("b", "信任传递两形态：**链式/层级**（根 CA → 中间 CA → 用户，证书链一路验到根）｜**网状 mesh**（各 CA 互签 = cross-certification，不用重发证书）；OCSP 另一缺点：CA 知道谁在查哪张证书（隐私）")
add("b", "PGP 合法性：**trusted/X + usually/Y ≥ 1**（2/3 + 2/5 = 16/15 ✓）；三种情形：自己的键 / 自签 / 达阈值")
add("b", "子公司用别的 CA → **cross-certification**（互签，不用重发证书）；根自签证书 = 信任锚 → 装机必须带外验证")
add("b", "0102Q3 PKI 运营：(a) CA 发证绑 ID↔公钥，服务器验签 + 有效期 + 撤销后**挑战持私钥证明**；RA 审身份、目录发布 ｜ (b) 根证书装机/更新走**带外验指纹**的受控通道（假根 = 恶意 CA 攻击全网生效） ｜ (d) critical extension：看不懂必须拒收 → 两家策略冲突互拒，先统一 policy OID")

add("h", "G. IKE：写协议 + 性质题（0809Q4b,c / 0910Q7b,d / 1112Q5d,a / 1314Q3b,c）")
add("qa", "「Name two properties of signature main mode not supported by aggressive」/「which supports anonymity」/「plausible deniability」/「identify the challenge and response components」/「show the MITM」")
add("code", "1. A→B: g^a mod p, {\"Alice\"}_Bob\n2. B→A: g^b mod p, {\"Bob\"}_Alice, proof_B\n3. A→B: proof_A\nproof = h(g^ab, g^a, g^b, \"ID\")")
add("b", "sig main 比 sig aggr 多：**身份保护**（ID 用 K 加密）+ **g,p 协商**；匿名 = sig main / pk main / pk aggr（**sym main 不算**，IP ID 暴露）；可否认 = pk 变体（proof 是 MAC 不是签名）")
add("b", "挑战 = 只有对方能处理的东西（信封只有对方私钥拆得开）；响应 = 只有持秘密指数者算得出的（proof 掺 g^ab）")
add("b", "R_A/R_B 可删：**g^a、g^b 每次随机 → 它们本身就是 nonce**")
add("b", "IKE cookie（先验证后工作，防 DoS）：服务器**不存状态**，先向源地址回 C = h(K_S, IP_peer, t)（K_S 只有服务器知道）→ 客户端下一条消息原样带回 → 核对通过、确认该地址真能收发后才做 DH 与分配状态 → 伪造源地址的 flood 烧不到 CPU；身份认证仍由后面受保护的消息完成")
add("code", "IKE Phase 1 六变体(L9)        身份保护/匿名  可否认          协商g,p  消息\nsig main        ✓(ID加密)      ✗(proof=签名)    ✓        6\nsig aggressive  ✗(ID明文msg1)  ✗                ✗        3\npk main         ✓              ✓(proof=MAC型)   ✓        6\npk aggressive   ✓              ✓                ✗        3\nsym main/aggr   ✗ / ✗          ✓ / ✓            ✓ / ✗    6 / 3")
add("b", "匿名三变体 = sig main, pk main, pk aggr ｜ 可否认 = 全部 pk 变体（proof 是 MAC 型哈希）；代价 = 购物可抵赖，除非另签名（L9 p27-28）")
add("b", "简化 aggressive 的 MITM：合法用户 C 拿 A 的 g^a 以**自己身份**重开一轮 → 拿到 B 对 g^a 的签名 → 冒充 B 回给 A；**根因 = 签名只绑 DH 值不绑身份** → 修：[g^a, g^b, \"Alice\", \"Bob\"]_signer")
add("code", "简化 aggressive 的 MITM 四步: 1. A→B: \"Alice\",\"Bob\", g^a\n2. C→B: \"C\",\"Bob\", g^a        (C 是系统里的合法用户)\n3. B→C: \"Bob\",\"C\", g^b, [g^a]_Bob\n4. C→A: \"Bob\",\"Alice\", g^c, [g^a]_Bob  ← 重放 B 对 g^a 的合法签名，冒充 Bob")
add("b", "逐行对账: 签名者签的值必须是他**实际收到**的那个 DH 值，否则验证方会拒收")

add("h", "H. SSL：写协议 + 改协议（0809Q4a / 1112Q5b / 1314Q3a / 0910Q7a / 1011Q7）")
add("qa", "「what three security features does SSL provide」/「why can the server not remain anonymous」/「is the revised protocol more susceptible to DoS」/「describe the SSL decryption」")
add("code", "1. A→B: R_A\n2. B→A: Cert_B, R_B\n3. A→B: {S}_B, PRF(K, h(msgs))\n4. B→A: PRF(K, h(msgs))\n5. A→B: Data enc under K      K = h(S, R_A, R_B)")
add("b", "三服务：**服务器认证（默认单向）+ 保密 + 完整性**；网站场景 → **SSL 不是 ESP**（先选家族）")
add("b", "SSL 为什么用证书不用预共享密钥：面向任意陌生网站，不可能给每个「客户端-站点」对预置 K_AB（n(n−1)/2 不可扩展）；客户端只需预置 CA 公钥 → 验陌生站点证书 + 看它签名/解开 {S}_B 证明持私钥")
add("b", "SSL vs IPSec 位置：SSL/TLS 在传输层之上（应用要调用 SSL 库：http vs https，**对应用不透明**）｜ IPSec 在网络层（**对应用透明**，无需改程序）")
add("b", "TLS 1.3 补充（考纲答疑）：规范只定义 **5 个 cipher suite**（全是 AEAD：AES-128-GCM / AES-256-GCM / ChaCha20-Poly1305 / AES-128-CCM / CCM-8，配 SHA-256/384 做密钥派生）；浏览器内置受信任根 CA ≈ **100–200 个** → 误装恶意根 = 任意网站可被伪造（MITM）；服务器证书身份字段 = **DNS 主机名**，邮件证书 = **email 地址**")
add("b", "**Bob 由 msg4 Finished 认证**（证书只负责送密钥）；Finished = 密钥确认 + h(msgs) 防篡改；新连接复用 S = **零次公钥运算**")
add("b", "匿名性：**Cert_B 明文 → 藏不住**；改法：**先匿名 DH**（只发 g^a, g^b）→ K → **{Cert_B}_K**")
add("b", "DoS 判据：**谁先做昂贵运算** + 消息是否自包含；{S‖h(msgs)}_B 挪到 client 第一条 → **匿名盲 flood 烧服务器 CPU**；防御 = 先便宜交换再贵运算")
add("b", "SSL 里的 RSA：解密三步 **c^d → 拆两半 → r = 2nd ⊕ H(1st) → m = 1st ⊕ G(r)**；e=p? No（p|φ=4pq）；e=3 & M<320b → 立方根；|m| ≤ 768（n=1024, r=256），G 输出 |m| 位、H 输出 256 位")
add("code", "SSL 匿名改法: 1. A→B: R_A\n2. B→A: R_B, g^b      ← 不带身份\n3. A→B: g^a          ← 双方算 K = h(g^ab, R_A, R_B)\n4. B→A: {Cert_B, PRF(K, h(msgs))}_K\n5. A→B: PRF(K, h(msgs))\n理由: 窃听者只看到 g^a,g^b 与密文 → 身份不明文走（同 IPSec pk main）\nDoS(≤5句): Yes, more susceptible — {S‖h(msgs)}_B 变成 client 第一条消息，服务器立刻做私钥解密，前面没有廉价交换可过滤/限流；该消息自包含（只需 Bob 公钥）→ 匿名攻击者盲目 flood 烧服务器 CPU；原协议里昂贵解密在 msgs 1-2 之后才有")

add("h", "I. 三消息 KDC 协议五问 + 会话密钥判据（讲义定调 / ex07Q2）")
add("code", "1. A→S: A, B, N_A\n2. S→A: {N_A, B, K_AB, {K_AB, A}_KBS}_KAS\n3. A→B: {K_AB, A}_KBS        (the ticket)\n4. B→A: {N_B}_KAB\n5. A→B: {N_B − 1}_KAB")
add("b", "五问：S→A **Yes**（msg2 带 A 自己的 fresh N_A）｜ S→B **No**（msg3 无新鲜性可验）｜ B→A **Not really**（只有 B 造得出 msg4，但 A 无法验 N_B 新鲜）｜ A→B **Yes**（msg5 回答 fresh N_B）；control = S，explicit")
add("b", "会话密钥判据：**所有随机量都是公开的 → 没建立会话密钥**；修法 = 一方新选 fresh random K′，用长期密钥加密送入（E_K(R_1, K′) / E_K(R_2, K′)）→ fresh **且** secret 缺一不可")
add("b", "KDC 标准五消息（ISO 11770 mech 9 / ex07；2020Q3(d) 的非对称版见下方 J）：M1 A→B: R_B ｜ M2 A→T: R'_A‖R_B‖B ｜ M3 T→A: E_KAT(...)‖E_KBT(...) ｜ M4 A→B: E_KBT(...)‖E_KAB(R_A‖R_B) ｜ M5 B→A: E_KAB(R_B‖R_A) —— **nonce 互换**，否则 B 只是把 M4 原样送回")
add("code", "时间戳 KDC 代转票据 (ex07Q4, 推导): 1. A→T: A, B, T_A\n2. T→A: {T_T‖K‖B}_KAT,  票据 U = {T_T‖K‖A}_KBT\n3. A→B: U, {A‖T_A}_K          4. B→A: {T_A}_K\nT 选 K ⇒ control = T；U 由 A 代转；各步核对对端名 + 时间戳窗口 + 日志；B 收到 {A‖T_A}_K ⇒ A 持 K 且在线; A 收到 {T_A}_K ⇒ B 持 K")
add("b", "混合加密计数：签一次 + E_K(m) 一次 + 每个接收者一次 {K} → **1 次对称 + n 次非对称 + 1 次签名**；强度取最弱环节（56-bit IDEA ≪ 2048-bit RSA → 破 IDEA 约 **10^5 mips-years**）")
add("code", "数字信封 hybrid: 发送方 随机 K → C = E_K(M), 信封 = {K}_B, 签名 = [h(M)]_A → 发 C‖信封‖签名\n接收方 私钥开信封得 K → D_K(C) 得 M → 用 PK_A 验签\n为什么要混合: 对称快但 n(n−1)/2 把钥匙难分发；公钥好分发但慢 → 只用公钥包 K（K 比 M 短得多）")
add("b", "密钥层级 master(保护)→KEK→session(数据)；**强度 = 分发它的那把**（56b DES 包 256b AES ⇒ 只有 **2^55**）；用得越勤换得越勤")
add("h", "J. 2020Q3(d) 从零设计：TTP + 只许非对称 + 时间戳（10 分，按题面条件推导）")
add("qa", "「establish a new shared secret key K between Alice and Bob with the help of a third party … only asymmetric mechanisms and timestamps; mutual authentication A↔B; TTP↔Alice mutual, TTP→Bob unilateral; Alice must have key control; no explicit key authentication」")
add("code", "记号: {m}_X = 用 X 公钥加密(只有 X 能开) ｜ [m]_X = 用 X 私钥签名 ｜ T_X = X 的同步时间戳\n假设: 各方已知 PK_T; A、B 持 T 签发的 Cert_A/Cert_B; 时钟同步, 时间戳查窗口 + 记日志")
add("code", "1. A→T: \"A,B\", T_A, [A‖B‖T_A]_A      → T 验签+时间戳 ⇒ 认证 A\n2. T→A: [T_A‖T_T]_T, Cert_B              → A 用 PK_T 验签, 签的是 A 的新鲜 T_A ⇒ 认证 T（T↔A 互认证）\n3. T→B: [B‖T_T]_T, Cert_A                → B 用 PK_T 验签 ⇒ 认证 T（T→B 单向；T 不认证 B）")
add("code", "4. A→B: [A‖B‖T_A2‖{K}_B]_A              → B 验 Cert_A 后验签 ⇒ 认证 A；{K}_B 只有 B 能开；K 由 A 选 ⇒ key control = A\n5. B→A: [B‖A‖T_B‖T_A2]_B                → A 验签 ⇒ 认证 B（A↔B 互认证）；B 不证明持有 K ⇒ 无 explicit key auth")
add("b", "要点：A 选 K 再用 **B 公钥**封装 = **key transport**（control = A）；freshness 全靠时间戳；不用 nonce、不用对称密钥；T 只做签发与认证，不接触 K")

# ---------------- Q4 ----------------
add("bar", "Q4 · 网络与计算机安全（21 分）")
add("how", "**骨架**：**what**＝是什么机制/类型/模式 ｜ **why**＝安全后果或特征差异（**两边都要写**）｜ **how**＝包格式、配置表、步骤、算式。计算题：**先写公式再代数**；判断题：**先给标准再逐条理由**。")

add("h", "A. IPSec：模式 / AH vs ESP / 封装 / 地址（0809Q4d,e / 0910Q7c,e / 2020Q4a,b / 1112Q5c / 1011Q1a）")
add("qa", "「what mode for host-to-host / host-to-gateway / gateway-to-gateway」/「two differences between AH and ESP」/「show the encapsulation」/「inner and outer addresses」")
add("b", "模式：host-host → **transport**（tunnel 也可）；host-GW → **tunnel**；GW-GW → **tunnel**（整包变载荷）")
add("b", "AH vs ESP 两差异：ESP **加密**载荷，AH **完全不加密**；AH 的 ICV 覆盖 **IP 头不可变字段**（tunnel 时含整个内层头），ESP 的认证只覆盖 **ESP 头+密文+trailer**（不含外层 IP 头）")
add("b", "ESP padding 两目的：把载荷补到块长整数倍 + **掩盖真实载荷长度**（弱流量保密）；transport 比 tunnel 省带宽（不加新 IP 头）")
add("code", "只认证 → AH+transport:  [IP][AH][data]\n认证+保密 → ESP+tunnel: [new IP][ESP hdr][Enc(old IP+data)][trailer][auth]\n只许 transport 两者都要 → [IP][AH][ESP hdr][encr data][trailer][auth]")
add("b", "隧道地址：**内层 = 原主机**（A→B，受保护）；**外层 = 隧道两端**（网关接口）；host-host tunnel 内外同址")
add("b", "多网关：**内层永远是 1.1.1.23→8.8.8.72**；每过一台网关剥一层加一层")
add("code", "嵌套隧道(1011Q): [IP_GW1][ESP][ [IP_GW2][ESP][ [IP_A→B][data] ] ] ]   ← 内层原包不动，每过一台网关包一层外层 IP + ESP")

add("h", "B. DoS / DDoS（2020Q4c）")
add("b", "DoS = 第三方阻断授权使用 → 破坏 **Availability**；两类：**bandwidth**（flood / smurf 放大）+ **state**（SYN / 磁盘 / 锁定）")
add("b", "DDoS = **协调的僵尸网络多源** → 更难追查与过滤；协议级不对称 = 攻击者成本极低 / 受害者算力昂贵")
add("b", "DoS 防御：防火墙 + IDS、流量监控与阈值告警、速率限制、CDN/清洗中心、冗余备份；核心概念 = **资源放大**（攻击者便宜、受害者贵）")

add("h", "C. 恶意代码：按行为定类型（1314Q1a,c / 2020Q5 / 0809Q5e / 0910Q8c）")
add("qa", "「identify the type of malicious program」/「one difference between worm and bacteria」")
add("b", "决策树：复制自己吗？走网络 → **worm**；感染文件 → **virus**；只在本机开副本 → **bacteria**")
add("b", "不复制 → 秘密入口 → **trapdoor/backdoor**；日期/条件触发 → **logic bomb**；伪装+隐藏功能 → **trojan**（spyware 属此）")
add("b", "**类型看怎么传播，payload 不改类型**（wannaCry 仍是 worm）；差异题**两边都要写**：worm 过网络 / bacteria 只本机；virus 需宿主 / worm 独立自传播")
add("b", "病毒/蠕虫四阶段：**休眠 → 传播 → 触发 → 执行**；防御：防火墙、及时打补丁、防毒软件、陌生附件一律当可疑")

add("h", "D. 口令文件八法 + salt（1314Q1b / 0910Q8d / 0809Q5b / 2020Q5）")
add("qa", "「List which of the methods are secure against (precomputed) dictionary attack」/「how many dictionary entries」")
add("b", "**剥盐三问**：① s 能被剥掉吗（s 当 E 的 key → D_s(y)=pw；H(s) 被异或 → XOR 抵消）② 剥掉后剩无盐 pw / 无盐 H(pw) → **通用预计算表可跨用户复用** ③ 剥不掉 → 只能 per-user 重算 → 安全")
add("b", "1314 卷：安全 **i, ii, v, vii, viii**；不安全 **iii, iv, vi**（ii 安全因 salt 在单向 hash **里面**，异或对象是 pw 不是 s）")
add("b", "0910 卷：安全 1,5,7,8；不安全 2,3,4,6（差别只在 ii：0910 的 2 = H(s)⊕pw 不安全）")
add("b", "0809 卷变体（0809Q5b）：y = h(password, s) 把 h 改成 **MAC → 仍安全**——salt 变成 MAC 的 key，MAC 无逆，不能像 E(s, password) 那样 D_s(y) 剥壳；s 每用户随机 → 只能 per-user 重算。^^先读题干记号：0809 的 MAC(M, K) 消息在前、密钥在后^^")
add("b", "salt 字典：公开 salt → 总表 = 密码空间 × 2^|s|；保密 salt → 表一样大，但**每次试一个候选要试全部 salt**（×2^|s|）")
add("b", "为什么要 salt（0708Q / L8 / 2020Q5）：① 预计算表按用户作废（每个 salt 一张表）② 相同口令不同用户存值不同 → 看不出谁共用口令")

add("h", "E. 三因素 / 2FA / QR 复制 / 防钓鱼（2020Q5）")
add("qa", "「Give your own example of two-factor authentication」/「what security assumption does this attack break」/「how to resist phishing」")
add("b", "**know**（口令/PIN）/ **have**（卡、手机 OTP、token）/ **are**（生物特征）；**OTP = HAVE 不是 ARE**；2FA = 泄一个不等于进；认证 = 你是谁，授权 = 你能干什么")
add("code", "OTP 两型（L8 原话 must explain both; K 只存 token 与服务器）: ① 挑战-应答 — 服务器发 R → 用户把 R(+PIN) 输入 token → token 显示 H(R, K) → 服务器用自己存的 K 重算比对 ⇒ 认证「持有 token + 知道 PIN」(两因素)\n② TOTP — token 算 H(T, K), T = Unix 时间 ÷ 30（30 秒一换）; 需时钟同步 ⇒ 只认证「控制着 token」, 捡到就能用")
add("b", "QR 被复制：破坏的假设 = **「持有的凭据证明本人在场」**；修法 = 绑到人（活体生物 / PIN / 不可复制设备属性）")
add("b", "防钓鱼：**一次性凭据**（OTP / 挑战应答）+ 第二因素 HAVE；钓到的 OTP 重放时已过期；静态口令钓一次用一辈子")
add("b", "钓鱼定义：冒充可信实体（邮件引到假网站）诱取信息或诱导动作 = 社会工程；变种：常规（广撒网）/ 鱼叉 spear（针对个人或组织，高度定制）/ 鲸钓 whaling（高管）/ 克隆（复制受害者收过的真邮件、换链接或附件）")
add("b", "L8 讨论点（Revision 点名，推导）：**partial password entry** = 每次只输入口令的随机子集（服务器预存各位置组合的哈希）→ 肩窥/键盘记录一次拿不到完整口令；**dual password** = 两组独立口令分开输入校验 → 单次钓鱼只骗到一组")

add("h", "F. 防火墙 / ACL / 扫描（1112Q6 / 0910Q8a / 0304Q1a,b / 0809Q5c,d）")
add("qa", "「Construct an ACL」/「common purpose of ACK scan and Firewalk」/「can packet filtering solve all intrusions」")
add("b", "三型：包过滤（网络层最快、无状态、看不见数据）/ 状态化（+连接表、**挡 ACK scan**）/ 应用代理（应用层、重建包、深过滤、藏内网、最慢）")
add("b", "第四型：**个人防火墙** = 只保护单机或家庭小网，可用包过滤/状态化/代理任一实现")
add("b", "**包过滤不能解决全部入侵**：不看内容、不看状态、允许端口上的攻击照过")
add("b", "ACK scan + Firewalk = 探测防火墙放行哪些端口；状态化防火墙：孤儿 ACK 被丢；**TTL = 跳数+1**（1112: 3 跳→4）；代理重建包 TTL 重置 → Firewalk 打瞎")
add("code", "ACL 四步: 出站行 → 回程行(Outside|Inside|svcPort|>1023|TCP|ACK) → 内网行 → deny\nACK 只放行内部发起连接的回包；内网服务不需回程行")
add("code", "0910Q8(a) 范例（≤4 行，默认 deny）:\nAllow | Inside  | Outside | Any | 443 | TCP | Any\nAllow | Outside | Inside  | 443 | >1023 | TCP | ACK\nAllow | Inside  | Inside  | Any | 80  | TCP | Any\nAllow | Inside  | Inside  | Any | 22  | TCP | Any")
add("b", "摆放：**对外可达服务（web、RAS）→ DMZ**（内层防火墙之外）；VPN 网关取代拨号 RAS：本地 ISP 拨号 + 加密隧道")
add("b", "0304Q1(a) 答法：web server 放 **DMZ**（能被外层防火墙保护、又在内层防火墙之外，被攻破也不能进内网）；RAS 同样放 DMZ（拨入用户不可信）")
add("b", "0304Q1(a)(ii) 过滤表：外层 Allow | Outside | Bastion(200.205.95.12) | Any | 443 | TCP | Any；内层放行 内→外 80/443 + 其 ACK 回程(>1023) 与 内→边界 的 TCP；其余 deny")
add("b", "WEP 三条错：**IV 24 位会重复 → 同一密钥流** → 密文 XOR 得明文；**首字节恒为 0xAA**；CRC-32 是校验和不是 MAC → 可伪造")
add("b", "WEP → WPA → WPA2：RC4+静态 40b+CRC32 ｜ RC4+TKIP+动态 128b+Michael ｜ AES-CCMP+会话密钥+CBC-MAC")
add("b", "3G 六条修的是 GSM 六个病：假基站→互认证；无完整性→IK；密钥重用→每会话新钥；triplet 重放→SQN；A5 弱→AES；只加密到 BS→到 BSC")

add("h", "G. GSM / WEP（0910Q9a-d / 1314Q5c / 1112Q5a / 1011Q1b）")
add("qa", "「which parties know Ki」/「purpose of SRES」/「bit lengths」/「probability an active adversary guesses SRES」/「WEP authentication algorithm」")
add("b", "Ki 只在 **SIM 和 AuC**；BS 只拿 triplet (RAND, XRES=A3(RAND,Ki), Kc=A8(RAND,Ki))；空口 A5(Kc)；IMSI 一次性 → TMSI")
add("b", "**SRES = 32 bit（回应，会被猜）/ RAND = 128 bit（挑战，防重放）**；猜中概率 **2^−32**；active 攻击者可反复交互 → 在线穷举约 **2^32 次**（不是 2^128 离线打 Ki）")
add("b", "SRES 的作用：证明 SIM 持有 Ki 而**从不传输 Ki**；active = 能发消息 + 看得到回应（**有反馈 → 在线**）；passive = 只旁听（离线）")
add("b", "3G 修六条：**双向认证 / 消息认证(IK) / 密钥不复用 / 无三元组重放(SQN) / AES(CK+IK 各 128b) / 加密到 BSC**；GSM+3G 共同目标 = 用户认证 + 空口保密 + 身份匿名")
add("b", "WEP = **RC4 + 静态 40 位手写密钥 + CRC-32**（线性可伪造）+ 24 位 IV 明文；2001 被破：IV 重复 → 同一密钥流，1st 明文字节恒为 0xAA")
add("b", "WEP 弱 IV（FMS）：特定 IV 取值下 RC4 输出前几字节与密钥首字节强相关 → 收集足够多「弱 IV」帧即可**逐字节**推出 40 位密钥（几分钟到几小时）；加上 CRC-32 线性可伪造 + 静态密钥不换 → 保密与完整性同时失效")
add("b", "WEP 共享密钥认证（0304Q）为何不安全：BS 发明文挑战 n，站回 **n ⊕ k** → 窃听一次即 **k = response ⊕ n**，之后可冒充")
add("b", "GSM 匿名（L9 p49）：IMSI 只在首次识别用 → 之后 TMSI，TMSI 频繁更换且加密发送 → **not a strong form of anonymity, but sufficient for most uses**；对 eavesdropper 基本成立，对 service provider 不成立（它持 Kc；L9 p48 提问，推导）")
add("code", "IV 重用: KS = C′ ⊕ M′;  M″ = C″ ⊕ KS = C″ ⊕ C′ ⊕ M′\nWPA = RC4+TKIP+动态128b+Michael ｜ WPA2 = AES-CCMP+会话密钥+CBC-MAC")

add("h", "H. GSM 改互认证（1112Q5a，8 分设计题）")
add("qa", "「Consider the GSM security protocol … modify it so that the network is also authenticated to the mobile」")
add("code", "M→BS: R_M (128-bit nonce)\nBS→M: h(Kc, R_M) (64-bit)\nM 用自己的 Kc 验（Kc = A8(RAND,Ki)）")
add("b", "原 GSM 两个前提让**假基站**成立：BS 从不被认证 + 加密可被要求关闭；本题改的是第一条 → 挑战-响应互认证")
add("b", "新参数必须标 bit 长度（R_M 128 bit、回应 64 bit）；Kc = A8(RAND,Ki)，与 R_M 无关")
add("b", "3G 做法：把互认证 + 消息认证密钥 IK 一起进协议")
add("code", "GSM 改互认证(整段可抄): 1. M→BS: IMSI | 2. BS→AuC: IMSI | 3. BS←AuC: RAND, XRES, Kc\n4. M←BS: RAND | 5. M→BS: SRES, R_M (128-bit fresh nonce)\n6. M←BS: SRES2 = MAC(Kc, R_M) (64 bit)\n理由: M 用自己的 Kc=A8(RAND,Ki) 验 SRES2，只有掌握 Kc 的真网络才算得出 ⇒ 假基站无法应答 ⇒ 互认证；R_M 每会话新鲜 ⇒ 旧 (R_M,SRES2) 不可重放")

# ---------------- Q5 ----------------
add("bar", "Q5 · 安全工程（8 分）· 开放设计题")
add("how", "**骨架**：**what**＝资产 + 威胁 ｜ **why**＝缺哪个安全服务 ｜ **how**＝机制 + 怎么建立 + 怎么确认 + 残余风险。")
add("code", "服务 ← 威胁 ← 机制 ← 算法（答题顺序: 担心什么 → 保护目标 → 怎么实现 → 具体实现）\n保密 confidentiality ← 数据泄露 ← 加密 ← AES / RSA\n完整性 integrity ← 篡改 ← MAC 或数字签名 ← HMAC-SHA256 / RSA 签名\n不可否认 non-repudiation ← 抵赖 ← 数字签名（起源 + 交付两方向；交付需 TTP/流程）← RSA/DSA + 证书\n可用性 availability ← DoS ← 冗余 / 限流 / 备份\n实体认证 entity authentication ← 冒充 ← 认证协议（freshness + 数据来源认证）\n来源认证 data origin authentication ← 伪造 ← MAC 或签名\n访问控制 access control ← 非法访问 ← 访问控制矩阵 / ACL")
add("code", "英文骨架: The assets are …; the threats are …; the required security services are … (confidentiality, integrity, authentication, non-repudiation, availability); the mechanisms are …, established by …, and confirmed by …; the residual risks are ….")
add("b", "可用与追责（工程题常漏）：限流、冗余、备份、恢复演练 → availability；保护日志（时间、主体、请求号、批准与决策）→ accountability；认证 = 核实身份，授权 = 决定能否读写；共享密码削弱个人归属")
add("b", "支付卡例：威胁 = 盗刷；服务 = 认证 + 完整性 + 不可否认；机制 = 卡私钥签名 + 证书（CA 签）+ 终端存银行 CA 公钥验签 + 密钥管理（银行侧共享对称密钥，终端→银行）+ 通道 TLS")
add("b", "「哪个方案更好」→ 先说**缺哪个服务**（多半是新鲜性：可记录可重放）→ 补法：每次带 fresh nonce / 时间戳")
add("b", "口令：**存 hash 不存 encrypt**，要加盐 + 慢函数")
add("b", "密钥/口令放哪（讨论点）：**HSM**（硬件安全模块：防篡改、密钥不出模块、有备份）或 secure memory 优于数据库明文/可逆加密；口令只存 salted slow hash")
add("b", "SSL stripping（降级）：中间人把页面里的 https 链接改回 http，让用户明文登录 → 防：**HSTS**（浏览器记住「此站只走 https」）")
add("b", "^^不会就写：相关机制 + 服务名 + 假设；绝不空着（空 = 0 分，部分给分）^^")

# ============================== 渲染 ==============================
def build_paras():
    out = []
    for kind, text in BLOCKS:
        if kind == "title":
            out.append(p(runs(text, base_sz=19, base_color="FFFFFF"),
                         shd=NAVY, line=220, before=0, after=30, keep_next=True))
        elif kind == "bar":
            out.append(p(runs(text, base_sz=16, base_color="FFFFFF"),
                         shd=NAVY, line=200, before=30, after=20, keep_next=True,
                         bdr="<w:pBdr><w:bottom w:val=\"single\" w:sz=\"8\" w:space=\"1\" w:color=\"FFFFFF\"/></w:pBdr>"))
        elif kind == "how":
            out.append(p(runs(text), shd=YELLOW, line=LINE, before=0, after=25,
                         bdr=bdr(YBRD, 4, 18), keep_next=True, keep_lines=True))
        elif kind == "h":
            out.append(p(runs(text, base_color=NAVY), line=160, before=18, after=10, keep_next=True))
        elif kind == "qa":
            out.append(p(runs("▸ " + text, base_color=BROWN, italic_all=True),
                         line=LINE, before=12, after=0, keep_next=True, keep_lines=True))
        elif kind == "b":
            out.append(p(runs("\u00b7 " + text), line=LINE, left=115, hanging=115))
        elif kind == "plain":
            out.append(p(runs(text), line=LINE, after=20))
        elif kind == "code":
            lines = text.split("\n")
            for k, ln in enumerate(lines):
                out.append(p(runs(ln, mono=True), shd=GREY, line=LINE,
                             left=115, hanging=0,
                             bdr=("<w:pBdr><w:left w:val=\"single\" w:sz=\"12\" w:space=\"2\" w:color=\"8899AA\"/></w:pBdr>"
                                  if k == 0 else None),
                             before=(8 if k == 0 else 0), after=(8 if k == len(lines) - 1 else 0),
                             keep_lines=True))
    return "".join(out)


DOCUMENT = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
    'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
    "<w:body>" + build_paras() +
    "<w:sectPr>"
    '<w:pgSz w:w="16838" w:h="11906" w:orient="landscape"/>'
    '<w:pgMar w:top="57" w:right="57" w:bottom="57" w:left="57" w:header="0" w:footer="0" w:gutter="0"/>'
    '<w:cols w:num="5" w:space="0" w:equalWidth="1"/>'
    '<w:docGrid w:linePitch="160"/>'
    "</w:sectPr>"
    "</w:body></w:document>"
)

STYLES = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    "<w:docDefaults><w:rPrDefault><w:rPr>"
    '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1" w:cs="Times New Roman"/>'
    '<w:sz w:val="14"/><w:szCs w:val="14"/><w:spacing w:val="-10"/>'
    "</w:rPr></w:rPrDefault>"
    "<w:pPrDefault><w:pPr>"
    '<w:spacing w:before="0" w:after="0" w:line="160" w:lineRule="exact"/>'
    "</w:pPr></w:pPrDefault>"
    "</w:docDefaults>"
    '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
    "</w:styles>"
)

CONTENT_TYPES = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
    '<Default Extension="xml" ContentType="application/xml"/>'
    '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
    '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
    '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
    "</Types>"
)

RELS = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
    '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
    "</Relationships>"
)

DOC_RELS = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
    "</Relationships>"
)

CORE = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
    'xmlns:dc="http://purl.org/dc/elements/1.1/">'
    "<dc:title>CS5285 \u671f\u672b\u8003\u573a\u901f\u67e5</dc:title>"
    "<dc:creator>ZhuangZhanquan 60209978</dc:creator>"
    "</cp:coreProperties>"
)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", CONTENT_TYPES)
    z.writestr("_rels/.rels", RELS)
    z.writestr("word/document.xml", DOCUMENT)
    z.writestr("word/_rels/document.xml.rels", DOC_RELS)
    z.writestr("word/styles.xml", STYLES)
    z.writestr("docProps/core.xml", CORE)

n_chars = sum(len(t) for _, t in BLOCKS)
print("blocks:", len(BLOCKS), "| chars:", n_chars, "| file:", OUT, os.path.getsize(OUT), "bytes")

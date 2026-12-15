# -*- coding: utf-8 -*-
"""Build CS5285 final cheat sheet v3 as a DOCX (raw OOXML, no deps).
Layout: A4 portrait, 1 sheet double-sided (2 pages), 5 columns,
7.5pt (六号) 微软雅黑/Arial, fixed line spacing 8pt, condensed 0.5pt,
margins 0.1 cm, column spacing 0.5 char.
"""
import zipfile, html, os, sys

OUT = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet\CS5285_期末考场速查_v3.docx"

SZ = 15          # half-points -> 7.5pt
LINE = 160       # twentieths of a point -> 8pt exact
NAVY = "1A3D5C"
LBLUE = "D7E3EE"
YELLOW = "FFF6D8"
YBRD = "C9A93A"
GREY = "F2F4F6"
RED = "C00000"
GREEN = "1E6B33"


def esc(t):
    return html.escape(t, quote=False)


def runs(text, base_sz=SZ, base_color=None, mono=False, bold_all=False):
    """mini markup: **bold**, //italic//, ^^red^^"""
    out = []
    i = 0
    bold, color, ital = bold_all, base_color, False
    buf = []

    def flush():
        if not buf:
            return
        rpr = ["<w:rPr>"]
        if mono:
            rpr.append('<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1"/>')
        else:
            rpr.append('<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1"/>')
        if bold:
            rpr.append("<w:b/>")
        if ital:
            rpr.append("<w:i/>")
        if color:
            rpr.append('<w:color w:val="%s"/>' % color)
        rpr.append('<w:sz w:val="%d"/><w:szCs w:val="%d"/>' % (base_sz, base_sz))
        rpr.append('<w:spacing w:val="-10"/>')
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
add("title", "CS5285 期末考场速查 · A4 一页正反 · 六号字 5 栏 · **蓝条=考题分区 / 黄框=答题顺序 / 红字=踩过的坑 / 等宽=照抄的英文**")
add("plain", "**先认题，再动笔**：见「identify the flawed one」→ 先跑组合方案两问；见「which is secure against」→ 剥盐三问；见「probability」→ 分清单次成功率 vs 总工作量；见「modify this protocol」→ 协议五步；见「give the equations」→ 只写加密侧；见「explain why」→ 写**安全后果**不写现象。")

add("bar", "Q1 · 对称加密（25 分）")
add("how", "**怎么答**：① 写出模式的方程 → ② 说清一个 bit 错会坏几块 → ③ 说出攻击 + 谁赢 → ④ 要「推荐」再给建议并证明。")
add("h", "A. 模式与方程（只记加密侧，解密自己 30 秒能推）")
add("b", "**CBC**  C_i = E(K, P_i ⊕ C_{i-1}), C_0 = IV；链式 + 自带完整性校验")
add("b", "**CTR**  C_i = P_i ⊕ E(K, IV+i)；并行、无错误传播，但**计数器重用 = 灾难**（密钥流重复）")
add("b", "**OFB**  O_i = E(K, O_{i-1}), O_0 = IV, C_i = P_i ⊕ O_i；无错误传播")
add("b", "**CFB**  C_i = E(K, C_{i-1}) ⊕ P_i；**自同步**（丢块后自己恢复）")
add("b", "**ECB**  C_i = E(K, P_i)；相同明文块 → 相同密文块（模式泄露）")
add("h", "B. 错一个 bit 坏几块（老师爱问）")
add("b", "**CBC**：当前块整块乱 + 下一块对应位翻 1 bit → 共 2 块（比 CTR 差）")
add("b", "**CTR / CFB / OFB**：只坏 1 块；CTR 最干净")
add("b", "通用：**链式依赖 = 错误传播**（C_i 同时进 P_i 和 P_{i+1} 的 D）")
add("h", "C. 自定义模式（老师练习第 1 题，今天练过）")
add("code", "C_1 = IV ⊕ E(K, P_1);   C_i = C_{i-1} ⊕ E(K, P_i)")
add("b", "**弱点两步法**：① 数 C_i 进了几个 D 的肚子 → 错传播几块（这里 2 块，比 CBC 差）② 两块密文 XOR → 拼出 E(K,P_i) 吗？→ 拼得出 = **E(K,P_i) 公开可算** → 明文重复模式像裸 ECB 泄露 + 白送已知明文对")
add("b", "^^弱点必须是安全后果，不能写「慢 / 不能并行」（今天写错过）^^")
add("b", "解密：密文喂进 D 再异或前一块密文（照葫芦画瓢，别背）")
add("h", "D. CBC 第 n 块与篡改")
add("b", "第 n 块只需 **1 次** D 调用；篡改 C_n → C_{n+1}…C_end 链式全乱 → **1 + 2×(end−n)** 次加密")
add("h", "E. 加密 + 认证 组合方案（今天错在这）")
add("b", "**先跑两问**：① M 到底发出去了吗（Bob 能还原吗）② 认证值攻击者能重算吗")
add("b", "E(K,M‖H(M)) ✅ ｜ E(K,M)‖H(E(K,M)) ❌（H 无钥匙，人人能重算）｜ **E(K,H(M)) 单独发 ❌（M 根本没发出去）** ｜ E(K,M)‖E(K,H(M)) ✅（E 要钥匙，剥不掉）")
add("b", "^^两个卷子互为镜像，别套旧结论^^")
add("h", "F. 暴力破解")
add("b", "worst = 空间 ÷ 速率；**avg = 空间 ÷ (2×速率)**；2^56 @10^9/s ≈ 20,000 小时；AES 块 = 128 位")

add("bar", "Q2 · 公钥密码与消息完整性（26 分）")
add("how", "**怎么答**：① 点名困难假设（factoring / DLP）→ ② 写公式 → ③ 完整性题必须说**级别**（检测 / 来源认证 / 不可否认）→ ④ 说清谁能伪造（谁都不行 / 持钥者 / 全体）。")
add("h", "A. RSA")
add("b", "n = pq，φ(n) = (p−1)(q−1)；选 e 使 gcd(e,φ)=1；d = e^(−1) mod φ")
add("b", "加密 C = M^e mod n；解密 M = C^d mod n；签名 S = M^d mod n；验签 M = S^e mod n")
add("b", "安全 = **分解 n**；n ≥ 1024 位（建议 2048）")
add("b", "e = 3 且 M < n^(1/3) → **直接开立方根**（无模约简）")
add("h", "B. ElGamal / Diffie-Hellman")
add("b", "公钥 y = g^x mod p；加密：r 随机, A = g^r, B = M·y^r → C = (A,B)；解密 s = A^(x−1), M = B·s^(−1)")
add("b", "安全 = **DLP**；DH: K = g^(ab) → **只能密钥协商**，不能加密")
add("h", "C. 哈希与三级完整性")
add("b", "三级：检测（偶然损坏）→ 数据来源认证（MAC）→ 不可否认（签名）")
add("b", "生日界：碰撞 ≈ **2^(n/2)**；MD5(128)→2^64；SHA-1(160)→2^80；原像 2^n")
add("b", "MAC tag t 位 → 伪造 **2^(t/2)**（由 tag 长度决定，与密钥长度无关）")
add("b", "★ **H(x) = SHA(MD5‖MD5‖MD5)：内层 MD5 是瓶颈** → 撞一次 MD5 (2^64) → SHA 输入相同 → 必撞 → **2^64**；不是 2^80 也不是 2^192（三段不是独立 bit）")
add("h", "D. MAC vs 签名 / 组合方式")
add("b", "MAC：对称、双方持 K、快、无不可否认性、不能公开验证 ｜ 签名：非对称、慢、可公开验证、可不可否认")
add("b", "**加密+认证 ≠ 认证+加密**；优先 MAC-then-encrypt 或 **AEAD(GCM)**")
add("b", "签过的值是公开的 → **永远别签必须保密的东西**")

add("bar", "Q5 · 安全工程（8 分）· 开放设计题")
add("how", "**五步**：① 资产 + 威胁 → ② 要哪些安全服务（保密 / 完整性 / 认证 / 不可否认 / 可用性）→ ③ 每个服务配一个机制 → ④ 怎么建立 + 怎么确认 → ⑤ 残余风险。")
add("b", "支付卡例：威胁 = 盗刷；服务 = 认证 + 完整性 + 不可否认；机制 = 卡私钥签名 + 证书（CA 签）+ 终端存银行 CA 公钥验签 + 密钥管理（银行侧共享对称密钥，终端→银行）+ 通道 TLS")
add("b", "「哪个方案更好」→ 先说**缺哪个服务**（多半是新鲜性：可记录可重放）→ 给补法：每次带 fresh nonce / 时间戳")
add("b", "口令：**存 hash 不存 encrypt**，要加盐 + 慢函数")
add("b", "^^不会就写：相关机制 + 服务名 + 假设；绝不空着（空 = 0 分，部分给分）^^")

add("bar", "Q3 · 密钥管理与认证（20 分）")
add("how", "**设计协议五步**：① 谁认证谁 ② 验证方发**新鲜挑战** ③ 响应 = 只有对方能做的运算 ④ 把身份 + 方向绑进 tag ⑤ 说清被破坏的是什么（重放 / 反射 / 冒充）+ 怎么修。")
add("h", "A. 对称 C-R 四法（今天只写对 2 个）")
add("code", "1) B→A: N        A→B: MAC(K,N)\n2) B→A: N        A→B: E(K,N)\n3) B→A: E(K,N)   A→B: N          <- 题目给 D 就因为它\n4) B→A: N        A→B: MAC(K,N||\"Alice\")")
add("b", "每个理由两句（照抄）：**the response covers the fresh N and can only be produced by a holder of K**")
add("b", "^^题目若说「让 A 认证 B」→ 箭头镜像（A→B: N，B←A: 响应），身份串换成 \"B\"^^")
add("h", "B. 公钥 C-R 两法")
add("code", "sig:     B→A: R     A→B: [R]_A\ndecrypt: B→A: {R}_A   A→B: R")
add("b", "都**抗反射**（反射 = 对称病）；{X}_A 不证明发送者（人人能公钥加密）→ 挑战要封给响应者")
add("h", "C. 新鲜性 / 防重放 / 防反射")
add("b", "nonce（provider 唯一、无时钟）/ timestamp（时钟同步 + 窗口）/ counter（> n > AB）")
add("b", "防反射：MAC(K,R‖\"Alice\") ≠ MAC(K,R‖\"Bob\")；**不 XOR 密钥与 nonce**（k = resp⊕n 一次泄露就完蛋）")
add("b", "DB 支撑的 C-R：存 h(pw) + 响应 h(pw‖N)；session key 必须 fresh 且**保密**")
add("h", "D. 密钥管理术语")
add("b", "establishment / agreement（双方都没独享控制权）/ transport（选方控制）/ confirmation")
add("b", "**PFS ⇒ DH**（临时 a,b 算 g^(ab)，用完即弃；长期密钥只用来认证）；KDC 中心发长期密钥，KTC 转发")
add("h", "E. 证书与 PKI")
add("b", "Cert = (ID, PK, expiry, Sign_CA)；用**签发者**的公钥验（不是自己的）→ 验证链到根")
add("b", "撤销：CRL（定期发布 → 有 staleness 窗口）/ OCSP（实时 → CA 在线 = 瓶颈 + 单点）")
add("b", "信任模型：Hierarchical / Oligarchy(rogue-CA risk) / PGP=Anarchy / org=Monopoly；恶意 CA 给你的域名签自己公钥的证书")
add("h", "F. IKE Phase 1 —「写协议」（今天的痛点）")
add("code", "1. A→B: g^a mod p, {\"Alice\"}_Bob\n2. B→A: g^b mod p, {\"Bob\"}_Alice, proof_B\n3. A→B: proof_A\nproof = h(g^ab, g^a, g^b, \"ID\")")
add("b", "挑战部分只让对端算 g^ab；响应里的 proof 只有持 secret 的人算得出；R_A/R_B 可删（g^a、g^b 每次随机）→ 它们**就是** nonce")
add("b", "有签名时：法律用户 C 拿 A 的 g^a 以**自己身份**另开一轮 → 拿到 B 对 g^a 的签名 → 冒充 B 回给 A → 根因：**签名只绑 DH 值不绑身份** → 修：签名里放**双方身份 + 两个 DH 值**")
add("b", "6 变体 = 3 机制 × main/aggressive（sym / pk / …）；pk 变体的 proof 是 MAC → **可抵赖**")
add("h", "G. SSL —「写协议 / 改协议」（今天的痛点）")
add("code", "1. A→B: R_A\n2. B→A: Cert_B, R_B\n3. A→B: {S_B, PRF(K, h(msgs))}\n4. B→A: PRF(K, h(msgs))\n5. A→B: Data enc. under K\nK = h(S, R_A, R_B)")
add("b", "「协议被改了，会更糟吗？」→ **DoS**：服务端私钥解密最贵；若客户端第一条消息就带 {X}_B（自含），攻击者拿服务器**公钥**盲 flood 烧 CPU → 修：**先便宜交换，再让服务器做贵的**")
add("b", "SSL 默认 = **只认证服务器**（单向）+ 保密 + 完整性；Cert_B 放明文（不匿名）；msg 4 Finished = 密钥确认")

add("bar", "Q4 · 网络与计算机安全（21 分）")
add("h", "A. GSM / 移动（今天刚练）")
add("b", "Ki 128 位**只存在 SIM 和 AuC**；基础站只拿 triplet (RAND, XRES=A3(RAND,Ki), Kc)")
add("b", "流程：AuC→BS triplet；BS→M: RAND；M→BS: SRES=A3(RAND,Ki)；BS 比对 SRES=XRES；空口用 A5(Kc)；IMSI 一次性 → TMSI")
add("b", "★ **SRES = 32 位**（回应，会被猜）；**RAND = 128 位**（挑战，防重放）→ 短的那个 = 回应")
add("b", "猜中概率 **2^-32**；active attacker 可反复交互 → 在线穷举 ~**2^32 次**（不是 2^128 离线打 Ki）")
add("b", "active = 能发消息 + 看得到回应（**有反馈** → 在线）；passive = 只旁听（无反馈 → 离线）")
add("b", "3G 修：双向认证、独立完整性密钥 IK、密钥不复用、无三元组重放、AEAD")
add("h", "B. 恶意程序")
add("b", "分类轴 = **怎么传播**：需要宿主程序（后门 / 逻辑炸弹 / 木马 / rootkit）/ 宿主无关（蠕虫）")
add("b", "特例：病毒（要宿主文件）、蠕虫（网络自传播）、细菌（本地自复制）；勒索软件是另一轴（加密受害者文件）")
add("h", "C. 口令文件 + 剥盐")
add("b", "存 y = h(pw, s)，s 随机 40 位，**s 不保密**；攻击者能重算字典哈希 → 预制表")
add("b", "**剥盐三问**：① s 能被剥掉吗（s 当可逆 E 的 key → D_s(y)=pw；H(s) 被异或 → XOR 掉）② 剥掉后剩无盐 pw / 无盐 H(pw) → **通用预计算表跨用户复用** ③ 剥不掉 → 只能 per-user 重算 → 安全")
add("b", "★ 八法判定（1314 卷）：**安全 i, ii, v, vii, viii ｜ 不安全 iii, iv, vi**")
add("b", "iii: y⊕H(s)=H(pw) → 无盐哈希；iv: D_s(y)=pw；vi: D_s(y)=H(pw) → 无盐哈希")
add("b", "ii 安全的原因：salt 在单向 hash **里面**，异或对象是 pw 不是 s → 没东西可剥；v: pw 当 key，试一个候选要算 E_pw(s)；vii/viii: **MAC 没有逆** → 剥不掉")
add("h", "D. 三因素 / OTP / 钓鱼")
add("b", "know(password/PIN) / have(card, phone OTP, token) / are(biometric)；2FA = 三选二")
add("b", "**OTP = HAVE 不是 ARE**；认证 = 你是谁，授权 = 你能干什么")
add("b", "C-R OTP：服务器发 R，token 显示 H(R,K)；TOTP = 加时间窗；抗钓鱼 = 绑定来源 / 一次性")
add("h", "E. 防火墙")
add("b", "包过滤（网络层，快、无状态、挡不住 ACK 扫描）/ 状态化（连接表，挡 ACK 扫描）/ 应用代理（重建包，深过滤，慢）")
add("b", "TTL 戏法：包 TTL 到 1 时防火墙回 ICMP → 泄露内部结构 → Firewalk；DF 位也可探测")
add("b", "位置：internet-facing / DMZ / 内部；internal-facing → DMZ")

# ============================== 增补内容 ==============================
def insert_after(marker, blocks):
    for idx, (k, t) in enumerate(BLOCKS):
        if t == marker:
            BLOCKS[idx + 1:idx + 1] = blocks
            return
    raise SystemExit("marker not found: " + marker[:40])


# --- 标题瘦身 + 题型→动作 速查 ---
for i, (k, t) in enumerate(BLOCKS):
    if k == "title":
        BLOCKS[i] = ("title", "CS5285 期末考场速查 v3 · A4 一页正反（6 号字 / 5 栏 / 固定行距 8pt）")
    if k == "plain" and t.startswith("**先认题"):
        BLOCKS[i] = ("plain", "**蓝条**=考题分区 ｜ **黄框**=答题顺序 ｜ **红字**=踩过的坑 ｜ **灰底**=照抄的英文 ｜ 中文=帮你推演，英文=抄进卷子")
        insert_after("**蓝条**=考题分区 ｜ **黄框**=答题顺序 ｜ **红字**=踩过的坑 ｜ **灰底**=照抄的英文 ｜ 中文=帮你推演，英文=抄进卷子", [
            ("h", "题型 → 动作（先认题再动笔，题目变化再大也走这张表）"),
            ("b", "「identify the flawed one / which is flawed」→ 组合方案**两问**（M 发出没 / 认证值能重算吗）"),
            ("b", "「which is secure against (precomputed) dictionary attack」→ **剥盐三问**"),
            ("b", "「what is the probability」→ 先分**单次成功率 vs 总工作量**，再分**在线(有反馈) / 离线**"),
            ("b", "「modify this protocol」→ 协议**五步** + 指出破坏了什么 + 怎么修"),
            ("b", "「give the equations」→ 写**加密侧** + 说错误传播 + 说攻击谁赢"),
            ("b", "「explain why」→ 写**安全后果**（不写现象、不写性能）"),
            ("b", "「identify two problems」→ 服务（保密/完整性/认证/不可否认/新鲜性）+ 机制 + 攻击者能力"),
            ("b", "「compare / which is better」→ 先说**缺哪个服务**（多半是新鲜性）"),
            ("b", "「list which of the methods are secure」→ 先给判定标准，再逐条给理由"),
            ("b", "「what is the purpose of X」→ 一句定义 + 一个用途 + 一个为什么（例：SRES 的作用）"),
        ])
        break

# --- Q1 增补 ---
insert_after("worst = 空间 ÷ 速率；**avg = 空间 ÷ (2×速率)**；2^56 @10^9/s ≈ 20,000 小时；AES 块 = 128 位", [
    ("h", "G. 模式怎么选 + 常见攻击（题目换皮时靠这段）"),
    ("b", "流式/随机访问 → **CTR 或 OFB**；要并行 → CTR/OFB；要自带完整性 → **CBC**；链路会丢包 → **CFB**（自同步）；**永远不要 ECB**"),
    ("b", "IV 要求：**随机、与密钥独立、不可预测**（否则首个明文块泄露，可被选择）"),
    ("b", "三个经典攻击：ECB **模式泄露** ｜ CTR **计数器重用** → 两块明文异或泄露 ｜ CBC **padding oracle** → 解密错误提示泄露明文（别把校验错误返回给攻击者）"),
    ("b", "流密码结构 C = P ⊕ K；one-time pad 用一次就废（两次 K 相同 → C1⊕C2 = P1⊕P2）"),
])

# --- Q2 增补 ---
insert_after("签过的值是公开的 → **永远别签必须保密的东西**", [
    ("h", "E. 哈希三性质 + 几处易混"),
    ("b", "preimage resistance（找 y 使 H(x)=y）｜ second preimage（找 x'≠x 同哈希）｜ collision（找 x≠x' 同哈希）→ 碰撞 2^(n/2)，原像 2^n"),
    ("b", "**签名给不可否认性，MAC 不给**（双方都能造出 MAC）"),
    ("b", "**没有认证的 DH → MITM**（双方都以为在跟对方说话）"),
    ("b", "ElGamal 每次必须用**新随机数 r**；验签 M = S^e mod n 后与原消息比"),
])

# --- Q3 增补 ---
insert_after("SSL 默认 = **只认证服务器**（单向）+ 保密 + 完整性；Cert_B 放明文（不匿名）；msg 4 Finished = 密钥确认", [
    ("h", "H. IKE 六变体 + 三种坏毛病（写协议题的判断依据）"),
    ("b", "变体 = 3 机制 × main/aggressive：sym-main / sym-aggressive / pk-main / pk-aggressive（+ 无认证）"),
    ("b", "**main**：3 条消息、身份用 {ID}_Bob 加密（隐藏身份）；**aggressive**：消息少但**明文暴露身份**，易被 DoS / 离线词典攻击"),
    ("b", "sym 变体 proof = MAC（双方都有 K → **可抵赖**）；pk 变体 proof = 签名 + 身份（可追责）"),
    ("b", "三种坏毛病：① **重放**（freshness: nonce / timestamp / counter）② **反射**（身份写进 MAC：MAC(K,R‖\"Alice\") ≠ MAC(K,R‖\"Bob\")）③ **冒充**（对手拿 A 的 g^a 以自己身份开新会话骗到 B 的签名 → 签名必须绑**双方身份 + 两个 DH 值**）"),
    ("h", "I. SSL 五步各干什么 + 证书链验证"),
    ("b", "1-2 交换随机数（防重放、绑定密钥）→ 3 客户端验证书 + 送 pre-master secret → 4 服务器确认 → 5 用 K 传数据；**K = h(S, R_A, R_B)** 把 pre-master 与双方随机数绑在一起（防混入/降级）"),
    ("b", "Finished = **密钥确认**（双方验证同一个 K）；证书放明文是因为挑战-响应要求服务器证明「我就是证书持有者」"),
    ("b", "证书链验证五步：验签(用**签发者**公钥) → 查有效期 → 查身份/域名 → 逐级到根 → 查 CRL/OCSP"),
    ("b", "会话密钥分发三法：KDC 集中分发（对称）/ 公钥加密分发（谁都能发）/ 预共享；认证 = 你是谁，授权 = 你能干什么"),
])

# --- Q4 增补 ---
insert_after("位置：internet-facing / DMZ / 内部；internal-facing → DMZ", [
    ("b", "GSM 三个算法：**A3** 算 SRES/XRES（认证）、**A8** 算 Kc、**A5** 用 Kc 加密空口流量"),
    ("b", "八法判定有**两套**（老师可能换卷子）：**1314 卷** 安全 i,ii,v,vii,viii；**0910 卷** 安全 1,5,7,8（✗2,3,4,6）→ 差别只在 ii：1314 的 ii = H(s,pw)⊕pw（安全），0910 的 2 = H(s)⊕pw（不安全）"),
    ("b", "strip test 口诀：**s 当 E 的 key → D_s(y)=pw ❌ ｜ H(s) 被 XOR → 抵消 ❌ ｜ 其余 ✅**"),
    ("b", "内部防火墙：internal-facing 的一侧通常放 **DMZ**，别把内外网直接连起来"),
])

# --- 交卷前自检（放最后） ---
BLOCKS.append(("bar", "交卷前 30 秒自检"))
BLOCKS.append(("b", "每问都答了？空着 = 0 分；术语用英文（Confidentiality / Integrity / Authentication / Non-repudiation / Freshness）"))
BLOCKS.append(("b", "公式写全（密钥、模式、参数别省）；说清**谁赢**；说清是**哪个服务**"))
BLOCKS.append(("b", "时间：2 小时 100 分 → Q1 25′ / Q2 30′ / Q3 25′ / Q4 20′ / Q5 10′，最后 10 分钟只检查不新开题"))

# --- 第 2 页内容（框架里真题考过、v3 尚未收录的点） ---
insert_after("流密码结构 C = P ⊕ K；one-time pad 用一次就废（两次 K 相同 → C1⊕C2 = P1⊕P2）", [
    ("h", "H. 其余真题点（背短句）"),
    ("b", "**只解 CBC 第 n 块**：只需 C_{n-1} 与 C_n，**一次 D**（链式 → 不必先解前面的块）；画法 [D] → ⊕ 与 C_{n-1} 侧进"),
    ("b", "**CTR 插块**：n 之后插入 → 新块 + 之后全部移位重算（计数器绑位置）→ 79/80 那个例子 = 22 块"),
    ("b", "**CBC-MAC**：T = E(K, E(K, E(K,m1)⊕m2)⊕m3)，**只取最后一块**；另一类认证 = 数字签名；MAC 快、免 PKI；HMAC(SHA-1)=160b 比 CBC-MAC 快"),
    ("b", "**ECB 两问题**：重复块看得见 + **块拼接不被察觉**；CTR 优于 CBC：并行、随机访问、无填充、密钥流可预计算"),
    ("b", "**IV 翻转**：只影响 P_1 的对应位（P_1 = D(K,C_1) ⊕ IV），块 2+ 不受影响"),
    ("b", "**h(m) 小消息空间**：明文 + 小空间 = 秒破（码本）→ 修：mic = h(IV‖m)，每条换新 IV（给 MAC 加盐）"),
    ("b", "**H(x) = g^x mod p**：有周期（g^(p−1)=1）→ H(x) = H(x+p−1)，弱/强碰撞都不抗；64 位哈希碰撞 2^32 不够用"),
    ("b", "**模式选择**：MAC → CBC（链式）/ 磁盘任意改 → CTR（单块独立）/ 单块小数据低带宽 → ECB（无 IV，单块无模式泄露）"),
])

insert_after("ElGamal 每次必须用**新随机数 r**；验签 M = S^e mod n 后与原消息比", [
    ("h", "F. 完美保密 vs 计算安全"),
    ("b", "**perfect secrecy** = 无界攻击者也学不到任何东西（OTP：随机、与消息等长、只用一次）；**computational** = 算力上不可行（AES）"),
    ("b", "公钥加密 {X}_A **不证明发送者**（人人能加密）→ 挑战要封给响应者 {R_A}_B"),
    ("b", "签过的值是公开的 → **会泄露**（含会话密钥）→ 会话密钥必须 fresh **且** secret"),
])

insert_after("会话密钥分发三法：KDC 集中分发（对称）/ 公钥加密分发（谁都能发）/ 预共享；认证 = 你是谁，授权 = 你能干什么", [
    ("h", "J. 密钥管理其余真题点"),
    ("b", "五术语：**establishment** / control（谁**选**了这个值）/ agreement（共同决定 → control = nobody）/ transport（选方有 control）/ confirmation（对方已持有）；implicit = K 没用上，explicit = K 出现在消息里"),
    ("b", "**PFS ⇒ DH**：会话密钥 = 临时 a,b 算出的 g^(ab)（用完即弃）；**绝不能用长期密钥传会话密钥**；签名/加密只用来认证 DH 值"),
    ("b", "**DH 的 MITM**：Trudy 换掉两边值，与 A 共享 g^(au)、与 B 共享 g^(tb) → 修：签名/认证 DH 值；小阶参数 → 密钥空间极小"),
    ("b", "**KDC vs KTC**：KDC 中心生成（control = TTP）；KTC 中心转发、控制权在 A（transport）；每条约束都要满足，新密钥 = 长期密钥下的新随机数 或 DH"),
    ("b", "**证书验证顺序**：用**签发者**公钥验签 → 查有效期 → 链到根 → 查撤销；证书公开 → **出示者还要证明自己持有私钥**"),
    ("b", "**PGP 合法性**：trusted/X + usually/Y ≥ 1（2/3 + 2/5 = 16/15 ✓）；自己的键 / 自签 / 达阈值"),
    ("b", "**hybrid 加密**：签一次 + E_K(m) 一次 + 每个接收者一次 {K} → 1 次对称 + n 次非对称（+1 签名）"),
    ("b", "**密钥层级**：master(保护) → KEK → session(数据)；强度 = 分发它的那把（56 位 DES 包 256 位 AES ⇒ 2^55）"),
    ("b", "**Needham-Schroeder 五问**：S→A yes（N_A 用 KAS 保护）/ S→B no / B→A \"not really\"（只有 B 能造 msg4，A 无法验 N_B 新鲜）/ A→B yes（msg5 回答新 N_B）；control = S，explicit"),
    ("b", "**会话密钥判断**：没有会话密钥 ⇔ 全部随机量都是公开的 → 修：fresh random K′ 用长期密钥送（E_K(R_1, K′)）；fresh **且** secret 都要"),
    ("h", "K. 网络协议其余真题点（IPSec / SSL / IKE）"),
    ("b", "**IPSec 模式 ↔ 连接类型**：host-host → transport（也可 tunnel）；host-GW → tunnel；GW-GW → tunnel（整个原包变载荷）"),
    ("b", "**AH vs ESP**：AH 认证**含 IP 头**（不可变字段；tunnel 时含整个内层头），**不保密**；ESP 加密载荷，认证覆盖 ESP 头 + 密文 + trailer（**不含外层 IP 头**）"),
    ("b", "**封装**：只认证 → AH+transport [IP][AH][data]；认证+保密 → ESP+tunnel [new IP][ESP][Enc(old IP+data)][auth]（原头在密文里）；两者都要 transport → [IP][AH][ESP][encr data][trailer][auth]"),
    ("b", "**隧道地址**：内层 = 原始主机地址（受保护）；外层 = 隧道两端（网关接口）；多 SGW 嵌套 = 每跳剥一层加一层"),
    ("b", "**SSL 三服务**：默认 = **只认证服务器** + 保密 + 完整性；网站场景选 SSL 而不是 ESP（先看业务）"),
    ("b", "**SSL 不匿名**：Cert_B 是明文 → 改法：先匿名 DH（只发 g^a, g^b）→ K → {Cert_B}_K"),
    ("b", "**SSL 里的 RSA**：c = m^e → 解密得带填充的块 → r = 2nd ⊕ H(1st) → m = 1st ⊕ G(r)；e = p? NO（p 整除 φ=4pq）；e = 3 且 M < 320bit < n^(1/3) → 直接开立方根"),
    ("b", "**IKE 性质题**：sig main > sig aggr（身份保护 + 协商 g,p）；匿名性 = sig main / pk main / pk aggr（**sym main 不算**，IP 会暴露身份）；可否认性 = pk 变体（proof 是 MAC 不是签名）"),
    ("b", "**DoS**：第三方阻断授权使用 → 可用性；bandwidth（flood/smurf）+ state（SYN/disk/lockout）；DDoS = 协调的僵尸网络，更难追查"),
    ("b", "**SSL 细节**：Bob 对 Alice 的认证靠 **msg 4 Finished**（证书只负责送密钥）；Finished = 密钥确认 + h(msgs) 防篡改；新连接复用 S，零公钥运算"),
])

insert_after("3G 修：双向认证、独立完整性密钥 IK、密钥不复用、无三元组重放、AEAD", [
    ("b", "**GSM 改互认证（8 分设计题模板）**：M→BS: R_M(128b)；BS→M: h(Kc, R_M)(64b)；M 用自己的 Kc 验（Kc = A8(RAND,Ki)）"),
    ("b", "**3G 修了六条**：双向认证 / 消息认证(IK) / 密钥不复用 / 无三元组重放(SQN) / AES(CK+IK 各 128b) / 加密到 BSC；GSM+3G 共同目标 = 用户认证 + 空口保密 + 身份匿名(IMSI)"),
    ("b", "**WEP 四条**：RC4 + 静态 40 位手写密钥 + CRC-32（线性、可伪造）+ 24 位 IV 明文；2001 被破：IV 会重复 → 同一密钥流 → 密文 XOR 得明文"),
    ("b", "**WEP IV 重用算式**：KS = C′⊕M′；M″ = C″⊕KS = C″⊕C′⊕M′"),
])

insert_after("内部防火墙：internal-facing 的一侧通常放 **DMZ**，别把内外网直接连起来", [
    ("b", "**WEP / WPA / WPA2**：RC4+静态40b+CRC32 ｜ RC4+TKIP+动态128b+Michael ｜ AES-CCMP+会话密钥+CBC-MAC"),
    ("b", "**口令空间**：space = ∏choices；无反馈 avg = space/(2×rate)；**逐字符反馈** avg = len×α/2（8×62/2 = 248 次）"),
    ("b", "**salt 字典大小**：s 公开 → 总表 = 密码空间 × 2^|s|；s 保密 → 表一样大，但每次猜测成本 ×2^|s|（要试所有 salt）"),
    ("b", "**ACL 三步**：出站行 → RETURN 行（Outside|Inside|svcPort|>1023|TCP|ACK）→ 内网行 → deny；ACK = 只回内部发起连接的包"),
    ("b", "**防火墙局限**：包过滤不看内容、不看状态 → 允许端口上的攻击照样过；代理型会重建包、TTL 重置 → Firewalk 打盲"),
    ("b", "**DMZ / VPN**：对外服务（web、RAS）放 DMZ（内外防火墙之间）；VPN 网关取代拨号 RAS：本地 ISP 拨号 + 加密隧道"),
    ("b", "**计算速查**：碰撞 2^(n/2) / 原像 2^n / MAC 伪造 2^(t/2)（只看 tag，与密钥无关）"),
    ("b", "**手撕 RSA**：φ=(p−1)(q−1) → e = min{e>1 : gcd(e,φ)=1} → d：e·d ≡ 1 (mod φ) → 验算 e·d = k·φ + 1"),
    ("b", "**DLP / ElGamal 手算**：列 g^i mod p 表；x = log_g(y)；s = A^x；M = B·s^(−1) mod p"),
    ("b", "**e = 3 且 n ≡ 2 (mod 3)**：{p,q} mod 3 = {1,2} → 3 | φ(n) → gcd(e,φ)=3 → **不存在 d**"),
    ("b", "**RSA 固定点**：M ≡ 0/±1 (mod p 且 mod q) → 3×3 = 9 个（含 0）；签名只依赖 M mod n → m ± kn 同签名"),
])

insert_after("**RSA 固定点**：M ≡ 0/±1 (mod p 且 mod q) → 3×3 = 9 个（含 0）；签名只依赖 M mod n → m ± kn 同签名", [
    ("bar", "英文句式库（写句子直接抄，考试是英文）"),
    ("h", "开场 / 定义"),
    ("b", "The purpose of X is to ...  ｜  X is used to provide the security service of ...  ｜  A secure scheme must satisfy the following: (1) ... (2) ..."),
    ("b", "X is an important component of Y because ...  ｜  X provides <confidentiality / integrity / data-origin authentication / non-repudiation>."),
    ("h", "说攻击 / 说为什么不行"),
    ("b", "An attacker can mount a <replay / reflection / man-in-the-middle / dictionary / brute-force> attack by ...  ｜  This scheme is vulnerable to X because ..."),
    ("b", "The attacker knows ... but cannot ... without knowing K.  ｜  The security of the scheme relies on the hardness of the <factoring / discrete logarithm> problem."),
    ("b", "Since N is fresh, a captured response cannot be replayed in a later session.  ｜  The main drawback of X is that ...  ｜  X is preferable to Y because ..."),
    ("b", "It does not provide non-repudiation, because both parties hold the same symmetric key."),
    ("h", "改协议（问 modify 时照抄）"),
    ("b", "To fix this, we modify the protocol so that ...  ｜  We append a fresh nonce R to message n, so that ..."),
    ("b", "We bind the identity of X into the tag, i.e., MAC(K, R || \"X\"), which prevents reflection.  ｜  The cost of this modification is ..."),
    ("b", "Therefore, the protocol achieves mutual authentication and is secure against replay and reflection."),
    ("h", "数字与概率"),
    ("b", "The probability of guessing the value correctly is 2^-n.  ｜  The expected number of trials is 2^n / (2 x rate).  ｜  The effort for the attacker is about 2^32 online attempts."),
    ("b", "Since the key is n bits long, an exhaustive search requires 2^n operations.  ｜  On average the attacker needs half of the key space, i.e. 2^(n-1)."),

    ("bar", "中英术语速查（脑中想中文 → 落笔写英文）"),
    ("b", "**服务**：保密 confidentiality ｜ 完整性 integrity ｜ 数据来源认证 data-origin authentication ｜ 不可否认性 non-repudiation ｜ 可用性 availability ｜ 新鲜性 freshness"),
    ("b", "**身份**：认证 authentication ｜ 授权 authorization ｜ 冒充 masquerade ｜ 重放 replay ｜ 反射 reflection ｜ 中间人 man-in-the-middle ｜ 凭据 possession"),
    ("b", "**密钥**：对称密钥 symmetric key ｜ 公钥 public key ｜ 私钥 private key ｜ 会话密钥 session key ｜ 长期密钥 long-term key ｜ 密钥协商 key agreement ｜ 密钥传输 key transport ｜ 密钥建立 key establishment ｜ 前向保密 forward secrecy ｜ 一次性令牌 one-time password"),
    ("b", "**密码**：分组密码 block cipher ｜ 流密码 stream cipher ｜ 一次性密码本 one-time pad ｜ 密钥流 keystream ｜ 初始化向量 IV ｜ 计数器 counter ｜ 填充 padding ｜ 加密模式 mode of operation"),
    ("b", "**完整性**：消息认证码 MAC ｜ 数字签名 digital signature ｜ 散列 hash ｜ 原像 preimage ｜ 二次原像 second preimage ｜ 碰撞 collision ｜ 生日界 birthday bound ｜ 带密钥的散列 keyed hash ｜ AEAD"),
    ("b", "**模式**：模式泄露 pattern leak ｜ 错误传播 error propagation ｜ 自同步 self-synchronizing ｜ 填充谕示攻击 padding oracle ｜ 计数器重用 counter reuse ｜ 模式选择 mode selection"),
    ("b", "**口令文件**：加盐 salted ｜ 盐 salt ｜ 预计算字典攻击 precomputed dictionary attack ｜ 剥离 strip ｜ 字典 dictionary ｜ 反馈 feedback ｜ 逐字符反馈 per-character feedback"),
    ("b", "**公钥**：分解 factoring ｜ 离散对数 discrete logarithm (DLP) ｜ 模数 modulus ｜ 欧拉函数 φ(n) ｜ 陷门 trapdoor ｜ 单向函数 one-way function ｜ 平方剩余 quadratic residue"),
    ("b", "**PKI**：证书 certificate ｜ 证书链 certificate chain ｜ 撤销 revocation ｜ 证书撤销列表 CRL ｜ 在线证书状态协议 OCSP ｜ 信任模型 trust model ｜ 根 CA root CA ｜ 密钥分配中心 KDC ｜ 密钥传输中心 KTC ｜ 信任锚 trust anchor"),
    ("b", "**攻击**：窃听 eavesdropping ｜ 流量分析 traffic analysis ｜ 选择明文 chosen-plaintext ｜ 已知明文 known-plaintext ｜ 仅密文 cipher-text only ｜ 降级 downgrade ｜ 拒绝服务 DoS ｜ 放大 amplification ｜ 中继 relay ｜ 侧信道 side channel ｜ 回滚 rollback ｜ 中继攻击 relay attack"),
    ("b", "**恶意代码**：病毒 virus ｜ 蠕虫 worm ｜ 细菌 bacteria ｜ 木马 trojan ｜ 后门 backdoor ｜ 逻辑炸弹 logic bomb ｜ rootkit ｜ 勒索软件 ransomware ｜ 间谍软件 spyware ｜ 钓鱼 phishing ｜ 肩窥 shoulder surfing"),
    ("b", "**边界防护**：防火墙 firewall ｜ 包过滤 packet filter ｜ 状态化 stateful inspection ｜ 应用代理 application proxy ｜ 堡垒机 bastion host ｜ DMZ ｜ 虚拟专用网 VPN ｜ 拨号接入 dial-in ｜ TTL ｜ 扫描 port scan"),

    ("bar", "数值与手算速查（计算题照抄格式）"),
    ("b", "**生日界**：64b→2^32 ｜ 128b→2^64 ｜ 160b→2^80 ｜ 256b→2^128；原像 = 2^n；MAC tag t 位 → 2^(t/2)（与密钥长度无关）"),
    ("b", "**密钥长度**：DES 56 ｜ 3DES 168 ｜ AES 128 ｜ RSA ≥ 1024（建议 2048）｜ ECC 256"),
    ("b", "**攻击成本 @10^9 次/秒**：2^56 ≈ 20,000 小时 ｜ 2^64 ≈ 585,000 年 ｜ 2^80 ≈ 10^16 年；2^-32 ≈ 2.3×10^-10"),
    ("b", "**RSA 范例（照抄这个格式）**：p=5,q=7 → n=35, φ=24; e=5 (gcd=1), d=5 (5×5=24+1); M=2 → C=2^5 mod 35=32; 验：32^5 mod 35=2 ✓"),
    ("b", "**ElGamal 范例**：p=7, g=3, x=2 → y=2; M=4, r=3 → A=3³ mod 7=6, B=4×2³ mod 7=4; s=A^x=1; M=B·s⁻¹=4 ✓"),
    ("b", "**DH 范例**：p=7, g=3, a=2 → g^a=2; b=3 → g^b=6; K=g^ab=2³ mod 7=1（双方一致）"),
    ("b", "**GSM 概率**：SRES 32 bit → 2^-32；active 在线穷举 ~2^32 次；RAND 128 bit 防重放"),
])

# ============================== 渲染 ==============================
def build_paras():
    out = []
    for kind, text in BLOCKS:
        if kind == "title":
            out.append(p(runs(text, base_sz=19, base_color="FFFFFF", bold_all=False),
                         shd=NAVY, line=230, before=0, after=30, keep_next=True))
        elif kind == "bar":
            out.append(p(runs(text, base_sz=16, base_color="FFFFFF"),
                         shd=NAVY, line=200, before=40, after=20, keep_next=True,
                         bdr="<w:pBdr><w:bottom w:val=\"single\" w:sz=\"8\" w:space=\"1\" w:color=\"FFFFFF\"/></w:pBdr>"))
        elif kind == "how":
            out.append(p(runs(text), shd=YELLOW, line=LINE, before=0, after=25,
                         bdr=bdr(YBRD, 4, 18), keep_next=True, keep_lines=True))
        elif kind == "h":
            out.append(p(runs(text, base_color=NAVY), line=170, before=25, after=10, keep_next=True))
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
    '<w:pgSz w:w="11906" w:h="16838"/>'
    '<w:pgMar w:top="57" w:right="57" w:bottom="57" w:left="57" w:header="0" w:footer="0" w:gutter="0"/>'
    '<w:cols w:num="5" w:space="75" w:equalWidth="1"/>'
    '<w:docGrid w:linePitch="160"/>'
    "</w:sectPr>"
    "</w:body></w:document>"
)

STYLES = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    "<w:docDefaults><w:rPrDefault><w:rPr>"
    '<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="\u5fae\u8f6f\u96c5\u9ed1" w:cs="Arial"/>'
    '<w:sz w:val="15"/><w:szCs w:val="15"/><w:spacing w:val="-10"/>'
    "</w:rPr></w:rPrDefault>"
    "<w:pPrDefault><w:pPr>"
    '<w:spacing w:before="0" w:after="0" w:line="160" w:lineRule="exact"/>'
    "</w:pPr></w:pPrDefault></w:docDefaults>"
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
    "<dc:title>CS5285 \u671f\u672b\u8003\u573a\u901f\u67e5 v3</dc:title>"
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

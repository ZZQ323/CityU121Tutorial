# -*- coding: utf-8 -*-
"""Read-only coverage probe: every 考法 of 期末高频考点统计.md §二 rows 1-20,22 must map to >=1 block with a source header."""
import ast, io, re

SRC = r"D:\Projects\one2oneTutorial\.qwen\tmp\build_sheet_v3.py"
blocks, header, bar = [], "", ""
for ln in io.open(SRC, encoding="utf-8"):
    m = re.match(r'^add\("(\w+)", "(.*)"\)\s*$', ln.rstrip("\n"))
    if not m:
        continue
    kind, text = m.group(1), ast.literal_eval('"' + m.group(2) + '"')
    if kind == "bar":
        bar = text
    elif kind == "h":
        header = text
    blocks.append((kind, text, bar, header))

COV = [
    ("1", "①对称C-R四法(0809/0910/1011/1314)", ["MAC(K,N)", "E(K,N)"]),
    ("1", "②协议分析+攻击+修复(2020Q3b/0809Q3)", ["R_A+1"]),
    ("1", "③从零设计TTP(2020Q3d)", ["{K}_B", "key control"]),
    ("1", "④签名型C-R(1112Q4a)", ["[R]_A"]),
    ("1", "⑤C-R响应函数三例(0304Q3b)", ["k = response ⊕ n"]),
    ("1", "⑥Novell两防(0304Q3c)", ["h(h(pw)‖N)"]),
    ("1", "⑦反射攻击流", ["反射攻击"]),
    ("1", "⑧设计矩阵ENC/MAC/SIG×ts/nonce", ["设计矩阵"]),
    ("2", "①解/改/插第n块", ["解第 n 块"]),
    ("2", "②1-bit错误传播", ["整块乱"]),
    ("2", "③场景选模式", ["MAC → **CBC**"]),
    ("2", "④E(K,M)+H(M)组合缺陷", ["两问"]),
    ("2", "⑤自定义模式解密式+弱点", ["弱点1"]),
    ("2", "⑥只有单向函数选模式(2020Q1e)", ["f(K, IV+i)"]),
    ("3", "①p,q,e→d", ["e·d ≡ 1"]),
    ("3", "②e=3立方根", ["立方根"]),
    ("3", "③固定点", ["固定点"]),
    ("3", "④签名碰撞M±kn", ["M ± kn"]),
    ("3", "⑤n=15全部(e,d)", ["n=15"]),
    ("3", "⑥模逆速算", ["5×5=24+1"]),
    ("4", "①生日界", ["2^(n/2)"]),
    ("4", "②H(x)=g^x碰撞", ["g^(p−1)"]),
    ("4", "③weak vs strong", ["second preimage"]),
    ("4", "④组合哈希复杂度", ["SHA(MD5‖MD5‖MD5)"]),
    ("5", "①tunnel内外地址", ["内层 = 原主机"]),
    ("5", "②选mode+protocol", ["AH+transport"]),
    ("5", "③host-to-host", ["host-host"]),
    ("5", "④嵌套隧道", ["嵌套隧道"]),
    ("6", "①SSL匿名+改法", ["{Cert_B}_K"]),
    ("6", "②SSL三服务", ["服务器认证"]),
    ("6", "③SSL RSA细节", ["c^d"]),
    ("6", "④删消息DoS", ["匿名盲 flood"]),
    ("6", "⑤业务选协议(2020)", ["SSL 不是 ESP"]),
    ("7", "①AES-CBC MAC图", ["CBC-MAC:"]),
    ("7", "②MAC vs签名 vs hash/HMAC长度", ["HMAC-SHA-1"]),
    ("7", "③加密+MAC组合缺陷", ["E(K,M‖H(M))"]),
    ("7", "④MAC(z)碰撞次数", ["2^(t/2)"]),
    ("8", "①口令文件八法", ["剥盐三问"]),
    ("8", "②口令空间/破解时间", ["space/(2×rate)"]),
    ("8", "③为什么要salt", ["为什么要 salt"]),
    ("9", "①ElGamal手算", ["A^x"]),
    ("9", "②DLP假设", ["log_g"]),
    ("9", "③假设配对", ["integer factoring"]),
    ("10", "①DH+MITM", ["MITM: 1. A→T"]),
    ("10", "②DH手算", ["7^27"]),
    ("10", "③两消息PFS", ["PFS ⇒ DH"]),
    ("11", "①main vs aggressive", ["身份保护"]),
    ("11", "②匿名变体", ["匿名 = sig main"]),
    ("11", "③可否认", ["可否认 = pk 变体"]),
    ("11", "④简化aggressive MITM", ["简化 aggressive 的 MITM 四步"]),
    ("11", "⑤六变体表", ["六变体"]),
    ("12", "①SRES32/RAND128", ["2^−32"]),
    ("12", "②Ki谁知道", ["SIM 和 AuC"]),
    ("12", "③改互认证", ["SRES2 = MAC(Kc, R_M)"]),
    ("12", "④共同目标", ["共同目标"]),
    ("12", "⑤2G→3G六条", ["3G 六条"]),
    ("13", "①ACL规则表", ["ACL 四步"]),
    ("13", "②packet filter vs proxy", ["应用代理"]),
    ("13", "③Firewalk", ["TTL = 跳数+1"]),
    ("13", "④ACK scan+stateful", ["ACK scan"]),
    ("14", "①验证公钥合法", ["查有效期"]),
    ("14", "②证书四项", ["Cert = (ID, PK, expiry"]),
    ("14", "③信任模型", ["Monopoly"]),
    ("14", "④撤销两步", ["撤销两步"]),
    ("14", "⑤PGP合法性", ["trusted/X"]),
    ("14", "⑥PKI运营(0102Q3)", ["cross-certification"]),
    ("15", "①行为判类型", ["决策树"]),
    ("15", "②worm vs bacteria", ["bacteria"]),
    ("15", "③trapdoor", ["trapdoor"]),
    ("16", "①IV重复求明文", ["IV 重用"]),
    ("16", "②CRC-32/40bit", ["CRC-32"]),
    ("16", "③WEP XOR认证", ["n ⊕ k"]),
    ("17", "①DoS定义+服务", ["bandwidth"]),
    ("17", "②DDoS", ["僵尸网络"]),
    ("18", "①2FA举例", ["HAVE"]),
    ("18", "②防钓鱼", ["一次性凭据"]),
    ("18", "③QR手环", ["QR 被复制"]),
    ("19", "①DES 2^56换算", ["20,016"]),
    ("19", "②100年最短密钥", ["最短 63 位"]),
    ("20", "①Feistel图", ["Feistel：L_i"]),
    ("20", "②DES位数", ["S-box"]),
    ("20", "③Rijndael四操作", ["SubBytes"]),
    ("22", "①shift先试key", ["−5"]),
    ("22", "②Vigenère", ["Vigenère"]),
]

ok = True
for row, label, kws in COV:
    hits = [b for b in blocks if all(k in b[1] for k in kws)]
    src = (hits[0][3] if hits and hits[0][3] else (hits[0][2] if hits else "-")) if hits else "-"
    n = len(hits)
    ok = ok and n >= 1
    print("row %s | %s | blocks=%d | %s" % (row, label, n, src))
maxlen = max(len(b[1]) for b in blocks)
for b in sorted(blocks, key=lambda b: -len(b[1]))[:3]:
    print("LONG %d | %s | %s" % (len(b[1]), b[3][:30], b[1][:60]))
print("BLOCKS=%d MAX_BLOCK_CHARS=%d" % (len(blocks), maxlen))
print("COVERAGE_OK=%d" % (1 if ok and maxlen <= 450 else 0))

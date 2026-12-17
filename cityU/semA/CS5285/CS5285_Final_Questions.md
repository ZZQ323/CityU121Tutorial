---
# CS5285 Introduction to Cybersecurity — 2026-27 Semester A Final Examination（回忆稿）

**考试日期：2026-12-16 · 回忆日期：2026-12-17 · 回忆人：Zhanquan Zhuang（60209978）**

> 考后凭记忆重构，不是原卷。题面按回忆用英文转写，措辞不保证与原卷一致；大题标题为整理者所加。
> 标注：【不确定】= 记不清或前后有矛盾；【未回忆出】= 卷上有此内容但想不起来；无标注 = 确定。各题说明与猜测统一放在文末。

---

## Question 1

**Marks:** (1) 6 · (2) 6 · (3) 2 · (4) 2 · (5) 2

**Stem — three block cipher modes, shared by (1)–(5):**

- Mode 1: C_i = P_i ⊕ E(K, C_{i−1})
- Mode 2: C_i = E(K, P_i ⊕ P_{i−1} ⊕ C_{i−1})【不确定】
- Mode 3: CTR mode【未回忆出】
- Definition of IV / C_0【未回忆出】

(1) Write down **P_1 and P_2 explicitly**; do **not** write the general formula. (6 marks)

(2) **C_1 is lost.** What can be done with **C_2**? (6 marks)

(3) Let M′ be M with its **first bit** changed. C is the ciphertext of M. How does **C′_20** differ from C_20? (2 marks)

(4) Which of the modes can be **encrypted in parallel**? (2 marks)

(5) **Error propagation when one ciphertext bit is in error** — which mode is best and how each mode is affected. (2 marks)【不确定】

---

## Question 2

**Marks:** 【未回忆出】

(1) ElGamal with p = 31, g = 3, x = 7, r = 9, M = 14. (i) Given M, compute the ciphertext C. (ii) Given C, compute M (decrypt). The paper prints only **C = 29**.

(2) ElGamal with the **same r** used for two messages, g = 2, p = 13. Two ciphertexts C_1 = (2, 23) and C_2 = ( , ) are given.【不确定】 Given M_1, find M_2.

(3) RSA signature: p = 29, q = 31, M = 1000.【不确定】 The paper gives e and d. Explain **how to sign this message**.

(4) Which of the three modes in Question 1 is suitable for use as a **MAC**?

(5) State the **number of attempts** required in each case. A database stores password hashes; the hash H has a **100-bit** output; a **MAC** has a **128-bit** output; the **key** is **64 bits**.

   (i) The attacker **knows nothing**.

   (ii) The attacker **has broken into the database and knows the key**.

---

## Question 3

**Marks:** 【未回忆出】

(1) A and B share a key K. Explain the authentication situation of A and B (who authenticates whom).

   - A → B: E_K(R_A)
   - B → A: E_K(R_A ‖ R_B)

(2) Analyse who authenticates whom. The protocol looks like IKE **symmetric main mode** with the SA-negotiation messages removed. Three messages are printed:

   - 1. A → B: g^a, E_K(ID_A ‖ R_A)
   - 2. B → A: g^b, E_K(…)【未回忆出】
   - 3. A → B: E_K(R_A ‖ ID_B)【不确定】

(3) **Protocol design.** KDC style: T is the trusted centre. A, B and C need to establish **pairwise sessions** (A–B, A–C, B–C). Asymmetric cryptography. A and B can contact T directly; **C cannot contact T directly** — C can only contact A and B. **Nonces and timestamps** are available. Explain **why** the protocol is designed this way.

---

## Question 4

**Marks:** 【未回忆出】

(1) IPsec: which protocol (**ESP / AH**) and which mode (**transport / tunnel**) should be used for:

   - (a) a company VPN;
   - (b) not **concealing** the IP header.

(2) IPsec — write the **inner and outer IP packet headers** for a transmission from **1.1.1.1 to 2.2.2.2** in a **VPN** context; no gateway addresses were given.【不确定】

(3) Which security protocol should be used for **online shopping**?

(4) **CA / certificates** (Alice and Bob), two sub-questions: (i) how to verify that a public key belongs to that person; (ii) what **two** things must be checked for a certificate to be valid.【不确定】

(5) A program that **propagates itself over the network** — is it a **virus or a worm**?

---

## Question 5

**Marks:** (1) 5 · (2) 2

(1) GSM variant — **protocol design**: adapt the GSM authentication to **electric-vehicle charging** (the company's charging station must authenticate the car). Write the **basic design only**; no analysis required. (5 marks)

(2) Opt-in (ask the customer first) vs. opt-out (mobile data on by default, customer opts out) — which is **friendlier to the customer**? (2 marks)

---

## 回忆覆盖清单

| # | 小问 | 结论 | 备注 |
|---|---|---|---|
| 1 | Q1(1) | 回忆 | 写 P_1、P_2，6 分 |
| 2 | Q1(2) | 回忆 | C_1 丢失，6 分；具体措辞不确定 |
| 3 | Q1(3) | 回忆 | 首 bit 翻转 → C′_20，2 分 |
| 4 | Q1(4) | 回忆 | 并行加密，2 分 |
| 5 | Q1(5) | 不确定 | 错 1 位的错误传播，2 分（Q1 合计 18）；问法未回忆出 |
| 6 | Q2(1) | 回忆 | 卷面只印 C = 29（即 g^r mod p = 3^9 mod 31） |
| 7 | Q2(2) | 不确定 | 同 r、由 M_1 求 M_2 已回忆；p = 13、g 与 Q2(1) 不同；密文 (2, 23) 与 p = 13 不自洽 |
| 8 | Q2(3) | 不确定 | p = 29、q = 31 为复问时在候选中选定（φ(n) = 840 吻合），最初记为 p = 41；n = 899 < M = 1000 不自洽；题给 e、d 但未记其值，题目未要求计算 |
| 9 | Q2(4) | 回忆 | 三模式哪个适合 MAC |
| 10 | Q2(5) | 回忆 | 问在线攻击的尝试次数；题面未说明 MAC 与 key 的用法 |
| 11 | Q3(1) | 回忆 | 括号内 R_A / R_A‖R_B 为引导后确认 |
| 12 | Q3(2) | 不确定 | 第 1 条 E_K(ID_A‖R_A)；第 3 条记为 E_K(R_A‖ID_B)；第 2 条 E_K(…) 内部未回忆出 |
| 13 | Q3(3) | 回忆 | KDC 设计题，C 不能直接联系 T |
| 14 | Q4(1) | 回忆 | (b) 原记「不 consise IP header」，引导后确认为 conceal |
| 15 | Q4(2) | 不确定 | VPN 背景下写 1.1.1.1→2.2.2.2 的 inner/outer IP 报文（未给 GW 地址）；原话带「好像」 |
| 16 | Q4(3) | 回忆 | 在线购物用什么安全协议 |
| 17 | Q4(4) | 不确定 | CA/证书两小问；「两个」具体未回忆出，考场答「有效期和根 CA 是否被信任」 |
| 18 | Q4(5) | 回忆 | virus 还是 worm |
| 19 | Q5(1) | 回忆 | GSM 变体 → 充电站认证车辆，basic 设计，5 分 |
| 20 | Q5(2) | 回忆 | opt-in vs opt-out，2 分 |

---

## 引导回忆记录

（2026-12-17；R1–R3 为首轮整理 12 问，R4–R6 为针对 8 个不确定/未回忆出条目的复问 12 问；「答」为回忆人原话或所选选项）

### R1-Q1 · Q1 模式 1 括号内的内容
- 问：Q1 第一种模式你记的是 Ci = Pi ⊕ Ek( )，括号里的内容是哪一个？
- 答：E(K, C_{i−1})

### R1-Q2 · Q1 第 (5) 小问
- 问：Q1 第 (5) 小问想不起来——下面哪个看着眼熟？（2020 卷 Q1 的 (b)(c)(d)(e) 小问分别是这些）
- 答：错 1 位的错误传播

### R1-Q3 · Q2(1) 中「C=29」的角色
- 问：Q2(1) ElGamal（p=31, g=3, x=7, r=9, M=14）里「C=29」是什么角色？
- 答：给M算C，给C算M

### R1-Q4 · Q2(3) 的 q 与 e
- 问：Q2(3) RSA 签名（p=41, M=1000）：q 和 e 你记得的是哪种情况？
- 答：q反正是30几，phi_n 算出来是 840 ，其实给了e和d，但感觉用不上，因为没让计算，所以我没有印象e和d

### R2-Q1 · Q2(2) 的题目形式
- 问：Q2(2) ElGamal「同一个 r，g=2，p=13，C1(2, 23)，C2(, )」——这条题目的形式更接近哪个？
- 答：两个密文同 r，由 M1 求 M2

### R2-Q2 · Q2(5) 中 MAC 与 key 的用法
- 问：Q2(5) 密码哈希库（H 输出 100 bit、MAC 128 bit、key 64 bit）：题目里 MAC 和 key 是怎么用的？
- 答：这个其实并没有说，只说了，hash宽和MAC和key，考试题目也确实是这个意思，所以当时我读了好几遍，印象是这样的

### R2-Q3 · Q3(1) 两条消息 E_K( ) 的内容
- 问：Q3(1) 两条消息 Ek( ) 里面装的是什么？
- 答：R_A / R_A‖R_B

### R2-Q4 · Q3(2) 卷面印了几条消息
- 问：Q3(2)「对称 main mode 省去前两步」——卷面印了几条消息？
- 答：3条，就是交换 g^a g^b，然后后面两个交流，都跟着 Ek() 去加密的东西

### R3-Q1 · Q3(3)「C 不能联系」的对象
- 问：Q3(3) KDC 设计题里「C 不能联系」——是谁不能联系谁？
- 答：C不能直接联系T，AB可以直接联系T，C只能跟A、B联系，但要建立的是 A、B、C 两两session

### R3-Q2 · Q4(1)(b) 的原词
- 问：Q4(1)(b) 你记的「不 consise IP header」原词是哪个？
- 答：conceal（隐藏）IP header

### R3-Q3 · Q4 后面几问的内容
- 问：Q4 后面三问大概是哪类内容？（可多选）
- 答：IPsec 其余；第三问是，在线购物用什么安全协议；第五问是，一个东西通过网络自传播，问是virus还是worm

### R3-Q4 · Q3(2) 三条消息的排布
- 问：Q3(2) 的 3 条消息更接近哪种排布？
- 答：g^a, E_K(…) ｜ g^b, E_K(…) ｜ E_K(…)

### R4-Q1 · Q1(5) 的分值
- 问：Q1 第 (5) 小问（错 1 位的错误传播）的分值你记得是？（前四问是 6+6+2+2）
- 答：6+6+2+2+2

### R4-Q2 · Q2(1) 卷面 C 的形式（本轮未作答）
- 问：Q2(1) ElGamal（p=31, g=3, x=7, r=9, M=14）卷面上给的 C 是什么形式？
- 答：（未作答；R6-Q1 重问）

### R4-Q3 · Q2(2) 的 p
- 问：Q2(2) ElGamal（g=2，同一个 r）里你记的是 p=13，但密文分量 23 ≥ 13 不可能——p 更可能是哪个？
- 答：p确实是13，但g是和 Q2的第一问不同的

### R4-Q4 · Q2(3) 的 q
- 问：Q2(3) RSA 签名（你记 p=41、q 是 30 几、φ(n)=840）：q 更接近哪个？
- 答：q = 31

### R5-Q1 · Q2(5) 问的是哪种尝试次数
- 问：Q2(5)「说明尝试次数」（H 输出 100 bit、MAC 128 bit、key 64 bit；情形 (i) 什么都不知道 (ii) 黑进库且知道 key）问的是哪种尝试次数？
- 答：在线攻击的尝试次数

### R5-Q2 · Q3(2) 第 1 条 E_K(…) 的内容
- 问：Q3(2) 第 1 条消息「A→B: g^a, E_K(…)」里，E_K(…) 括号内印的是什么？
- 答：E_K(ID_A ‖ R_A)

### R5-Q3 · Q4(2) 的内容
- 问：Q4(2)「与 IPsec 相关」——下面哪道历年真题的问法看着眼熟？
- 答：好像是让写，inner和outer的ip报文，1.1.1.1 到 2.2.2.2 的传输，VPN背景（但是没有GW地址）

### R5-Q4 · Q4(4) 的内容
- 问：Q4(4) 完全想不起——Q4 其余是 IPsec×2、在线购物协议、virus/worm。第 (4) 问更可能是下面哪类？
- 答：问的好像是CA，Alice和Bob，两个小问，第二个是cert有效要看两个什么，第一个小问是，怎么验证这个公钥是这个人的

### R6-Q1 · Q2(1) 卷面 C 的形式（重问）
- 问：Q2(1) ElGamal（p=31, g=3, x=7, r=9, M=14）卷面上给的 C 是什么形式？（上一轮这题没答；29 = 3^9 mod 31 正好是 g^r mod p）
- 答：只印了 C = 29

### R6-Q2 · Q3(2) 第 3 条 E_K(…) 的内容
- 问：Q3(2) 第 3 条消息「A→B: E_K(…)」里，E_K(…) 括号内印的是什么？
- 答：Ra和B身份吧

### R6-Q3 · Q2(3) 的 p
- 问：Q2(3) RSA 签名（你已选 q=31、算得 φ(n)=840）：p 你确定是 41 吗？
- 答：p = 29

### R6-Q4 · Q4(4)「证书有效要看两个什么」
- 问：Q4(4) 第二小问「证书有效要看两个什么」——你记得是哪两个？
- 答：这个就是问题。我写的而答案是 有效期和根CA是否被信任，所以逆推出来这个问题

---

## 缺口与推测

（以下为整理者的推测，不是原卷内容，仅供参考核对）

1. **Q1 模式与 IV**——Mode 2 推测为 PCBC `C_i = E(K, P_i ⊕ P_{i−1} ⊕ C_{i−1})`（原话只记得「E(Pi Pi−1 Ci−1)」）；Mode 3 推测为标准 CTR `C_i = P_i ⊕ E(K, IV + i)`；Q1(1) 推测三种模式都要写（同 2020 卷 Q1(a)）。
2. **Q1(5) 问法**——推测与 2020 卷 Q1(b) 同型：密文错 1 位时哪种模式最好、各模式影响几块。
3. **Q2(1)**——29 = 3^9 mod 31 = g^r mod p；推测题目只要求算/解第一分量，或第二分量另有给出。
4. **Q2(2)**——推测 (2, 23) 的数字记错，或两个数属于不同密文的分量；确定的是「同一 r、已知 M_1 求 M_2」。
5. **Q2(3)**——推测 p = 41 为误记；n = 899 < M = 1000 与直接对 M 签名不自洽，可能题目允许对 M 的哈希签名，或 M 的数值记错。
6. **Q2(5)**——推测为 0809 卷 Q5(b) 变体（密码文件存 MAC_K(H(password))），分别给出「不知道 K」与「知道 K」两种攻击者在线猜中一次所需的尝试次数。
7. **Q3(2)**——推测第 2 条按对称结构为 E_K(ID_B ‖ R_B)，密钥掺 K_AB 与 DH 结果。
8. **Q4(2)**——推测与 2020 卷 Q4(a)(ii) 同型（ESP tunnel mode 包格式），outer 头地址为 VPN 网关地址。
9. **Q4(4)**——推测「两个」为有效期与吊销状态，或 CA 签名与有效期。
10. **Q4(3)**——推测期望答案为 SSL/TLS（HTTPS）。
11. **Q4(5)**——推测期望答案为 worm（worm 自身通过网络传播；virus 需宿主程序与用户动作）。
12. **分值**——Q1 合计 18；Q2、Q3、Q4 各小问分值与全卷总分未回忆出。

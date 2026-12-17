> ⚠️ **本文件已批改（2026-12-07）**：每个答案下方的 quote 块 = 【得分】/【答案】/【批注】；文末有批改总表与考前动作清单。
> **总分 ≈ 111 / 146（76%）** —— Task A 57.5/78 · Task B 53/68

# Task A

## Que1



(a)

|LAN|network Address|usable|broadcast|
|-|-|-|-|
|Engineering（512,9）|198.51.100.0/23|198.51.100.1-198.51.101.254|198.51.101.255|
|Science（256,8）|198.51.102.0/24|198.51.102.1-198.51.102.254|198.51.102.255|
|Arts（128,7）|198.51.103.0/25|198.51.103.1-198.51.103.126|198.51.103.127|

> **【批改 10/12】** 分配、usable range、broadcast 三条全对 ✓，2⁹−2=510 / 2⁸−2=254 / 2⁷−2=126 的标注思路 ✓。
> **【答案】** mask 列：Engineering **255.255.254.0**（/23）、Science **255.255.255.0**（/24）、Arts **255.255.255.128**（/25）。
> **【批注】** 题目点名要 dotted-decimal mask，这一列漏写（−2）。

(b)

CIDR has 2^(32-22)-512-256-128-2 = 126 usable blocks

network Address 198.51.103.128 , usable from 198.51.103.129 - 198.51.103.254

> **【批改 2/3】** 126 ✓、网络地址 .128 ✓、可用范围 ✓。
> **【答案】** 剩余块 = **198.51.103.128/25**（要写成带前缀的 CIDR 块），usable = 2⁷−2 = **126**。
> **【批注】** "express as one CIDR block" 要求带 /25，只给网络地址扣 1。

(c)

1 , 2 , 1 , 0 , 4

> **【批改 3/5】**
> **【答案】** **0、2、1、0、4**；规则 = "the **longest matching prefix** wins"（这句必须写，你漏了）。
> **【批注】** 第一条 ❌——.103.200 不在 198.51.103.128/26 里（/26 只盖 **.128–.191**），也不在 /25（.0–.127）里；/24 那行是 102 网段不匹配 → 回落 /22 → **if0**。你答 if1 没有依据。其余四条 ✓。⚠️ 答案 md 这行写 if3 也是错的（勘误见 `期末限时模拟卷_20261207_答案与批改.md` §6）。
> **【Que1 小计 15/20】**

## Que2

(a)

Mframe = 4800/4+40 =1240

Tframe = Mframe/4Mbps = 2.48ms

Tprop = 1.0ms

Tstore\_first = 3Tframe+3Tprop = 10.44ms

Tstore\_fin = Tstore\_first + 3Tframe = 17.88ms

> **【批改 8.5/9】** 1240 / 2.48 / 10.44 / 17.88 四个数全对 ✓。
> **【答案】** T_trans = 1240 **×8** bit ÷ 4×10⁶ bit/s = 2.48 ms。
> **【批注】** ×8（bytes→bits）要显式写出来（−0.5）。

(b)

Tcuirt = Tsetup + 3Tprop + TframeWhole = 12 + 3 + 9.6 = 24.6ms

if Tsetup > 5.28 ,the  store and forward is faster

> **【批改 8/9】** 24.6 ✓、阈值 5.28 ✓。
> **【答案】** circuit = 12 + 9.6 + 3.0 = 24.6 ms；结论句：**store-and-forward is faster (17.88 < 24.6)**；阈值 s > 5.28 ms。
> **【批注】** 题目点名 "stating which method is faster"，结论句漏写（−1）。
> **【Que2 小计 16.5/18】**

## Que3

(a)

|Direction|SN|AN|details|
|-|-|-|-|
|Client-Server|250||setup|
|Server-Client|900|251||
|Client-Server|251|901|handshakeover|
|||||

> **【批改 6/6】** 三行全对 ✓（SYN 250 / SYN+ACK SN 900·AN 251 / ACK SN 251·AN 901）。

(b)

client : SN = 251 payload=50 AN = 901

server: SN = 901 AN=252

> **【批改 2/4】** Client 数据段三要素 ✓（SN 251 / payload 50 / AN 901）。
> **【答案】** Server 纯 ACK 的 AN = 251 + 50 = **301**。
> **【批注】** 你答 252 ❌——**AN = SN + payload**（next expected byte）；+1 只有 SYN/FIN 才有。你自己在 (d) 写 FIN SN=301，说明 50 字节占了 251–300，那 ACK 必然回 301——两处自相矛盾。

(c)

(i) 512 B  wait for ACK

(ii) SN = 901 playload = 512B

(iii) cwnd = 2MSS = 1024B ; 2048B

(iv) 3 times

> **【批改 4.5/8】**
> **【答案】** (i) **512 B** ✓；(ii) SN=901、payload=512 B ✓；(iii) cwnd = 2 MSS = **1024 B**，在途上限 = min(1024, 2048) = **1024 B**；(iv) 2500 = 4×512 + 452 → **5 段**（4 满 + 1 个 452 B）。
> **【批注】** (iii) 你答 2048 ❌——**min 是取小**，此刻 cwnd 是瓶颈；(iv) 你答 3 ❌——你拿 cwnd=1024 当段大小了。**口诀：MSS 管一段多大，cwnd 管路上最多压多少。**

(d)

FIN cost one sequence number ; SN 301 ; AN 302

> **【批改 4/4】** ✓ FIN 消耗 1 个序号、SN 301、AN 302 全对。
> **【Que3 小计 16.5/22】**

## Que4

(a)

|Frame #|Src MAC|Dst MAC|Src IP|Dst IP|Purpose|
|-|-|-|-|-|-|
||00-23-26-AA-AA-AA|FF-FF-FF-FF-FF-FF|192.168.1.68|255.255.255.255|where is the DNS |
||00-24-17-BB-BB-BB |00-23-26-AA-AA-AA|192.168.1.254|192.168.1.68|DNS、gateway reply|
||00-23-26-AA-AA-AA|00-24-17-BB-BB-BB|192.168.1.68|192.168.1.254|DNS query   http://www.example.edu|
||00-24-17-BB-BB-BB|00-23-26-AA-AA-AA|192.168.1.254|192.168.1.68|DNS reply 93.184.216.34|
||00-23-26-AA-AA-AA|00-24-17-BB-BB-BB|192.168.1.68|93.184.216.34|HTTP establish request |
||00-24-17-BB-BB-BB||public ip:port|93.184.216.34|NAT |
|||00-24-17-BB-BB-BB|93.184.216.34|public ip:port|HTTP ACK I can hear you|
||00-24-17-BB-BB-BB|00-23-26-AA-AA-AA|93.184.216.34|192.168.1.68|NAT|
||00-23-26-AA-AA-AA|00-24-17-BB-BB-BB|192.168.1.68|93.184.216.34|HTTP ACK I can hear you, connection establish |
||00-24-17-BB-BB-BB||public ip:port|93.184.216.34|NAT|
||00-23-26-AA-AA-AA|00-24-17-BB-BB-BB|192.168.1.68|93.184.216.34|HTTP request |
||00-24-17-BB-BB-BB||public ip:port|93.184.216.34|NAT|

> **【批改 5/10】** #1–#5、#7、#9 的骨架 ✓。
> **【答案】** 全表共 **9 帧、只列 H 收发的帧**：#6 SYN+ACK 的 Dst MAC = **00-23-26-AA-AA-AA（H）**、Dst IP = **192.168.1.68**；#9 = HTTP response（Src 93.184.216.34 → Dst 192.168.1.68），这是题目点名的收尾帧。
> **【批注】** 三个问题——① 你混入 3 行 "NAT / public ip:port"：那些是 R 往公网发的帧，H 不发也不收，题目问的是 "sent and received by H"，而且 **A4 根本没有 NAT**（NAT 是 B4 的设定）；② 缺收尾帧 **#9 HTTP response**；③ #6 的 Dst MAC / Dst IP 空缺写错。

(b) MAC decides the next hop while the 93.184.216.34 is a public Ip , it needs gateway to translate private Ip to public feo outgoing .

> **【批改 1/4】**
> **【答案】** ARP 是链路层协议，只解析**同子网**的 MAC；93.184.216.34 在远端网，帧的下一跳是 default gateway（192.168.1.254），所以 H 只需要**网关的 MAC**——远端服务器的 MAC 既解析不到也不需要。
> **【批注】** 你答的 "gateway to translate private IP to public" 是 **NAT** 的职责，与 ARP 无关（本题也没 NAT）；"MAC decides the next hop" 直觉对，但没点到「同子网」这个判据。

(c) 3 fiels in total . HTTP 1.1 can reuse TCP connection ,so only 1RTT for hand shake then is done  , but HTTP 1.0 has to spend 3RTT in handshaking .

> **【批改 3.5/4】** 结论对 ✓。
> **【答案】** HTTP/1.0 non-persistent：每对象一条 TCP → 3 对象 = **3 次握手、3 条连接**；HTTP/1.1 persistent：**1 条连接 1 次握手**；persistent 更少。
> **【批注】** "files" 应写 "objects"。
> **【Que4 小计 9.5/18】**

---

# Task B

## Que1

(a)
(i) FF-FF-FF-FF-FF-FF

> **【批改 1/2】** dst MAC ✓。
> **【答案】** A broadcasts an **ARP request**："who has 192.168.1.20?"，目的 MAC = FF-FF-FF-FF-FF-FF。
> **【批注】** 「广播了**什么**」没写——ARP request 这半句是给分点。

(ii) reply with B's Mac,unicast,for B knows A's Mac and ip ,no need to broadcast again

> **【批改 2/2】** ✓ unicast + 理由对（B 从 request 的 sender 字段学到 A 的 MAC/IP，无需再广播）。

(iii) source MAC:AA-AA-AA-AA-AA-AA , destination MAC:BB-BB-BB-BB-BB-BB

> **【批改 2/2】** ✓（题面没给 B 的 MAC，BB-BB-BB-BB-BB-BB 作为「reply 里学到的 B 的 MAC」占位可接受；关键得分点：源 A、目的 B 的 MAC，不再广播）。

(b)
(i) Discover offer request ACK

> **【批改 2/2】** ✓ Discover → Offer → Request → ACK（DORA）。

(ii) src MAC: AA-AA-AA-AA-AA-AA ; dest MAC: FF-FF-FF-FF-FF-FF ; src Ip: 0.0.0.0 ; dest Ip: 255.255.255.255

> **【批改 2/2】** ✓ 三层全对：dst MAC 广播、src IP **0.0.0.0**（还没 IP）、dst IP 255.255.255.255。

(c)
(i) iterative query . recursive usually acts on DNS server side ， One by one

> **【批改 2/3】** iterative ✓。
> **【答案】** 理由要说清：root 不替你查到底，只回 **referral**（.hk TLD 的地址），让查询者自己去查下一级；recursive 才是「替你查到底、回最终答案」。
> **【批注】** 你的解释太含糊，给分点在 referral vs full-resolution 的对比。

(ii) AAAA record , CNAME

> **【批改 3/3】** ✓ AAAA（IPv6）、CNAME（alias）。
> **【Que1 小计 14/16】**

## Que2

(i)
M_{frame} = 1240 bytes
T_{frame} = \frac{M_{frame}}{rate} = 1240/3Mbps

> **【批改 1/2】** 包大小 1240 ✓（6000/5+40）。
> **【答案】** T_trans = 1240 ×8 ÷ 3×10⁶ = **3.31 ms**。
> **【批注】** 你只写了公式没算出数（×8 也漏了）——"transmission time" 要给数值。

(ii)
T_{first} = 3T_{frame} + 3T_{prop} = 11.42ms

> **【批改 3/3】** ✓ 3×(3.307+0.5) = 11.42 ms。

(iii)
T_store = T_{first} + 4T_{frame} = 24.64666

> **【批改 3/3】** ✓ 11.42 + 4×3.307 = 24.65 ms（3 s.f. 写 24.6 ms 即可）。
> **【Que2 小计 7/8】**

## Que3

(a)
|Direction|SN|AN|details|
|-|-|-|-|
|Client-Server|800||setup|
|Server-Client|2000|801||
|Client-Server|801|2001|handshakeover|

> **【批改 6/6】** ✓（SYN 800 / SYN+ACK SN 2000·AN 801 / ACK SN 801·AN 2001）。

(b)
(i) SN = 801 AN=2001 payload length=200-byte
(ii) SN = 2001 AN=1001

> **【批改 4/4】** ✓✓ Server 纯 ACK 的 AN = 801+200 = **1001**——Task A 那个 252 的错这次**没有复发，自愈了**。

(c)
(i) sends 1024 bytes
(ii) SN=2001 payload=1024B
(iii) cwnd=2MSS , min(cwnd,rwnd) = 4096
(iv) 3

> **【批改 4/8】**
> **【答案】** (i) **1024 B** ✓；(ii) SN=2001、payload=1024 B ✓；(iii) cwnd = 2 MSS = **2048 B**（题目要 bytes，要换算），在途上限 = min(2048, 4096) = **2048 B**；(iv) 5000 = 4×1024 + **904** → **5 段**。
> **【批注】** 两条顽固错误**复发**——(iii) 你答 4096 ❌：**min 是取小（短板）**，cwnd(2048) < rwnd(4096)，瓶颈是 cwnd；(iv) 你答 3 ❌：你拿 cwnd=2048 当段大小了（5000/2048≈2.4→3），**段数永远按 MSS=1024 切**（5000/1024=4.88 → 5）。

(d)
(i) yes
(ii)client  SN=1001  server AN=1002

> **【批改 4/4】** ✓ FIN 消耗序号；FIN SN=1001；ACK AN=1002。
> **【Que3 小计 18/22】**

## Que4

(a)
|Frame #|Src MAC|Dst MAC|Src IP|Dst IP|Purpose|
|-|-|-|-|-|-|
||00-11-22-AA-AA-AA|FF-FF-FF-FF-FF-FF|10.0.0.5|10.0.0.1|ARP for Ip 10.0.0.1|
||00-11-22-BB-BB-BB|00-11-22-AA-AA-AA|10.0.0.1|10.0.0.5|gateway reply 00-11-22-BB-BB-BB|
||00-11-22-AA-AA-AA|00-11-22-BB-BB-BB|10.0.0.5|10.0.0.1|DNS query http://www.example.edu|
||00-11-22-BB-BB-BB|00-11-22-AA-AA-AA|10.0.0.1|10.0.0.5|DNS reply 140.113.1.100|
||00-11-22-AA-AA-AA|00-11-22-BB-BB-BB|10.0.0.5|140.113.1.100|HTTP establish request |
||00-11-22-BB-BB-BB|00-11-22-AA-AA-AA|140.113.1.100|10.0.0.5|HTTP ACK I can hear you |
||00-11-22-AA-AA-AA|00-11-22-BB-BB-BB|10.0.0.5|140.113.1.100|HTTP ACK I can hear you, connection establish |
||00-11-22-AA-AA-AA|00-11-22-BB-BB-BB|10.0.0.5|140.113.1.100|HTTP request |
||00-11-22-BB-BB-BB|00-11-22-AA-AA-AA|140.113.1.100|10.0.0.5|HTTP reply |

> **【批改 6.5/12】** 帧表结构这次**全对**：9 帧、只列 H 收发的帧、没再发明 NAT 行、收尾在 HTTP response ✓；MAC 列全对 ✓；#1–#4 的 IP ✓。
> **【答案】** **140.113.1.100 是 R 的 NAT 公网 IP，在 H 的帧表里一次都不该出现。** 服务器侧 IP 全部是题面给的 **140.112.33.50**：#4 DNS reply 内容 = **140.112.33.50**；#5–#9 的服务器侧 Src/Dst IP = **140.112.33.50**。
> **【批注】** H 发的包目的地就是服务器 140.112.33.50；NAT 把 10.0.0.5:port ↔ 140.113.1.100:port 的改写发生在 R 的 WAN 口，**H 完全看不见**。另外 #3 目的域名写成 example.edu（本题是 **university.edu**，抄 Task A 抄串了）。

(b)
ARP resolves the MAC in the same subnet , and for public equipment MAC will be found in different subnet

> **【批改 2/4】** 前半句 ✓（same subnet）。
> **【答案】** 完整版：ARP 只解析**同子网**的 MAC；140.112.33.50 在远端网，H 的帧下一跳是 default gateway（10.0.0.1），所以 ARP 问的是**网关的 MAC**；远端服务器的 MAC 既解析不到也不需要。
> **【批注】** 后半句没说结论（H 要的是网关的 MAC），关键给分点漏了。

(c)
DHCP:automatically configures H with an Ip address , subnet masks  defulat gateway and DNS server
DNS:server:resolves a domain name to it's corespponding ip
Default gateway: forwards packets to outside network that is not dierectly reach by Home
NAT:translates private IP into public Ip for outgoding traffic  and reverse the translation for replies.

> **【批改 4/4】** ✓ 四个角色全对：DHCP server / DNS server(proxy) / default gateway / NAT，描述到位。

(d)
HTTP1.1 can reuse the tcp connection , making the connection a longer one , while HTTP1.0 has to rebuild the connection evertime sending a file .

> **【批改 1.5/2】** 对比内容 ✓。
> **【答案】** 要落数字：HTTP/1.0 non-persistent：1 HTML + 3 images = **4 条 TCP 连接**；HTTP/1.1 persistent：**1 条**；**persistent 更少**。
> **【批注】** 题目要 contrast + "which approach requires fewer"，数字和结论句都要写。
> **【Que4 小计 14/22】**

---

# 批改总表（2026-12-07）

| 卷 | 得分 |
|---|---|
| Task A | 57.5 / 78 |
| Task B | 53 / 68 |
| **总计** | **≈ 111 / 146（76%）** |

## 🔴 顽固错误（Task B 复发，考前必须灭掉）

1. **min(cwnd, rwnd) = 取小（短板）**：B3(c)(iii) 你答 4096 ❌ → 正确 **2048**——cwnd 是瓶颈时 rwnd 再大也被 min 掉。
2. **段数按 MSS 切**：B3(c)(iv) 你答 3 ❌ → 5000 = 4×1024 + 904 = **5 段**——两份卷你都拿 cwnd 当段大小。口诀：**MSS 管一段多大，cwnd 管路上最多压多少**。

## ✅ 已自愈（不用再管）

- 纯 ACK 的 AN：Task B 答 1001 = 801+200 ✓（Task A 的 252 错误未复发）。
- 帧表范围：Task B 没再发明 NAT 行，9 帧 + HTTP response 收尾 ✓。

## 🟡 Task B 新增错误

- **NAT 公网 IP ≠ 服务器 IP**：140.113.1.100 在 H 的帧表里**一次都不出现**；服务器侧一律 **140.112.33.50**（6 行都写错）。
- B1(c)(i) iterative 的理由 = root 只回 **referral**，查询者自己查下一级（解释太薄）。
- B1(a)(i) 要写「广播什么」：ARP request "who has 192.168.1.20?"。
- B2(i) transmission time 要算出数：1240×8 ÷ 3 Mbps = **3.31 ms**。
- B4(d) 要落数字：4 条 vs 1 条，persistent 更少。
- 拼写（答题卡注意一次）：every time / directly / corresponding / outgoing / payload。

## 明天考试的动作清单

1. **动笔前圈出题目点名的每个交付物**（mask 列、规则句、which is faster、数字、"state the rule"）——这次丢分近一半来自「会但没写」。
2. TCP 题三连：**AN = SN + payload**；**min 取小**；**段数 ÷ MSS**。
3. NAT 场景：**H 的表只放 H 收发的帧，公网 IP 不出现**。
4. 帧序列题收尾永远是 **HTTP response** 那一行。

---

*批改：Qwen Code · 2026-12-07 · 所有答案均为逐步重推（「听 min，不听版本号」），非照抄答案 md*

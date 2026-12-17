# EE5609 2026-27 Semester A Final Examination

**Duration: 120 minutes        Total Marks: 100**

Name _________________________ Student ID _________________________

*Answer all five questions. Show working and include units. Use decimal units: 1 kbps = 1,000 bit/s and 1 Mbps = 1,000,000 bit/s. Round final numerical results to at least three significant figures.*

---

## Question 1: (30 marks)

(a) A system is required to achieve an availability of 99.999%. Assuming a year of 365 days, calculate the maximum allowable downtime of this system. (6 marks)

(b) A half-duplex wired LAN uses CSMA/CD at 10 Mbps. The longest path between two stations S and D contains five cable segments of 300 m each, connected by four repeaters. Propagation takes 1 μs per 100 m of cable, and each repeater adds 2 μs in each direction. Determine the minimum whole-byte frame length needed for collision detection. Count the complete frame and ignore all other timing overhead; do not apply a standard Ethernet minimum frame size. (8 marks)

(c) Consider a 150 km point-to-point link that operates at 6 Mbps. The signal propagation speed is $2 \times 10^{8}\ \text{m/s}$. A sender transmits frames of 750 bytes each over this link using stop-and-wait flow control. The receiver sends an ACK immediately after receiving an entire frame; the ACK transmission time and all processing times are negligible. The sender always has data available. (16 marks)

(i) Calculate the one-way propagation delay and the transmission delay of one frame. (4 marks)

(ii) Calculate the utilization U of the link. (6 marks)

(iii) The sender now uses Go-Back-N with a sender window of $W = 2$ frames. Calculate the new utilization U of the link. (6 marks)

---

## Question 2: (20 marks)

Figure 1 shows three hub-based Ethernets connected by a router. Host A and two other hosts are attached to hub 1, three hosts are attached to hub 2, and host B and two other hosts are attached to hub 3. Hosts attached to different hubs are in different IP subnets, and the router is the default gateway of every host.

The MAC addresses are:

- A: 10:16:10:3E:10:10
- Router interface attached to hub 1: 10:16:10:3E:10:01
- B: 10:16:30:3E:10:10

```mermaid
graph TB
    R[Router] --- H1[hub 1]
    R --- H2[hub 2]
    R --- H3[hub 3]
    H1 --- A[A]
    H1 --- HA1[·]
    H1 --- HA2[·]
    H2 --- HB1[·]
    H2 --- HB2[·]
    H2 --- HB3[·]
    H3 --- B[B]
    H3 --- HC1[·]
    H3 --- HC2[·]
```

*Figure 1. Network for Question 2.*

All ARP caches are initially empty. A sends one ping request to B, and B replies. No other hosts transmit.

(a) Complete the table in chronological order with the frames as seen at A. For each frame, give its source MAC address, destination MAC address, and purpose. (12 marks)

| Frame | Source MAC address | Destination MAC address | Purpose |
|:--:|:--:|:--:|:--:|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |

(b) In IEEE 802.11 wireless LANs, explain the terms basic service set (BSS) and extended service set (ESS). Does an ad hoc WLAN need an access point? Justify your answer. (8 marks)

---

## Question 3: (20 marks)

Figure 2 shows a network of six routers. Links are bidirectional, with the same cost in both directions.

```mermaid
graph TB
    u ---|6| w
    u ---|4| v
    u ---|2| x
    w ---|2| v
    w ---|4| x
    v ---|3| x
    w ---|2| y
    y ---|1| x
    w ---|2| z
    y ---|3| z
```

*Figure 2. Network and link costs for Question 3. (Drawn as a rhombus on the original paper.)*

(a) Run Dijkstra's algorithm from $u$ and complete the table. $N'$ contains the nodes whose least-cost paths are known. $D(a)$ is the current cost estimate from $u$ to $a$, and $p(a)$ is its predecessor. Initialization is supplied. (8 marks)

| Step | $N'$ | $D(v),\ p(v)$ | $D(w),\ p(w)$ | $D(x),\ p(x)$ | $D(y),\ p(y)$ | $D(z),\ p(z)$ |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 0 | $u$ | $4,\ u$ | $6,\ u$ | $2,\ u$ | $\infty$ | $\infty$ |
| 1 |  |  |  |  |  |  |
| 2 |  |  |  |  |  |  |
| 3 |  |  |  |  |  |  |
| 4 |  |  |  |  |  |  |
| 5 |  |  |  |  |  |  |

(b) Draw the least-cost-path tree rooted at $u$, with link costs. (5 marks)

(c) Distinguish forwarding from routing. Which of the two jobs does Dijkstra's algorithm perform? Justify your answer. (7 marks)

---

## Question 4: (15 marks)

(a) A UDP client on a host with IP address 198.30.6.10 sends a request from source port 53000 to a server with IP address 196.10.0.50 at port 1200. The server sends one UDP reply back to the client. State the source IP address, source port number, destination IP address, and destination port number of the reply. (6 marks)

(b) Compare TCP with UDP with respect to each of the following three aspects: (i) reliable delivery; (ii) delivery order; (iii) connection establishment. Briefly describe how the two protocols differ in each aspect. (9 marks)

---

## Question 5: (15 marks)

Computer H connects to the Internet through a home broadband gateway M (a combined modem and home router). H has the following network settings. M's LAN address is 192.168.20.1 and its public Internet-facing address is 203.0.113.6.

| Setting | Value |
|---|---|
| DHCP enabled | Yes |
| IPv4 address | 192.168.20.30 |
| Subnet mask | 255.255.255.0 |
| Default gateway | 192.168.20.1 |
| DHCP server | 192.168.20.1 |
| DNS server | 192.168.20.1 |

(a) M performs four major tasks in this home network. Identify the four tasks and briefly describe the purpose of each. (6 marks)

(b) H requests the Web page at http://www.example.net. All caches on H are initially empty. The Web server's IP address is 198.51.100.80. Complete the table in chronological order up to the first frame carrying the Web page. Give each frame's purpose and its source and destination IP addresses as seen at H. Include only application-layer requests and replies. Omit ARP and TCP connection-establishment frames. (9 marks)

| Frame | Source IP address | Destination IP address | Purpose of frame |
|:--:|:--:|:--:|:--:|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |

End of examination paper

---

# EE5609 Final Solutions and Marking Guide

*Post-exam reconstruction — not the official marking scheme. Filled-in scenario data are listed in the notes at the end of this file.*

## Question 1: (30 marks)

**(a)** (6 marks)

One year $= 365 \times 24 \times 60 = 525{,}600$ min, and the downtime fraction is $1 - 0.99999 = 0.00001$:

$$\text{Downtime} = 0.00001 \times 525{,}600\ \text{min} = \mathbf{5.256}\ \text{min} \approx 315\ \text{s}$$

**(b)** (8 marks)

One-way propagation delay along the longest S–D path:

$$T_{\text{prop}} = (5 \times 300)\ \text{m} \times \frac{1\ \mu\text{s}}{100\ \text{m}} + 4 \times 2\ \mu\text{s} = 15 + 8 = 23\ \mu\text{s}$$

For collision detection, the sender must still be transmitting when the collision signal returns from the far end, so the transmission time must be at least the round-trip delay:

$$T_{\text{rt}} = 2 \times 23\ \mu\text{s} = 46\ \mu\text{s}$$

$$L_{\min} = R \times T_{\text{rt}} = 10 \times 10^{6}\ \text{bit/s} \times 46 \times 10^{-6}\ \text{s} = 460\ \text{bits}$$

The minimum whole-byte frame length is $\lceil 460/8 \rceil = \lceil 57.5 \rceil = \mathbf{58}$ bytes (464 bits).

**(c)** (16 marks)

(i)

$$T_{\text{prop}} = \frac{d}{s} = \frac{150{,}000\ \text{m}}{2 \times 10^{8}\ \text{m/s}} = 7.50 \times 10^{-4}\ \text{s} = \mathbf{0.750}\ \text{ms}$$

$$T_{\text{tx}} = \frac{L}{R} = \frac{750 \times 8\ \text{bits}}{6 \times 10^{6}\ \text{bit/s}} = 1.00 \times 10^{-3}\ \text{s} = \mathbf{1.00}\ \text{ms}$$

(ii)

$$U = \frac{T_{\text{tx}}}{T_{\text{tx}} + 2\,T_{\text{prop}}} = \frac{1.00}{1.00 + 2(0.750)} = \frac{1.00}{2.50} = \mathbf{0.400} \quad (40.0\%)$$

(iii) One cycle spans $T_{\text{tx}} + 2\,T_{\text{prop}} = 2.50$ ms, i.e. $2.50$ frame-transmission times, so $U(W) = \min(1,\ W/2.50)$:

$$U(2) = \frac{2}{2.50} = \mathbf{0.800} \quad (80.0\%)$$

## Question 2: (20 marks)

**(a)** (12 marks)

B is on a different subnet, so A delivers the echo request to its default gateway — the router's hub-1 interface — and must first resolve that gateway's MAC address by ARP. A hub-based Ethernet is a shared medium, so A sees every frame transmitted on hub 1's segment:

| Frame | Source MAC address | Destination MAC address | Purpose |
|:--:|:--:|:--:|:--:|
| 1 | 10:16:10:3E:10:10 (A) | FF:FF:FF:FF:FF:FF (broadcast) | ARP request from A for its default gateway |
| 2 | 10:16:10:3E:10:01 (router) | 10:16:10:3E:10:10 (A) | ARP reply from the router |
| 3 | 10:16:10:3E:10:10 (A) | 10:16:10:3E:10:01 (router) | Ping request from A to B (framed to the default gateway) |
| 4 | 10:16:10:3E:10:01 (router) | 10:16:10:3E:10:10 (A) | Ping reply from B to A (forwarded by the router) |

The router's own ARP exchange with B takes place on hub 3 and is not seen at A; B's MAC address therefore never appears in a frame at A.

**(b)** (8 marks)

A **basic service set (BSS)** is the fundamental building block of an 802.11 WLAN: one or more wireless stations within a basic service area that communicate over a shared radio channel using CSMA/CA. In infrastructure mode the BSS also contains an access point (AP) and is identified by the AP's BSSID (its MAC address); all frames — even between two stations in the same BSS — are relayed through the AP.

An **extended service set (ESS)** consists of two or more BSSs interconnected by a distribution system (typically a wired Ethernet) through their APs. The ESS appears to the LLC layer as a single 802.11 LAN, identified by one SSID, and enables a station to roam between BSSs (handoff) while keeping upper-layer connectivity.

An ad hoc WLAN does **not** need an access point. By definition, an ad hoc WLAN is an independent BSS (IBSS): the stations communicate directly, peer-to-peer, and every frame is sent straight from the source station to the destination station. The AP's functions — relaying intra-BSS traffic, bridging to the distribution system, association and authentication — are absent by definition, and the little coordination needed (e.g., beacon generation) is performed by the stations themselves. (Consequently an IBSS cannot form an ESS.)

## Question 3: (20 marks)

**(a)** (8 marks)

| Step | $N'$ | $D(v),\ p(v)$ | $D(w),\ p(w)$ | $D(x),\ p(x)$ | $D(y),\ p(y)$ | $D(z),\ p(z)$ |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 0 | $u$ | $4,\ u$ | $6,\ u$ | $2,\ u$ | $\infty$ | $\infty$ |
| 1 | $ux$ | $4,\ u$ | $6,\ u$ |  | $3,\ x$ | $\infty$ |
| 2 | $uxy$ | $4,\ u$ | $5,\ y$ |  |  | $6,\ y$ |
| 3 | $uxyv$ |  | $5,\ y$ |  |  | $6,\ y$ |
| 4 | $uxyvw$ |  |  |  |  | $6,\ y$ |
| 5 | $uxyvwz$ |  |  |  |  |  |

At step 1, adding $x$ yields no improvement for $v$ ($2 + 3 = 5 > 4$) and none for $w$ ($2 + 4 = 6$, equal to the current $6$ via $u$, so the predecessor stays $u$); $y$ is first reached at $2 + 1 = 3$. At step 2, adding $y$ improves $w$ to $3 + 2 = 5$ with predecessor $y$ and first reaches $z$ at $3 + 3 = 6$, also with predecessor $y$. At step 3, $w$ via $v$ would be $4 + 2 = 6 > 5$, and at step 4, $z$ via $w$ would be $5 + 2 = 7 > 6$ — neither estimate changes.

**(b)** (5 marks)

```mermaid
graph TB
    u ---|2| x
    u ---|4| v
    x ---|1| y
    y ---|2| w
    y ---|3| z
```

*Least-cost-path tree rooted at u, with link costs.*

Least-cost path costs from $u$: $x = 2$, $y = 3$, $v = 4$, $w = 5$, $z = 6$.

**(c)** (7 marks)

**Forwarding** is the router-local, data-plane action: when a packet arrives on an input port, the router transfers it to the appropriate output port for transmission. It is performed for every packet, in the forwarding hardware, by looking up the packet's destination address in the forwarding table (longest prefix match).

**Routing** is the network-wide, control-plane process that determines the end-to-end paths that packets take from source to destination. It is implemented by routing protocols, which exchange control messages to learn the topology and then compute paths; its output fills the forwarding tables. Routing computes the paths; forwarding moves the packets using those paths.

Dijkstra's algorithm performs the **routing** job. Given the topology and the link costs, it computes the least-cost paths from a node to all other nodes — exactly the $D(a)$ estimates and $p(a)$ predecessors recorded in part (a) and the tree in part (b). This is control-plane computation, run by routing software such as OSPF periodically or on topology change. Dijkstra itself never moves packets: the per-packet transfer from input port to output port is forwarding, which merely consumes the forwarding-table entries that Dijkstra's computation produces.

## Question 4: (15 marks)

**(a)** (6 marks)

The reply swaps the client's four-tuple into the source and destination fields:

| Field | Value |
|---|---|
| Source IP address | 196.10.0.50 |
| Source port number | 1200 |
| Destination IP address | 198.30.6.10 |
| Destination port number | 53000 |

**(b)** (9 marks)

(i) **Reliable delivery** — TCP provides reliable data transfer: sequence numbers, checksums, ACKs and retransmissions (on timeout or after three duplicate ACKs) ensure that data arrives at the receiver correctly and exactly once. UDP is best-effort: datagrams are neither acknowledged nor retransmitted; a lost datagram is not recovered, and a datagram that fails the checksum is simply discarded.

(ii) **Delivery order** — TCP delivers the byte stream to the receiving application in the same order it was sent; sequence numbers let the receiver reorder out-of-order segments before delivery. UDP does not reorder: datagrams are delivered in the order they arrive, which may differ from the sending order (a UDP header carries no sequence number).

(iii) **Connection establishment** — TCP is connection-oriented: before data transfer the two ends perform a three-way handshake (SYN, SYN-ACK, ACK) to exchange initial sequence numbers and set up connection state, and the connection is later torn down with FINs. UDP is connectionless: there is no handshake and no connection state; a process may send datagrams to any destination immediately.

## Question 5: (15 marks)

**(a)** (6 marks)

| Task of M | Purpose |
|---|---|
| DHCP server | Automatically configures H with an IP address, subnet mask, default gateway, and DNS server. |
| DNS server | Resolves a domain name to its corresponding IP address. |
| Default gateway | Forwards packets to outside networks not directly reachable by H. |
| NAT | Translates private IP addresses to a public IP address for outgoing traffic and reverses the translation for replies. |

**(b)** (9 marks)

| Frame | Source IP address | Destination IP address | Purpose of frame |
|:--:|:--:|:--:|:--:|
| 1 | 192.168.20.30 | 192.168.20.1 | DNS request |
| 2 | 192.168.20.1 | 192.168.20.30 | DNS reply |
| 3 | 192.168.20.30 | 198.51.100.80 | HTTP request |
| 4 | 198.51.100.80 | 192.168.20.30 | HTTP reply |

DNS resolves the domain name to an IP address. The Web page is requested using HTTP. On the LAN, the IP packet carrying the HTTP request has H's private source IP address. The IP packet carrying the HTTP reply has H's private destination IP address after NAT at M.

---

## Reconstruction Notes（非试卷内容 · 存档说明）

> 本文件由考后回忆稿 `26final_test.md`（2026-12-08 期末）重构，卷面语言与版式仿 mid1/mid2 真题卷。**回忆原值**＝照抄自回忆稿；**补齐值**＝回忆缺失、按期中卷惯例与课程材料补齐，不保证与真题一致。**卷末 Solutions and Marking Guide（2026-12-09 增补）为考后 AI 重构的参考答案，非老师官方评分答案**；答案与补齐数据的依赖关系见「Solutions」小节。

### 卷头（全部为补齐值）

- 考试时长 120 minutes、Total Marks: 100、各题与小问分值均未出现在回忆稿中。分值分配仿期中卷风格：Q1 30（a 6 / b 8 / c 16）、Q2 20（a 12 / b 8）、Q3 20（a 8 / b 5 / c 7）、Q4 15（a 6 / b 9）、Q5 15（a 6 / b 9），合计 100。
- 标题、Name/Student ID 行与 instructions 行（"Answer all five questions…"）沿用 mid1 卷头原句；卷尾 "End of examination paper" 沿用 mid2 卷尾原句。

### Question 1

- (a) 99.999%、365 天：**回忆原值**。
- (b) 5 段×300 m、1 μs per 100 m、4 repeaters×2 μs each direction、站点名 S/D、以 bytes 计最小帧长：**回忆原值**；**链路速率 10 Mbps 为补齐值**（回忆缺失；mid1 Q3(a) 同型题用 25 Mbps）。措辞整体仿 mid1 Q3(a) 原句，含 "do not apply a standard Ethernet minimum frame size"。
- (c) 150 km、6 Mbps、750-byte frame、stop-and-wait、GBN W=2：**回忆原值**；**传播速度 $2 \times 10^{8}\ \text{m/s}$ 为补齐值**（课程标准假设）；"receiver sends an ACK immediately…negligible / sender always has data available" 两句仿 mid1 Q2 场景补入。

### Question 2

- (a) 拓扑（router 连 3 个 hub、A 在 hub 1、B 在 hub 3、每 hub 三台主机）与三个 MAC 地址：**回忆原值**。**触发场景 "A pings B, B replies" 为补齐值**（仿 mid2 Q1 场景；回忆只记了 all cache 空）。回忆原话"以A的视角，写从A发出去的帧"在卷面写成 "frames as seen at A"——回忆中的 4 行空表只有按 A 所在网段上出现的 4 个帧（ARP request / ARP reply / ping request / ping reply）才能闭合，**这是全卷最大的一处推断**。B 的 MAC 在 A 网段的帧中不出现，推测真题将其给出作干扰项。"Hosts on different hubs are in different IP subnets / router is the default gateway" 两句为补齐值（跨子网 ARP 的前提）。
- (b) BSS、ESS、ad hoc WLAN 是否需要 AP：**回忆原值**。

### Question 3

- (a) 回忆稿当时只记了 "Dijkstra" 一词，初版网络图系补齐值；**2026-12-09 考生追忆补全边权**（原图形为一个菱形）：6 节点 u, v, w, x, y, z；边权 u–v 4、u–x 2、u–w 6、v–x 3、v–w 2、x–w 4、x–y 1、w–y 2、w–z 2、y–z 3，共 10 条无向边（双向同代价）。题目图与 Q3(a)(b) 解答均已按追忆边权整体重算。表格版式（N′ 列、D(·), p(·) 列、Step 0 初始化行、5 步空行）仿 mid2 Q2(a)。
- (b) 回忆只有 "least-cost" 一词：**按 mid2 Q2(b) 原句式补全**（least-cost-path tree rooted at u）。
- (c) forwarding vs routing、Dijkstra 做哪个 job：**回忆原值**，按卷面语气补全。

### Question 4

- (a) 198.30.6.10:53000 → 196.10.0.50:1200、求 server 回复四元组：**回忆原值**。
- (b) reliable delivery / delivery order / connection establishment 三点：**回忆原值**。

### Question 5

- (a) "光猫 M 有 4 个任务、分别说出职责"：**回忆原值**；场景段与设置表为**补齐值**——数值沿用 mid2 Q4 惯用段（H=192.168.20.30、M LAN 口=192.168.20.1、公网=203.0.113.6、DHCP/DNS/gateway 均为 M）；设备表述取 "home broadband gateway M (a combined modem and home router)" 以兼容回忆中的"光猫"。本小问疑似 mid2 Q4(a)（"identify the roles performed by R"）的变体；增补解答时已核对 mid2 Q4(a) 官方答案（四角色：DHCP server / DNS server / default gateway / NAT，不含 modem），解答照此口径作答，详见「Solutions」小节。
- (b) "H 问 DNS" 与 4 行表（Frame / Source IP / Destination IP / Purpose 列序）：**回忆原值**；其余按 mid2 Q4(b) 原句补全：example.net、服务器 198.51.100.80、"as seen at H"、"up to the first frame carrying the Web page"、"Omit ARP and TCP connection-establishment frames"。

### Solutions（2026-12-09 增补）

- 卷末「EE5609 Final Solutions and Marking Guide」为**考后 AI 重构的参考答案，非老师官方评分答案**；体例仿 mid2《Solutions and Marking Guide》（整卷题目在前、解答节独立在后）。解答措辞多处沿用两份期中卷官方解答的原句与方法：Q1(a) 仿 mid1 Q1 的 availability 计算式；Q1(b) 完全同构 mid1 Q3(a) 官方解法（$T_{\text{prop}}$ = 线缆 + repeaters → $\times 2$ 取往返 → $L_{\min} = R \times T_{\text{rt}}$ → $\lceil \cdot/8 \rceil$ 向上取整字节）；Q1(c) 仿 mid1 Q2（$T_{\text{cycle}} = T_{\text{tx}} + 2\,T_{\text{prop}}$、$U(W) = \min(1,\ W/\ldots)$）；Q2(a) 帧表 purpose 措辞仿 mid2 Q1(b)；Q3(a) 表格沿 mid2 Q2(a) 官方填表约定（节点入 N′ 后其列留空、N′ 连写如 ux）；Q5(a)(b) 逐句仿 mid2 Q4(a)(b) 官方答案（R→M）。
- **答案依赖补齐数据处**：Q1(b) 的 58 bytes 依赖补齐的 10 Mbps（真题若为其他速率 $R$，则 $L_{\min} = R \times 46\ \mu\text{s}$ 后向上取整字节；单向时延 23 μs 与往返 46 μs 本身只由回忆原值决定）；Q1(c) 三个数值均依赖补齐的传播速度 $2 \times 10^{8}\ \text{m/s}$；Q3(a)(b) 的表与树由 2026-12-09 追忆补全的网络图决定（若边权追忆有误，数值随之而变，算法流程本身不变）；Q2(a) 的帧序列在回忆的 MAC 地址与补齐的 ping 触发场景、跨子网前提下成立；Q5(b) 各行 IP 在回忆的 IP 与补齐场景下成立。
- **答案不随补齐数据变化**：Q1(a)、Q2(b)、Q3(c)、Q4(a)(b) 只依赖回忆原值。
- Q5(a) 四任务口径：按 mid2 Q4(a) 官方答案作答（DHCP server / DNS server / default gateway / NAT）。因回忆稿称 M 为「光猫」，若真题将 modem 职能（物理层调制解调、接入线路端接）计入四任务之一而替换上述某项，回忆稿无法判定——存档以 mid2 官方口径为准。

---

*最后更新：2026-12-09（增补 Solutions and Marking Guide；公式与符号 LaTeX 排版；Q3 网络图按考生追忆边权重构，两张网络图与解答树改用 Mermaid 绘制，Q3 解答同步重算）· 依据：`26final_test.md`（回忆稿）+ mid1/mid2《Questions & Solutions》卷面风格与官方解答 · 作者：60209978 Zhuang Zhanquan（AI 协助重构）*

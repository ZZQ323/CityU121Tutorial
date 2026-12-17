# L05B 从平面路由到两级路由：RIP/OSPF 与 BGP（EE5609 L5，PDF p44–p62）

> 覆盖 `EE5609_L5.pdf` 第 44–62 页，共 19 页。页码一律用 PDF 页码；本卷页脚编号与 PDF 页码一致，无偏移，故标题后不再括注页脚。
> 本讲对应课件 L5 的后半部分：平面路由为何不可扩展 → AS 与两级路由 → intra-AS（RIP/OSPF）→ 层次化 OSPF → inter-AS（BGP/eBGP/iBGP）→ 路径属性与策略 → 转发表如何被填满。

## 本讲速览

- 前面学的路由是"理想化的平面网络"：所有路由器相同、人人都知道全网。现实有两条硬约束——规模（scale，数十亿目的地，表存不下、更新会淹没链路）与行政自治（administrative autonomy，每个网络管理员要自己说了算），于是 Internet 把路由器聚合成 AS。
- 两级路由：intra-AS（域内）负责"AS 内部怎么走"，inter-AS（域间）负责"出 AS 走哪个门"。两者共同写同一张转发表：AS 内目的地只靠 intra-AS；AS 外目的地要 inter-AS 给出口、intra-AS 给到出口的路径。
- intra-AS 追求性能：RIP 是经典距离向量（DV，每 30 s 交换一次），OSPF 是链路状态（LS，LSA 泛洪 + Dijkstra），EIGRP 是 DV（原 Cisco 私有），IS-IS 是 ISO 标准的 LS。
- OSPF 再分层：area 0 为骨干（backbone），LSA 只在**本 area 或骨干**内泛洪；ABR 汇总本 area 的距离向骨干通告；每个节点只有本 area 的详细拓扑，对外部只知道"往哪个方向"。
- inter-AS 服从策略：BGP 是事实标准（"把 Internet 粘起来的胶水"），是路径向量（path vector）协议，通告的是 prefix + 属性（AS-PATH、NEXT-HOP），不是"距离"。
- eBGP 跨 AS 建立（两端各在本 AS，靠 AS 间物理链路）；iBGP 在 AS 内建立（逻辑全连接，不要求直连）。gateway router 两种都跑。
- AS-PATH 一举两得：收到含自己 AS 号的路由即丢弃（防环），长度短者优先（选路）；AS 再通告时把自己的 AS 号**加在最左边**。
- NEXT-HOP 只是一个 IP，不是出接口：必须拿它再查一次 IGP 路由（递归查表），才得到 interface——所以"BGP 定方向、IGP 定出口"。
- 为什么两种路由不同：policy（域间政策压过性能）、scale（层次化省表、省更新）、performance（域内才谈得上优化）。

## 逐页讲解

### P44 让路由可扩展：平面模型的三个不成立

- **页面类型**：问题提出页（标题 + 四条要点 + 一个装饰性小图）。
- **页面内容**：
  - 标题 "Making routing scalable"。副标题点明：我们此前的路由研究是**理想化的**（idealized）——"all routers identical"（所有路由器相同）、"network flat"（网络是平的）——"… not true in practice"（现实中不成立）。
  - 两条现实约束：
    1. **scale（规模）**：数十亿个目的地（billions of destinations）。后果有两条——"can't store all destinations in routing tables!"（路由表存不下所有目的地）、"routing table exchange would swamp links!"（路由表交换的流量会把链路淹掉）。
    2. **administrative autonomy（行政自治）**：Internet 是"a network of networks"（网络的网络）；"each network admin may want to control routing in its own network"（每个网络管理员都想控制自己网络里的路由）。
- **讲解**：这一页是全讲的"立案"，把前面所有路由算法（DV、LS）的共同前提拆掉。平面模型隐含两件事：一是**状态量**——每台路由器为每个目的地存一条表项，N 个目的地就是 O(N) 条，且每次拓扑变化都要把变化传播到所有路由器；二是**同质性**——所有人用同一套度量、听同一个指挥。规模上来后，第一条崩：表项数随全球前缀数线性增长，而每次抖动产生的更新量 ≈ 变化数 × 路由器数，两者相乘会把链路带宽吃光。自治这条更根本：Internet 由成千上万个互相不隶属的 ISP、企业、大学组成，没有人有权力命令别人"按我的度量算最短路"。所以出路只有一条——**聚合 + 分层**：把一大片路由器折叠成一个"黑盒"（AS），盒内自己管，盒间只交换"我这边有哪些网段可达"。
- **考点·易错**：
  - 问"为什么 Internet 路由需要分成 AS"，必须答两条：scale（路由表太大 + 路由更新流量太大）与 administrative autonomy（各管理域要自主决定路由）。只写"因为网络很大"拿不到分。
  - 易错：把"network flat"理解成"网络是平面的/二层平面"。这里 flat 指**没有层次、没有聚合**——每个路由器都要认识全世界每一个目的地。
  - 易错：把"routing table exchange would swamp links"说成"路由表太大占用内存"。这是两件事：前者是**带宽/控制流量**问题，后者才是**存储**问题，课件两条并列写。
  - 反推题：若题目给"某自治系统内部所有路由器运行同一协议、且不需要知道其他 AS 的内部拓扑"，问这解决了上面哪一条——答 scale（状态与更新被限制在域内）+ autonomy（协议与策略本地决定）。

### P45 Routing in the Internet：一页过渡，但定义藏在图里

- **页面类型**：章节过渡页（大标题 + 一段定义 + 一张三 AS 拓扑图）。注意：本页文字层几乎为空，AS 的定义是**印在图片里**的，只看文本会漏掉。
- **页面内容**：
  - 标题 "Routing in the Internet"。
  - 定义（图内文字）："For routing purpose, **Internet** is divided into **Autonomous Systems (AS)**. An AS is a **group of routers** under the authority of a **single administration**; e.g. an ISP."
  - 配图：三个云状区域 AS1、AS2、AS3。AS1 内含 1a、1b、1c、1d（1a–1c、1a–1d、1c–1b、1d–1b 互连成环）；AS2 内含 2a、2b、2c；AS3 内含 3a、3b、3c。AS1 的 1c 与 AS3 的 3a 相连，AS1 的 1b 与 AS2 的 2a 相连；各云边缘的路由器还各伸出短线接向图外的 "other networks"。
- **讲解**：这页在结构上是"上一节到此为止、下一节从这里开始"的铰链：P44 提出两条痛点，这页给出唯一的答案——**把路由器按管理权聚合成块**。"single administration"是关键词：AS 的边界不是地理边界、不是技术边界，而是**管理边界**（谁付钱、谁配置、谁负责）。一个 ISP 是典型 AS；一家大公司、一所大学也可以是一个 AS。所以"AS 内所有路由器听同一个管理员"这句话，直接解释了后面两件事：为什么 AS 内可以强制统一协议（P46），为什么 AS 间只能靠协商与策略（P53、P62）。看图要注意：**云内是密连线（同一管理员铺的），云间是单线（两个管理员之间的合同/互联）**，这条"内密外疏"的视觉差别就是两级路由的物理来源。
- **考点·易错**：
  - 背定义：AS = 处于**单一管理权限**（single administration）下的一组路由器（group of routers），例如一个 ISP。三个关键词缺一不可：group of routers、single administration、e.g. an ISP。
  - 易错：把 AS 说成"一种路由协议"或"一个网段"。AS 是**管理实体/路由器集合**；它内部跑什么协议由它自己定。
  - 易错：以为 AS 号就是 IP 前缀。AS 有独立编号（ASN），一个 AS 可以拥有很多前缀（补充：ASN 现为 32 位）。

### P46 Internet 的可扩展路由方案：AS、intra-AS、inter-AS、gateway

- **页面类型**：概念定义页（左右两栏要点 + 一张小图）。
- **页面内容**：
  - 总纲："Aggregate routers into regions known as **autonomous systems** (AS)（a.k.a. 'domains'）"——把路由器聚合成"自治系统"，也叫"域"。
  - 左栏 **intra-AS（aka intra-domain）**：同一 AS 内路由器之间的路由（"routing among routers within same AS ('network')"）。三条性质：AS 内**所有路由器必须运行相同的 intra-domain 协议**；**不同 AS 可以运行不同的** intra-domain 协议；**gateway router**——位于自己 AS 的"边缘"，与其他 AS 的路由器有链路。
  - 右栏 **inter-AS（aka inter-domain）**：AS 之间的路由（"routing among AS'es"）。性质：**gateway 既做 inter-domain 路由，也做 intra-domain 路由**。
- **讲解**：这页把 P45 的一个名词拆成一套制度。三个要点值得逐条抠：
  1. "同一 AS 内必须同协议"——因为域内拓扑要拼成一张一致的图（LS）或一致的距离表（DV），协议不同就无法互操作；这是**技术强制**。
  2. "不同 AS 可以不同协议"——这是**自治的体现**：AS 是管理边界，换协议不需要通知邻居，邻居也不关心，因为跨域只交换可达性（P53）。
  3. "gateway 两种都跑"——它一只脚在里、一只脚在外，所以必须同时懂"内部怎么走"和"外面谁能到"。这句话是 P54（eBGP/iBGP）与 P60（递归查表）的源头：gateway 是唯一同时持有两张信息的路由器。
- **考点·易错**：
  - 判断题高频："All routers in an AS must run the same intra-domain protocol"——**对**；"All routers in the Internet must run the same routing protocol"——**错**。
  - 名词对应：intra-AS = intra-domain = 域内；inter-AS = inter-domain = 域间；AS = domain。
  - gateway router 的定义要带两条：位于本 AS **边缘**、与**其他 AS** 的路由器有链路。只说"连接外网的路由器"不严谨（还要说明它在自己 AS 内也跑域内协议）。
  - 易错：把 gateway router 与后面 OSPF 的 "boundary router"（P51）混为一谈——两者都连外部，但 gateway 是 BGP 语境下的说法，boundary router 是 OSPF 层次里的角色名。

### P47 互联的 AS：一张转发表，两套算法

- **页面类型**：原理图页（路由器剖面图 + 三 AS 拓扑 + 两条结论）。
- **页面内容**：
  - 上半部分：一个路由器圆柱的剖面，里面画着两个椭圆——蓝色 "Intra-AS Routing" 与红色 "Inter-AS Routing"，两支箭头（蓝、红）**同时指向**同一个方框 "forwarding table"（转发表）。
  - 文字结论："forwarding table configured by intra- and inter-AS routing algorithms"（转发表由域内与域间路由算法共同配置）；下分两条：**intra-AS routing determine entries for destinations within AS**（域内路由决定"AS 内目的地"的表项）；**inter-AS & intra-AS determine entries for external destinations**（域间 + 域内共同决定"外部目的地"的表项）。
  - 下半部分：AS1（1a、1b、1c、1d）、AS2（2a、2b、2c）、AS3（3a、3b、3c）三个云。云内画着环形的 "intra-AS routing" 箭头（自己转圈），云与云之间是红色的 "inter-AS routing" 箭头（AS1↔AS2、AS1↔AS3），云间由黑色实线相连。
- **讲解**：这页的图回答了一个很容易被忽略的问题——**"两种路由协议"为什么不是两套互不相干的系统？** 因为它们的输出汇到同一张表。看剖面图：蓝色箭头与红色箭头都指向 forwarding table，谁也不覆盖谁，而是各管一段地址空间。再看下面的拓扑：云内的环形箭头是"自转"，表示域内协议只在本云的路由器之间交换信息，从不越界；云间的红箭头是"公转"，表示域间协议只在 AS 边界上交换**可达性**。于是外部目的地的表项是"两段拼出来的"：inter-AS 告诉你"去 8.8.8.0/24 请出 1c 这扇门"，intra-AS 告诉你"到 1c 走哪个接口"。这也是 P60 递归查表的前身——**一条外部路由在转发表里其实由两次查询合成**。
- **考点·易错**：
  - 必背一句："转发表由 intra-AS 与 inter-AS 算法共同配置：域内目的地靠 intra-AS，域外目的地靠 inter-AS 定出口 + intra-AS 定路径。"
  - 问"若一个 AS 只跑 OSPF、不跑 BGP，它的路由器能转发去外部的包吗"——答：只能靠默认路由（default route）硬指一个出口，无法按目的地选择不同出口，也拿不到外部可达性。
  - 易错：以为 inter-AS 路由"取代"intra-AS。红色箭头只在云与云之间，云内仍然是 intra-AS 的地盘。
  - 看图题常问"哪个箭头代表域间路由信息"——认红色跨云箭头；"云内的环形箭头代表什么"——域内路由，范围仅限本 AS。

### P48 inter-AS 路由在域内转发中的角色：到底交给哪个网关

- **页面类型**：问题驱动页（左边提问 + 右边两条编号要求 + 拓扑图）。
- **页面内容**：
  - 左栏设问："suppose router in AS1 receives datagram destined outside of AS1"（设 AS1 内某路由器收到一个目的地在 AS1 之外的数据报）；旁边一个红色"?"："router should forward packet to gateway router in AS1, but **which one**?"（应把包转给 AS1 的网关路由器，但**是哪一台**？）
  - 右栏给出 AS1 的域间路由必须做到的两件事：
    1. **learn which destinations reachable through AS2, which through AS3**——学到"哪些目的地经 AS2 可达、哪些经 AS3 可达"；
    2. **propagate this reachability info to all routers in AS1**——把这份可达性信息传播给 AS1 内的**所有**路由器。
  - 图：AS1 内 1a（左侧，旁边打"?"，并有粗箭头指向图外）、1b（右侧）、1c（上方）、1d（下方），四者互连；1c 连到 AS3 的 3a，1b 连到 AS2 的 2a；图左右两端都标着 "other networks"，说明每个 AS 还有别的外部邻居。
- **讲解**：这页把一个抽象结论变成一道"选门"题。包要出 AS，物理上只能走**本 AS 的某台 gateway**，可 AS1 里 1a、1b、1c 都各有对外链路——门不止一扇。选错门，包要么被邻居 AS 退回，要么绕地球一圈。所以"出口选择"必须由**目的地**决定：去 AS3 那边的网段走 1c，去 AS2 那边的走 1b。这就是第 1 条要求（学到"哪边通哪边"）。第 2 条同样关键：做出判断的只是边界上的 gateway，可**发包的是全 AS 的路由器**（1d 也要会发），所以可达性必须灌到每一台路由器——这正是 iBGP 的职责（P53 第三条、P58 第二步）。两条要求合起来说明：**域间路由不只是"边界上的事"，它必须把结论下发到域内每一台路由器**，否则 1d 根本不知道该往哪个方向丢包。
- **考点·易错**：
  - 问"为什么 AS 内非边界路由器也需要域间路由信息"，答：包可以由任意路由器发起/转发，它必须知道"去此外部目的地该用哪个 gateway"，否则只能丢掉或乱送。
  - 两条要求要能按编号背：①学可达性（哪个目的地方向走哪个邻居 AS）；②向全 AS 传播。
  - 易错：以为"有默认路由就够了"。默认路由只能表达"其余的都走这扇门"，当 AS 有多个出口且不同出口通向不同目的地时必然出错。
  - 易错：把"which one"答成"最近的那个 gateway"。选门的依据是**可达性/策略**，不是域内距离（距离只决定"到那扇门怎么走"，见 P60）。

### P49 域内路由协议：RIP、EIGRP、OSPF、IS-IS

- **页面类型**：协议清单页（四条要点，纯文字）。
- **页面内容**："most common intra-AS routing protocols"（最常见的域内路由协议）：
  - **RIP**（Routing Information Protocol）[RFC 1723]：classic **DV**（经典距离向量），"DVs exchanged every **30 secs**"（每 30 秒交换一次距离向量）；"no longer widely used"（已不再广泛使用）。
  - **EIGRP**（Enhanced Interior Gateway Routing Protocol）：**DV based**；"formerly Cisco-proprietary for decades (became open in **2013** [RFC 7868])"（曾为 Cisco 私有数十年，2013 年开放）。
  - **OSPF**（Open Shortest Path First）[RFC 2328]：**link-state routing**（链路状态路由）。
  - **IS-IS** 协议：ISO 标准，"not RFC standard"（不是 RFC 标准）。
- **讲解**：这页是一张"分类记忆表"，考法几乎固定为"给协议判 DV/LS"。记忆骨架：**RIP 与 EIGRP 属 DV 家族，OSPF 与 IS-IS 属 LS 家族**；两个"老资格"（RIP、IS-IS）都出自早期，两个"工程化"的（EIGRP、OSPF）都在企业网大量部署。要理解为什么 RIP 会"不再广泛使用"：DV 的收敛慢、计数到无穷（count-to-infinity）、最大跳数只有 15（补充），在大型网络上既慢又不稳；而 OSPF 用 LS 泛洪 + Dijkstra，收敛快、支持层次（P51），于是成为主流。EIGRP 虽是 DV，但用 DUAL 算法做到无环、快收敛，加上 Cisco 生态，长期占据企业网；2013 年开放（RFC 7868）后其他厂商也能实现。IS-IS 与 OSPF 同为 LS，区别在"出身"：IS-IS 来自 OSI 协议栈，由 ISO 标准化，所以课件特意注明它不是 RFC 标准——这是常考的一个"例外项"。
- **考点·易错**：
  - 匹配题必背：RIP→DV；EIGRP→DV；OSPF→LS；IS-IS→LS。**EIGRP 是唯一"看起来像 LS 其实不是"的陷阱**（名字里有 "Enhanced Interior"，易被误认为新式 LS）。
  - 数字：RIP 每 **30 s** 交换一次 DV；EIGRP 于 **2013** 年开放，RFC **7868**；OSPF 的 RFC 是 **2328**。
  - 易错：把 IS-IS 说成 IETF/RFC 标准。课件明写 "ISO standard, not RFC standard"。
  - （补充）课件把 RIP 引为 RFC 1723，那是 RIPv2 的文档；最早的 RIP（v1）是 RFC 1058。答题写课件给的 1723，若题目追问版本再区分。

### P50 OSPF 要点：open、LS 泛洪、Dijkstra、认证

- **页面类型**：机制要点页（四条 bullet，无图）。
- **页面内容**：
  - **"open"**：publicly available（公开可用，任何人可实现）——这是名字里 Open 的含义。
  - **classic link-state**（经典链路状态）：
    - 每台路由器把 OSPF 的 **link-state advertisements（LSA，链路状态通告）泛洪给整个 AS 内的所有其他路由器**，"directly over IP rather than using TCP/UDP"（直接封装在 IP 之上，不用 TCP/UDP）；
    - 链路代价度量（metrics）可以有多种："bandwidth, delay"（带宽、时延）；
    - 每台路由器都拥有**完整拓扑**，用 **Dijkstra 算法**计算转发表。
  - **security**：所有 OSPF 报文都经过**认证**（authenticated），"to prevent malicious intrusion"（防止恶意入侵）。
- **讲解**：这四条其实就是 LS 路由的"四件套"，可以和 DV 逐条对照着记：DV 只把"到各目的地的距离向量"发给**邻居**，LS 把"我这条链路的状态"发给**全 AS**；DV 里每台路由器只知道自己那一列数字（**邻居视角**），LS 里每台路由器手里有一张**全图**（**上帝视角**），所以能自己跑 Dijkstra。这正是 LS 收敛快、不会计数到无穷的根本原因：拓扑一变，新 LSA 泛洪到全网，人人重算，不会出现"邻居说 3、我说 4"的互相骗。代价是泛洪本身的开销与拓扑数据库的存储，这也解释了 P51 为什么还要在 OSPF 内部再分层。两个细节别漏：**OSPF 不走 TCP/UDP**（它是 IP 上的独立协议，协议号 89，补充），因为路由协议不能依赖"路由还没算好"的传输层；**认证**是域内协议少见的显式安全设计，防止有人伪造 LSA 把流量引走。至于度量，"bandwidth、delay"说明 OSPF 允许按链路带宽/时延设 cost，管理员可自定义权重——这就是"域内可以追求性能"的具体手段（对比 BGP 只能数 AS 跳数）。
- **考点·易错**：
  - 四个关键词：open（公开）、link-state 泛洪、Dijkstra、authentication。问"OSPF 属于哪类路由"必须答 link-state，不能答 DV。
  - 易错：说"OSPF 跑在 TCP/UDP 之上"。课件明写 "directly over IP"；可靠交付靠 OSPF 自己的确认/重传机制（补充），不靠 TCP。
  - 易错：把 LSA 说成"路由表"。LSA 描述的是**链路状态**（我连了谁、cost 多少），路由表是各路由器用 Dijkstra **算出来**的结果。
  - （补充）Dijkstra 出现等代价多路径时可做 **ECMP**（等代价多路径转发），把流量分摊到多条最短路——课件本页未提 ECMP，属补充结论，答题时以"OSPF 基于 Dijkstra，可支持等代价多路径"表述即可。
  - 本页说 LSA 泛洪"to all other routers in **entire AS**"，与 P51 的"只在 area 内泛洪"看似矛盾：P50 讲的是**扁平/经典** OSPF，P51 讲的是**层次化**部署后的实际行为，后者才是现代网络的常态。

### P51 层次化 OSPF：area 0、ABR、backbone router、boundary router

- **页面类型**：结构图页（拓扑图 + 四组角色标注）。
- **页面内容**：
  - 主结论："**two-level hierarchy**: local area, backbone"（两级层次：本地 area + 骨干）。
    - "link-state advertisements flooded **only in area, or backbone**"（LSA 只在**本 area 内或骨干内**泛洪）；
    - "each node has **detailed area topology**; only knows **direction** to reach other destinations"（每个节点拥有本 area 的详细拓扑；对别的目的地只知道"方向"）。
  - 图：顶部一大片浅蓝区域标 "**backbone**"（即 area 0），其下挂着三个用虚线椭圆圈的 area——area 1、area 2、area 3；路由器画成小圆柱。
  - 四类角色（图上的红/黑标注）：
    - **area border routers（ABR，区域边界路由器）**：把自己 area 内目的地的距离**"summarize"（汇总）**后在 backbone 中通告；
    - **backbone router（骨干路由器）**：只运行**限于 backbone** 的 OSPF；
    - **boundary router（边界路由器）**：连接到**其他 AS**；
    - **local routers（本地/内部路由器）**：①只在**本 area 内**泛洪 LS；②计算**本 area 内**的路由；③出 area 的包**交给 area border router** 转发。
- **讲解**：这页是 P44"规模"论证在 OSPF 内部的**同构复用**：全国一张图太大，就切成省（area），省里自己算，跨省只报"我这边有哪些方向"。效果有三：**拓扑数据库变小**（每台路由器只存本 area 的详细图 + 骨干的方向信息）、**泛洪范围变小**（LSA 不跨 area）、**Dijkstra 计算量变小**。代价是**最优性下降**：ABR 只通告"汇总后的距离"，所以跨 area 的路径是"先到 ABR 再走"的近似最短路，不是全局最优——这正是"层次化用最优性换可扩展性"的标准代价，考简答时常要写。
  四个角色要分清层次，别互相串：
  - **内部路由器（internal/local）**：所有接口都在同一个非骨干 area 里，只懂本 area。
  - **ABR**：接口同时落在**骨干**和**某个 area**——它是"翻译官"，把 area 内的距离汇总后灌进骨干，也把骨干的方向带回 area。
  - **backbone router**：接口**全部**在骨干（area 0）。注意 ABR 同时也是 backbone router（它有一脚在骨干），但反之不成立。
  - **boundary router（ASBR）**：一脚在 OSPF 域内、一脚在**别的 AS**（跑 BGP 或静态路由），负责把外部路由引进 OSPF。
  最容易错的是 ABR 与 boundary router：一个是"**区域**之间的边界"，一个是"**自治系统**之间的边界"。
- **考点·易错**：
  - 名词对应必背：骨干 = **area 0**；area 间 = ABR；AS 间 = boundary router（ASBR）；纯域内 = internal/local router。
  - 问"LSA 泛洪范围"，答"只在本 area 内，或骨干内"，**不能**答"整个 AS"（那是 P50 的扁平模型）。
  - 问"层次化 OSPF 的代价"，答"跨 area 只能得到汇总后的近似最短路，损失全局最优性"；换来的是表更小、泛洪更少、计算更快。
  - 易错：说"ABR 知道全网详细拓扑"。它只知道**本 area 详细 + 骨干方向**；"only knows direction"是课件的原话。
  - 易错：把 backbone router 与 ABR 当同义词。ABR 必然连着骨干，但骨干路由器不必连任何普通 area。

### P52 回到全景：intra-AS 与 inter-AS 的定义复述

- **页面类型**：过渡/复习页（与 P47 同一张 AS 拓扑，去掉了路由器剖面图与转发表）。
- **页面内容**：
  - 图：AS1、AS2、AS3 三个云，云内仍是环形 "intra-AS routing" 箭头；云与云之间仍是红色 "inter-AS routing" 箭头（AS3↔AS1、AS1↔AS2）。
  - 两条定义（用绿勾与红箭头作视觉标记）：
    - **intra-AS（aka "intra-domain"）**：routing among routers **within same** AS（"network"）——同一 AS **之内**路由器之间的路由；
    - **inter-AS（aka "inter-domain"）**：routing **among** AS'es——AS **之间**的路由。
- **讲解**：这页不是新内容，而是"讲完域内、准备讲域间"的复位动作：把 P47 的图重新摆出来，把 P46 的两条定义再念一遍，让读者带着全景进入 BGP。它的作用在复习时反而很大——**这一页就是两级路由的最小记忆图**：三个云 = 三个管理域；云内环 = 域内协议（RIP/OSPF）自转；跨云红箭头 = 域间协议（BGP）公转。看图时注意箭头方向：红箭头是双向的，表示两个 AS 之间**互相交换可达性**（每个方向各自通告"我这边有什么"），不是"数据包只能这么走"。还有一个细节：AS2 与 AS3 之间**没有**红箭头，因为它们不直连——没有物理/合同上的互联，就不可能有 eBGP 会话（P54）。
- **考点·易错**：
  - 两个定义只差一个介词：**within** same AS（域内）vs **among** AS'es（域间）。填空题常直接挖这两个词。
  - 易错：看到红箭头就以为"AS2 与 AS3 之间有路由"。图上没有 AS2–AS3 的箭头，说明二者不直接交换路由，去对方那边必须经 AS1 转（这正是 P59 多路径的来源）。
  - 名词等价：intra-AS = intra-domain；inter-AS = inter-domain；AS = domain。考试混用不扣分，但同一份答卷里要统一。

### P53 BGP：Internet 的胶水，四件事

- **页面类型**：概念页（五条要点，无图）。
- **页面内容**：
  - **BGP**（Border Gateway Protocol）是"**the de facto inter-domain routing protocol**"（事实上的域间路由协议）——"**glue that holds the Internet together**"（把 Internet 粘在一起的胶水）。
  - 作用：允许一个子网"**advertise its existence, and the destinations it can reach, to rest of Internet**"，课件把它拟人化为："I am here, here is who I can reach, and how"（我在这儿，这是我能到达的谁，以及怎么到）。
  - BGP 给每个 AS 提供四种手段：
    1. 从**邻居 AS** 获得目的地网络的可达信息（**eBGP**）；
    2. 依据可达信息**与 policy** 决定到其他网络的路由；
    3. 把可达信息传播给 **AS 内所有路由器**（**iBGP**）；
    4. 向**邻居网络**通告目的地可达信息。
- **讲解**：四条手段其实是 BGP 的**生命周期四步**：**收（eBGP 从邻居收）→ 选（按 policy 选路）→ 内传（iBGP 灌给全 AS）→ 外发（再通告给邻居）**。把它和 P48 的两条要求对照：第 1 条对应"收"，第 3 条对应"向全 AS 传播"——完全吻合，说明 P48 就是在为 BGP 铺路。三个词要抠准：
  - **de facto**（事实标准）：BGP 不是某个国际组织强制的规定，而是"用出来的"标准；全世界只有一个域间协议，所以它是"胶水"。
  - **policy**：第 2 条把 policy 与可达信息并列，是 BGP 区别于所有 IGP 的地方——IGP 算"最短路"，BGP 算"**可接受且最优**的路"。
  - **"I am here, here is who I can reach, and how"**：三个分句分别对应"我存在（宣告前缀）"、"我能到哪些网段（可达性）"、"怎么到（AS-PATH）"。这句几乎是简答题的标准答案。
- **考点·易错**：
  - 问"BGP 是什么类型的协议"，答：**path vector**（路径向量），域间、基于策略；不要答 DV 或 LS（虽然它像 DV 一样只和邻居交换，但它交换的是**整条 AS 路径**）。
  - 四步顺序要能背：eBGP 收 → policy 选 → iBGP 内传 → 再向外通告。
  - 易错：以为 eBGP 与 iBGP 是两个协议。**它们是同一个 BGP 协议的两种会话**，区别只在"对端是否在本 AS 内"。
  - 易错：把 "glue" 当成修辞而漏掉要点。它对应的是"**唯一**的域间协议，所有 AS 都必须实现它，否则无法接入 Internet"。

### P54 eBGP 与 iBGP 连接：跨 AS 的实线，域内的虚线

- **页面类型**：拓扑图页（三 AS 各四台路由器 + 两种连线 + 图例）。
- **页面内容**：
  - 图：AS1（1a、1b、1c、1d）、AS2（2a、2b、2c、2d）、AS3（3a、3b、3c、3d），每云四台路由器。
  - 图例两种线：
    - **红色粗虚线 = eBGP connectivity**（eBGP 连接）：只画在**跨 AS 的物理链路**上——1c–2a、2c–3a 两段；
    - **蓝色细虚线 = logical iBGP connectivity**（逻辑 iBGP 连接）：画在**每个 AS 内部**，四台路由器两两相连，构成**全连接（full mesh）**。
  - 红圈标出的是 **1c、2a、2c、3a** 四台路由器，图注："**gateway routers run both eBGP and iBGP protocols**"（网关路由器同时运行 eBGP 与 iBGP）。
- **讲解**：这页是全卷最容易被画错的一页，关键在两种线的**性质不同**：
  - **eBGP 是"真的有一根线"**：会话两端分别属于两个 AS，必须落在 AS 间的那条物理链路上（1c 与 2a 直连、2c 与 3a 直连）。所以 eBGP 邻居数很少——只有跨界的端口才有。
  - **iBGP 是"逻辑的"**：蓝虚线并不对应物理链路，它表示"两个路由器之间建立了 iBGP 会话"，报文实际要**穿过 AS 内部的若干跳**（由 IGP 送达）。因此 iBGP 可以"隔空"相连，但代价是**必须全连接**：AS 内每台路由器都要和其他所有路由器建会话，否则从 gateway 学到的路由传不到某些角落（n×(n−1)/2 条会话，n 大时非常重；补充：实际用 route reflector 或 confederation 缓解）。
  - **gateway 的角色**：1c 是 AS1 唯一的出口，它同时是"对 AS2 的 eBGP 发言人"和"AS1 内部的 iBGP 源头"；2a、2c 分居 AS2 两端（一个朝 AS1、一个朝 AS3），所以 AS2 是**转接（transit）**网络；3a 是 AS3 的入口。
  - 看图口诀：**跨云的粗红线是 eBGP，云内的细蓝网是 iBGP；红圈里的路由器两种都跑。**
- **考点·易错**：
  - 问"iBGP 邻居之间需要直连吗"，答：**不需要**，iBGP 是逻辑连接，底层靠 IGP 可达即可；但必须是**全连接**（或使用反射器）。
  - 问"哪台路由器跑 eBGP"，答：只有 gateway（本例 1c、2a、2c、3a）；非 gateway 路由器只跑 iBGP。
  - 易错：把 iBGP 说成"AS 之间的 BGP"。i 是 **internal**——**AS 内部**；e 是 **external**——**AS 之间**。
  - 易错：认为 eBGP 会话也画在 AS 内部。图上红线只跨云，云内一条红线都没有。
  - 数会话题：n 台路由器全连接 iBGP 需 $n(n-1)/2$ 条会话；本题每 AS n=4，故 6 条。

### P55 BGP 基础：会话、路径、以及"承诺"

- **页面类型**：概念 + 拓扑页（两条要点 + 一张带通告箭头的图）。
- **页面内容**：
  - **BGP session（会话）**：两个 BGP 路由器（"**peers**"，对等体）在**半永久（semi-permanent）TCP 连接**上交换 BGP 报文；交换的内容是"到不同目的地网络**前缀**的**路径**"（BGP 是 "**path vector**" 协议）。
  - **通告的语义**：当 AS3 的 gateway **3a** 向 AS2 的 gateway **2c** 通告路径 "**AS3, X**" 时——"**AS3 promises to AS2 it will forward datagrams towards X**"（AS3 向 AS2 **承诺**：会把去往 X 的数据报转发下去）。
  - 图：AS1、AS2、AS3 三云；X 是挂在 AS3 边缘的一个目的地网络；从 3a 指向 2c 的红色粗箭头标注 "**BGP advertisement: AS3, X**"。
- **讲解**：两个词撑起这一页——**path vector** 与 **promise**。
  - **path vector**：BGP 通告的不是"距离 5"，而是"**一条完整的 AS 序列**"。为什么必须给整条路径？因为距离向量在域间会出两个致命问题：①**无法防环**（AS 之间没有统一的度量，计数到无穷会真的把包转圈）；②**无法表达策略**（"我不走 AS Y"这种话，用距离根本说不出来）。给出整条 AS 序列，两个问题一起解决：序列里出现自己就说明有环（P57），序列的形状可以拿来套策略（P58）。
  - **promise（承诺）**：这是 BGP 的语义核心，也是它和"链路状态泛洪"最大的不同。OSPF 泛洪的是**事实**（"我这条链路 up、cost=1"），谁都可以验证；BGP 通告的是**承诺**（"你发给我，我一定往下送"）。承诺是可以**不做**的——AS 完全可以收下路由却不通告出去（P58 的"based on policy"），这正是"策略路由"的制度基础。理解这一点，就能明白为什么 BGP 的路由不等于最短路径，而等于"经过谈判后各方都愿意走的路"。
  - 记法：**"AS3, X" = 前缀 X + 路径 AS3"**。读作"去 X，要经过 AS3"；AS3 是**起源 AS**（X 所在的 AS），位于 AS-PATH 的**最右端**。等 AS2 再往外说的时候，会变成 "AS2, AS3, X"（P58）——**新的 AS 号加在最左边**。
- **考点·易错**：
  - 解释 "AS3, X" 的含义：X 是目的前缀，AS3 是该前缀已经过的 AS 序列（此处只有一个，即起源 AS）；语义是 AS3 承诺为去 X 的流量转发。
  - 问"BGP 为什么跑在 TCP 上"，答：路由信息必须可靠、有序地送达（一条 UPDATE 丢了会导致路由黑洞），用 TCP 免去自己实现重传（补充：TCP 端口 179）。
  - 易错：把 "semi-permanent" 理解成"临时连接"。它指连接**长期保持**（靠 KEEPALIVE 维系，P56），只有出错或策略变更才拆。
  - 易错：把 AS-PATH 的顺序写反。**最左 = 最近经过的 AS（最后加进来的），最右 = 起源 AS**。

### P56 BGP 的四种报文：OPEN / UPDATE / KEEPALIVE / NOTIFICATION

- **页面类型**：要点清单页（四条定义，纯文字）。
- **页面内容**："BGP messages exchanged between peers over **TCP connection**"；BGP 报文 [RFC 4371] 分四种：
  - **OPEN**：打开到远端 BGP 对等体的 TCP 连接，并对发送方 BGP 对等体**认证**；
  - **UPDATE**：通告**新路径**（或**撤销**旧路径）；
  - **KEEPALIVE**：在没有 UPDATE 时**保持连接存活**；同时也用来**确认（ACK）OPEN 请求**；
  - **NOTIFICATION**：报告上一条报文中的**错误**；也用于**关闭连接**。
- **讲解**：四种报文正好覆盖一条会话的**生命周期**：**建（OPEN）→ 改（UPDATE）→ 保（KEEPALIVE）→ 断/报错（NOTIFICATION）**。逐个抠：
  - **OPEN** 干两件事：建 TCP、**认证对端**（互相确认"你是哪个 AS 的哪台路由器、AS 号是多少"）。所以 BGP 的邻居关系不是"能 ping 通就行"，而是要先"对上身份"。
  - **UPDATE** 是唯一携带路由的报文，而且**一条报文同时承担"加"和"删"**：既带新路径（NLRI），也带要撤销的前缀（withdrawn routes，补充）。这解释了为什么 BGP 不需要单独的"撤销报文"。
  - **KEEPALIVE** 是"心跳"，兼作 OPEN 的确认——所以 BGP 没有专门的 ACK 报文，靠 KEEPALIVE 兼职（这也说明它依赖 TCP 的可靠传输，自己不再造一套确认机制）。
  - **NOTIFICATION** 是"错误报告 + 挂断电话"：检测到格式错、hold timer 超时、不支持的能力等，就发一条 NOTIFICATION 然后关连接。注意它**兼作正常关闭**的手段——想优雅地拆会话，也发它。
- **考点·易错**：
  - 四问四答要秒回：建连+认证→OPEN；通告/撤销路由→UPDATE；保活+ACK OPEN→KEEPALIVE；报错+关闭→NOTIFICATION。
  - 易错：以为 KEEPALIVE 携带路由信息。它**不携带**任何前缀。
  - 易错：以为 UPDATE 只能"加"不能"删"。它同时能撤销（withdrawn routes）。
  - 易错：以为 NOTIFICATION 只用于出错。它也是**正常的关闭手段**。
  - （补充）课件引 [RFC 4371]，而 BGP-4 的报文定义在 **RFC 4271**（4371 是 Best Path Selection 的信息性文档），疑为笔误；答题写"BGP-4（RFC 4271）"更稳。

### P57 路径属性与 BGP 路由：prefix + AS-PATH + NEXT-HOP

- **页面类型**：概念页（定义 + 属性 + 策略三条）。
- **页面内容**：
  - BGP 通告的一条路由 = **prefix + attributes**（前缀 + 属性）。prefix 是被通告的目的地。
  - 两个重要属性：
    - **AS-PATH**：该前缀的通告**已经过的 AS 列表**（list of ASes through which prefix advertisement has passed）；
    - **NEXT-HOP**：指示"到下一跳 AS 的、**具体的 AS 内路由器**"（specific internal-AS router to next-hop AS）——注意它是一个**IP 地址**。
  - **policy-based routing（基于策略的路由）**：
    - 收到路由通告的 gateway 用 **import policy** 决定**接受/拒绝**该路径（例："never route through AS Y"，绝不经过 AS Y）；
    - AS 的 policy **也决定是否把该路径再通告**给其他邻居 AS（即 export 方向）。
- **讲解**：这页把 P55 的"路径"落成两个可考的字段。
  - **AS-PATH 是"足迹"**：每经过一个 AS 的通告，就在最左边盖一个章（P58）。它有两个用途，考试要成对写：**①防环**——收到一条 AS-PATH 里含**自己 AS 号**的路由，直接丢弃，因为那意味着"从我这儿出去又绕回我这儿"；**②选路**——AS 跳数短者优先（默认首选准则之一，补充）。这两条合起来就是"用路径本身当度量"，绕开了"域间没有统一 cost"的死结。
  - **NEXT-HOP 是"下一站的 IP"**：注意课件的措辞 "specific **internal-AS router** to next-hop AS"——它指向的是下一跳 AS 里那台路由器的**内部接口地址**（例如 2c 收到的 "AS3,X" 里，NEXT-HOP 是 3a 在 2c–3a 链路上的地址）。它**不是出接口**，也不是"下一个 AS 号"。这一点直接决定了 P60 的递归查表：BGP 只给一个 IP，要把它丢进 IGP 的表里再查一次，才知道从哪个 interface 发出去。
  - **两个方向的策略**：import policy 管"**收不收**"（我不愿意经过 AS Y，就在入口把带 Y 的路由拒掉）；export policy 管"**说不说**"（我收下了，但我不告诉邻居，因为我不想替别人白转发）。一收一发，构成了域间的"商业合同"。要注意：**拒绝一条路由 ≠ 不能发包**——若还有别的路径可用，只是这条不用；若全被拒，该目的地就不可达。
- **考点·易错**：
  - 问"AS-PATH 有哪两个作用"，答：防环（含本 AS 号即丢弃）+ 选路（长度短者优先）。
  - 问"AS-PATH 与 NEXT-HOP 的区别"，答：AS-PATH 是**经过的 AS 序列**（用于防环/选路）；NEXT-HOP 是**下一跳路由器的 IP 地址**（用于转发，需 IGP 解析）。
  - 易错：把 NEXT-HOP 当成"下一个 AS 的编号"。它是**IP 地址**，而且通常属于邻居 AS 的路由器。
  - 易错：以为"不收某条路由"等于"不通"。策略只影响选路，物理可达性另说。
  - 判断题高频："BGP 的路由选择只依据 AS-PATH 长度"——**错**，还有 policy、NEXT-HOP 可达性、以及本地偏好等（补充），课件强调 policy 优先。

### P58 路径通告与策略：AS2 收下、内传、再加自己的号发出

- **页面类型**：过程图页（三步编号说明 + 通告箭头）。
- **页面内容**：
  - 图：AS1（1a、1b、1c、1d，1c 在右侧靠近 AS2）、AS2（2a 在左、2c 在右、2b/2d 上下）、AS3（3a 在左、3b/3c/3d，X 挂在 AS3 右侧）。三条红色箭头分别标 **AS3,X**（3a→2c）、**AS3,X**（2c→2a 与 2c→2d，iBGP 内传）、**AS2,AS3,X**（2a→1c）。
  - 三步说明：
    1. "AS2 router **2c** receives path advertisement **AS3,X** (via **eBGP**) from AS3 router **3a**"——2c 经 eBGP 从 3a 收到 AS3,X；
    2. "based on **AS2 policy**, AS2 router 2c **accepts** path AS3,X, **propagates (via iBGP) to all AS2 routers**"——按 AS2 的策略，2c 接受该路径，并经 iBGP 传给 AS2 内**所有**路由器；
    3. "based on **AS2 policy**, AS2 router **2a** advertises (via **eBGP**) path **AS2, AS3, X** to AS1 router **1c**"——按 AS2 的策略，2a 经 eBGP 向 1c 通告 AS2,AS3,X。
- **讲解**：这页是 BGP 的"全流程样板"，注意三个动作的**接口类型不同、方向不同**：
  - **第一步（收）**：跨 AS，走 **eBGP**，发生在 2c（它是对 AS3 的 gateway）。此时 AS-PATH 里只有 AS3——因为这条路是从 AS3 那边传过来的，此前没经过别的 AS。
  - **第二步（内传）**：AS 内，走 **iBGP**，从 2c 发给 2a、2b、2d。**注意此时 AS-PATH 不变**（还是 AS3），变的只是"谁知道这件事"。这一步对应 P48 的第 2 条要求（把可达性灌给全 AS）、P53 的第 3 条手段。
  - **第三步（外发）**：又跨 AS，走 **eBGP**，发生在 2a（它是对 AS1 的 gateway）。**关键动作：AS2 把自己加在最左边**，于是 "AS3,X" → "**AS2,AS3,X**"。这就是 AS-PATH 增长的唯一机制，也是防环的物理基础。
  - **两次 "based on AS2 policy"** 是重点：第一次决定"**收**"（import），第二次决定"**发**"（export）。AS2 在这里扮演 **transit（转接）**角色——它愿意替 AS3 和 AS1 之间的流量转发，通常因为这是它的商业关系（客户/提供商/对等）。若 AS2 是纯 stub（只连一个上游），它就会"收但不发"，甚至"不发也不收"。
  - 一句话串起来：**eBGP 收 → iBGP 内传（路径不变）→ eBGP 外发（路径前插本 AS 号）**。
- **考点·易错**：
  - 问"1c 收到的 AS-PATH 是什么"，答 **AS2, AS3**（前缀仍是 X）；不是 AS3，也不是 AS2。
  - 问"AS-PATH 什么时候变长"，答：**每次被某个 AS 向另一个 AS 再通告时**，该 AS 把自己的 AS 号加在**最左**。
  - 易错：以为 iBGP 内传时也会加 AS 号。**不会**——同一条路由在 AS 内传播，AS-PATH 原样不动。
  - 易错：把第二步说成"2c 用 eBGP 告诉 2a"。AS 内部一律 iBGP；eBGP 只跨 AS 边界（P54）。
  - 看图题：2c→2a 与 2c→2d 两支红箭头是 iBGP，2a→1c 那支才带 "AS2," 前缀——从标签就能反推哪一步加了 AS 号。

### P59 多路径：1c 同时学到两条，按策略选一条

- **页面类型**：过程图页（多路径对比 + 三条 bullet）。
- **页面内容**：
  - 图：AS1（1a、1b、1c、1d）、AS2（2a、2b、2c、2d）、AS3（3a、3b、3c、3d，X 在右侧）。**关键变化：AS1 的 1c 与 AS3 的 3a 之间多了一条直连链路**（一条长黑线从 1c 横穿到 3a）。
  - 红箭头标注：3a→1c 直连方向标 **AS3,X**；2a→1c 标 **AS2,AS3,X**；1c 向 1a、1b、1d 三台路由器各发一支标 **AS3,X** 的 iBGP 箭头。
  - 三条说明：
    1. "**AS1 gateway router 1c learns path AS2,AS3,X from 2a**"；
    2. "**AS1 gateway router 1c learns path AS3,X from 3a**"；
    3. "**based on policy, AS1 gateway router 1c chooses path AS3,X and advertises path within AS1 via iBGP**"。
  - 小结句："gateway router may learn about **multiple** paths to destination"（网关路由器可能学到**多条**到同一目的地的路径）。
- **讲解**：这页是"BGP 要选路"的最小完整案例，注意三点：
  - **拓扑为什么变了**：P55/P58 里 AS1 只通过 2a 连 AS2、AS2 通过 2c 连 AS3，去 X 必须"绕"AS2；这一页给 1c 加了一条直连 3a 的链路，于是 1c 同时握着两条真实可用的路。出题人加这条线，就是为了制造"多路径"。
  - **两条路的差别**：经 AS2 的 AS-PATH 是 **AS2, AS3**（2 个 AS），直连的是 **AS3**（1 个 AS）。按"最短 AS-PATH 优先"，直连胜出；按"少经过一个转接 AS"，也胜出；按"少一次域间转发、时延更低"，还是胜出。课件只说 "based on **policy**"，但结论与三条常规准则一致，答题时可以两条都写：**策略允许 + AS-PATH 更短**。
  - **选完之后干什么**：1c 只把**选中的那条**（AS3,X）通过 iBGP 灌给 AS1 内所有路由器（图上三支红箭头指向 1a、1b、1d）。这一步说明 **iBGP 传播的是"决策结果"，不是"全部候选"**——域内路由器不需要知道备选路径，只需要知道"去 X 走 1c"。这与 P48 的"propagate reachability to all routers"完全对应，也是 P60 转发表能算出来的前提。
- **考点·易错**：
  - 问"1c 有几条到 X 的路由、分别是什么"，答：两条——**AS3,X（来自 3a，直连）** 与 **AS2,AS3,X（来自 2a，经 AS2）**。
  - 问"1c 选哪条、为什么"，答：选 **AS3,X**；理由写"policy 允许 + AS-PATH 更短（1 跳 vs 2 跳）"最稳。
  - 易错：以为 1c 会把两条都灌给 AS1 内部。课件明写只通告**选中的那条**。
  - 易错：把 "gateway may learn multiple paths" 理解成"只有 gateway 才有多路径"。普通路由器从 iBGP 也可能学到多条（来自不同 gateway），只是本例中被 gateway 先筛掉了。
  - 数字陷阱：AS-PATH 长度数的是 **AS 个数**，不是路由器跳数；AS2,AS3 长度为 2，AS3 长度为 1。

### P60 填充转发表（1d）：BGP 给方向，OSPF 给接口

- **页面类型**：机制图页（拓扑 + 放大的转发表 + 三条 bullet）。
- **页面内容**：
  - 图：与 P59 相同的拓扑（1c–3a 直连仍在）。AS1 内标注了**本地链路接口号**：在 **1a**，去 1b 的链路标 **1**、去 1d 的链路标 **2**；在 **1d**，去 1c 的链路标 **1**、去 1a 的链路标 **2**。图左侧注明 "local link interfaces at 1a, 1d"。
  - 放大的转发表（属于 **1d**，画在路由器圆柱旁）：两列 `dest | interface`，有效行为 **1c → 1**、**X → 1**（其余为省略号）。
  - 三条 bullet：
    1. "recall: **1a, 1b, 1d learn via iBGP from 1c**: 'path to X goes through 1c'"——1a、1b、1d 经 iBGP 从 1c 学到"去 X 的路径经过 1c"；
    2. "at **1d**: **OSPF intra-domain routing**: to get to **1c**, use **interface 1**"——在 1d，用 OSPF 域内路由算：到 1c 走接口 1；
    3. "at 1d: **to get to X, use interface 1**"——所以在 1d，去 X 也用接口 1。
- **讲解**：这页是"**递归查表（recursive lookup）**"的标准演示，也是全讲最值得反复看的一页。链条只有两步，但每步的信息来源完全不同：
  1. **BGP 那一步**：1d 从 iBGP 得到的不是"接口"，而是"**去 X 要经过 1c**"——也就是 NEXT-HOP 是 1c 的地址。BGP 表里 X 这一项指向的是**另一台路由器**，不是一条链路。
  2. **IGP 那一步**：1d 拿 "1c" 这个地址去查 OSPF 算出的域内路由表，得到 "1c → interface 1"。把这一步的结果**回填**给 X，就得到 "X → interface 1"。
  所以转发表里 X 那一行的 interface，其实是**两次查询的复合结果**：`X →(BGP)→ 1c →(OSPF)→ interface 1`。这也解释了三件事：
  - **为什么 BGP 表不能直接给出接口**：AS 间的"下一跳"是另一个 AS 里的一台路由器，BGP 不知道、也不该知道本 AS 内部的链路细节；域内拓扑是 IGP 的地盘（P47 的"两套算法共同配置一张表"）。
  - **为什么 IGP 挂了 BGP 路由就废了**：若 OSPF 算不出到 1c 的路由（1c 不可达），那么 "X via 1c" 这条 BGP 路由就**无法安装**到转发表（BGP 会认为 next-hop 不可达而不用它），哪怕 BGP 会话本身还活着。
  - **为什么 1d 走 interface 1 而不是 2**：1d 的接口 2 通向 1a，接口 1 直连 1c；到 1c 的最短路就是那条直连链路，所以是 1。**接口号不是全局统一编号**，只是"本机端口编号"，1a 的 1 号口和 1d 的 1 号口是两条不同的物理链路。
- **考点·易错**：
  - 给拓扑 + "1c 是 X 的 next-hop" + "1d 到 1c 走接口 1"，问"1d 的转发表里 X 指向哪个接口"——答 **1**，并写出两步链条。
  - 问"BGP 路由为什么需要 IGP 配合"，答：NEXT-HOP 是 IP 地址，必须由 IGP 解析成出接口（递归查表）；next-hop 不可达则路由不可用。
  - 易错：把 1a 的接口 2 与 1d 的接口 2 当成"同一条链路"。它们只是各自的本地编号，恰好都指向 1a–1d 这条链路的两端而已。
  - 易错：以为 iBGP 通告里带的是"接口"。iBGP 带的是路径/下一跳（本课件的简化表述是"经过 1c"）。
  - （补充）真实 BGP 中，iBGP 重新通告时默认**不修改 NEXT-HOP**，仍是外部 peer（如 3a）的地址，于是 1d 要对 **3a 的地址**做递归查表；课件为了讲清"出口是 1c"把它简化成"经过 1c"。考试按课件答"经 1c"，若题目明确问"iBGP 是否改 next-hop"，答"默认不改"。

### P61 填充转发表（1a）：同一目的地，不同接口

- **页面类型**：机制图页（与 P60 同一张图，换一台路由器 + 五条 bullet）。
- **页面内容**：
  - 图：拓扑不变（1c–3a 直连）；1a 旁标注接口 **1**（去 1b）与 **2**（去 1d）。
  - 放大的转发表（属于 **1a**）：`dest | interface`，有效行为 **1c → 2**、**X → 2**。
  - 五条 bullet（前三条是 P60 的复述，后两条是新增）：
    1. 1a、1b、1d 经 iBGP 从 1c 学到"去 X 的路径经过 1c"；
    2. 在 1d：OSPF 算到 1c 走接口 1；
    3. 在 1d：去 X 走接口 1；
    4. "**at 1a: OSPF intra-domain routing: to get to 1c, use interface 2**"——在 1a，OSPF 算到 1c 走接口 **2**；
    5. "**at 1a: to get to X, use interface 2**"——所以在 1a，去 X 也走接口 **2**。
- **讲解**：这页与 P60 构成**对照实验**：目的地同为 X、BGP 结论同为"经 1c"，但两台路由器给出的接口不同（1d 用 1，1a 用 2）。原因不在 BGP，而在 **IGP 的最短路**：1a 到 1c 没有直连链路，最短要走 1a→1d→1c，所以第一跳是"去 1d"的接口 2；1d 到 1c 有直连链路，所以用接口 1。这正好把上一页的结论钉死——**BGP 只决定"往哪个 gateway 方向走"，"从哪个本地端口迈出第一步"完全由 IGP 决定**。换句话说，同一张 BGP 表可以派生出**每个路由器各不相同**的转发表项。这也解释了一个常见的运维现象：域间路由一切正常，但某台路由器到 gateway 的 IGP 路径变了（链路 cost 调整），它的外部流量出口端口就会跟着变，而 BGP 表一条都没动。
- **考点·易错**：
  - 问"为什么 1a 与 1d 去 X 的接口不同"，答：BGP 只给"经 1c"，出接口由各自到 1c 的 OSPF 最短路决定；1a→1d→1c 故用接口 2，1d→1c 直连故用接口 1。
  - 问"若把 1a–1d 链路 cost 调大，1a 的 X 表项会怎样"，答：可能改走 1a→1b→1c，接口变成 1；BGP 表不变。
  - 易错：以为"所有路由器去同一目的地都用同一个接口"。接口是**本地的**，逐路由器不同。
  - 易错：把表中 "1c → 2" 理解成"去 1c 要经过两台路由器"。它只是"目的 1c，出接口 2"。
  - 本页 bullet 1–3 与 P60 完全重复（课件复制粘贴），读的时候只需关注 4–5 两条新增内容。

### P62 为什么 intra-AS 与 inter-AS 不同：policy、scale、performance

- **页面类型**：总结对比页（三条并列理由）。
- **页面内容**：
  - **policy（策略）**：
    - inter-AS：管理员**想要控制**自己的流量怎么走、"who routes through its network"（谁可以穿过它的网络）；
    - intra-AS：**单一管理员**（single admin），所以 policy 不太是问题（"less of an issue"）。
  - **scale（规模）**：
    - **hierarchical routing saves table size, reduced update traffic**（层次化路由节省表大小、减少更新流量）。
  - **performance（性能）**：
    - intra-AS：**can focus on performance**（可以专注性能）；
    - inter-AS：**policy dominates over performance**（策略压过性能）。
- **讲解**：这页是全讲的"收口"，把前 18 页的所有设计选择归结为三条理由，考试几乎必考。逐条展开：
  - **policy**：域内只有一个老板，度量怎么设、走哪条路，都是内部事务，冲突可以用行政手段解决；域间是**多个互不隶属、甚至互相竞争**的实体，路由选择直接对应钱（谁付转接费、谁借谁的路），所以必须能表达"我不给谁转、我不走谁"。这就是 BGP 存在的第一理由，也是"BGP 通告 = 承诺"的含义（P55）。
  - **scale**：域内用 area 分层（P51），域间用 AS 聚合（P46/P47），本质是同一招——**把细节折叠起来，只暴露摘要**。折叠的代价是最优性（跨 area 只是近似最短路），收益是表项数与更新量从"全局"降到"局部"。
  - **performance**：域内拓扑已知、度量可控，于是可以真的算最短路、可以做流量工程、可以 ECMP；域间连"对方内部是什么样"都不知道（AS 是黑盒），能拿到的只有 AS 跳数和策略标签，所以"性能"只能退居次席。
  一句话对照：**intra-AS 是"工程问题"（怎么最快），inter-AS 是"政治/商业问题"（怎么允许）**。
- **考点·易错**：
  - 三个词必须能默写并各配一句解释：**policy、scale、performance**。
  - 标准答法：①域间涉及多个管理域，策略（谁能穿、走谁）优先于性能；域内单一管理域，策略冲突小；②层次化（AS、area）减小路由表与更新流量；③域内可以专注性能优化，域间 policy dominates。
  - 易错：只答"因为规模大"。policy 是三条里最"域间特有"的一条，漏掉必扣分。
  - 易错：说"inter-AS 也用最短路，只是跳数少"。域间根本没有统一 cost，BGP 数的是 **AS 跳数 + 策略**，不是链路代价。
  - 反过来问"为什么 OSPF 不能直接用于域间"，答：①OSPF 要求全 AS 共享拓扑，域间做不到（管理域不愿暴露内部）；②OSPF 没有 policy 表达能力；③规模上泛洪不可行。

## 本讲小结

| 要点 | 必须能背/能算 |
|---|---|
| 平面路由为何不可扩展 | 两条：scale（数十亿目的地 → 表存不下、路由表交换淹没链路）+ administrative autonomy（各管理员要自治）。 |
| AS 的定义 | 处于**单一管理权限**（single administration）下的**一组路由器**，例：一个 ISP。AS = domain。 |
| 两级路由的分工 | intra-AS 管 AS 内目的地；外部目的地 = inter-AS 定出口 + intra-AS 定到出口的路径；两者共同配置**同一张**转发表。 |
| AS 内协议 | 同一 AS 内**必须**同协议；不同 AS **可以**不同协议。gateway 在 AS 边缘、连其他 AS、同时跑 intra 与 inter。 |
| 域内协议分类 | RIP→DV（每 30 s，RFC 1723，已少用）；EIGRP→DV（原 Cisco 私有，2013 开放，RFC 7868）；OSPF→LS（RFC 2328）；IS-IS→LS（ISO 标准，非 RFC）。 |
| OSPF 四要点 | open（公开）；LS 泛洪（**直接跑在 IP 上**，不用 TCP/UDP）；Dijkstra 算表；所有报文认证。度量可用 bandwidth/delay。 |
| 层次化 OSPF | 两级：local area + backbone（area 0）；LSA 只在**本 area 或骨干**泛洪；ABR 汇总本 area 距离向骨干通告；backbone router 只跑骨干；boundary router 连其他 AS；local router 出 area 的包交给 ABR。 |
| 层次化的代价 | 每节点只有本 area 详细拓扑、对他处"只知道方向"；跨 area 是汇总后的近似最短路，损失全局最优。 |
| BGP 的定位 | 事实上的域间协议、"Internet 的胶水"；path vector；报文跑在**TCP** 上（补充：端口 179）。 |
| BGP 四件事 | eBGP 从邻居收 → 按 policy 选路 → iBGP 灌给 AS 内所有路由器 → 再向邻居通告。 |
| eBGP vs iBGP | eBGP：跨 AS，两端分属不同 AS，落在 AS 间物理链路上（1c–2a、2c–3a）；iBGP：AS 内，**逻辑**全连接，不要求直连；gateway 两种都跑。 |
| BGP 四种报文 | OPEN（建 TCP + 认证）；UPDATE（通告新路径/撤销旧路径）；KEEPALIVE（保活 + ACK OPEN）；NOTIFICATION（报错 + 关闭）。 |
| 路径属性 | 路由 = prefix + attributes；AS-PATH = 经过的 AS 列表（最右为起源 AS）；NEXT-HOP = 下一跳 AS 中**具体路由器的 IP**。 |
| AS-PATH 的两用 | 防环（含本 AS 号即丢弃）+ 选路（短者优先）；再通告时把本 AS 号加在**最左**。 |
| 策略的两个方向 | import policy 决定收不收（如"绝不经过 AS Y"）；export policy 决定是否再通告给邻居。 |
| 递归查表 | `X →(BGP)→ 1c →(OSPF)→ interface`；next-hop 是 IP 不是接口，next-hop 不可达则 BGP 路由不可用。 |
| 同目的地不同接口 | 1d 去 X 用接口 1（1d–1c 直连）；1a 去 X 用接口 2（1a→1d→1c）。BGP 定方向，IGP 定出口。 |
| 两种路由为何不同 | policy（域间政策压过性能、域内单一管理员）、scale（层次化省表省更新）、performance（域内才谈优化）。 |

**考前速记**：

1. 平面路由两条死因：**表存不下 / 更新淹链路（scale）** + **各管各的（autonomy）** → 聚合为 AS。
2. 域内**必须**同协议、域间**可以**不同协议；gateway 一只脚在里、一只脚在外，两种路由都跑。
3. **intra-AS 追性能（OSPF 算最短路），inter-AS 服策略（BGP 谈合同）**——一句话概括 P62。
4. **eBGP 跨 AS（真链路）、iBGP 在 AS 内（逻辑全连接）**；gateway 两种都跑；iBGP 会话数 $n(n-1)/2$。
5. **AS-PATH 防环也选路**：含自己即丢、短者优先、外发时把本 AS 号加最左（AS3,X → AS2,AS3,X）。
6. **next-hop 是 IP，必须递归查 IGP**：`X→1c→interface`；BGP 只给方向，出口由 OSPF 决定。
7. OSPF 分层一句话：**LSA 不出 area，ABR 汇总进骨干，出 area 找 ABR**；area 0 = backbone。
8. BGP 四报文：**OPEN 建、UPDATE 改、KEEPALIVE 保、NOTIFICATION 断**。

> 课件问题 1（P56）：BGP 报文处标注 "[RFC 4371]"，而 OPEN/UPDATE/KEEPALIVE/NOTIFICATION 的定义在 **RFC 4271**（BGP-4）；RFC 4371 是 *BGP Best Path Selection Algorithm* 的信息性文档。疑为 4271 误写为 4371，答题建议写 RFC 4271。
>
> 课件问题 2（P50 vs P51）：P50 说 LSA 泛洪给 "all other routers in **entire AS**"，P51 说 LSA "flooded **only in area, or backbone**"。二者是"扁平 OSPF"与"层次化 OSPF"的差别，课件未作过渡说明，容易被读成自相矛盾；答题时以 P51 的层次化行为为准，并注明"未分层时是全 AS 泛洪"。
>
> 课件问题 3（P49）：RIP 处标注 "[RFC 1723]"，该文档是 **RIPv2**；经典 RIP（v1）为 RFC 1058。属引用不精确，不影响"RIP 是 DV、30 s 周期"的考点。
>
> 课件问题 4（P45）：该页文字层近乎为空，"Internet is divided into Autonomous Systems…" 这段 AS 定义**印在图片里**，只读文本会整页丢失定义；且该页并非纯过渡页（P46 又重复了一遍 AS 定义）。
>
> 课件问题 5（P47 与 P52）：两页标题同为 "Interconnected ASes"、配同一张 AS 拓扑，P52 仅删去路由器剖面图、补两条定义，属重复页；复习时可只记 P47（含"两套算法共同配置转发表"的关键结论）。
>
> 课件问题 6（P60 与 P61）：两页标题同为 "BGP: populating forwarding tables"，P61 的 bullet 1–3 与 P60 逐字重复，仅新增 1a 的两条；另外 P59–P61 的拓扑比 P55/P58 多了一条 1c–3a 直连链路（为构造多路径），课件未提示拓扑变化。
>
> 课件问题 7（P54）：该页文字层出现两个孤立的 "∂" 符号（提取噪声/符号字体丢失），图中并无对应内容；不影响图意。

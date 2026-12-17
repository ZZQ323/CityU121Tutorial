# L01A Internet 结构与分层（EE5609 L1，PDF p14–p34）

> 覆盖 `EE5609_L1.pdf` 第 14–34 页，共 21 页。页码一律用 PDF 页码；本卷页脚与 PDF 页码一致（P31、P33、P34 无页脚）。
> 本讲对应课件 L1 的前半部分：Internet 构成 → 协议 → 分层 → 封装 → OSI vs TCP/IP。

## 本讲速览

- Internet 的四种构件：hosts（端系统）、packet switches（路由器/交换机）、communication links（光纤/铜线/无线电/卫星）、networks（组织管理的设备+路由器+链路），合起来是"网络的网络"。
- 协议是"对等实体之间的规则"，可拆成 format（语法）、order（时序）、actions（语义）三要素；Internet 靠 RFC + IETF 标准化。
- 分层的两个动机：显式结构让复杂系统可识别、可讨论；模块化让"换实现"对系统其余部分透明。
- 五层栈自下而上：physical → link → network → transport → application；每层的协议例子必须能对上号。
- 封装是逐层加前缀头：M → [Ht|M] segment → [Hn|Ht|M] datagram → [Hl|Hn|Ht|M] frame；越晚加的头越靠左。
- 设备实现到第几层就处理到第几层：host 五层、router 三层、switch 两层；Hl 逐跳更换，Hn/Ht 端到端不变。
- OSI 七层的 7/6/5 对应 TCP/IP 的 Application，2/1 对应 Link（RFC1122 四层）或 Data Link + Physical（常用五层）。

## 逐页讲解

### P14 L1 标题页：Network layer & physical resilience

- **页面类型**：章节标题页。
- **页面内容**：白底，右上角 CityU HONG KONG 校徽，页面中部大标题「L1: Network layer & physical resilience」，右侧与左下角为紫红/橙色几何装饰块，右下角页脚 14。
- **讲解**：这是 L1 的开场页，给整讲定名：网络层 + 物理韧性。但 p14–p34 这 21 页并不直接讲路由算法或光纤故障，而是先铺两张"底图"：Internet 由哪些部件组成（P16–P20），以及这些部件为什么必须分层、分层后数据长什么样（P18–P34）。没有这两张底图，后面讲"网络层如何转发"就无从谈起——转发发生在层间接口上，而封装格式决定了每层能读到哪些字段。所以本卷的定位是 L1 的总纲，标题里的 network layer 细节与 physical resilience 从 P35 之后才展开。
- **考点·易错**：
  - 若问「L1 的组织顺序」，答：Internet 构成与协议概念 → 分层理由 → 五层栈 → 封装/解封装 → OSI 与 TCP/IP 对照 →（后半）网络层与物理韧性。
  - 易错：看到标题就以为本讲只讲网络层；网络层只是五层中的第三层，本卷有大量篇幅在讲分层与封装这两件"跨层"的事。

### P15 提纲：本讲路线图

- **页面类型**：提纲页。
- **页面内容**：标题 Outline，五条要点：What the Internet connects；Devices, links, networks, and protocols；Why networks use layers；Encapsulation across hosts, switches, and routers；Physical resilience and network availability。页脚 15。
- **讲解**：五条提纲既是目录，也是复习时的自测清单。前四条对应 p16–p34：第一条对应 P16–P17（连接什么、如何演化），第二条对应 P19–P21（设备/链路/网络/协议），第三条对应 P18、P22–P24（为什么分层、分成哪五层），第四条对应 P25–P29（封装在三类设备上的差异）。第五条 Physical resilience and network availability 在本卷范围之外，属于 L1 后半。特别注意第四条把 hosts、switches、routers 并列，这是在预告 P29 的核心结论：三类设备实现的层数不同，因而处理的封装单位也不同。
- **考点·易错**：
  - 简答题「explain encapsulation across hosts, switches and routers」按 P29 作答：host 五层全实现；switch 只到链路层；router 到网络层；每过一个 router，帧头被换掉，数据报不变。
  - 易错：把提纲第三条（why layers，设计方法论）与第五条（resilience，可靠性目标）混为一谈。
  - 易错：以为提纲五条都在本卷；只有前四条在 p16–p34。

### P16 计算机网络连接了什么

- **页面类型**：概念页 + 配图。
- **页面内容**：标题「Computer networks are everywhere」，其下「Computer networks now connect:」列四条：People and organizations；Clouds, edges, and data centers；Vehicles, sensors, robots, and infrastructure；AI services, agents, and machines。底部结论句：Networking has become the hidden operating system of modern society. 右侧 3D 插图：笔记本/手机视频会议 → 无线 AP → 路由器 → 地球 → 服务器机柜与云 → 机械臂、汽车、传感器、机器人。
- **讲解**：这页先把"计算机网络"的外延拉大。传统说法是网络连接"主机"，这里列的四类层层外扩：人/组织（使用者）→ 云/边缘/数据中心（算力所在）→ 车/传感器/机器人/基础设施（物理世界）→ AI 服务/agent/机器（机器对机器）。四类都跑在同一套协议上，所以才说网络是"隐藏的操作系统"：像 OS 一样对上提供统一接口、把异构硬件藏起来。这句话同时是本讲分层的伏笔——分层就是"隐藏"的具体手段，应用层只看见服务，看不见下面的光纤与无线电。
- **考点·易错**：
  - 名词：host = end system，位于 Internet 的 edge，运行网络应用（P19 给出完整定义）。
  - 判断题「Internet 只连接计算机」→ 错；还连接云/数据中心、车辆/传感器/机器人、AI 服务与 agent。
  - 若问 hidden operating system 指什么：网络为上层应用提供与底层介质无关的统一通信服务。

### P17 A Brief History of the Internet（时间轴图）

- **页面类型**：时间轴图页（文本只有标题，必须看图）。
- **页面内容**：一条从左到右的时间轴，事件在轴上下交替：1969 · ARPANET — First message；1983 · TCP/IP — A network of networks；1989–1991 · WORLD WIDE WEB；1995 · COMMERCIAL INTERNET；2007 · MOBILE INTERNET；2010s · CLOUD + STREAMING；2020s · 5G + EDGE + IoT；2022–NOW · GENERATIVE AI + AGENTS。轴本身从左侧一条细线（少数节点串成链）逐渐分叉，右端变为多节点密集互联的网状。
- **讲解**：这条轴讲的是"网络形态"的演化，不是技术细节。1969 年 ARPANET 只有一条链路上的第一条消息，那是"一个网络"；1983 年 TCP/IP 上线，才把彼此独立的网络连成"网络的网络"（a network of networks）——这是全讲的第一个关键词；1989–1991 WWW 让应用层爆发；1995 商用化；2007 移动互联网把 edge 从桌面扩到手机；2010s 云 + 流媒体让 content provider 成为网络的一部分；2020s 5G/edge/IoT 把终端铺进物理世界；2022 至今生成式 AI 与 agent 成为新的连接主体。图右端越画越密，正是在提示：节点与互联关系增长，才需要分层与统一协议来控制复杂度。
- **考点·易错**：
  - 年份对应：1969 ARPANET 第一条消息；1983 TCP/IP；1989–1991 WWW；1995 商用 Internet；2007 移动互联网。
  - 「a network of networks」对应 1983 的 TCP/IP，不是 1969 的 ARPANET——最常考的一个错点。
  - 2020s 关键词是 5G + EDGE + IoT；2022–NOW 是 GENERATIVE AI + AGENTS，不要都写成 2010s 的 CLOUD + STREAMING。

### P18 为什么要分层：Motivations

- **页面类型**：要点页。
- **页面内容**：标题「Motivations for Layered Network Architecture」。上半：Networks are complex with many "pieces"：Hosts, routers, links of various media, applications, protocols, hardware, software。下半「Dealing with complex systems」两条：① explicit structure allows identification, relationship of system's pieces — layered reference model for discussion；② modularization eases maintenance, updating of system — change in layer's service implementation: transparent to rest of system，举例 change in gate procedure doesn't affect rest of system。
- **讲解**：这页给"为什么要分层"两个理由，且两条指向不同目标：第一条是"看得懂"——复杂系统先要有显式结构，才能指认每个部件、说清彼此关系，分层参考模型就是讨论用的共同语言；第二条是"改得动"——模块化让某一层的服务实现可以替换，只要接口不变，其余部分不受影响。gate procedure 的例子是机场类比：登机口流程改了，买票、行李、飞行环节都不用改，因为接口（登机牌、登机口）没变。翻译成网络：把以太网换成 WiFi，IP 与 TCP 不用改，因为链路层对网络层提供的服务没变。
- **考点·易错**：
  - 两条动机的关键词：explicit structure（可识别、可讨论）、modularization（可维护、可更新）。
  - 「change in layer's service implementation is transparent to the rest of the system」的前提是接口不变——只换实现，不换服务。
  - 易错：把分层的目的说成"提高速度/提高可靠性"；分层的直接目的是降低设计与维护复杂度。

### P19 Inside the Internet：四类构件与拓扑

- **页面类型**：概念页 + 网络拓扑图。
- **页面内容**：左栏四个定义块：① Billions of connected computing devices：hosts = end systems，running network apps at Internet's "edge"；② Packet switches: forward packets (chunks of data)：routers, switches；③ Communication links：fiber, copper, radio, satellite，transmission rate: bandwidth；④ Networks：collection of devices, routers, links: managed by an organization。右栏拓扑：mobile network（基站 + 手机/车/传感器）、home network（笔电、电视、家庭路由器）、enterprise network（多台主机 + 交换机 + 路由器）、local or regional ISP、national or global ISP、content provider network、datacenter network。
- **讲解**：这页把 Internet 拆成四种粒度：设备（host）→ 链路（link）→ 交换设备（packet switch）→ 网络（network，一个组织管理的设备+路由器+链路集合）。四者层层嵌套，最后 Internet 是"网络的网络"。看拓扑要抓连接方向：终端先接入 mobile / home / enterprise 这类 access network；access network 上行到 local or regional ISP；regional 再上行到 national or global ISP；content provider network（放服务器的一侧）同时挂在 global / regional ISP 上，其下再连自己的 datacenter network。图的高低不是"贵贱"，而是"谁给谁提供接入"：越往上覆盖越大、路由器越少、链路越粗。
- **考点·易错**：
  - 名词配对：host = end system（edge）；packet switch = router / switch（core）；link 的传输速率叫 bandwidth；network 由组织管理。
  - 拓扑层级顺序必须能背：access（home / mobile / enterprise）→ local or regional ISP → national or global ISP；content provider / datacenter 挂在 ISP 一侧。
  - 易错：把 content provider network 当成"一个应用"或"一台服务器"；它是有路由器、有链路的网络，只是归内容提供商所有。
  - 易错：以为链路只有光纤；课件列的是 fiber、copper、radio、satellite 四类介质。

### P20 network of networks：协议与标准

- **页面类型**：概念页 + 同一张拓扑（标注协议）。
- **页面内容**：左栏三条：① Internet: "network of networks" — Interconnected ISPs；② protocols are everywhere — control sending, receiving of messages，例 HTTP (Web)、streaming video、Zoom、TCP、IP、WiFi、4/5G、Ethernet；③ Internet standards — RFC: Request for Comments；IETF: Internet Engineering Task Force。右侧拓扑与 P19 相同，但用红箭头把协议贴到具体位置：4G（移动网络）、IP（ISP 骨干）、Streaming video（内容提供商方向）、Skype（家庭网与移动网之间）、HTTP（企业网主机 → 内容服务器）、Ethernet（企业网有线）、WiFi（企业网无线）、TCP（到数据中心）。
- **讲解**：这页与 P19 是同一张图的两遍读法：P19 读"硬件有什么"，P20 读"软件按什么规则跑"。结论是协议无处不在，而且不同位置跑不同层的协议：最靠近终端的一跳是以太网 / WiFi / 4G（链路层），跨 ISP 的主干是 IP（网络层），端到端有 TCP（传输层），最上面是 HTTP、Skype、流媒体（应用层）——这正好预演 P24 的五层栈。另一条线是标准化：Internet 不靠单一厂商，靠 RFC 文档与 IETF 把协议写死，任何厂商照 RFC 实现就能互通，这是"分层 + 开放标准"能成立的组织基础。
- **考点·易错**：
  - RFC = Request for Comments，IETF = Internet Engineering Task Force，常考填空。
  - Internet 的定义句：a "network of networks"，即 interconnected ISPs。
  - 给图中位置问层：Ethernet / WiFi / 4G → 链路层；IP → 网络层；TCP → 传输层；HTTP / Skype / 流媒体 → 应用层。
  - 易错：把 HTTP 归到传输层、把 Ethernet 归到网络层——这两个错配出现频率最高。

### P21 什么是协议：定义与时序

- **页面类型**：定义页 + 时序图。
- **页面内容**：左栏 Network protocols：a set of rules governing communication between two peering parties/computers；all communication activity in Internet governed by protocols。蓝框：Protocols define the format, order of messages sent and received among network entities, and actions taken on message transmission, receipt。右栏时序图：纵轴 time 向下，左客户机、右服务器，四步箭头：TCP connection request →；TCP connection response ←；GET http://gaia.cs.umass.edu/kurose_ross →；<file> ←。
- **讲解**：定义里其实塞了三样东西，考试要能拆开：format（报文长什么样，语法）、order（谁先发谁后发，时序）、actions（收发报文触发什么动作，语义）。右侧时序图就是三要素的实例：先 TCP 连接请求，再连接响应（顺序不可颠倒），然后才发 HTTP GET，最后回文件；每一步都是"收到上一条才发下一条"，这就是 order 与 actions。注意 peering parties 指同一层的两个对等实体（peer entity），不是 P2P 对等网络，这是本页最容易被误读的词。
- **考点·易错**：
  - 三要素：format / order / actions ↔ 语法 / 时序 / 语义；作答时把英文与中文对应写清。
  - 时序图题：为什么 GET 之前必须先完成 TCP 连接？因为 HTTP 使用 TCP 提供的进程到进程传输服务，连接未建立就没有可用的字节流。
  - 易错：把 peering parties 解释成 P2P；把协议等同于"报文格式"而漏掉 order 与 actions。
  - 补充：协议是同层对等实体之间的规则，服务是上下层之间的约定，两者不要混。

### P22 分层网络体系结构

- **页面类型**：定义页。
- **页面内容**：三条：① Network organized as a stack of layers；② Purpose of layer is to offer services to the layer above it and passes data & control information to the layer below, using a well-defined interface；③ Reducing design complexity。下半 Network Architecture：A set of layers and protocols with specifications enabling hardware/software developers to build systems compliant with a particular architecture。
- **讲解**：这页把 P18 的动机落成一条可操作的规则：每层只做两件事——向上提供服务，向下传数据与控制信息，中间靠 well-defined interface 隔开。方向要记牢：服务向上给，数据向下传。由此有两个推论：一是每层只需知道相邻层的接口，不必知道对方的内部实现；二是"体系结构"不是某台机器的实现，而是"层 + 协议 + 规范"的集合，厂商照它做就能互通。P23 的三条好处就是这条规则直接带来的结果。
- **考点·易错**：
  - 层间关系：向上 offer services，向下 pass data & control information，通过 well-defined interface。
  - Network Architecture 的定义要能背：a set of layers and protocols with specifications。
  - 易错：说"每层直接与所有其他层通信"；实际只与上下相邻层通过接口交互，逻辑上的同层对等通信靠封装实现。
  - 易错：把 architecture（规范）与 implementation（实现）混为一谈。

### P23 分层的好处

- **页面类型**：要点页（三条）。
- **页面内容**：Benefits of Layers：Simplicity — easy to design once layers and their interactions are defined clearly；Flexibility — easy to modify and develop networks by separate layers modifications；Incremental Changes — easy to add new layers, add new functions to a layer。
- **讲解**：三条与 P18 的两个动机一一对应：Simplicity 对应"显式结构让复杂系统可设计"，把层与层间交互定义清楚，设计就退化成若干独立小问题；Flexibility 对应"改一层不影响其余"，各层独立修改、独立演进；Incremental Changes 最易被忽略，它不只说"改"，还说"加"：可以新增一层（例如在应用层内加安全子层），也可以在某一层内加新功能（例如链路层从以太网扩到 802.11），旧层不动。三条合起来解释了分层为何能长期存活：网络从 1969 年演化至今，靠的不是一次设计完美，而是每层都能独立增量演进。
- **考点·易错**：
  - 三条名称要能默写：Simplicity / Flexibility / Incremental Changes。
  - 给场景判归属：新增一层 → Incremental Changes；替换某层实现 → Flexibility；把复杂系统拆成可分别设计的小块 → Simplicity。
  - 易错：把 Flexibility 与 Incremental Changes 混答；前者强调"改"，后者强调"加"。

### P24 五层 Internet 协议栈

- **页面类型**：协议栈图 + 协议举例。
- **页面内容**：左栏五条：application: supporting network applications — HTTP, IMAP, SMTP, DNS；transport: process-process data transfer — TCP, UDP；network: routing of datagrams from source to destination — IP, routing protocols；link: data transfer between neighboring network elements — Ethernet, 802.11 (WiFi), PPP；physical: bits "on the wire"。右侧红色五层方框，自上而下 application / transport / network / link / physical。
- **讲解**：五层的排列依据是"作用范围"逐层收窄：应用层管"应用要什么"，传输层管"进程到进程"，网络层管"主机到主机（源到目的）"，链路层管"相邻结点之间"，物理层只管"比特上线"。记协议要按层挂：HTTP/IMAP/SMTP 在应用层，DNS 也是应用层协议（只是通常由 UDP 承载，属补充）；传输层就 TCP、UDP 两个代表；网络层是 IP 加 routing protocols；链路层是 Ethernet、802.11、PPP；物理层没有具名协议，只有 bits on the wire。network 层的描述用 routing of datagrams，说明这一层的核心动作是路由 + 转发。
- **考点·易错**：
  - 五层名称与顺序（从上到下）必须默写，每层至少一个协议例。
  - 三个作用域关键词：process-process → 传输层；source to destination / host-to-host → 网络层；neighboring → 链路层。
  - 易错：把 DNS 说成传输层（它是应用层，用 UDP 承载）；把 routing protocols 说成应用层（它是网络层控制协议）。
  - 易错：给 physical 层编一个"协议名"；课件只描述为 bits on the wire。

### P25 封装第一步：传输层加 Ht

- **页面类型**：封装示意图（1/3）。
- **页面内容**：左右各一台主机的五层栈（source / destination）。中间自上而下两条水平箭头：M（application 层交换 message）、[Ht | M]（transport 层）。文字：Application exchanges messages to implement some application service using services of transport layer；Transport-layer protocol transfers M (e.g., reliably) from one process to another, using services of network layer；transport-layer protocol encapsulates application-layer message M with transport layer header Ht to create a transport-layer segment；Ht used by transport layer protocol to implement its service。
- **讲解**：封装的第一步发生在应用层与传输层之间。应用层交下来的是裸报文 M，传输层在它前面加自己的头 Ht，得到 [Ht | M]，这个单位叫 segment（报文段）。为什么必须加：传输层要实现"进程到进程"的服务，就得在头里带复用/解复用标识、序号、确认等控制信息（端口号等，补充），这些信息只能随数据一起走。注意加头位置——加在 M 的前面（左侧），后续各层的头会继续加在更左边，所以线上顺序永远是"最后加的头在最前"。
- **考点·易错**：
  - segment 的定义：transport-layer segment = Ht + M。
  - Ht 的作用：让传输层协议实现自己的服务（复用/解复用、可靠性等）。
  - 易错：把封装理解成"在数据后面追加"；实际是加前缀头，越外层的头越靠左。
  - 易错：认为传输层会改写 M；它只加头，不动载荷。

### P26 封装第二步：网络层加 Hn

- **页面类型**：封装示意图（2/3）。
- **页面内容**：同样的双主机五层栈；新增一条水平箭头 [Hn | Ht | M]。文字：Network-layer protocol transfers transport-layer segment [Ht | M] from one host to another, using link layer services；network-layer protocol encapsulates transport-layer segment [Ht | M] with network layer header Hn to create a network-layer datagram；Hn used by network layer protocol to implement its service。
- **讲解**：传输层把 [Ht | M] 交给网络层，网络层再加一个头 Hn，得到 [Hn | Ht | M]，这个单位叫 datagram（数据报）。Hn 里装的是让"主机到主机"成立的信息：源 IP、目的 IP、TTL 等（补充）。这里出现了本讲最重要的"视野差"：传输层只看见 M，网络层看见的是整个 [Ht | M]——它把传输层的头当成载荷的一部分，不解析、不修改。正因为如此，网络层换实现（比如换路由算法）不会破坏传输层，这就是 P18 说的透明性在封装上的体现。
- **考点·易错**：
  - datagram 的定义：network-layer datagram = Hn + [Ht | M]。
  - 视野：网络层把 [Ht | M] 当作不透明载荷；传输层看不到 Hn。
  - 易错：以为网络层会解析 TCP 头；路由器只读 Hn（分片时读少量字段），不碰 Ht。
  - 易错：画图题把 segment 与 datagram 的边界画错，这是最常见的扣分点。

### P27 封装第三步：链路层加 Hl

- **页面类型**：封装示意图（3/3）。
- **页面内容**：同样的双主机五层栈；新增一条水平箭头 [Hl | Hn | Ht | M]。文字：Link-layer protocol transfers datagram [Hn | [Ht | M] from host to neighboring host, using network-layer services；link-layer protocol encapsulates network datagram [Hn | [Ht | M], with link-layer header Hl to create a link-layer frame。图中 source 与 destination 两侧都画出 M、Ht、Hn、Hl 的叠放。
- **讲解**：链路层把 [Hn | Ht | M] 再加一个头 Hl，得到 [Hl | Hn | Ht | M]，这个单位叫 frame（帧）。Hl 里是"这一跳"才需要的信息：MAC 地址、帧定界、校验（补充：FCS）。关键区别在作用域：Ht 与 Hn 是端到端的，从源主机一直保留到目的主机；Hl 只保证"相邻结点"这一段，每经过一个路由器就被剥掉、换一个新的。所以封装不是套完就固定，而是逐跳重建最外层。至此三个头齐备，顺序 Hl → Hn → Ht → M，与 P31 图中 MAC → IP → TCP → 数据 完全一致。
- **考点·易错**：
  - frame 的定义：link-layer frame = Hl + Hn + Ht + M。
  - 作用域：Ht / Hn 端到端；Hl 逐跳有效、每跳重建。
  - 课件此页写 "using network-layer services"，按分层定义链路层应使用物理层服务（见文末「课件问题」）；答题写 physical layer services。
  - 易错：把 Hl 说成端到端不变；MAC 地址每一跳都会换。

### P28 端到端封装与解封装（套娃图）

- **页面类型**：封装/解封装全景图。
- **页面内容**：左 source 五层栈、右 destination 五层栈。中间四个单位自上而下：message M、segment [Ht | M]、datagram [Hn | Ht | M]、frame [Hl | Hn | Ht | M]，每个单位左侧画一个由小到大的俄罗斯套娃。红色箭头从 source 的链路层向下穿到物理层，横穿介质，再从 destination 的物理层向上逐层走到应用层；destination 各层左侧依次标出剥完后的内容 M、[Ht | M]、[Hn | Ht | M]、[Hl | Hn | Ht | M]。
- **讲解**：这页是全讲的中心图。左边套娃表示封装：每层把上层整体当载荷，外面再包一层自己的头；右边向上的红箭头表示解封装：每层剥掉自己的头，把剩下的交给上层。套娃比喻要抓两点：一是每层只认自己那层壳，内层内容对它不透明；二是壳只能按相反顺序剥——物理层先收到比特，链路层组帧剥 Hl，网络层剥 Hn，传输层剥 Ht，应用层最后拿到 M。这就是"封装后每层看到什么"的标准答案：链路层看到 frame，网络层看到 datagram，传输层看到 segment，应用层看到 message。
- **考点·易错**：
  - 给定 [Hl | Hn | Ht | M]，问各层看到什么：link 看整帧；network 看 [Hn | Ht | M]；transport 看 [Ht | M]；application 看 M。
  - 方向：发送端自上而下封装，接收端自下而上解封装，顺序不可颠倒。
  - 易错：把解封装说成"一次去掉所有头"；实际是每层各剥各的。
  - 易错：认为目的端还会保留 Hl；最后一跳的 Hl 已被链路层剥掉。

### P29 经过交换机与路由器：设备只实现部分层

- **页面类型**：拓扑 + 协议栈对比图。
- **页面内容**：左上 source 主机五层栈；右侧 switch 只有 link + physical 两层（红框标出）；右下 router 有 network + link + physical 三层（红框标出）；左下 destination 五层栈。图中标注：message M、segment [Ht | M]、datagram [Hn | Ht | M]、frame [Hl | Hn | Ht | M]；router 处先收到 frame，剥出 [Hn | Ht | M]，再重新封装成新 frame 发出（router 右侧并排画出 [Hn | Ht | M] 与 [Hl | Hn | Ht | M] 两组）。
- **讲解**：这页回答提纲第四条。设备实现到第几层，就只能处理到第几层的数据单位：host 五层全有；switch 只有链路层与物理层，按 Hl 中的 MAC 地址转发帧，看不懂 IP；router 有网络层，剥掉 Hl 读出 Hn，按目的 IP 选路，再套上新链路的 Hl 发出去。由此得到一条清晰规律：Hl 逐跳更换，Hn 与 Ht 原样保留。这也解释了为什么"端到端"与"逐跳"要分开讲：进程寻址与可靠性是端到端的（Ht），寻址与选路是网络层的（Hn），而一段介质上的传输只归链路层（Hl）。
- **考点·易错**：
  - 设备与层数：host 5；router 3（network / link / physical）；switch 2（link / physical）；hub、repeater 1（physical，见 P33）。
  - router 的动作顺序：剥 Hl → 读 Hn → 选路 → 加新 Hl → 发出；不改 Hn 中的源/目的 IP。
  - 易错：认为 switch 会读 IP 或端口号；switch 只处理到链路层。
  - 易错：认为 frame 从源到目的始终是同一个；每跳都重建。

### P30 Internet 栈缺少的两层

- **页面类型**：概念页 + 七层栈图。
- **页面内容**：标题「Two layers not found in Internet protocol stack!」。presentation: allow applications to interpret meaning of data, e.g., encryption, compression, machine-specific conventions；session: synchronization, checkpointing, recovery of data exchange；Internet stack "missing" these layers! — these services, if needed, must be implemented in application；"needed?"。右侧竖排七层 application / presentation / session / transport / network / link / physical，下方注 The seven layer OSI/ISO reference model。
- **讲解**：这页解释 Internet 为什么是五层而不是七层。表示层管"数据的含义与形式"：加密、压缩、不同机器的编码约定；会话层管"对话的管理"：同步点、检查点、断点恢复。Internet 的选择是把这两层砍掉，理由是它们并非所有应用都需要（"needed?" 就是反问），需要时由应用自己实现——TLS 做加密、HTTP 做压缩与字符编码、应用自己做断点续传，都是这个思路。代价是每个应用重复实现同样的功能；收益是栈更瘦、内核更简单、新需求不必等标准。
- **考点·易错**：
  - 缺的两层：presentation、session；职责各举一例（加密/压缩；同步/检查点/恢复）。
  - 缺了怎么办：在 application 层实现，不是"无法实现"。
  - 易错：说"Internet 没有表示层，所以不能加密"；加密由应用层协议或库完成（如 TLS）。
  - 易错：把会话层的"会话"与 TCP 连接混为一谈；TCP 连接是传输层概念。

### P31 OSI 七层封装图

- **页面类型**：示意图（外部来源 networkacademy.io）。
- **页面内容**：左侧浏览器发消息 "Hey! What's up?"，右侧 facebook 服务器。中间自上而下：Data（"Hey! What's up?"）→ [Data | HTTP] → [Data | HTTP | TCP] → 加 IP 头 → 加 MAC 头 → 比特流 10100110101…；右侧反向 Decapsulation，逐层去掉 MAC、IP、TCP、HTTP，最终得到 Data。左列标注 7 Application、6 Presentation、5 Session、4 Transport、3 Network、2 Data Link、1 Physical；中间文字：The OSI model provides a step-by-step framework for how data should be encapsulated and decapsulated。
- **讲解**：这张图把抽象分层落成"看得见的加头顺序"：应用层产生 Data，然后 HTTP 头 → TCP 头 → IP 头 → MAC 头，物理层把帧变成比特。注意一个细节：左边标了七层，实际只加了四个头（HTTP、TCP、IP、MAC），表示层与会话层没有加头——这正好印证 P30：OSI 名义七层，实际封装动作只发生在应用、传输、网络、链路四层。另外此图把头部画在数据右侧（[Data | HTTP]），只是绘图习惯，等价于前文的 [HTTP | Data]；读图时不要把左右当成"前后"。
- **考点·易错**：
  - 加头顺序：HTTP → TCP → IP → MAC；解封装顺序相反。
  - 图中只有 4 个头，对应 4 个实际封装的层；presentation / session 不加头。
  - 易错：把图中左右排列当成"头加在数据后面"；协议头的语义位置是前缀。
  - 易错：把 MAC 头放在 IP 头内侧；MAC 在最外层。

### P32 OSI vs TCP/IP：三列对照

- **页面类型**：对比图（外部来源 networkacademy.io）。
- **页面内容**：三列。OSI Model 七层：7 Application、6 Presentation、5 Session、4 Transport、3 Network、2 Data Link、1 Physical。TCP/IP Model (RFC1122) 四层：Application（跨 7–5 三行）、Transport、Network、Link（跨 2–1 两行）。TCP/IP Model (Common) 五层：5 Application、4 Transport、3 Network、2 Data Link、1 Physical。
- **讲解**：这张图分两步读。第一步看"哪些层被合并"：OSI 的 7/6/5 合成一个 Application，2/1 合成一个 Link，七层变四层（RFC1122 的写法）。第二步看"为什么又出现五层"：教学中把 Link 再拆成 Data Link 与 Physical，因为二者职责差别很大（成帧/寻址 vs 比特/介质），拆开后正好对应 P24 的五层栈。所以三列不是三个互相矛盾的模型，而是同一套分层思想的三种粒度：7 = 功能最细，4 = 规范最少，5 = 教学最常用。
- **考点·易错**：
  - 对应关系必背：应用/表示/会话 → Application；数据链路 + 物理 → Link（RFC1122）或拆成 Data Link + Physical（五层）。
  - RFC1122 是四层，Common 是五层——同一页并列，选择/填空按括号标注作答。
  - 易错：把 OSI 的第 5、6 层对应到 TCP/IP 的 Session / Presentation；TCP/IP 没有这两层。
  - 易错：以为五层模型里 Network 改叫 Internet 就变成了另一层；P34 写作 Internet (Network)，是同一层。

### P33 OSI 七层功能表

- **页面类型**：表格页。
- **页面内容**：三列 Layer / Name / Function，7 到 1：7 Application — allows applications to request network services；6 Presentation — converts data so that systems that use different data formats can exchange information；5 Session — establishes sessions between network applications；4 Transport — provides for reliable delivery of packets；3 Network — handles routing of data across network segments；2 Data Link — provides MAC addresses to uniquely identify network nodes and a means for data to be sent over the Physical layer in the form of frames；bridges and switches are layer 2 devices；1 Physical — governs the layout of cables (media) and devices such as repeaters and hubs。
- **讲解**：这张表的价值在"每层一个动词"：request（7 请求服务）、convert（6 转格式）、establish（5 建会话）、deliver（4 交付）、route（3 选路）、frame（2 成帧 + MAC）、cable（1 布线）。按动词记比按整句背快得多。第 2 行信息量最大：把"MAC 地址、帧、网桥/交换机是二层设备"三件事打包，是全表唯一给出设备归属的一行，也是考试最爱考的一行。第 1 行给出中继器与集线器属于物理层，与第 2 行形成"一层设备 vs 二层设备"的对照。
- **考点·易错**：
  - 给功能问层号，或给层号问功能；重点是第 2 层（MAC/帧/网桥/交换机）与第 1 层（线缆/中继器/集线器）。
  - 设备归属：repeater、hub → L1；bridge、switch → L2；router → L3（P29）。
  - 课件把 Transport 写成 "reliable delivery of packets"，但传输层的 UDP 并不保证可靠——按课件背，同时知道这是简化说法。
  - 易错：把 "routing of data across network segments" 答成传输层；routing 是第 3 层。

### P34 TCP/IP 五层功能表

- **页面类型**：表格页。
- **页面内容**：三列 Layer / Name / Function，5 到 1：5 Application — acts as final endpoints at either end of a communication session between two network hosts；4 Transport — manages the flow of traffic between two hosts or devices, ensuring that data arrives at the application on the host for which it is targeted；3 Internet (Network) — contains all functionality that manages the movement of data between two network devices over a routed network；2 Link and Media Access — deals with the network connectivity among neighboring devices；1 Physical — handles physical media and devices。
- **讲解**：与 P33 对照着读，能看出 TCP/IP 版本措辞更"功能化"、少提具体设备。第 5 层说 final endpoints，强调应用层是通信的终点而不是"提供界面"；第 4 层说 ensuring that data arrives at the application on the host for which it is targeted，把传输层的关键词从"可靠"换成"送到正确的应用"，正好对应端口与复用/解复用；第 3 层说 over a routed network，点明这一层处理跨网段的路由；第 2 层名字变为 Link and Media Access，强调"介质访问"（MAC 的另一半含义）。同一层在 P24 叫 link、P32 叫 Data Link、这里叫 Link and Media Access，是三种叫法一层。
- **考点·易错**：
  - 关键词对应：final endpoints → 应用层；arrives at the application → 传输层；routed network → 网络层；neighboring devices → 链路层。
  - 第 3 层名字写作 Internet (Network)，作答时两个名字都给更稳。
  - 易错：把 "manages the flow of traffic" 理解成流量控制/拥塞控制专有；此处泛指把数据送到目标应用。
  - 易错：把 Link and Media Access 当成新的一层，与 Data Link 并列成两层。

## 本讲小结

| 要点 | 必须能背/能算 |
|---|---|
| Internet 四构件 | hosts / end systems（edge）；packet switches（router / switch）；communication links（fiber, copper, radio, satellite，速率 = bandwidth）；networks（组织管理的设备+路由器+链路） |
| network of networks | 互连的 ISP：access（home / mobile / enterprise）→ local or regional ISP → national or global ISP；content provider / datacenter 挂在 ISP 一侧 |
| 协议三要素 | format（语法）、order（时序）、actions（语义）；定义句 "a set of rules governing communication between two peering parties" |
| 分层动机 | explicit structure（可识别、可讨论）+ modularization（换实现透明） |
| 三大好处 | Simplicity / Flexibility / Incremental Changes |
| 五层栈与协议例 | application（HTTP, IMAP, SMTP, DNS）/ transport（TCP, UDP）/ network（IP, routing protocols）/ link（Ethernet, 802.11, PPP）/ physical（bits on the wire） |
| 封装链 | M → [Ht\|M] segment → [Hn\|Ht\|M] datagram → [Hl\|Hn\|Ht\|M] frame；新头加在最左 |
| 每层看到什么 | link：frame；network：datagram；transport：segment；application：message |
| 设备层数 | host 5；router 3；switch 2；hub / repeater 1 |
| OSI ↔ TCP/IP | 7/6/5 → Application；4 → Transport；3 → Network (Internet)；2 → Data Link；1 → Physical；RFC1122 合并为 4 层（Link 跨 2–1） |
| 缺的两层 | presentation（加密/压缩/格式约定）、session（同步/检查点/恢复）→ 需要时在 application 实现 |

**考前速记**：

1. 一条链背封装：M → Ht|M → Hn|Ht|M → Hl|Hn|Ht|M；头从内到外是传输/网络/链路，越晚加越靠左。
2. 三个作用域：process-process（传输层）、source-destination / host-to-host（网络层）、neighboring（链路层）。
3. 设备层数：host 5 → router 3 → switch 2 → hub/repeater 1；Hl 逐跳换，Hn/Ht 端到端不变。
4. OSI 七层 = 应用/表示/会话/传输/网络/数据链路/物理；TCP/IP 五层 = 应用/传输/网络/链路/物理；RFC1122 四层把链路+物理并成 Link。
5. 缺表示层与会话层不是缺陷而是取舍：要就在应用里做（TLS 加密、HTTP 压缩、应用层断点续传）。

> 课件问题：P27 写 "Link-layer protocol ... using network-layer services"，按分层定义链路层应使用物理层服务；P25→P26→P27 本应是 transport 用 network、network 用 link、link 用 physical，此页把最后一环写反了。
> 课件问题：P25–P27 文字 "transport layer-layer header"、"network layer-layer header" 多写了一个 layer；P27 "datagram [Hn| [Ht |M]," 括号缺失/错位，应按 [Hn | [Ht | M]] 理解。
> 课件问题：同一层出现三种名字——P24 "link"、P32 "Data Link"、P34 "Link and Media Access"；P32 同时列 RFC1122 的 4 层与 Common 的 5 层，页面未说明二者关系。
> 课件问题：P33 把传输层功能写成 "reliable delivery of packets"，与传输层包含 UDP（不可靠）矛盾，属简化表述。
> 课件问题：P31 标题称 "breaks encapsulation into 7 layers"，但图中只有 HTTP/TCP/IP/MAC 四个头；P31、P33、P34 三页无页脚页码。

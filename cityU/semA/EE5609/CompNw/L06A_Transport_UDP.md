# L06A 传输层服务与 UDP（EE5609 L6，PDF p2–p15）

> 覆盖 `EE5609_L6.pdf` 第 2–15 页，共 14 页。页码一律用 PDF 页码；本 PDF 页脚编号与 PDF 页码一致（图中 P4/P6/P7/P8/P9/P13/P14 页脚分别为 4/6/7/8/9/13/14）。
> 本卷是 L6 的前半段：传输层做什么 → 端口与 socket → 复用/分用 → TCP/UDP 总览 → UDP 的服务、用途、发送动作与首部。TCP 的连接管理参见 L06B，流量/拥塞控制参见 L06C。

## 本讲速览

- 传输层提供**进程到进程**的逻辑通信；网络层只做到**主机到主机**。
- 一台主机只有一个传输层实体，靠**端口号**区分多个应用进程；端口号**只在本机有意义**。
- 发送端**复用**（mux）：多个 socket 的数据各自加传输层首部后汇入一条通道；接收端**分用**（demux）：按首部字段把 segment 投递到正确的 socket。
- 分用键不同：UDP 按**目的端口**分用（socket = 目的 IP + 目的端口）；TCP 按**四元组**（源 IP、源端口、目的 IP、目的端口）分用。
- Internet 只有两种传输协议：TCP（可靠、按序、连接管理、流量控制、拥塞控制）与 UDP（不可靠、无连接、best-effort 的"精简版 IP"）。
- UDP 的价值全在"省"：省握手 RTT、省连接状态、首部仅 8 B、不受拥塞控制约束；代价是丢包与乱序由应用自己处理。
- UDP 首部四个字段各 16 bit：源端口、目的端口、长度、校验和；`length` 含 8 B 首部，校验和可选。
- UDP **保留报文边界**（一次 send = 一个 datagram），TCP 是**字节流**——这是两者最本质的语义差别。

## 逐页讲解

### P2 学习目标（Learning Objectives）

- **页面类型**：标题/目标页。
- **页面内容**：五条目标：① 解释并比较 UDP 与 TCP；② 描述 TCP 连接的建立与终止；③ 解读 TCP 的序号与确认号；④ 解释 TCP 的重传、流量控制与基本拥塞控制；⑤ 用序号、ACK 与窗口限制分析一次 TCP 交换。
- **讲解**：这页是 L6 全讲的"考试地图"。五条目标里只有第 ① 条落在本卷（P2–P15：UDP 与 TCP/UDP 总览），②③④ 属于 L06B（P16–P27），⑤ 是综合题，通常配合 L06C 出。注意措辞差别：compare 对应"对比表式"简答，背结论即可；interpret / analyse 对应"给一段报文轨迹，算序号、ACK、窗口"的计算题，必须动手算。复习时按题型分工，别把目标页当目录跳过。
- **考点·易错**：
  - 若问"本讲要掌握什么"，按五条原文回答，别漏 "connection establishment **and termination**"（建立与终止都要）。
  - "reliable, in-order delivery" 是 **TCP 的属性**，不是 Internet 或网络层的属性；把"网络层提供可靠交付"当正确选项是典型错误。

### P3 传输层服务与协议：进程到进程的逻辑通信

- **页面类型**：概念图（Internet 全景拓扑 + 两个端系统协议栈）+ 要点。
- **页面内容**：图左右各一台端系统，各画 application / transport / network / data link / physical 五层；中间的云标注 mobile network、home network、enterprise network、national or global ISP、local or regional ISP、datacenter network、content provider network。文字三条：传输层为运行在**不同主机**上的应用**进程**之间提供**逻辑通信**；传输层在端系统里的动作是——发送方把应用报文拆成 segment 交给网络层，接收方把 segment 重组成报文交给应用层；Internet 上广泛使用的传输协议是 TCP 与 UDP。
- **讲解**：关键词是 logical communication：两个进程"看起来"有一条直连管道，实际中间要穿过一整张 Internet，逐跳转发由网络层及以下完成。于是分工很清楚：网络层管主机到主机（host-to-host），传输层管进程到进程（process-to-process）。这也解释了为什么传输层只画在两端——路由器只处理到网络层，它既不需要端口，也不需要知道是哪个进程在通信。
  "拆成 segment / 重组成报文"是分层的标准写法，但要注意 UDP 并不真正"重组"：它把每个应用报文原样装进一个 datagram，接收端按 `length` 切回一个完整报文（P15），这正是"UDP 保留报文边界"的来源；TCP 才是把字节流切段、在对端按序号拼回去。
- **考点·易错**：
  - 问"哪一层提供进程到进程的通信"答 transport；答 network 是错的（network 是 host-to-host）。
  - 问"传输层协议在哪些设备上实现"答**只在端系统**；路由器、交换机不实现传输层。
  - "逻辑通信"的"逻辑"指"看起来直连"，不是"虚电路"、也不是"已建立连接"，别和 TCP 的 connection 混为一谈。

### P4 传输层：端口（ports）

- **页面类型**：概念示意图 + 一句结论。
- **页面内容**：图上方一排文档图标（代表多个应用报文），每个都用双向箭头接到下方 "Transport Layer" 方块上沿；方块上沿画成一排"格口"，虚线引出标注 **ports**；Transport Layer 与下方 Network Layer 之间只有一个双向箭头。右侧结论句：*A single transport layer is used to support multiple application processes through the use of ports.*（用端口让**一个**传输层支撑**多个**应用进程。）
- **讲解**：这张图画的是"收发室"模型：整台主机只有一个传输层实体，上层却有很多进程，下层只有一条 IP 通道。端口就是收发室墙上的格口编号——报文从下面进来，按格口号投进对应格口，进程从自己的格口取信。所以端口的本质是**主机内部的寻址**：它回答"交给哪个进程"，不回答"送到哪台主机"（那是 IP 地址的事）。
  （补充）标准端口号是 **16 bit**，取值 0–65535；**well-known ports 0–1023**（如 HTTP 80、DNS 53、SNMP 161，由 IANA 分配，服务器侧使用），1024–49151 为 registered ports，**49152–65535 为 ephemeral（临时/动态）端口**，客户端发起连接时由本机临时分配。课件本页只说了 "ports"，位宽与区间需按标准补上。
- **考点·易错**：
  - **端口号只在本机有意义**：同一个 80 端口在 Web 服务器上指向 HTTP 服务，在你笔记本上可能什么都没开。所以"某进程用端口 X"必须连同主机（IP）一起说才有全局意义。
  - 16 bit 的合法范围是 0–65535；不要写 65536（那是"个数"，不是"最大编号"）。
  - 服务器进程用 well-known（0–1023），客户端用 ephemeral（49152–65535）；问"客户端源端口哪来的"就答这个区间。
  - 端口号写在**传输层首部**，不在应用数据里；应用只是通过 socket API 告诉传输层"我要绑哪个端口"。

### P5 复用与分用（multiplexing / demultiplexing）

- **页面类型**：概念图 + 双侧定义。
- **页面内容**：图中三台主机、共 4 个进程（P1–P4），每台主机各画 application / transport / network / link / physical；进程与传输层的接口标为 **socket**（传输层上沿的小方块），同一台主机上的多个进程共用一个传输层实体。文字两块：**作为发送端的复用（multiplexing as sender）**——从多个 socket 收数据，加上传输层首部（首部以后用于分用）；**作为接收端的分用（demultiplexing as receiver）**——用首部信息把收到的 segment 交付到正确的 socket。
- **讲解**：按方向记两个词：**复用 = 多进一出**（发送端），**分用 = 一进多出**（接收端）。两者的纽带是首部：发送端写进去的字段，就是接收端拆出来查表的键，所以"加首部"与"读首部"是同一件事的两个方向。socket 是进程与传输层之间的门（编程接口），端口号是写在首部里的门牌号——门和门牌号不是一回事，考试常拿这两个词做干扰。
  图上"每台主机只有一个 transport 实体、却连着多个 socket"，正是 P4 那张收发室图的另一种画法。
- **考点·易错**：
  - 定义题按方向答：发送端 multiplexing（收集 + 加首部），接收端 demultiplexing（读首部 + 投递），不要互换。
  - 问"分用依据什么信息"答**传输层首部中的字段**（端口号等），不是 socket 的编号、也不是进程名。
  - 一台主机同时做两件事；"复用只在发送端"说的是**动作方向**，不是"某台主机只复用"。

### P6 封装示例：一个 HTTP 报文的两趟旅程

- **页面类型**：分层封装/解封装示意图（三台主机 + 蓝色云）。
- **页面内容**：三台主机并排。左：client，application 层里画了 Skype、NETFLIX、Firefox 三个进程图标。中：HTTP server，application 层标 Apache HTTP Server。右：第三台主机，application 层只有一个 Firefox 图标。服务器侧自上而下加头：application 层是 `HTTP msg`；transport 层变成 `Ht HTTP msg`；network 层变成 `Hn Ht HTTP msg`；再往下 link、physical（图中用虚化表示）。报文穿过蓝色云到达 client，client 的 transport 位置标着 `Hn,Ht HTTP msg`，箭头继续向上进入 application 层；图底部另有一条反向箭头，表示响应沿同一条封装链返回。
- **讲解**：这页只讲一件事——**每层只加/去自己那层的头**。发送端（服务器）从上往下：应用产生 HTTP msg，传输层加 Ht（里面就含端口号），网络层加 Hn（含 IP 地址），链路层再加帧头帧尾。接收端从下往上逐层剥：链路层去帧头 → 网络层去 Hn → 传输层去 Ht → 应用层拿到原始 HTTP msg。下标 t = transport、n = network，考试常用 Ht / Hn 这种记号。
  这页同时为 P7 埋伏笔：报文到了 client 的传输层，面前有三个进程，凭什么交给 Firefox？
- **考点·易错**：
  - 封装顺序（发送）与解封装顺序（接收）必须相反；问"哪一层看到端口号"答传输层，问"哪一层看到 IP 地址"答网络层。
  - 图中把 `Hn,Ht HTTP msg` 标在 client 的 transport 位置，而按分层规则 Hn 应在 network 层就被剥掉，到 transport 只应剩 `Ht HTTP msg`——**按层剥头，别照抄图上标注**（同页 server 侧的标注是对的）。
  - 三层头不是重复信息：Ht 管进程、Hn 管主机、链路头管下一跳，各管一段。

### P7 提问页：传输层怎么知道该给 Firefox？

- **页面类型**：提问页（复用 P6 的图，强调 client 侧）。
- **页面内容**：同一张三栈图，client 的 application 层并排三个进程：Skype、NETFLIX、Firefox。红色问题：*Q: how did transport layer know to deliver message to Firefox browser process rather then Netflix process or Skype process?* 图中一条箭头从传输层向上指到 Firefox 图标，旁边标 `HTTP msg`。
- **讲解**：这页是 P8/P9 的引子，本身不给答案。要点是先把问题问准：传输层**不认识**"Firefox"这个名字，也没有"看内容猜应用"的能力（那要拆应用层数据，违反分层）。它唯一能用的信息就是首部里的几个数字。答案在下一页：**目的端口号**（再配合源端口、IP 地址等标识）决定交付给哪个 socket。
  （补充）顺便把"为什么不能只看 IP"讲透：IP 只能把包送到这台主机，而同一台主机上同时开着浏览器、流媒体、语音三个进程，必须再有一层"主机内寻址"，这就是端口。
- **考点·易错**：
  - 若把它当简答题："传输层读取 segment 首部中的**目的端口号**（配合目的 IP 等标识）查 socket 表，交付给绑定该端口的进程。"
  - 不要答"操作系统知道哪个窗口是活动窗口/前台进程"——那不是协议行为。
  - 课件原文 "rather **then**" 是笔误，应为 "rather than"；引用时按原意写。

### P8 分用（de-multiplexing）：一条入、多条出

- **页面类型**：单图概念页（箭头分发图）。
- **页面内容**：图中间是 transport 层，画成一个圆圈，圈内一个问号 `?`；一条箭头从下方（network 方向）向上进入圆圈；圆圈上方分出三条箭头，分别指向 application 层的 Skype、Firefox、NETFLIX 三个图标；虚线横线把 application 与 transport 分开，图下方标 **de-multiplexing**。
- **讲解**：分用就是接收端的"按门牌号投递"：一个 segment 从网络层上来，传输层读首部、决定交给哪个 socket，最后只有那一个进程收到数据。图里的问号问的是"读哪个字段"。
  （补充）两种协议的分用键不同，这是本节最值钱的结论：
  - **UDP**：socket 由（目的 IP, 目的端口）标识，实际分用**只看目的端口**——落在这个端口上的所有报文都进同一个 socket，不管来自谁。
  - **TCP**：socket 由**四元组**（源 IP、源端口、目的 IP、目的端口）标识，四个字段都要匹配。因为一个 Web 服务器在 80 端口上同时服务成千上万条连接，只看目的端口根本分不清是哪条连接。
  直观记法：**UDP 按"信箱"分，TCP 按"通话"分**。
- **考点·易错**：
  - 给一条到达的 segment 问交给哪个 socket：UDP 看目的端口；TCP 必须四元组全对。
  - 判断"是否同一个 socket"：两个客户端连同一服务器的 80 端口，目的端口相同但源 IP/源端口不同 → TCP 下是**两个**不同 socket。
  - 方向别反：分用在**接收端**，一条进、多条出。

### P9 复用（multiplexing）：多条入、一条出

- **页面类型**：单图概念页（箭头汇聚图），与 P8 对称。
- **页面内容**：application 层的 Skype、Firefox、NETFLIX 各出一条箭头，向下汇入 transport 层的圆圈（圈内空白，无问号），再由一条箭头向下进入 network 层；图下方标 **multiplexing**。
- **讲解**：复用是发送端的"合并投寄"：多个进程同时要发数据，传输层把各自的数据分别加上首部，变成一个个 segment，依次交给 IP。关键动作是"加首部"——正因为每个 segment 都带了源/目的端口，接收端才可能再把它们分开。所以复用不是"把数据搅在一起"，而是"给每份数据贴上可区分的标签后共用一条通道"。
  P8 的那个问号在这里被填上了：标签就是端口号。同一台主机既复用又分用，两个方向用的是同一套字段。
- **考点·易错**：
  - 一句话答复用："发送端从多个 socket 收集数据，加传输层首部后交给网络层。"
  - 不要写成"复用 = 把多个报文合并成一个报文"——UDP 不合并，每个应用报文仍是独立 datagram（见 P15 报文边界）。
  - 复用/分用是**传输层**的功能；应用层只负责选端口，不负责分用。

### P10 Internet 中的传输协议：TCP 与 UDP

- **页面类型**：要点对比页。
- **页面内容**：TCP（Transmission Control Protocol）：reliable, in-order delivery；congestion control；flow control；connection setup。UDP（User Datagram Protocol）：unreliable, unordered delivery；是 "best-effort" IP 的 "no-frills"（不加修饰）扩展。最后一条 **services not available**：delay guarantees、bandwidth guarantees。
- **讲解**：这页是"传输层能提供什么"的全景。TCP 的四项其实就是它在 UDP 之上额外做的四件事：可靠（丢包重传）、按序（序号 + 重组）、流量控制（别把接收方缓冲打爆）、拥塞控制（别把网络打爆），外加连接建立/终止。UDP 则几乎是"IP + 端口"，只多一层分用和可选检错。
  最后一条最容易被忽略：**两个协议都不提供时延保证和带宽保证**。原因是网络层是 best-effort，传输层只能在端系统做补偿（重传、限速），无法凭空预留链路资源；要"保证"就得靠网络里的资源预留/QoS，那在传输层之外。
- **考点·易错**：
  - 问"哪个传输协议提供 delay/bandwidth guarantee"答**都不提供**（课件明确列为 services not available）。
  - "reliable" 指最终不丢、不重复、按序交付，**不等于**低时延或实时；实时语音用 UDP 恰恰是不愿为重传而等待。
  - 课件用 "unordered" 描述 UDP：准确含义是**不保证顺序**；UDP 自己不会打乱报文，乱序由网络造成、接收端也不排序。

### P11 UDP：无连接传输

- **页面类型**：要点页（左"特性"、右"Why is there a UDP?"）。
- **页面内容**：左栏：**best effort** 服务，UDP segment 可能**丢失**、可能**乱序**交付给应用；**connectionless**——发送方与接收方之间没有握手，每个 UDP segment 独立于其他 segment 处理。右栏 Why is there a UDP?：没有连接建立（建立连接会带来额外 RTT 时延）；简单——发送方/接收方都不维护连接状态；首部小；无拥塞控制——"UDP can blast away as fast as desired!"；在拥塞面前仍能工作（can function in the face of congestion）。
- **讲解**：右栏五条其实是同一个逻辑：**每一项都在"省"**。省一个 RTT（DNS 这种一问一答的应用，一个 RTT 就是成倍的时延）；省状态（服务器可同时扛海量客户端，不必为每个客户端存缓冲和变量）；省首部字节（8 B 对 TCP 的 20 B）；省掉拥塞控制的"自我限速"。代价写在左栏：丢包与乱序都要应用自己处理。
  "can function in the face of congestion" 要读准：拥塞时 TCP 主动降速退让，UDP 不退让，所以 UDP 流还能继续发——但这同时意味着它会抢带宽、并可能丢更多包。这是"能工作"，不是"能保证"。
- **考点·易错**：
  - "UDP 无连接"的三层含义要分开说：无握手、无连接状态、每个 segment 独立处理（互不关联）。
  - "首部小"要能给数：**8 B**（P15 的四个 16 bit 字段）。
  - 别写"UDP 比 TCP 快"这种笼统结论；准确说法是"省掉握手 RTT 与状态开销，且不受拥塞控制约束"。
  - 课件 "blast away as fast as desired" 是口语，答题写成"UDP 不受拥塞控制约束，可按应用产生的速率发送"。

### P12 UDP 的用途

- **页面类型**：要点页（用途清单 + 一条"补救"说明）。
- **页面内容**：UDP use：**streaming multimedia apps**（容忍丢包 loss tolerant、对速率敏感 rate sensitive）、**DNS**、**SNMP**、**HTTP/3**。若要在 UDP 上获得可靠传输（例如 HTTP/3）：在**应用层**加所需的可靠性；在**应用层**加拥塞控制。
- **讲解**：四条用例的共同判据是"**丢一两个包没关系，但不能等**"。流媒体：晚到的帧没用，重传只会加时延；DNS/SNMP：单条小报文一问一答，用 UDP 省掉握手，丢了由应用自己的超时重发兜住；HTTP/3：想绕开 TCP 按序交付带来的队头阻塞，于是把可靠性与拥塞控制**搬到应用层**自己做。
  最后一句话是本页重点：UDP 不是"不能可靠"，而是"可靠性不由传输层提供"。要可靠就在上层自己实现——分层并不禁止你在应用层重建类似 TCP 的机制，只是工作量大。
  （补充）HTTP/3 跑在 QUIC 之上，QUIC 在应用层实现了可靠传输、拥塞控制与多路复用，底层用 UDP 承载，正好对应课件"在应用层加可靠性与拥塞控制"。
- **考点·易错**：
  - "为什么 DNS 用 UDP"：单报文请求/响应、开销小、免握手，超时由应用重传；不要答"DNS 不需要可靠"（解析结果错了是灾难）。
  - "HTTP/3 为什么用 UDP"：为了在应用层自定义可靠性与拥塞控制、避免 TCP 队头阻塞；不要说"HTTP/3 不可靠"。
  - 用途清单至少背 4 个：流媒体、DNS、SNMP、HTTP/3。

### P13 UDP 的传输层动作（一）：两端协议栈

- **页面类型**：协议栈对照图（动作页的第一张，只有图、无文字要点）。
- **页面内容**：左 "SNMP client"（旁边画一台路由器），右 "SNMP server"（旁边画一台服务器）；两端都画五层：application / **transport (UDP)** / **network (IP)** / link / physical，中间用一朵云相连。两端在 application 与 transport 之间各有一个**黄色小方块**（socket / 服务访问点）。
- **讲解**：这张图先把"谁在哪里"钉死：UDP 只出现在两端主机的 transport 层，中间的云里跑 IP 及以下，路由器根本不碰 UDP。黄色小方块是应用与 UDP 之间的接口——应用把报文交给它，UDP 把 segment 还给它；这也是"端口绑在 socket 上"的可视化。下一页要在这张图上演示发送端动作，所以本页可以理解为"舞台"。
- **考点·易错**：
  - 问"UDP 在哪里实现"答**端系统的传输层**；路由器只实现到 network (IP)。
  - 层次顺序不能颠倒：UDP 在 IP **之上**（UDP 使用 IP 的服务），图中 transport 在 network 上面一格。
  - 括注 "transport (UDP)"、"network (IP)" 就是在提示承载关系，答题用 "UDP over IP" 表述。

### P14 UDP 的传输层动作（二）：发送端四步

- **页面类型**：动作分解图（发送端高亮）。
- **页面内容**：与 P13 同一张图，右侧 SNMP **server** 栈高亮、左侧 client 栈淡化，说明此刻是 SNMP server 在发。图内标注逐层变化：application 层 `SNMP msg` → transport 层 `UDP_h | SNMP msg`（加了 UDP 首部）→ 再往下 network (IP)、link、physical。左侧文字四条 **UDP sender actions**：① 被交给一个应用层报文；② 确定 UDP segment 首部各字段的取值；③ 创建 UDP segment；④ 把 segment 交给 IP。
- **讲解**：四步就是 UDP 发送端的全部工作，没有任何"等待/重传/排序"成分——这正是 P11 说的"简单"。第 ② 步填的四个字段在 P15：源端口、目的端口、长度、校验和；源端口供对端回信，目的端口决定对端哪个进程收，长度界定报文边界，校验和查错。
  接上 P6 的封装链就是完整路径：**应用数据 → 加 UDP 首部（本页）→ 交给 IP 加 IP 首部 → 链路层加帧头帧尾 → 物理层发比特**；接收端反向剥头，最后按目的端口交付给应用进程（即 P8 的分用）。
- **考点·易错**：
  - 四步顺序会考排序：先"拿到报文"，再"定首部字段值"，再"组装 segment"，最后"交给 IP"。
  - 发送端动作里**没有**"重传""排序""等 ACK""建立连接"——选项里出现这些词一律排除。
  - 图中 `UDP_h` 只是一层首部的记号；UDP 首部固定 8 B，**不含序号/确认号**（那是 TCP）。

### P15 UDP segment 首部

- **页面类型**：字段格式图。
- **页面内容**：四行、每行 32 bit 宽的格式图：第 1 行 `source port #` | `dest port #`；第 2 行 `length` | `checksum`；其后是 `application data (payload)`，占满剩余宽度。标注：length 是"UDP segment 的字节长度，**包含首部**"；payload 是 "to/from application layer" 的数据；整块称 "UDP segment format"。
- **讲解**：四个字段排在两行 32 bit 里，所以每个字段 **16 bit**，固定首部共 **8 B**（4 × 2 B）。立刻能得到两条推论：`length` 最小是 8（只有首部、无数据）；`length = 8 + 载荷字节数`。length 只有 16 bit，最大 65535，所以 UDP 数据报总长上限 65535 B。
  （补充）校验和覆盖"伪首部 + UDP 首部 + UDP 数据"，填全 0 表示发送端未计算校验和（IPv4 下合法，IPv6 下强制）；即**校验和可选，length 必填**——接收端要靠 length 切分报文。
  **UDP length 与 IP total length 的区别**（最容易混的一对）：
  - `UDP length` = UDP 首部 + UDP 数据，**不含 IP 首部**，用来界定"这个 UDP 数据报有多长"。
  - `IP total length` = IP 首部 + IP 载荷（= UDP 首部 + UDP 数据），用来界定"这个 IP 包有多长"。
  - 无选项的 IPv4 下两者恰好差 **20 B**：应用发 1000 B 数据 → UDP length = 1008，IP total length = 1028。
  最后是语义差别：UDP 用 length 把每个 datagram 切成**一个完整报文**，所以 **UDP 保留报文边界**——应用调一次 send，对端就收到一个完整报文（要么整条到达，要么不到）；TCP 没有 length 字段，序号按**字节**编号，是**字节流**，接收端看到的是一条没有边界的连续数据。
- **考点·易错**：
  - 计算：给载荷长度求 length 字段 → **加 8**；再求 IP total length → **再加 20**（无选项 IPv4）。别把 8 和 20 弄反。
  - 问"UDP 首部多大"答 8 B；问"几个字段、各多少位"答 4 个、各 16 bit。
  - 校验和"可选"不等于"没有"：字段一定存在（16 bit），只是可以填 0 表示不校验。
  - 报文边界题：应用发 3 条各 100 B 的报文 → 对端收到 3 个 datagram（不是 1 条 300 B 的流）；TCP 下则可能是 1 条 300 B 的字节流被任意切分。

## 本讲小结

| 要点 | 必须能背 / 能算 |
|---|---|
| 传输层职责 | 在不同主机的**进程**之间提供逻辑通信；网络层是主机到主机 |
| 端口号 | 16 bit，0–65535；well-known 0–1023；ephemeral 49152–65535；**只在本机有意义** |
| 复用 vs 分用 | 发送端 mux：多 socket → 加首部 → 一条通道；接收端 demux：读首部 → 投递到 socket |
| 分用键 | UDP：目的端口（socket = 目的 IP + 目的端口）；TCP：四元组（源 IP、源端口、目的 IP、目的端口） |
| TCP 提供 | 可靠、按序、连接建立/终止、流量控制、拥塞控制 |
| UDP 提供 | 复用/分用 + 可选校验和；不可靠、无连接、可能丢/乱序 |
| 两者都不提供 | 时延保证、带宽保证 |
| 为什么用 UDP | 省握手 RTT、省连接状态、8 B 小首部、无拥塞控制（拥塞下仍能发） |
| UDP 用途 | 流媒体、DNS、SNMP、HTTP/3（可靠性与拥塞控制搬到应用层） |
| UDP 发送四步 | 收报文 → 定首部字段 → 组装 segment → 交给 IP |
| UDP 首部 | 源端口 / 目的端口 / 长度 / 校验和，各 16 bit，共 8 B；length 含首部 |
| 长度换算 | UDP length = 8 + 载荷；IP total length = 20 + UDP length（无选项 IPv4）；例：1000 B → 1008 / 1028 |
| 语义差别 | UDP 保留报文边界；TCP 是字节流 |

**考前速记**：

1. 传输层 = 进程到进程，网络层 = 主机到主机；端口号只在本机有意义。
2. 复用是发送端"加端口"，分用是接收端"按端口交付"；TCP 认四元组，UDP 认目的端口。
3. TCP 四件套：可靠按序、流量控制、拥塞控制、连接管理；UDP 只剩 IP + 端口 + 可选校验和。
4. 时延保证、带宽保证两个协议都没有——best-effort 是网络层的底色。
5. UDP 首部 8 B 四字段；length 含首部，IP total length 比它多 20 B。
6. UDP 保留报文边界、TCP 是字节流：UDP 下 1 次 send = 1 个 datagram；TCP 下 1 次 send 与 segment 边界无对应关系。

**课件问题汇总**

- **P7 拼写**：问题句 "...rather **then** Netflix process or Skype process?" 中 "then" 应为 "than"（比较级），属笔误。
- **P6 分层标注不严谨**：client 侧把 `Hn,Ht HTTP msg` 标在 transport 位置，按封装规则 Hn 应在 network 层剥离，到 transport 只剩 `Ht HTTP msg`；同页 server 侧的三层标注是正确的。答题按"逐层剥头"处理。
- **P4 内容缺口**：只给了一句"用端口支持多进程"，未给端口号位宽（16 bit）与区间（well-known 0–1023、ephemeral）；这是常考内容，需按标准补（本卷 P4 已标「补充」）。
- **P15 标注缺口**：图只标了每行 32 bit，未标四个字段各 16 bit，也未说明 length 必填而校验和可选（全 0 关闭）；计算时需自行按 16 bit 处理。
- **P10 用词**："unordered delivery" 应理解为"不保证顺序"，UDP 本身不会打乱报文；读成"UDP 会乱序发送"是常见误读。

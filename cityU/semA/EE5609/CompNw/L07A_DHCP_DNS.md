# L07A DHCP 与 DNS：自动配置与域名解析（EE5609 L7，PDF p2–p25）

> 覆盖 `EE5609_L7.pdf` 第 2–25 页，共 24 页。页码一律用 PDF 页码；已核对 p5–p8、p11–p13、p16–p18、p20–p25 的页脚，均与 PDF 页码一致，故标题不加页脚注。
> 本讲对应 L7 前半段：DHCP（应用层自动配置）→ DHCP 五报文/中继/字段 → DNS（域名到 IP）→ 层次结构/四类服务器 → 迭代查询 → 资源记录 → 报文格式。HTTP 部分见后续分卷。

## 本讲速览

- DHCP 是**应用层**协议，跑在 UDP 上，服务器端口 67、客户端端口 68；它解决的是"主机还没有地址时，怎样一次拿到 IP、掩码、默认网关、DNS"。
- 四步交换 Discover → Offer → Request → ACK，加上 Release 共 **5 种**报文；Discover/Request 一律源 `0.0.0.0`、目的 `255.255.255.255` 广播，Offer/ACK 可单播可广播。
- 广播过不了路由器，跨子网必须靠 **relay agent**：路由器收下广播、在 giaddr 填入自己面向客户的接口地址、单播给服务器；服务器按 giaddr 选地址池。
- DHCP 报文字段记"四件套"：ciaddr（客户现有）、yiaddr（分给你的）、siaddr（下一个要用的服务器）、giaddr（中继/网关），外加 xid 与 options。
- DNS 把**域名解析成 IP**，服务器端口 53，UDP 与 TCP 都用；层次是 root → TLD → authoritative，另外还有一台**本地 DNS 服务器**负责缓存和代查。
- **迭代查询是本地 DNS 服务器在追**（被问者只回"下一个该问谁"）；**递归查询是被问的服务器替你追**（被问者必须回最终答案）。实际部署：主机→本地用递归，本地往上用迭代。
- 资源记录 RR 是 `(name, value, type, ttl)` 四元组，类型码 A=1、NS=2、CNAME=5、MX=15、AAAA=28。
- DNS 报文头固定 **12 字节**：identification + flags + 四个计数字段，后接 question / answer / authority / additional 四个变长区。

## 逐页讲解

### P2 章节标题：The Application Layer

- **页面类型**：章节标题页。
- **页面内容**：整页只有居中标题 "The Application Layer"，右上角 CityU 校徽，右下页脚 2。
- **讲解**：这是 L7 的封面，标记课程从网络层进入应用层。前面几讲解决的是"比特怎样送到对端"（链路、MAC、IP、路由），从这一讲起只关心"两个进程之间怎样对话"。本卷只覆盖应用层的两个基础设施：DHCP 让主机先拿到 IP 配置，DNS 让主机把域名换成 IP；有了这两样，浏览器才可能发起 HTTP 连接（本讲后半段）。标题页没有技术内容，但它给出本讲的因果顺序：**先有地址（DHCP）→ 再有名字解析（DNS）→ 才能请求网页（HTTP）**。
- **考点·易错**：① 若问"DHCP、DNS 属于哪一层"→ 都是应用层协议，尽管它们服务的对象是网络层的地址问题。② 简答题开头写"主机上网前要先完成地址配置与名字解析"，能体现本讲的结构，比直接背协议细节更稳。

### P3 学习目标：四条主线

- **页面类型**：学习目标页。
- **页面内容**：四条：① 解释设备如何获得它的 IP 设置（DHCP）；② 解释 DNS 如何找到网站的 IP 地址；③ 解释浏览器如何请求并接收一个 Web 页面（HTTP）；④ 解释更新的 HTTP 版本、缓存与 CDN 如何减少等待时间。
- **讲解**：四条目标就是 L7 的四段路线，也是考试简答题的四个母题。前两条是本卷的内容；后两条（HTTP 请求/响应、HTTP 新版本、Web cache、CDN）在后半卷。注意第一条的措辞是 "IP **settings**" 而不是 "IP address"——DHCP 给的不止地址，还有掩码、默认网关、DNS 服务器，P13 的 ACK 抓包就是证据，这个措辞差别本身就是考点。第二条用 "finds a website's IP address"，点明 DNS 的核心动作是"名字→地址"的解析，而不是"分配地址"。两条合起来正好是主机上网的前两步：先有身份，再能找别人。
- **考点·易错**：① 问"DHCP 配置哪些参数"→ 至少写 IP 地址、子网掩码、默认网关、DNS 服务器四样。② 区分方向：DHCP 是"网络给我一个地址"，DNS 是"我把名字换成地址"，两者相反，简答常一起问。③ 本卷只到 DNS 报文格式，别把 HTTP 的内容混进来答题。

### P4 DHCP 的定位：应用层、UDP、67/68

- **页面类型**：概念界定页（协议定位 + 端口）。
- **页面内容**：三条：① 应用层协议，用于自动配置主机的 IP 地址、默认网关、DNS 等（标注 "echo Lecture 4"）；② DHCP 被设计为运行在 **UDP** 上，服务器监听众所周知的端口 **67**；③ 客户端被要求运行在众所周知的端口 **68**。
- **讲解**：这一页把 DHCP 的三个身份一次说清：层次（应用层）、传输（UDP）、端口（服务器 67、客户端 68）。为什么归应用层而不是网络层：它读写的是 IP 地址、网关、DNS 这些网络层配置，但它自己必须在一台"还没有 IP"的主机上运行，只能借 UDP + 广播，协议逻辑（租约、选项）全在应用层，IP/UDP 只是搬运工。为什么服务器端口固定为 67：客户端此刻不知道服务器 IP，只能向广播地址喊，唯一能定位服务的线索就是"67 端口上的 DHCP 进程"；客户端端口固定为 68，服务器回包时才知道交给谁（此时还没有 IP，无法靠四元组区分进程）。"echo Lecture 4" 说明 L4 已从"主机地址从哪来"的角度讲过 DHCP，本讲换成应用层视角，把报文和字段讲细。用一句话概括它的价值：插上网线就能自动获得全部配置，即 **plug-and-play**。
- **考点·易错**：① 端口方向记死：服务器 67、客户端 68，服务器用的是较小的那个。② DHCP 跑在 UDP 上而不是 TCP：客户端还没有 IP，TCP 三次握手根本无从谈起。③ "IP settings" 包含地址、掩码、网关、DNS，只答地址会漏分。④ "DHCP 是应用层协议"与"DHCP 配置网络层参数"两句话都正确，不矛盾。

### P5 五个报文的总览：喊—应—点—认

- **页面类型**：报文总览页（编号列表）。
- **页面内容**：四条编号：1. **DHCP Discover** – client requesting for DHCP server；2. **DHCP Offer** – server responding to client's request；3. **DHCP Request** – client accepting server's offer；4. **DHCP Acknowledge** – server confirming the offer。
- **讲解**：四个报文按"喊—应—点—认"记：客户喊（Discover）、服务器应（Offer）、客户点单（Request）、服务器确认（ACK）。注意每一行的主语：Discover 和 Request 是 **client** 发，Offer 和 Acknowledge 是 **server** 发，一问一答交替，所以顺序永远是 C→S→C→S。这一页只列 4 个，第 5 种报文 **Release**（以及续租）在 P10 才出现，所以"DHCP 有几种报文"要答 **5 种**：Discover/Offer/Request/ACK/Release。为什么必须有 Request 这"第三句"：一个网络里可以有多台 DHCP 服务器做容错（P6），客户可能收到多个 Offer，必须由客户公开宣布"我选了谁"，否则多台服务器都以为自己的报价生效，同一个地址会被重复许诺。下面这张表把 P6–P9 的取值汇总在一起，便于横向对比。

| # | 报文 | 谁发 | 源 IP : 端口 | 目的 IP : 端口 | 发送方式 | 作用 |
|---|---|---|---|---|---|---|
| 1 | Discover | 客户 | `0.0.0.0 : 68` | `255.255.255.255 : 67` | IP 广播（二层全 F） | 找服务器："有没有 DHCP 服务器？" |
| 2 | Offer | 服务器 | 服务器 IP : `67` | yiaddr : `68`，或 `255.255.255.255 : 68` | 可单播（按 chaddr）可广播 | 报价："这个地址可以给你用" |
| 3 | Request | 客户 | `0.0.0.0 : 68` | `255.255.255.255 : 67` | IP 广播 | 点单，并通告落选服务器 |
| 4 | ACK | 服务器 | 服务器 IP : `67` | yiaddr : `68`，或 `255.255.255.255 : 68` | 按 broadcast flag 决定 | 确认租约，下发全部配置 |
| 5 | Release | 客户 | 租到的 IP : `68` | 服务器 IP : `67` | 单播 | 提前结束租约、归还地址 |

- **考点·易错**：① 四个报文的发送方与顺序必须默写，Offer 与 Request 的先后是最常见的错。② 问"DHCP 报文有几种"→ 5 种（含 Release）；只答 4 种等于不知道租约怎么结束。③ 问"Request 为什么广播"→ 让落选的服务器也知道自己的 Offer 被拒。④ 经中继时，Offer/ACK 的源 IP 会变成 relay agent 的地址而不是服务器地址（P11、P13），表中"服务器 IP"是未中继时的写法。

### P6 DHCP Discover：源 0.0.0.0，目的 255.255.255.255

- **页面类型**：网络拓扑图 + 报文要点（必须看图）。
- **页面内容**：左侧一台 DHCP Client，标注 MAC `00:a0:24:71:e4:44`；它发出一个粉色 `DHCPDISCOVER` 报文框，框内写 "Sent to 255.255.255.255"；一条总线连到两台 DHCP Server（右侧一台、下方一台），箭头分叉指向两台服务器，链路旁标注 "Port = 67"。上方文字："To be fault-tolerant, a network can have more than 1 DHCP servers."。下方两条：UDP source port **68**、destination port **67**；Source IP **0.0.0.0**、destination IP **255.255.255.255**（IP broadcast）。
- **讲解**：这一页回答"一台还没有地址的主机怎样开口说话"。三个"不知道"决定了三个字段：不知道自己该用什么地址 → 源 IP 填 `0.0.0.0`（未指定地址的占位符）；不知道服务器在哪 → 目的 IP 填 `255.255.255.255`（受限广播，同一广播域人人有份）；不知道服务器是哪个进程 → 目的端口固定 67。源端口 68 是客户端的"回信地址"，服务器看到 68 就知道回给谁。图里画两台服务器，是在讲**容错**：广播会被同网段所有 DHCP 服务器收到，客户可能收到多个 Offer，这正是 P8 必须用 Request 广播的原因。要强调 `0.0.0.0` 不是"本机地址"，而是"我还没有地址"；`255.255.255.255` 是受限广播，路由器不转发，这一条直接导致 P11 的中继需求。
- **考点·易错**：① 四个值（`0.0.0.0`、`255.255.255.255`、68、67）必须能默写，源/目的不要写反。② 问"为什么用广播"→ 不知道服务器 IP，且网络中可能有多台服务器。③ `255.255.255.255` 是受限广播（limited broadcast），不会被路由器转发；子网定向广播是另一回事。④ `0.0.0.0` 在这里只作源地址，不能作为可达的目的地址。

### P7 DHCP Offer：yiaddr、事务 ID、单播还是广播

- **页面类型**：网络拓扑图 + 要点（必须看图）。
- **页面内容**：同一台客户（`00:a0:24:71:e4:44`）与两台服务器；两条 `DHCPOFFER` 箭头从两台服务器回到客户端，上方标注 "Both DHCP servers can respond with offers."；客户端一侧标注 "Port = 68"。文字三条：服务器发送 DHCP Offer 有两种方式——① **IP 单播**，目的地址就是报给客户的那个 IP（可行，因为客户的物理地址已知）；② **IP 广播**到 `255.255.255.255`；③ 客户端在 UDP 端口 **68** 接收响应。
- **讲解**：Offer 里最关键的两个内容正文没写，但能从 P12/P13 对上：**yiaddr**（"Your IP Address"，报价的地址）和 **transaction ID**（与 Discover 的 xid 相同，用来配对）。为什么能拿"客户还不能用的 IP"作目的地址做单播：服务器不靠 ARP 找客户，而是从 Discover 的 **chaddr** 字段拿到客户 MAC，把这帧的目的 MAC 直接填成它，IP 层目的地址填 yiaddr；客户网卡收帧只看 MAC，所以收得下。但 IP 层是否接收一个"还未配置"的地址，取决于实现和 broadcast flag，所以协议允许退化成广播——这正是 P9 说的"按 broadcast flag 决定单播还是广播"。图中两台服务器都回了 Offer，说明客户端可能面对多个报价，下一步必须选择且必须公告。
- **考点·易错**：① Offer 的源端口 67、目的端口 68，方向与 Discover 相反。② 问"Offer 为什么可以单播"→ Discover 里带了客户端 MAC（chaddr），二层可直接寻址，不依赖 ARP。③ 给地址的字段叫 **yiaddr**（Your IP Address），不是 ciaddr。④ 多台服务器同时发 Offer 是正常现象，不是配置错误。

### P8 DHCP Request：选中服务器，但还是要广播

- **页面类型**：网络拓扑图 + 要点（必须看图）。
- **页面内容**：图中客户向右侧一台 DHCP Server 发出 `DHCPREQUEST`（下方另一台服务器也挂在总线上）；文字三条：① 客户选择其中一个 Offer，发送 DHCP Request，报文里包含被选中服务器的 **server identifier**；② Request 的目的地址是 `255.255.255.255`（IP 广播），这样**其他** DHCP 服务器也会收到，从而知道自己的 Offer 被拒绝；③ 客户仍然使用源 IP `0.0.0.0`，因为 Offer 还没有被确认。
- **讲解**：Request 是四步里唯一"已经知道服务器是谁、却故意广播"的报文，这一点最容易被问。它广播不是为了找服务器（Offer 里已经带了 server identifier），而是为了**公告**：让所有发过 Offer 的服务器都听到"我选了这一台"，落选者撤回报价，避免同一个地址被重复许诺。源地址仍是 `0.0.0.0`，因为 ACK 未到、地址还不能用。报文里同时隐含"我要的是哪个地址"（通常就是选中 Offer 的 yiaddr），服务器据此核对"你选的是不是我报的那个地址"。这就是 DHCP 用"广播 + 显式选择"解决多服务器竞争的办法，代价是局域网里多一个广播包。
- **考点·易错**：① 问"Request 为什么广播而不单播给选中的服务器"→ 要通告所有服务器，防止地址重复许诺；单播只有被选中的那台知道。② 源 IP 仍是 `0.0.0.0`，别因为"已经选了服务器"就写成 yiaddr。③ server identifier 是服务器的 **IP 地址**（不是 MAC），对应 P13 抓包里的 option 54。④ 顺序陷阱：先 Offer 后 Request，Request 是客户发的第三句。

### P9 DHCP ACK：租约生效

- **页面类型**：要点页（ACK 的发送方式 + 租约）。
- **页面内容**：两条：① 与 DHCP Offer 类似，DHCP Ack 依据 DHCP 报文的 **broadcast flag** 决定用 IP 单播还是广播发送；② 一旦收到 DHCP Ack，客户就可以在**租约时间（lease time）**内开始使用这个 IP 地址。
- **讲解**：ACK 是"合同生效"的那一刻：在此之前客户只有报价，不能发包；收到 ACK 后才把地址装到网卡上。发送方式二选一：broadcast flag=0 → 单播到 yiaddr；flag=1 → 广播（客户可能还不能接收单播，例如驱动尚未配置地址）。P13 的抓包正好是 `Bootp flags: 0x0000 (Unicast)`，所以那条 ACK 是单播的。ACK 里不只有地址，还有掩码、网关、DNS、租期等选项（P13 逐条列出），所以"收到 ACK"等于"整机网络配置完成"。注意租约从 ACK 开始计时，而不是从 Discover 开始；到期前必须续租，否则地址会被回收。
- **考点·易错**：① broadcast flag 是**客户**告诉服务器"我能不能收单播"，不是服务器自己的选择。② 租约从 ACK 起算，不是从 Discover 起算。③ 问"ACK 之后客户还要做什么"→ 可以直接用；租期将到时续租（P10）。④ ACK 是四步里最后一个，别与 Offer 混淆：Offer 是报价，ACK 是确认。

### P10 DHCP Release 与续租：租约的结束与延长

- **页面类型**：要点页（第 5 种报文 + 续租）。
- **页面内容**：两条：① 要**延长**租约，重复 DHCP Request/Ack 过程；② 要**结束**租约，客户通过**单播**向服务器发送 DHCP Release。
- **讲解**：这一页补上第 5 种报文，也把租约的生命周期闭合：租期内正常使用 → 到期前续租（再来一次 Request/ACK，不重新 Discover）→ 不用了主动 Release。续租能省掉 Discover/Offer，是因为双方都还记着上次的地址和服务器，直接"续签"即可；这正是 P5 只列 4 个报文、却仍要说 5 种的原因。Release 用单播而不是广播：此时客户已有地址、也知道服务器地址，这只是"点对点通知"，不需要让全网知道。结合 P13 的数值还能算出租约的三个时间点：租期 14 天，续租时间（T1）7 天 = 50%，重新绑定时间（T2）12 天 6 小时 = 12.25 天 = 87.5%，两个比例正是常见默认值。
- **考点·易错**：① 续租只重复 Request/ACK，不重新 Discover/Offer。② Release 是**单播**（客户→服务器），不是广播。③ 会算：租期 14 天 → T1=7 天、T2=12 天 6 小时；一般规律是 T1=50%、T2=87.5% 租期（补充）。④ "租约到期"与"Release"不同：到期是服务器自动回收，Release 是客户主动归还。

### P11 跨子网 DHCP：relay agent

- **页面类型**：网络拓扑图（必须看图）。
- **页面内容**：一台路由器居中，三个接口分别接三个子网：左 `223.1.1.4`（子网 `223.1.1.0/24`，主机 .1/.2/.3）、右 `223.1.2.9`（子网 `223.1.2.0/24`，**DHCP server 223.1.2.5**、主机 .1/.2）、下 `223.1.3.27`（子网 `223.1.3.0/24`，主机 223.1.3.1、223.1.3.2）。右下方一台 "Arriving DHCP client"（笔记本），红色虚线把路由器标为 "router/relay agent"。
- **讲解**：问题很清楚：新客户在 `223.1.3.0/24`，DHCP 服务器在 `223.1.2.0/24`，而 Discover 的目的地址 `255.255.255.255` 是受限广播，**路由器不转发**——客户的喊声出不了本子网。解法是让路由器兼任**中继代理（relay agent）**：

  ```
  客户 223.1.3.x --广播--> 路由器接口 223.1.3.27 --单播, giaddr=223.1.3.27--> 服务器 223.1.2.5
  客户 223.1.3.x <--广播/单播-- 路由器接口 223.1.3.27 <--单播-- 服务器 223.1.2.5
  ```

  中继在自己面向客户的接口上收到广播，把报文改成单播发给 `223.1.2.5`，并在 **Gateway IP Address（giaddr）** 里填上 `223.1.3.27`；服务器据此知道"这个请求来自 `223.1.3.0/24`"，从那个网段的地址池取地址，回包也发给 `223.1.3.27`，由中继在本地子网广播或单播给客户。所以中继做的是"广播→单播→再广播/单播"的翻译，服务器不必直连每个子网。
- **考点·易错**：① 问"为什么需要 relay"→ 广播不跨路由器，服务器在别的子网时客户喊不到。② giaddr 填的是"收到请求的那个路由器接口地址"（本例 `223.1.3.27`），服务器靠它选地址池。③ 中继不是"转发广播"，而是把广播收下来、改成单播再送出去。④ 数接口：`223.1.1.4`、`223.1.2.9`、`223.1.3.27` 是同一台路由器的三个接口，别当成三台路由器。

### P12 DHCP 报文字段：BOOTP 固定首部 + 变长选项

- **页面类型**：报文字段表（必须看图）。
- **页面内容**：表共 10 行：第 1 行 `Operation Code | Hardware Type | Hardware Length | Hop Count`；第 2 行 `Transaction ID`（横跨整行）；第 3 行 `Number of Seconds | Flags`；随后依次是 `Client IP Address`、`Your IP Address`、`Server IP Address`、`Gateway IP Address`、`Client Hardware Address (16 Byte)`、`Server Name (64 Byte)`、`Boot File Name (128 Byte)`、`Option (Variable Length)`。脚注来源 geeksforgeeks。
- **讲解**：这张表是 BOOTP 的固定首部加 DHCP 的选项区，按用途分四组记：

| 组 | 字段 | 含义 |
|---|---|---|
| 谁在说话 | Operation Code / Hardware Type / Hardware Length / Hop Count | 请求还是应答（补充：1=请求、2=应答；P13 的 `Boot Reply (2)` 即应答）；硬件类型与地址长度（补充：以太网=1、MAC 长度=6）；经过几个中继 |
| 配对与状态 | Transaction ID / Number of Seconds / Flags | xid 把请求与应答绑在一起；客户已尝试的秒数；Flags 最高位是 broadcast flag |
| 地址四件套 | Client IP（ciaddr）/ Your IP（yiaddr）/ Server IP（siaddr）/ Gateway IP（giaddr） | 客户现有地址（首次为 0）；服务器分给你的地址；下一个要用的服务器（如启动服务器）；中继代理地址 |
| 身份与启动 | Client Hardware Address（16 B）/ Server Name（64 B）/ Boot File Name（128 B）/ Option（变长） | chaddr 是单播回包的依据；服务器名；启动文件名；DHCP 的报文类型与全部配置都在 Option 里 |

  DHCP 的"报文类型"（Discover/Offer/Request/ACK/Release）**不在固定首部**，而在 option 53；服务器标识在 option 54；租期、掩码、网关、DNS 分别在 option 51/1/3/6——P13 的抓包把这些选项逐条印证了。
- **考点·易错**：① 四个 IP 字段别混：ciaddr=客户已有、yiaddr=将给你的、siaddr=服务器（下一跳启动服务器）、giaddr=中继/网关。② 报文类型不在首部，在 option 53。③ chaddr 定长 16 字节是 BOOTP 的规定，以太网只用前 6 字节；这 6 字节正是 Offer 能单播的依据。④ Transaction ID 在同一轮四个报文里必须一致（P13 的 `0x2e5024f1` 就是这一轮的编号）。

### P13 实例：读一条真实的 DHCP ACK

- **题目**：给出 P13 的 Wireshark 抓包（一条 DHCP ACK），要求读出：这条报文是谁发给谁的、客户端最终获得哪些配置、租期多长、为什么是单播。抓包关键行：Ethernet `Cisco_ff:fc:a0 → HewlettP_ce:fa:82`；IP `172.21.151.254 → 172.21.144.250`；UDP `67 → 68`；Bootstrap `Boot Reply (2)`；Transaction ID `0x2e5024f1`；Bootp flags `0x0000 (Unicast)`；Client IP `0.0.0.0`；Your IP `172.21.144.250`；Next server IP `172.21.147.61`；Relay agent IP `172.21.151.254`；Client MAC `HewlettP_ce:fa:82`；Boot file `ARDBP32.BIN`。
- **思路**：按封装层次自外向内读（Ethernet → IP → UDP → BOOTP/DHCP），再用 Options 逐条取配置；关键是把"IP 首部的源地址"与"option 54 的服务器标识"分开看，否则会把中继当成服务器。
- **步骤**：
  1. 二层：中继侧网卡 `Cisco_ff:fc:a0` 发给客户网卡 `HewlettP_ce:fa:82`，说明是单播帧，目的 MAC 来自 chaddr。
  2. 三层：源 `172.21.151.254`、目的 `172.21.144.250`——源不是 DHCP 服务器，而是 **relay agent**；目的正是 yiaddr。
  3. 四层：UDP `67 → 68`，服务器端口到客户端端口，方向与 DHCP ACK 一致。
  4. BOOTP：`Boot Reply (2)` 表示服务器→客户；`Your (client) IP = 172.21.144.250`；`Client IP = 0.0.0.0`；`Relay agent IP = 172.21.151.254`；`Next server IP = 172.21.147.61`；启动文件 `ARDBP32.BIN`。
  5. Options：53=DHCP ACK；54=服务器标识 `155.69.151.1`；51=租期 14 天；58=续租 7 天；59=重新绑定 12 天 6 小时；1=掩码 `255.255.248.0`；3=网关 `172.21.151.254`；6=DNS；15=域名 `cityu.edu.hk`；81=FQDN。
- **答案**：客户端得到 `172.21.144.250/21`（掩码 `255.255.248.0`），默认网关 `172.21.151.254`，DNS 服务器由 option 6 给出，域名 `cityu.edu.hk`，租期 14 天（T1=7 天、T2=12 天 6 小时）；真正的 DHCP 服务器是 `155.69.151.1`（option 54），报文由中继 `172.21.151.254` 转发；因为 `flags=0x0000`，这条 ACK 走单播。
- **易错点**：① 把 IP 源地址 `172.21.151.254` 当成 DHCP 服务器——它是中继，也是客户端网关。② 把 `0.0.0.0` 当成"没配置成功"——首次分配时 ciaddr 本来就是 0，地址在 yiaddr。③ 掩码 `255.255.248.0` 是 **/21**，网络地址 `172.21.144.0`，别算成 /24。④ `Next server IP 172.21.147.61` 与 option 54 的 `155.69.151.1` 不是同一台机器：前者是启动文件服务器（siaddr），后者才是 DHCP 服务器。

### P14 DNS 定义：域名到 IP，端口 53

- **页面类型**：定义页。
- **页面内容**：DNS——把**域名解析成 IP 地址**（resolve domain name to IP address）；被设计为运行在 **UDP 或 TCP** 上，服务器监听众所周知的端口 **53**。页面上另附一个 YouTube 讲解链接。
- **讲解**：DNS 是 Internet 的电话簿：人记名字（`www.amazon.com`），路由器只认 IP。它有两个身份——一个**分布式数据库**（存资源记录），一个**应用层协议**（查询与应答）。端口 53 同时开在 UDP 和 TCP 上：普通查询用 UDP，一问一答开销最小；响应大到 UDP 装不下（被截断）或做区域传送（zone transfer）时改用 TCP。为什么 DNS 不做进网络层：名字→地址是应用的需求，网络层只需地址；做成应用层服务，才能独立演进、分布式管理。注意 resolve 的方向是**域名→IP**（正向解析），不是 IP→域名（反向解析用 PTR 记录，是另一套）。
- **考点·易错**：① 端口 53，**UDP 和 TCP 都用**；只答 UDP 不完整，课件原话是 "UDP or TCP"。② 方向是"域名→IP"，别写成"IP→域名"。③ DNS 是应用层协议；被问"它属于哪一层"不要答网络层。④ 简答"DNS 作用"要写"把主机名解析为 IP 地址，供应用建立连接"。

### P15 第一近似：根 → TLD → 权威的三步链

- **页面类型**：层次图 + 三步说明（必须理解，图为 DNS 层次）。
- **页面内容**：文字：客户想得到 `www.amazon.com` 的 IP，第一近似（1st approximation）是三步——① 客户向**根服务器**查询 `.com` 的 DNS 服务器；② 客户向 `.com` 的 DNS 服务器查询 `amazon.com` 的 DNS 服务器；③ 客户向 `amazon.com` 的 DNS 服务器查询 `www.amazon.com` 的 IP。图中三层：**Root DNS Servers** → **Top Level Domain**（`.com`、`.org`、`.edu` …）→ **Authoritative**（`nyu.edu`、`umass.edu`、`yahoo.com`、`amazon.com`、`pbs.org` 各自的 DNS servers）。
- **讲解**：这是"第一近似"，故意把"谁去查"简化成 client；真实解析中客户只问自己的本地 DNS 服务器，由它跑这三步（P19–P21 修正）。三步的逻辑是**逐级下推**：根只知道 TLD 在哪，TLD 只知道哪个域的权威服务器在哪，权威服务器才知道具体主机的地址。每一级只回答"下一级是谁"，不越权回答最终地址——这正是分布式数据库的分层**委派（delegation）**。图里三层节点从左到右越来越多，说明越往下越细：根只有 13 个逻辑服务器，TLD 多一个量级，权威服务器的数量最多。把这三步记为"根给 TLD、TLD 给权威、权威给 IP"。
- **考点·易错**：① 三步的返回物不同：根→TLD 服务器名；TLD→权威服务器名；权威→IP。② 根服务器**不知道** `www.amazon.com` 的 IP，别答"根直接给 IP"。③ 这页是简化模型；若题目问"客户直接问根吗"→ 实际不是，客户问本地 DNS 服务器，本地再迭代（P20）。④ 三层名称写对：root / TLD / authoritative。

### P16 域名是分层的：ece.toronto.edu 怎么读

- **页面类型**：层次结构图（必须看图）。
- **页面内容**：标题 "Domain names are hierarchical"。示例 `ece.toronto.edu.`：`ece` = 3rd level，`toronto` = 2nd level，`edu` = top level，最后的点 = root（可省略）。图中 root 下 `org`/`edu`/`gov`/`com` 为 Top-level Domains；`edu` 下挂 `uci.edu`、`toronto.edu`；`toronto.edu` 下挂 `math.toronto.edu`、`ece.toronto.edu`；并标注 `toronto.edu` "Managed by UofT"、`ece.toronto.edu` "Managed by ECE of UofT"。
- **讲解**：域名是从右往左读的树：根 → 顶级域 → 二级域 → 三级域，越往右越"粗"，越往左越"细"。名字里的点就是层级分隔符，末尾那个点代表根，书写时通常省略，所以 `ece.toronto.edu` 与 `ece.toronto.edu.` 等价。**管理权也按这棵树分**：UofT 管 `toronto.edu` 这一层，ECE 管 `ece.toronto.edu` 这一层，每一层可以把下一层"委派"出去，这正是 DNS 能分布在全球的根本机制。注意 `toronto` 是注册给 UofT 的二级域，不是"多伦多市"这个地理概念；域名层级只表示管理边界，不表示地理位置，也不表示物理网络。
- **考点·易错**：① 数层级：`ece.toronto.edu` = 三级 + 二级 + 顶级（+ 根）。② 末尾的点是根，可省略；以点结尾的写法叫完全限定域名（FQDN）。③ 管理权随层级委派：`toronto.edu` 归 UofT，`ece.toronto.edu` 归 ECE，答题要能对应。④ 域名层级 ≠ 地理层级，别把 `.edu` 说成"教育网"的物理网络。

### P17 根服务器：13 个逻辑根，最后求助对象

- **页面类型**：世界地图 + 要点。
- **页面内容**：地图上各区域标注数字（如 2、4、4、39、376、125、102、308、204、90、144、65、31、23、8 等）；右侧写 "13 logical root name 'servers' worldwide"；下方两条：① 它们是那些**无法解析名字的域名服务器**的"官方、最后求助对象"（official, contact-of-last-resort）；② **ICANN**（Internet Corporation for Assigned Names and Numbers）管理根 DNS 域。
- **讲解**："13"是**逻辑**数量，不是物理机器数。（补充）每个逻辑根通过 **anycast** 在全球部署大量镜像实例（地图上的数字是各区域的实例数，远超 13），所以任何一台机器故障都不影响整体。根服务器不存具体主机的地址，只存"每个 TLD 的权威服务器在哪"（根区文件），所以它是"最后求助"而不是"第一站"：正常解析先问本地缓存/本地 DNS，只有缓存答不出来、又一路问到顶时才会碰根。ICANN 管的是根区（谁有权改 `.com` 的委派），不直接管每个域的内容。（补充）"13"这个数字的由来：早期 DNS 用 UDP，应答要装进 512 字节，13 个根服务器的名字加地址刚好塞得下。
- **考点·易错**：① "13"是逻辑根服务器数，不是全球只有 13 台机器；anycast 让每个逻辑根有大量实例。② 根服务器的角色是"最后求助"（contact of last resort），不是"第一站"。③ ICANN 管根区与 TLD 委派，不管具体网站内容。④ 根区里存的主要是各 TLD 的委派信息（NS 记录），不是主机的 A 记录（补充）。

### P18 TLD 服务器与权威服务器

- **页面类型**：要点 + 层次图。
- **页面内容**：**TLD 服务器**：负责 `.com`、`.org`、`.net`、`.edu`、`.aero`、`.jobs`、`.museums` 以及所有国家顶级域（`.cn`、`.uk`、`.fr`、`.ca`、`.jp`）；**Network Solutions** 是 `.com`、`.net` TLD 的权威注册机构；**Educause** 是 `.edu` TLD。**权威 DNS 服务器**：组织自己的 DNS 服务器，为本组织的命名主机提供权威的 hostname→IP 映射；可由组织自己维护，也可由服务提供商维护。图：Root → `.com`/`.org`/`.edu` → `yahoo.com`/`amazon.com`、`pbs.org`、`nyu.edu`/`umass.edu` 的 DNS servers。
- **讲解**：TLD 服务器是"批发商"：它不存 `www.amazon.com` 的地址，只存 `amazon.com` 这个域的权威服务器是谁（NS 记录）。权威服务器是"零售商"：它存本域内每台主机的 A/AAAA 记录，是最终答案的来源，所以叫 **authoritative**——它的回答是权威的，不是缓存来的二手答案。三级分工可以这样记：根知道"谁管 `.com`"，`.com` 知道"谁管 `amazon.com`"，`amazon.com` 的权威服务器知道"`www` 的 IP"。管理归属上，TLD 由注册机构（registry）运营，权威服务器由域名持有者或其托管商运营；这也是为什么同一个域可以换托管商而不换名字。
- **考点·易错**：① TLD 服务器返回的是"权威服务器名"（NS），不是主机 IP。② authoritative 的含义是"答案的最终来源"，区别于缓存/递归服务器的二手答案。③ 谁维护权威服务器：组织自己或服务提供商，两种都算对。④ 课件写 Network Solutions 是 `.com`/`.net` 的注册机构，这是历史信息（现为 Verisign）；考试按课件答，但知道这是过时说法（见文末课件问题）。

### P19 本地 DNS 服务器与缓存

- **页面类型**：要点页（本地解析器 + 缓存）。
- **页面内容**：主机发出 DNS 查询时，查询被送到它的**本地 DNS 服务器**；本地服务器用两种方式回答——① 从最近的"名字→地址"对的**本地缓存**里回答（**可能已过期！**）；② 把请求**转发进 DNS 层次**去解析。每个 ISP 都有本地 DNS 服务器；查看自己的：MacOS `scutil --dns`，Windows `ipconfig /all`。
- **讲解**：本地 DNS 服务器是客户与全局层次之间的"前台"：它通常不属于根/TLD/权威任何一级，而是 ISP 或组织自建的**缓存型解析器（caching resolver）**。它的回答有两条路：缓存命中 → 直接回，路径最短；缓存未命中 → 替客户去层次里查（P20 的迭代就是它干的），拿到后按 TTL 缓存。缓存带来两个后果：**性能**（大量查询在本地就结束，根和 TLD 不会被压垮）与**一致性**（TTL 内可能返回旧地址，课件特意打了 "possibly out of date!"）。所以 TTL 是"新鲜度 vs 命中率"的旋钮：TTL 长→命中率高，但改地址后要等；TTL 短→更新快，但上游压力大。这页也解释了 P15 的"第一近似"错在哪：真正跑那三步的是本地 DNS 服务器，不是主机。
- **考点·易错**：① 本地 DNS 服务器**不在**三级层次里（根/TLD/权威），它是客户侧的解析器。② 缓存可能过期，原因是 TTL 未到；问"如何保证拿到最新地址"→ 等 TTL 到期或主动刷新。③ 每个 ISP 有本地 DNS；两个命令只是查配置的工具，不必背全输出。④ "转发进层次"与"迭代查询"说的是同一件事的两个侧面：前者是动作，后者是方式。

### P20 例：迭代查询解析 gaia.cs.umass.edu

- **题目**：位于 `engineering.nyu.edu` 的主机要 `gaia.cs.umass.edu` 的 IP。图中节点：requesting host（`engineering.nyu.edu`）、local DNS server（`dns.nyu.edu`）、root DNS server、TLD DNS server、authoritative DNS server（`dns.cs.umass.edu`）。按图上 1–8 的编号复述迭代解析过程，并指出每一步谁问谁、返回什么。
- **思路**：迭代查询（iterated query）的规则是"被问的服务器只回**下一个该问的服务器名**"，由**本地 DNS 服务器**自己去追；客户只发一次查询（1）并等最终答案（8）。
- **步骤**：
  1. 主机 → 本地 `dns.nyu.edu`：查询 `gaia.cs.umass.edu` 的 IP。
  2. 本地 → 根：`gaia.cs.umass.edu` 的 IP 是多少？
  3. 根 → 本地：我不知道，去问 `.edu` 的 TLD 服务器（返回 TLD 服务器名）。
  4. 本地 → TLD：`gaia.cs.umass.edu` 的 IP 是多少？
  5. TLD → 本地：我不知道，去问 `dns.cs.umass.edu`（返回权威服务器名）。
  6. 本地 → 权威 `dns.cs.umass.edu`：`gaia.cs.umass.edu` 的 IP 是多少？
  7. 权威 → 本地：返回 `gaia.cs.umass.edu` 的 IP。
  8. 本地 → 主机：返回该 IP。
- **答案**：最终 IP 由权威服务器 `dns.cs.umass.edu` 给出；本地 DNS 服务器向上游发了 3 次查询（2、4、6）、收了 3 次回答（3、5、7），主机只发了 1 次查询、收 1 次回答。根和 TLD 都只给"介绍"，不给最终答案。
- **易错点**：① 根和 TLD 都不回最终 IP，只回"下一个服务器"；答"根返回 IP"直接错。② 箭头方向：2/4/6 是本地**发出**，3/5/7 是回答**回来**；别把 3 说成"根去问 TLD"。③ 迭代的"追"是**本地 DNS 服务器**在追，不是主机在追。④ 实际部署中主机→本地这一跳是递归的，图为了讲清"迭代"把整条链都画成迭代。

### P21 例：同一查询的递归版本

- **题目**：同一目标 `gaia.cs.umass.edu`、同一组节点，改为**递归查询**，按 1–8 复述过程，并说明与 P20 的区别。
- **思路**：递归查询（recursive query）的规则是"被问的服务器**必须负责到底**"：它自己再去问下一级，直到拿到答案才回复；负担压在**被问的服务器**身上。
- **步骤**：
  1. 主机 → 本地 `dns.nyu.edu`：查 `gaia.cs.umass.edu`。
  2. 本地 → 根：请帮我解析（递归请求）。
  3. 根 → TLD：根**替本地**去问 TLD（转发查询，而不是给介绍）。
  4. TLD → 权威 `dns.cs.umass.edu`：TLD 替上一级去问权威。
  5. 权威 → TLD：返回 `gaia.cs.umass.edu` 的 IP。
  6. TLD → 根：把 IP 回给根。
  7. 根 → 本地：把 IP 回给本地。
  8. 本地 → 主机：返回 IP。
- **答案**：主机只发 1 次查询就拿到最终 IP；中间每一级都"替上一级追问"，答案沿原路 5→6→7→8 返回。与 P20 的根本区别：迭代是"告诉你找谁"，递归是"我替你去找"。

| 维度 | 迭代查询（P20） | 递归查询（P21） |
|---|---|---|
| 被问的服务器 | 只回"下一个该问谁"（referral） | 必须回最终答案 |
| 谁在追 | 本地 DNS 服务器 | 被问的服务器，层层转发 |
| 本地服务器工作量 | 大（3 次上游查询） | 小（1 次查询后等） |
| 根/TLD 负担 | 小 | 大 |
| 实际部署 | 本地 → 根/TLD/权威 常用 | 主机 → 本地 常用 |

- **易错点**：① 递归里根要**转发查询**而不是"给介绍"，这是与迭代的根本区别。② 编号沿路径 1→2→3→4 下行、5→6→7→8 上行，别把 6 和 7 的方向搞反。③ 递归对上游服务器负担大，所以实际只在"主机→本地"这一跳用递归，本地往上用迭代。④ 两种方式下主机看到的报文数都是 2（一问一答），区别在中间服务器的工作量。

### P22 资源记录 RR：(name, value, type, ttl)

- **页面类型**：格式图 + 定义（必须看图）。
- **页面内容**：文字：DNS 中的数据以**资源记录（Resource Records, RRs）**存储；所有 RR 使用相同格式；**TTL** 规定该 RR 可在**客户端缓存**的时间间隔，单位秒。图是按 32 位排列的字段图，自上而下：`Name`（变长）、`Type`（16 bit）、`Class`（16 bit）、`Time To Live (TTL)`（32 bit）、`Resource Data Length`（16 bit）、`Resource Data`（变长）。
- **讲解**：逻辑上一条 RR 就是一个四元组 **(Name, Value, Type, TTL)**：Name 是"查什么"（域名），Type 是"哪类记录"（A/NS/CNAME/MX/AAAA），Value 是"答案内容"（IP、别名、服务器名），TTL 是"能缓存多久"。线格式比四元组多两个字段：**Class**（补充：通常为 `IN`，表示 Internet）和 **Resource Data Length**（RDATA 的字节数），后者是因为 RDATA 变长，解析器必须知道每条记录多长才能跳下一条。图上把 Name 画成 32 位一格只是示意，真实域名是变长的标签序列（补充：报文里可用压缩指针缩短）。TTL 的单位是秒，它是唯一能控制"缓存新鲜度"的字段，也直接对应 P19 的"缓存可能过期"。
- **考点·易错**：① 四元组顺序 `(name, value, type, ttl)` 要能写；Value 在报文里叫 **Resource Data（RDATA）**。② TTL 单位是秒，作用对象是"客户端/缓存服务器"，不是"权威服务器保存多久"。③ 字段宽度：Type 2 B、Class 2 B、TTL 4 B、RDLEN 2 B；Name 与 RDATA 变长。④ 别把 Name 当成定长 4 字节——图上的 32 位只是画格。

### P23 常见记录类型：A/NS/CNAME/MX/AAAA

- **页面类型**：表格页（必须看图）。
- **页面内容**：表头 `Type | Mnemonic | Description`，共 5 行：**1 A** — Address，32 位 IPv4 地址，把域名转成地址；**2 NS** — Name server，标识一个 zone 的权威服务器；**5 CNAME** — Canonical name，为主机定义一个别名；**15 MX** — Mail exchange，把邮件重定向到邮件服务器；**28 AAAA** — Address，IPv6 地址。
- **讲解**：这张表要**双向**记：看到类型码知道助记符，看到助记符知道回答什么。A 是最常见的"域名→IPv4"；AAAA 是"域名→IPv6"（用四个 A 是因为 IPv6 地址是 IPv4 的 4 倍长）；CNAME 是"别名→真名"，解析器拿到 CNAME 后会继续追到真名再取 A；MX 是"这个域的邮件交给谁"，值里通常还带优先级（补充）；NS 是"这个 zone 由谁权威管理"，根和 TLD 返回的就是 NS。**写记录的关键是分清 Name 与 Value**：A/AAAA 的 Name 是主机名、Value 是 IP；NS/MX/CNAME 的 Name 是域名、Value 是**另一个域名**，不是 IP——这是最容易答错的地方。给几个能直接套的例子：

| 题目要求 | 记录 |
|---|---|
| `www.example.com` 的 IPv4 是 `93.184.216.34` | `(www.example.com, 93.184.216.34, A, ttl)` |
| `www.example.com` 是 `example.com` 的别名 | `(www.example.com, example.com, CNAME, ttl)` |
| `example.com` 的权威服务器是 `ns1.example.com` | `(example.com, ns1.example.com, NS, ttl)` |
| `example.com` 的邮件交给 `mail.example.com` | `(example.com, mail.example.com, MX, ttl)` |
| `www.example.com` 的 IPv6 是 `2001:db8::1` | `(www.example.com, 2001:db8::1, AAAA, ttl)` |

- **考点·易错**：① 类型码：A=1、NS=2、CNAME=5、MX=15、AAAA=28；可能给码问名，也可能给名问码。② CNAME 的 Value 是"规范名"（另一个域名），不是 IP。③ MX 的 Value 是邮件服务器域名，不是邮件地址（`user@example.com` 不是 MX 的值）。④ 问"`www.example.com` 是 `example.com` 的别名"→ CNAME 记录；问"这个域由谁权威管理"→ NS。

### P24 DNS 报文头：identification + flags + 四个计数

- **页面类型**：报文格式图（必须看图）。
- **页面内容**：DNS **查询与应答使用完全相同的格式**。头部 6 个字段各 2 字节：`identification`、`flags`、`# questions`、`# answer RRs`、`# authority RRs`、`# additional RRs`；其后是四个变长区：`questions`、`answers`、`authority`、`additional info`。flags 包含：query or reply、recursion desired、recursion available、reply is authoritative。identification 是查询的 16 bit 编号，**应答使用同一个编号**。
- **讲解**：头部固定 **12 字节**（6 × 2 B），四个计数字段告诉解析器"每个区里有几条记录"——区是变长的，只能靠计数切分。identification 把查询与应答配对，思路与 DHCP 的 transaction ID 完全一样。flags 的四个位正好对应前面讲的两种查询：**recursion desired（RD）**是客户说"请你替我追"；**recursion available（RA）**是服务器说"我能替你追"；**reply is authoritative（AA）**表示"这答案是权威的，不是缓存"；query/reply 位表示方向。所以"这台服务器支不支持递归"不用猜，看 RA 位即可。
- **考点·易错**：① 头部 12 字节 = 6 个 2 字节字段，四个计数字段缺一不可。② identification 在应答里必须与查询相同，否则客户端配不上对。③ RD 是"客户请求递归"，RA 是"服务器支持递归"，两个位方向相反。④ AA 位标记"答案来自权威服务器"，缓存回答不置此位。

### P25 DNS 报文的四个区：question/answer/authority/additional

- **页面类型**：报文分区图（必须看图）。
- **页面内容**：同一张格式图，左侧四条注释分别指向四个区：`questions` = name, type fields for a query（查询的名字与类型字段）；`answers` = RRs in response to query（回答查询的 RR）；`authority` = records for authoritative servers（权威服务器的记录）；`additional` = additional "helpful" info that may be used（可能用到的附加帮助信息）。
- **讲解**：四个区像"正文 + 附录"。**question** 通常只有一条，写"问什么名字、问什么类型"；**answer** 是直接答案，可能有 CNAME 链导致多条；**authority** 放"能权威回答这个问题的服务器"记录（通常是 NS），让解析器知道下次该找谁；**additional** 放"你接下来会用到的地址"（glue，例如 TLD 服务器名字对应的 A 记录），省掉一次额外查询。一次典型的迭代应答就是：answer 为空、authority 里是下一级 NS、additional 里是该 NS 的 A——这就是 P20 里"介绍信"的报文形态。四个区的顺序固定，计数为 0 的区长度为 0、不出现内容。
- **考点·易错**：① 四个区顺序固定：question → answer → authority → additional。② 计数与区一一对应，计数为 0 时该区为空。③ authority 区不等于"权威回答"，它是"权威服务器记录"；真正标"权威"的是 flags 里的 AA 位。④ additional 是"有帮助的附加信息"，不是必需，解析器可以忽略。

## 本讲小结

| 要点 | 必须能背/能算 |
|---|---|
| DHCP 定位 | 应用层协议，跑在 UDP；服务器端口 67、客户端端口 68；下发 IP、掩码、默认网关、DNS |
| 五种报文 | Discover → Offer → Request → ACK，加 Release；方向 C→S→C→S→C |
| 地址与端口 | Discover/Request：`0.0.0.0:68 → 255.255.255.255:67` 广播；Offer/ACK：`67 → 68`，单播 yiaddr 或广播；Release：`68 → 67` 单播 |
| 中继 | 受限广播不过路由器 → relay 收下、填 giaddr、单播给服务器；服务器按 giaddr 选地址池 |
| 报文字段 | ciaddr（客户现有）/ yiaddr（分给你的）/ siaddr（下一服务器）/ giaddr（中继）+ xid + options（53 类型、54 服务器、51 租期、1 掩码、3 网关、6 DNS） |
| DNS 定位 | 域名→IP；端口 53，UDP 与 TCP 都用 |
| 四类服务器 | 根（13 逻辑，anycast 多实例）/ TLD / 权威 / 本地 DNS（缓存 + 代查，不属于三级层次） |
| 迭代 vs 递归 | 迭代＝本地 DNS 服务器追，回"下一个该问谁"；递归＝被问的服务器追，回最终答案 |
| RR | `(name, value, type, ttl)`；A=1、NS=2、CNAME=5、MX=15、AAAA=28；NS/MX/CNAME 的 Value 是域名 |
| DNS 报文 | 头 12 B：identification + flags + 四个计数；四区 question/answer/authority/additional |

**考前速记**

1. 端口口诀：DHCP 服务器 **67**、客户 **68**；DNS **53**（UDP/TCP）。
2. DHCP 地址口诀：源 `0.0.0.0`、目的全 1 的是 **Discover 和 Request**；Offer/ACK 看 broadcast flag。
3. 中继口诀：**广播进、单播出，giaddr 选池子**。
4. DNS 口诀：**根给 TLD、TLD 给权威、权威给 IP**；**迭代自己追、递归别人追**。
5. RR 口诀：A 给 v4、AAAA 给 v6、CNAME 给别名、MX 给邮件、NS 给权威。
6. 报文口诀：**12 字节头，id 配对，四计数切四区**。

> 课件问题：
> 1. P5 只列 4 个报文（Discover/Offer/Request/Acknowledge），第 5 个 Release 直到 P10 才出现；本讲实际共 5 种报文，复习时不要把 P5 当成完整清单。
> 2. P15 的三步写成 "client queries root server…"，与 P19–P21 的"客户只问本地 DNS 服务器"不一致；课件自己标了 "1st approximation"，属刻意简化，答题以 P20/P21 的分工为准。
> 3. P8 图上只画了一条箭头指向右侧 DHCP 服务器，但正文说 Request 广播给所有服务器（让落选者知道）；图是简化画法，以文字为准。
> 4. P12 的 "Server IP Address"（siaddr）与 P13 抓包的 "Next server IP address: 172.21.147.61" 是同一个字段，但它与 option 54 的 "DHCP Server Identifier: 155.69.151.1" 不是同一个地址；抓包时别把中继地址或启动服务器地址当成 DHCP 服务器。
> 5. P18 写 "Network Solutions: authoritative registry for .com, .net TLD"，这是 1999 年以前的情况，现在 `.com`/`.net` 的注册局是 Verisign；考试按课件答，但要知道这是过时信息。
> 6. P18 的 TLD 列表把 `.museum` 写成 ".museums"（拼写错误）；答题时写 `.museum` 或照抄课件都不影响得分。
> 7. P22 的字段图把 Name 画成 32 位定长的一行，实际域名是变长标签序列；图中也没有 "Value" 字样，Value 对应的是 Resource Data / RDATA，与常见的 `(name, value, type, ttl)` 四元组要对齐看。
> 8. P9 原文 "Similar as DHCP Offer" 应为 "Similar to DHCP Offer"（笔误，不影响理解）。

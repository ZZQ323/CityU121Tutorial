# L06B TCP 连接管理：段结构、握手与挥手（EE5609 L6，PDF p16–p27）

> 覆盖 `EE5609_L6.pdf` 第 16–27 页，共 12 页。页码一律用 PDF 页码；本 PDF 页脚与 PDF 页码一致，标题不再括注页脚。
> 本讲对应课件 L6 的后半段：TCP 特性 → 三件控制的分工 → 段结构 → 序号/确认号 → 三次握手 → 为什么不是两次/为什么三条 → 四次挥手 → 状态机 → 一条数据轨迹。

## 本讲速览

- TCP 是面向连接的可靠有序**字节流**：无报文边界、全双工、点对点，窗口由流量控制与拥塞控制共同设定。
- 段首部固定 20 B（带选项最多 60 B）：SN/AN 各 32 bit，rwnd 16 bit，8 个标志位按 C E U A P R S F 排列。
- SN 是本段第一个数据字节在字节流中的编号；AN 是期望收到的下一个字节，且为累计确认。
- ISN 是连接起点，第一个数据字节是 ISN+1；**SYN 和 FIN 各消耗 1 个序号，纯 ACK 不消耗**。
- 三次握手：SYN(x) → SYN+ACK(y, AN=x+1) → ACK(SN=x+1, AN=y+1)；两次会留下半开连接，三条是"双向 ISN 都被确认"的最小值。
- 四次挥手：FIN(x) → ACK(x+1) → FIN(y) → ACK(y+1)；半关闭期间双方仍可单向传数据。
- TIME_WAIT 等 2×MSL：一是最后的 ACK 丢了还能补发，二是让旧连接的残余段在网络中消亡。
- 计数口诀：发 L 字节则下一个 SN = SN+L，收 L 字节则 AN = SN+L；SYN/FIN 各按 1 字节计。

## 逐页讲解

### P16 TCP 的八个关键特性

- **页面类型**：概念要点页（8 条特性，无结构图）。
- **页面内容**：
  - **cumulative ACKs**：累计确认。
  - **pipelining**：流水线发送；TCP 的拥塞控制与流量控制共同设定窗口大小（set window size）。
  - **connection-oriented**：面向连接；数据交换前先握手（交换控制报文），初始化发送方、接收方状态。
  - **flow controlled**：受流量控制；发送方不会压垮（overwhelm）接收方。
  - **point-to-point**：点对点；一个发送方、一个接收方。
  - **reliable, in-order byte stream**：可靠、按序的字节流；没有"报文边界"（no message boundaries）。
  - **full duplex data**：全双工；同一连接内双向数据流。
  - **MSS**：maximum segment size，最大段大小。
- **讲解**：这 8 条可以归成四组，正好对应本卷后面的四块内容。"字节流 + 无边界"是语义层：TCP 把应用交下来的数据看成一串连续字节，所以编号只能按字节编（P19–P20），不能按报文编；这也意味着应用层的两次 `send` 可能被合成一段，一次 `send` 也可能被拆成几段。"累计确认"是可靠性层：ACK 带的是"下一个期望的字节"，一个 ACK 可以一次确认很多段（P20），丢一个 ACK 不一定需要重传。"流水线 + 窗口"是效率层：TCP 不像停等协议那样发一段等一段，而是在窗口允许的范围内连续发；窗口大小由流量控制和拥塞控制共同设定（P17 展开分工）。"面向连接 + 全双工 + 点对点"是连接层：面向连接要求在数据前握手（P21–P24），全双工意味着两个方向各自独立编号、各自关闭（P25 需要四条报文），点对点意味着 TCP 不支持组播/广播。MSS 在本页只出现一次，它是"一个段最多能装多少应用数据"，不含 TCP 首部和 IP 首部，常见取值由链路 MTU 决定。
- **考点·易错**：
  - 若问"TCP 是否保留应用报文边界"，答：不保留；接收端 `recv` 的次数与发送端 `send` 的次数没有一一对应关系。
  - 若问"TCP 的发送窗口由谁决定"，答：流量控制（接收方通告的 rwnd）与拥塞控制（发送方维护的 cwnd）共同决定，实际可用窗口取两者较小者（补充）。
  - 若问"MSS 是否包含首部"，答：只指数据部分；MSS + TCP 首部 + IP 首部才是链路层要承载的字节数。
  - 易错：把"全双工"理解成"两条连接"。全双工是**一条**连接内两个方向同时传数据，两个方向各有自己的 SN/AN 空间。
  - 课件拼写：本页 "reliable, in-order byte steam" 漏了字母 r，应为 **byte stream**。

### P17 TCP 的四项工作：流量、差错、拥塞、连接管理

- **页面类型**：职责要点页（4 条，无图）。
- **页面内容**：
  - **Flow control**：把发送速率保持在接收方容量之内（keep within the receiver's capacity）。
  - **Error control**：发现丢失的数据并恢复（detect missing data and recover it）。
  - **Congestion control**：调整注入网络的负载（adjust the load sent into the network）。
  - **Connection management**：建立、使用、关闭连接（establish, use, and close the connection）。
- **讲解**：这四条对应四种不同的失效模式，考试最爱问"流量控制和拥塞控制差在哪"。看约束对象：流量控制约束的是**接收方**（缓冲、处理速度），观测量是接收方在首部里通告的 rwnd（P18 的 receive window 字段）；拥塞控制约束的是**网络**（链路、路由器队列），观测量是 ACK 的到达情况与丢包，发送方据此维护 cwnd。两者最后都落到同一个动作——"能发多少"——所以 P16 说窗口大小由二者共同设定：可用窗口 = min(rwnd, cwnd)（补充）。差错控制的观测量也是 ACK，但目的不同：它关心"某个字节到底到没到"，手段是累计确认加超时重传（P20 的 cumulative ACK）。连接管理不调节速率，它解决"什么时候允许开始、什么时候结束"，对应 P21–P27 的握手与挥手。四者共用同一套首部字段（SN、AN、rwnd、标志位），这就是 P18 要先讲段结构的原因。
- **考点·易错**：
  - 若问"流量控制与拥塞控制的区别"，答：前者防止压垮**接收方**，依据 rwnd；后者防止压垮**网络**，依据 cwnd/丢包（补充）。
  - 若问"rwnd 变小是否说明网络拥塞"，答：不一定，只说明接收方缓冲吃紧；此时即使网络空闲，发送方也必须降速。
  - 若问"TCP 的差错控制靠什么发现丢包"，答：ACK 不到（超时）或收到重复 ACK（快速重传）；TCP 没有 NAK，不靠接收端主动报错。
  - 四条要能各用一句话复述，尤其"connection management = establish, use, close"三段式。

### P18 TCP 段结构：逐字段

- **页面类型**：协议首部字段图（32 bit 一行，5 行固定首部 + 选项 + 数据），四周带引线注释。
- **页面内容**：
  - 第 1 行：**source port #**（16 bit）| **dest port #**（16 bit）。
  - 第 2 行：**sequence number**（32 bit）。
  - 第 3 行：**acknowledgement number**（32 bit）。
  - 第 4 行：**head len**（首部长度，4 bit）| **not used**（4 bit）| 标志位 **C E U A P R S F**（8 个 1 bit）| **receive window**（16 bit）。
  - 第 5 行：**checksum**（16 bit）| **Urg data pointer**（紧急数据指针，16 bit）。
  - 第 6 行：**options**（可变长）。
  - 第 7 行：**application data**（可变长），即应用写入 TCP socket 的数据。
  - 引线注释（图上原文要点）：SN 是"把数据字节计入字节流的计数"（counting bytes of data into bytestream，**not segments**）；AN 是"期望收到的下一个字节的序号，A 位表示本段是一个 ACK"；receive window 用于流量控制，是"接收方愿意接收的字节数"；checksum 是 Internet checksum；head len 是 TCP 首部长度；C、E 用于拥塞通知（congestion notification）；TCP options 为可选字段；RST、SYN、FIN 用于连接管理。
  - 图下小字：**SYN=1** 同步序号，用于建立连接；**FIN=1** 我没有更多数据了，用于终止连接；**RST=1** 重置连接，连接建立过程中出错时使用。
- **讲解**：先数行：固定首部 5 行 × 32 bit = 160 bit = 20 B，这是一切计算的基准；有选项时首部变长，最长 15 × 4 B = 60 B。**head len 的单位是 4 B**，所以值 5 表示 20 B、值 15 表示 60 B，这是最常考的一个换算。SN 和 AN 各 32 bit，意味着序号空间是 2^32 字节，超过后回绕（补充）。receive window 只有 16 bit，不搭配窗口扩大选项时最大 65535 B，这解释了为什么高带宽时延积的链路需要 window scaling 选项（补充）。标志位按 C、E、U、A、P、R、S、F 从高到低排：C/E 管拥塞通知（ECN），U 管紧急指针有效，A 管确认号有效，P 是 push，R 是 reset，S 是 SYN，F 是 FIN；本卷后面的握手只看 A/S/F 三位，挥手只看 A/F 两位。紧急指针只有 URG=1 时才有意义，平时填 0。校验和覆盖首部与数据（补充：还包含伪首部），所以任何首部字段改动都要重算。
- **考点·易错**：
  - 若问"TCP 首部多长"，答：无选项 20 B；head len 最大 15，故首部最长 60 B；单位是 4 B，不是 1 B。
  - 若问"rwnd 字段表示什么"，答：从 AN 起接收方还能接收多少字节，不是接收缓冲的总大小（"从 AN 起算"要到 P19 才明说）。
  - 若问"哪些位与连接管理有关"，答：SYN（S）、FIN（F）、RST（R），再加 ACK（A）用于确认。
  - 易错：把标志位顺序记成 S/F 在前。课件顺序是 **C E U A P R S F**，S 在倒数第二位，F 在最后。
  - 易错：认为 `not used` 是纯浪费。标准里它是 3 bit Reserved + 1 bit NS，课件把两者合并画成 4 bit。

### P19 首部格式与 ISN：三个数的定义

- **页面类型**：定义页（SN / AN / W 三组文字定义，无图）。
- **页面内容**：
  - **Sequence Number (SN)**：每条 TCP 连接以一个 SN 开始，称为**初始序号 ISN**（Initial Sequence Number）；字节流中每个数据字节的位置从 **ISN+1** 开始标号；SN 表示**本段第一个字节**的位置。
  - **Acknowledgement Number (AN)**：期望从发送方收到的**下一个数据字节**的序号；隐含"AN−1 及以前的字节都已正确收到"。
  - **Window Size (W)**：从 AN 开始计数，接收方准备好接收的字节数。
- **讲解**：这三个量是滑动窗口的三个坐标，缺一不可：SN 是发送方的"我发到哪"，AN 是接收方的"我收到哪、还等哪"，W 是接收方的"我还能收多少"。ISN 是连接的零点，但**数据字节从 ISN+1 开始**，因为 SYN 本身占掉了一个序号（这正是 P22 第二次握手 AN=x+1 的来源；课件没有明写"SYN 占一个序号"，只能从这里反推）。AN 的定义要读两遍：它不是"最后收到的字节"，而是"下一个期望的字节"，所以 AN=100 的含义是 0–99 全部正确、正在等 100；这个"隐含确认之前全部"就是累计确认的数学表述。W 的参考点是 AN 而不是 ISN：窗口区间是 [AN, AN+W)，接收方承诺这个区间内的字节都能收下。三者合起来决定发送方"能发到哪"：最远只能发到 AN+W−1，而 W 就是 P18 首部里的 receive window（rwnd）。
- **考点·易错**：
  - 若问"第一个数据字节的编号"，答：ISN+1，不是 ISN。
  - 若问"AN=5000 说明什么"，答：4999 及以前全部正确收到，正在等 5000；不能说"5000 已收到"。
  - 若问"W 从哪里算起"，答：从 AN 起，共 W 字节，即区间 [AN, AN+W)。
  - 易错：把 AN 当成"最后正确收到的字节号"，两者差 1；把 W 当成接收缓冲总量，实际是"还能再收多少"。
  - 补充：ISN 不固定、不每次从 0 开始，而是随机选取，目的是降低旧连接残留在网络中的段被新连接误收的概率（与 P23 的旧请求问题同源）。

### P20 序号与确认号：窗口里的四种字节

- **页面类型**：概念图 + 示例（左侧两条定义，右侧"发送方序号空间"分区图 + 两个段首部示意）。
- **页面内容**：
  - 左栏：**SN** = 本段数据中第一个字节的字节流编号；**AN** = 期望从对方收到的下一个字节的序号，且是**累计确认**（cumulative ACK）。
  - 右上：一个 "outgoing segment from sender"，序号字段被高亮，引线指向下方的序号空间条。
  - 中部：**sender sequence number space** 横条被窗口大小 N 分成四段——**sent, ACKed**（已发已确认，绿）；**sent, not-yet ACKed ("in-flight")**（已发未确认，黄）；**usable but not yet sent**（窗口内可发但还没发，蓝）；**not usable**（窗口外不可发，灰）。窗口 N 的括号恰好覆盖"黄 + 蓝"两段。
  - 右下：一个 "outgoing segment from receiver"，确认号字段被高亮，A 位被标出。
- **讲解**：这张图把"窗口"具体化成一条字节带。窗口左沿是最早一个还没被确认的字节，也就是发送方最近收到的 AN；窗口右沿是左沿 + N。四种颜色要能背：绿色是历史（已确认，可以从缓冲释放），黄色是"在路上"（已发、等 ACK），蓝色是"额度还有但还没发"，灰色是"额度不够，不许发"。发送方每收到一个 AN，左沿右移，窗口整体滑动，蓝色就变成黄色，这就是"滑动窗口"。结合"SN 计字节不计段"：一个携带 L 字节的段，下一个段的 SN = 本段 SN + L，而不是 +1；一个段内的所有字节共享同一个 SN（首字节的编号）。示例：某段 SN=1000、携带 500 B 数据，则它覆盖字节 1000–1499，下一段 SN=1500，接收方正确收到后应回 AN=1500。若把这个 500 B 拆成 300 B + 200 B 两段发，则 SN 依次是 1000、1300，AN 仍然是 1500——段的切分不改变字节编号，这正是注释里 "not segments" 的含义。
- **考点·易错**：
  - 给 SN 和数据长度算下一段 SN：`SN_next = SN + L`。
  - 给收到的段算 AN：`AN = SN + L`（L 为该段数据字节数；SYN/FIN 各算 1，见 P22/P25）。
  - 若问图中四段分别是什么，答：已确认 / 已发未确认（in-flight）/ 窗口内未发 / 窗口外不可发；窗口 N 只覆盖中间两段。
  - 若问"收到 AN=3000 能确认什么"，答：2999 及以前全部正确，3000 尚未收到；累计确认不要求逐段 ACK。
  - 易错：以为一个段只能确认一个段。累计 ACK 下，一个 AN 可以一次确认多个段，这也是 P16 把 cumulative ACK 单列一条的原因。

### P21 连接建立要解决的四个问题

- **页面类型**：要点页（连接建立的四项目标，无图）。
- **页面内容**：
  - **Connection establishment** 要：
    - 确保两端都准备好通信（ensure both ends are ready to communicate）；
    - 建立初始序号 ISN；
    - 交换参数，例如窗口大小（exchange parameter, e.g. window size in bytes）；
    - 分配资源，例如缓冲空间（allocate resources, e.g. buffer space），以支撑连接。
  - 连接建立以一个**同步（SYN）请求**开始。
- **讲解**：这四条回答了"握手到底在握什么"。第一条是状态对齐：双方都要从 CLOSED/LISTEN 进入可以收发数据的状态，任何一方没准备好都不该开始。第二条是序号对齐：TCP 按字节编号，必须先把"零点"ISN 告诉对方，否则对方无法判断一个段是新数据还是重复数据。第三条是参数对齐：rwnd、MSS、窗口扩大因子、是否使用选择性确认等选项都在握手段里交换，这也是为什么 SYN 段常常比纯 ACK 段长（带 options）。第四条是资源对齐：接收方要为这条连接预留接收缓冲，否则数据一到就可能因为没地方放而被迫丢弃，流量控制也就无从谈起。注意 SYN 这个词：它是 **Synchronize**（同步序号）的缩写，不是 "start" 或 "connect"；它同步的正是第二条里的 ISN。
- **考点·易错**：
  - 若问"连接建立要协商哪些内容"，四条都要写：状态、ISN、参数（窗口大小）、资源（缓冲）。
  - 若问"SYN 的全称/含义"，答：Synchronize sequence numbers，同步序号；不是"建立连接"的字面缩写。
  - 若问"为什么握手段常带选项"，答：窗口扩大、MSS、SACK 等参数只在连接建立时协商一次。
  - 易错：只答"确认双方在线"。握手不只是探活，还要定序号、定参数、定资源。

### P22 三次握手：每条报文的 SN/AN

- **题目**：客户端从 CLOSED、服务端从 LISTEN 开始（服务端已 `socket/bind/listen`，阻塞在 `accept()`；客户端调用 `connect()`）。写出三次握手三条报文的标志位、SN、AN，以及两端的状态迁移。
- **思路**：两个方向各自独立选一个 ISN，所以需要两次"报序号"；每次报序号都要被对方正面确认，所以还需要两次"确认"。第二次的确认与第二次的报序号同方向，可以合成一条 **SYN+ACK**。SYN 占 1 个序号，因此对 SYN(x) 的确认是 **x+1**；第三个段是纯 ACK，不占序号，它的 SN 就是客户端自己的下一个序号 **x+1**。
- **步骤**：
  1. **客户端 CLOSED → SYN_SENT**：选 ISN = x，发送 `SYN`，`SYNbit=1, SN=x`（此时 A 位为 0，没有 AN）。SYN 消耗序号 x，客户端下一个可发序号变为 x+1。
  2. **服务端 LISTEN → SYN_RCVD**：收到 SYN(x)，选 ISN = y，回 `SYN+ACK`，`SYNbit=1, SN=y, ACKbit=1, AN=x+1`。含义是"我已收到 x，下一个要 x+1；我的起点是 y"。服务端的 SYN 也消耗 y，下一个可发序号变为 y+1。
  3. **客户端 SYN_SENT → ESTABLISHED**：收到确认了 x 的那个 SYNACK（图中记作 `received SYNACK(x)`），发 `ACK`，`ACKbit=1, SN=x+1, AN=y+1`；该段可以携带客户端到服务端的数据（piggyback）。服务端收到后 **SYN_RCVD → ESTABLISHED**。
- **答案**：

  | # | 方向 | 标志位 | SN | AN | 收到后状态（client / server） |
  |---|---|---|---|---|---|
  | 1 | client → server | SYN=1 | x | — | SYN_SENT / LISTEN |
  | 2 | server → client | SYN=1, ACK=1 | y | x+1 | SYN_SENT / SYN_RCVD |
  | 3 | client → server | ACK=1 | x+1 | y+1 | ESTABLISHED / ESTABLISHED |

  三次之后：两端都 ESTABLISHED；客户端下一个 SN = x+1，服务端下一个 SN = y+1；此后任意一段的 AN 都按"对方 SN + 数据长度"推进。
- **易错点**：
  - 第二条的 AN 是 **x+1** 不是 x：SYN 占一个序号。
  - 第三条的 SN 是 **x+1** 不是 x：课件图上只标了 AN=y+1，没标 SN，考试要自己补。
  - 图中 `SYNACK(x)`、`ACK(y)` 括号里的数是**被确认的序号**，不是本段的 SN；第二条的 SN 是 y，第三条的 SN 是 x+1。读图时不要被字母 x/y 骗。
  - 第三个段可以带数据，所以"客户端必须等三次握手全部完成才能发数据"不严格；准确说法是客户端在发出第三个 ACK 时就可以捎带数据，服务端要收到这个 ACK 才进 ESTABLISHED。
  - 服务端在 SYN_RCVD 阶段还不能发数据（`accept()` 尚未返回），这也是 SYN 洪泛攻击能占满半连接队列的原因（补充）。

### P23 为什么不能只握手两次

- **题目**：假设只做两次握手（客户端发 `req_conn(x)`，服务端回 `acc_conn(x)` 后双方即进入 ESTAB）。用课件图说明：一个**延迟的旧连接请求**会造成什么后果。
- **思路**：两次握手的要害不是"少一条报文"，而是**服务端仅凭一个 SYN 就提交了状态**：它一收到 req_conn(x) 就进 ESTAB 并分配资源，此时它无法区分这个 SYN 是"当前的新请求"还是"上一次连接遗留在网络里的旧请求"。三次握手把服务端进 ESTAB 的时机推迟到收到第三个 ACK，等于要求客户端对"服务端的 ISN"再确认一次；旧请求的发起方早已不存在，第三个 ACK 永远不会来。
- **步骤**（按图复述）：
  1. 客户端选 x，发出 `req_conn(x)`。
  2. 服务端收到，立即进 **ESTAB**，回 `acc_conn(x)`。
  3. 这个 `acc_conn(x)` 在途中被延迟（图中两条箭头交叉，表示它没有及时到达）。
  4. 客户端超时，**重传** `req_conn(x)`。
  5. 服务端再次收到同一个 x，再次进 ESTAB（图中第二个 ESTAB 点）。
  6. 客户端终于收到迟到的 `acc_conn(x)`，进 ESTAB；随后连接 x 正常使用并结束：客户端终止（client terminates），服务端忘掉 x（server forgets x）。
  7. 此时，网络中最初那个**更早的、迟到的 req_conn(x)** 才到达服务端。服务端无法分辨它是旧请求，再次进 ESTAB 并回 acc_conn，但客户端已经不存在了。
- **答案**：结果是**半开连接**（half open connection）：服务端认为连接 x 已建立并占着缓冲，客户端侧却没有这条连接（no client），直到服务端自己超时才发现。两次握手下这种状态无法避免；三次握手下，服务端收到旧 SYN 只会停在 SYN_RCVD，等不到第三个 ACK 就超时回收，不会进入 ESTAB。
- **易错点**：
  - 问"两次握手的问题"，必须答"旧/重复的 SYN 会让服务端建立半开连接、白白占用资源"，只答"不可靠"拿不到分。
  - 半开连接的定义：一方处于 ESTABLISHED，另一方不存在或已 CLOSED。
  - 三次握手并不能消灭"旧数据段"：它防的是旧**连接请求**建立连接；旧数据段仍可能被收到，靠 ISN 随机化加段寿命假设来降低概率（补充）。
  - 图中客户端进 ESTAB 是在收到 acc_conn 之后，不是发出 req_conn 之后；服务端则是在收到 req_conn 后立刻 ESTAB——这个"不对称"正是问题根源。
  - 图中重传的 req_conn(x) 没有画对应的 acc_conn 箭头，不要误读成"重传不需要响应"；服务端每收到一个 SYN 都会回 SYN+ACK。

### P24 为什么恰好是三条消息

- **页面类型**：论证页（一句结论 + 左"四条消息"、右"三条消息"两组时序图）。
- **页面内容**：
  - 结论框：**Synchronization can be made reliable if each connection request is positively acknowledged.**（只要每个连接请求都被正面确认，同步就是可靠的。）
  - 左图（完整版，4 条）：A `OPEN` → 发 `SYN x`；B 回 `ACK x+1`；B 再发 `SYN y`；A 回 `ACK y+1`，B `OPEN`。
  - 右图（归约版，3 条）：A `OPEN` → 发 `SYN x`；B 回 `SYN y, ACK x+1`（一条报文同时带 SYN 与 ACK）；A 回 `ACK y+1`，两端 `OPEN`。图中标注 "reduced to 3-way"。
- **讲解**：先看左图为什么是 4 条：A 要告诉 B 自己的 ISN，需要 1 条；B 要确认这个 ISN，需要 1 条；B 也要告诉 A 自己的 ISN，需要 1 条；A 再确认，需要 1 条——两个方向各"报一次 + 确认一次"，共 4 条。再看右图怎么减到 3 条：第二条 `ACK x+1` 和第三条 `SYN y` 都是 B→A，而且 TCP 首部里 SYN 位和 ACK 位各占 1 bit、可以同时置 1，SN 字段填 y、AN 字段填 x+1，两者互不冲突，于是合并成一条 `SYN+ACK`。为什么不能再减到 2 条：2 条报文最多完成"一个方向报序号 + 另一个方向确认"，必然有一个方向的 ISN 没被确认，或者有一个方向根本没报序号；而结论框要求"每个连接请求都被正面确认"，两个方向各需要一次确认，共 3 条，已经是最小值。
- **考点·易错**：
  - 问"为什么不是 4 条"，答：ACK 与 SYN 可以搭车（piggyback），同方向、同报文、不同字段，合并成 SYN+ACK。
  - 问"为什么不能 2 条"，答：两条无法同时满足"双向各报一次 ISN"和"双向各被确认一次"；少一条就有一方的 ISN 没被确认。
  - 问"SYN+ACK 段的 SN 和 AN 各是什么"，答：SN=y（服务端 ISN），AN=x+1（确认客户端 SYN）。
  - 易错：把图中的 `OPEN` 当成 TCP 状态名。它是应用层"已打开/可通信"的标记；TCP 的状态叫 ESTABLISHED（P27）。
  - 补充：合并的合法性来自标志位可以同时置位，这也是 P18 要把 A、S 分成两个独立 bit 的原因。

### P25 四次挥手：半关闭与 TIME_WAIT

- **题目**：客户端主动关闭（调用 `clientSocket.close()`），当前双方都在 ESTAB。写出四条报文的标志位、SN、AN，以及两端状态链；说明为什么需要四条、TIME_WAIT 的作用。
- **思路**：TCP 是全双工，两个方向的数据流要**各自**关闭：每个方向一次 FIN + 一次 ACK，共 4 条。FIN 和 SYN 一样各占 1 个序号，所以确认号是 FIN 的 SN+1。收到 FIN 只表示"对方不再发数据"，本方向仍可继续发，这就是**半关闭**（half-close）；主动关闭方最后要经过 TIME_WAIT 等 2×MSL。
- **步骤**：
  1. **客户端 ESTAB → FIN_WAIT_1**：发 `FIN`，`FINbit=1, SN=x`。此后客户端**不能再发数据，但仍可接收**（can no longer send but can receive data）。FIN 占 1 个序号，客户端下一个 SN 变为 x+1。
  2. **服务端 ESTAB → CLOSE_WAIT**：回 `ACK`，`ACKbit=1, AN=x+1`（纯 ACK，不占序号，服务端 SN 仍为 y）。服务端此时**仍可发数据**（can still send data），客户端在 FIN_WAIT_2 里继续接收。
  3. **客户端 FIN_WAIT_1 → FIN_WAIT_2**：收到 ACK(x+1) 后进入，等待服务端 close（wait for server close）。
  4. **服务端 CLOSE_WAIT → LAST_ACK**：服务端应用调用 close，发 `FIN`，`FINbit=1, SN=y`。此后服务端也不能再发数据（can no longer send data），下一个 SN 变为 y+1。
  5. **客户端 FIN_WAIT_2 → TIME_WAIT**：收到 FIN(y)，回 `ACK`，`ACKbit=1, AN=y+1`（纯 ACK，客户端 SN 仍为 x+1），然后进入 TIME_WAIT，定时等待 **2×最大段生存期**（2 * max segment lifetime）。
  6. **服务端 LAST_ACK → CLOSED**：收到 ACK(y+1) 后关闭。**客户端 TIME_WAIT 超时 → CLOSED**。
- **答案**：

  | # | 方向 | 标志位 | SN | AN |
  |---|---|---|---|---|
  | 1 | client → server | FIN=1 | x | — |
  | 2 | server → client | ACK=1 | y | x+1 |
  | 3 | server → client | FIN=1 | y | — |
  | 4 | client → server | ACK=1 | x+1 | y+1 |

  状态链：client `ESTAB → FIN_WAIT_1 → FIN_WAIT_2 → TIME_WAIT →（2MSL）CLOSED`；server `ESTAB → CLOSE_WAIT → LAST_ACK → CLOSED`。注意第 2、3 条服务端的 SN 都是 y：因为纯 ACK 不占序号，ACK 之后发 FIN 时序号没有前进。
- **易错点**：
  - FIN 占 1 个序号：AN 必须是 x+1 / y+1，写成 x / y 是典型错误。
  - 半关闭：FIN_WAIT_2 的客户端仍能收数据，CLOSE_WAIT 的服务端仍能发数据；"收到 FIN 就完全断开"是错的。
  - TIME_WAIT 的两个作用：① 最后一个 ACK 若丢失，对方会重传 FIN，处于 TIME_WAIT 的本端还能再回一次 ACK；② 让本条连接残留的旧段在网络中消亡（2MSL 后同一四元组的新连接才不会收到旧段）。
  - TIME_WAIT 只出现在**主动关闭方**；被动关闭方 LAST_ACK → CLOSED 直接结束。谁先 close 谁进 TIME_WAIT。
  - 若双方同时 close，会出现 `FIN_WAIT_1 → CLOSING → TIME_WAIT`（课件图未画，补充）；CLOSING 也是标准 11 个状态之一（P27）。
  - 本页的 x、y 是"关闭时的当前序号"，不是 P22 握手时的 ISN；课件复用同一组符号，读图时按"当前序号"理解。

### P26 一条数据轨迹：SN/AN 怎么变

- **题目**：主机 A 的用户键入字符 'C'，B 收到后回显 'C'，A 再确认。图中三段报文为：A→B `SN=42, AN=79, data='C'`；B→A `SN=79, AN=43, data='C'`；A→B `SN=43, AN=80`。说明每个数字的来源，并求两端下一个 SN。
- **思路**：TCP 按字节编号，一个 'C' 占 1 个序号。SN = 本段第一个数据字节的编号；AN = 期望对方发来的下一个字节 = 对方 SN + 对方数据长度；纯 ACK 不占序号，所以它的 SN 不变。
- **步骤**：
  1. **A→B**：`SN=42, AN=79, data='C'`。A 的这个 'C' 占字节 42；AN=79 表示 A 已收完 B 的 0–78，正在等 79（等价于：B 的 ISN=78，SYN 占了 78，此前的 B 数据都已收到）。
  2. **B→A**：`SN=79, AN=43, data='C'`。B 的 'C' 占字节 79；AN=43 = 42+1，确认 A 的 'C'。这一段同时完成"确认"和"回显"（piggyback），所以只有一个箭头却干了两件事。
  3. **A→B**：`SN=43, AN=80`。纯 ACK：AN=80 = 79+1，确认 B 的 'C'；没有数据，SN 仍是 43（A 下一个要发的字节），不前进。
- **答案**：A 的下一个 SN = 43，B 的下一个 SN = 80。反推 ISN：A 的第一个数据字节是 42，所以 A 的 ISN = 41；B 的第一个数据字节是 79，所以 B 的 ISN = 78（握手时两个 SYN 分别占了 41 和 78）。
- **易错点**：
  - 把 SN=42 当成 ISN：错，42 是 ISN+1，ISN=41。
  - 认为第三个段会把 SN 推到 44：错，纯 ACK 不消耗序号，SN 保持 43。
  - 把 AN 当"段计数"：一个 'C' 只让 AN 加 1；若回显的是 10 个字符，AN 要加 10。
  - 两个方向的编号互不干扰：A 的 42/43 与 B 的 79/80 是两套独立序号空间，全双工各编各的。
  - 课件这个 trace 与 Kurose 教材例题差 1（教材 A 首发 'C' 是 SN=43、AN=79，本课件是 SN=42、AN=79）；课件内部自洽（43 = 42+1），考试以课件数字为准，别把两套记混。

### P27 TCP 状态机：把握手和挥手串起来

- **页面类型**：状态迁移图（左 CLIENT、右 SERVER 两列，箭头标报文名）。
- **页面内容**：
  - CLIENT 列（自上而下）：**CLOSED** →（发 SYN）**SYN_SENT** →（收 SYN+ACK）**ESTABLISHED** →（发 FIN）**FIN_WAIT_1** →（收 ACK）**FIN_WAIT_2** →（收 FIN）**TIME_WAIT** →（2MSL 超时）回到 **CLOSED**。
  - SERVER 列（自上而下）：**CLOSED** →（应用 listen）**LISTEN** →（收 SYN）**SYN_RCVD** →（收 ACK）**ESTABLISHED** →（收 FIN）**CLOSE_WAIT** →（应用 close，发 FIN）**LAST_ACK** →（收 ACK）**CLOSED**。
  - 两列之间的箭头：`SYN`、`SYN+ACK`、`ACK`、`FIN`、`ACK`、`FIN`、`ACK`；中间用省略号表示数据传送阶段。
- **讲解**：这张图是 P22 与 P25 的合并版，考试常给一条报文问"现在处于什么状态"。记三条主线即可。第一条是建立：客户端 CLOSED → SYN_SENT → ESTABLISHED，服务端 CLOSED → LISTEN → SYN_RCVD → ESTABLISHED；服务端多一个 LISTEN，因为它要先被动打开。第二条是数据：双方都在 ESTABLISHED，图里用省略号带过。第三条是关闭：主动方 ESTABLISHED → FIN_WAIT_1 → FIN_WAIT_2 → TIME_WAIT → CLOSED，被动方 ESTABLISHED → CLOSE_WAIT → LAST_ACK → CLOSED；两边的"等待"位置不同——主动方等的是对方的 FIN（FIN_WAIT_2），被动方等的是自己应用的 close（CLOSE_WAIT）。把状态名翻译成一句话：SYN_SENT = 我的 SYN 发出去了；SYN_RCVD = 我回了 SYN+ACK；FIN_WAIT_1 = 我发了 FIN 还没被确认；FIN_WAIT_2 = 我的 FIN 被确认了，等对方关；CLOSE_WAIT = 对方关了，等我应用关；LAST_ACK = 我也关了，等最后一个 ACK；TIME_WAIT = 我确认完了，再等 2MSL。图中只画了正常路径：没有画 RST 直接回 CLOSED，也没有画同时关闭产生的 CLOSING，标准 TCP 共 11 个状态，本图 10 个。
- **考点·易错**：
  - 给事件判状态：收到 SYN → SYN_RCVD；收到 SYN+ACK → ESTABLISHED；主动关闭方收到 ACK → FIN_WAIT_2；主动关闭方收到 FIN → TIME_WAIT；被动关闭方收到 FIN → CLOSE_WAIT。
  - 若问"服务器长期停在 CLOSE_WAIT 说明什么"，答：对端已发 FIN，本端应用没有调用 close，属于应用层 bug（连接泄漏）。
  - 若问"TIME_WAIT 在哪一端"，答：主动关闭方；服务端被动关闭时不会出现 TIME_WAIT。
  - 易错：把 LAST_ACK 当成主动关闭方状态。LAST_ACK 在被动关闭方，等的是自己对 FIN 的 ACK。
  - 补充：图中 CLIENT 的 ESTABLISHED 框下方有一个孤立的 "!"，是动画/排版残留，不是状态或事件。

## 本讲小结

| 要点 | 必须能背/能算 |
|---|---|
| TCP 特性 | 点对点、可靠按序字节流（无报文边界）、流水线、全双工、面向连接 |
| 四项工作 | 流量控制（rwnd，防压垮接收方）、差错控制（发现并恢复丢失）、拥塞控制（cwnd，防压垮网络）、连接管理（建立/使用/关闭） |
| 首部 | 固定 20 B；head len 单位 4 B，最小 5、最大 15（60 B）；SN/AN 各 32 bit；rwnd 16 bit；标志位 C E U A P R S F |
| SN | 本段第一个数据字节的编号；按字节计数，不按段 |
| AN | 期望收到的下一个字节；AN=N 表示 N−1 及以前全收到；累计确认 |
| 序号消耗 | SYN 占 1、FIN 占 1、纯 ACK 不占、数据占 L |
| 下一段 SN | `SN_next = SN + L`（L 为数据字节数；FIN/SYN 的 L=1） |
| 三次握手 | SYN(x) → SYN+ACK(SN=y, AN=x+1) → ACK(SN=x+1, AN=y+1)，两端 ESTAB |
| 为什么不是两次 | 旧/延迟 SYN 会让服务端直接 ESTAB，形成半开连接、占用资源 |
| 为什么三条 | 双向各报 ISN + 双向各被确认；ACK 与 SYN 同车合并后最少 3 条 |
| 四次挥手 | FIN(x) / ACK(x+1) / FIN(y) / ACK(y+1)；主动方 TIME_WAIT，被动方 CLOSE_WAIT→LAST_ACK |
| TIME_WAIT | 等 2×MSL：补发丢失的最后一个 ACK + 让旧连接的残余段消亡 |
| 数据轨迹 | 收到 L 字节 → `AN = SN + L`；发出 L 字节 → 下一个 `SN = SN + L` |

**考前速记**：
- 字节流没有边界，所以序号按字节走：一段 L 字节，SN 加 L，AN 也加 L。
- SYN 和 FIN 各吃掉一个序号，纯 ACK 一个都不吃；三次握手的 AN=x+1、y+1 全从这来。
- 三次握手记方向：客户端 SYN(x) → 服务端 SYN+ACK(y, x+1) → 客户端 ACK(x+1, y+1)。
- 两次握手会留下半开连接；三条是"双向 ISN 都被确认"的下限，因为 ACK 与 SYN 能同车。
- 四次挥手记顺序：FIN → ACK → FIN → ACK；先关的一边进 TIME_WAIT，后关的一边 CLOSE_WAIT → LAST_ACK。
- TIME_WAIT 等 2MSL：既补最后一个 ACK，又让旧段死绝。

> 课件问题 1（P16）："reliable, in-order byte steam" 拼写错误，应为 byte stream。
>
> 课件问题 2（P18）：8 个标志位只解释了 C、E、A、R、S、F；P（PSH）全页无说明，U（URG）只出现在 "Urg data pointer" 字段名里，未说明"URG=1 时紧急指针才有效"。
>
> 课件问题 3（P18）：首部图中 "not used" 画成 4 bit，标准是 3 bit Reserved + 1 bit NS，课件把两者合并且未提 NS。
>
> 课件问题 4（P19 及全讲）：课件没有一处明写"SYN 与 FIN 各消耗 1 个序号、纯 ACK 不消耗"，只能从 P22 的 AN=x+1、P25 的 AN=y+1 反推；这是本讲最核心的规则，需单独记。
>
> 课件问题 5（P22）：第三个 ACK 只标 `ACKbit=1, AN=y+1`，漏标 SN=x+1；P25 的两个纯 ACK 也省略了 SN（应为 y 和 x+1），而这两个 SN 恰是易错点。
>
> 课件问题 6（P22）：`received SYNACK(x)` 与 `received ACK(y)` 的括号表示"被确认的序号"，与同页 `SN=x`、`SN=y` 的记法冲突，容易读成"SYNACK 的 SN 是 x"（实际是 y）。
>
> 课件问题 7（P23）：重传的 `req_conn(x)` 没有画对应的 `acc_conn` 箭头，图面上像是"重传无人应答"。
>
> 课件问题 8（P25）：FIN 的 SN 仍记作 x、y，与 P22 的 ISN 用同一组符号，但此处是"当前序号"（已含握手与数据消耗），符号复用易误导。
>
> 课件问题 9（P26）：trace 与常见教材例题差 1（教材 A 首发 'C' 为 SN=43、AN=79，课件为 SN=42、AN=79）；课件内部自洽，但照背教材数字会与课件对不上。
>
> 课件问题 10（P27）：状态图缺 CLOSING（同时关闭）与 RST 直接回 CLOSED 的路径，只画了 10 个状态；CLIENT 的 ESTABLISHED 框下有一个孤立的 "!" 排版残留。

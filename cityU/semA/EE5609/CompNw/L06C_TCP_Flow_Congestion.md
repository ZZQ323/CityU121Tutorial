# L06C TCP 流量控制、差错控制与拥塞控制（EE5609 L6，PDF p28–p45）

> 覆盖 `EE5609_L6.pdf` 第 28–45 页，共 18 页。页码一律用 PDF 页码；本卷页脚与 PDF 页码一致（P28–P45 页脚同号，无需括注）。
> 本卷是 L6 的后半段：流量控制（rwnd）→ 差错控制与超时重传（RTT/SRTT/RTO）→ 拥塞控制（cwnd/慢启动）→ 一道覆盖建链、传数据、拆链全过程的综合练习。

## 本讲速览

- 流量控制解决"接收方来不及取走数据"：接收端在 TCP 首部的 rwnd 字段通告空闲缓冲区，发送端把在途（in-flight）字节数压在 rwnd 以内。
- 差错控制是"IP 不可靠、TCP 要可靠"的补丁：乱序/重复靠 SN 发现，比特错靠校验和发现，丢失只能靠超时重传。
- 超时值不能拍脑袋：太短会多余重传，太长会恢复慢；用 RTT 采样平滑出 SRTT，再由 SRTT 导出 RTO。
- 拥塞控制解决"网络吃不下"：发送端用 cwnd 限制在途数据，慢启动从 1 MSS 起步、每 RTT 翻倍。
- 发送窗口 = $\min(\text{cwnd},\text{rwnd})$：rwnd 保护接收端，cwnd 保护网络，谁小听谁的。
- 综合练习的记账规则：SYN/FIN 各占 1 个序号，纯 ACK 不占；3000 B 在 MSS=536 下切成 6 段；慢启动让这 6 段按 1+2+3 三批发完。
- 练习按课件图示共 **18 段**；若按 P44 的提示把 ACK 与 FIN 合并，则为 17 段。

## 逐页讲解

### P28 流量控制的动机：接收缓冲区会被撑爆

- **页面类型**：问题引入页（协议栈示意图 + 一个 Q）。
- **页面内容**：右侧竖排画"receiver protocol stack"，自上而下是 application process → TCP socket receiver buffers → TCP code → IP code。两条红色粗箭头：一条从底部 "from sender" 的 IP code 上来，标注"Network layer delivering IP datagram payload into TCP socket buffers"；另一条从缓冲区向上进入 application process，标注"Application removing data from TCP socket buffers"。左侧红字 Q：What happens if network layer delivers data faster than application layer removes data from socket buffers?
- **讲解**：缓冲区是一个有限长的队列，入口速率由网络层（追根溯源是发送端）决定，出口速率由应用进程的处理速度决定，两个速率彼此独立。只要入口持续大于出口，占用就单调上升；一旦占满，后到的数据只能被丢弃。被丢的往往是已经通过校验的数据，发送端只能靠超时重传补，等于白烧带宽。所以必须有一个反馈机制，让接收端在缓冲区将满时叫发送端减速——这就是下一页引出的流量控制。看图时注意两支箭头的起点不同：一支从 IP code 上来，一支从缓冲区顶部走向应用进程，二者不是同一股数据流。
- **考点·易错**：问"为什么需要流量控制"，答"两端处理速度不匹配，防止接收端缓冲区溢出"，不要答成"防止网络拥塞"（那是拥塞控制）。图上数据进入的是 TCP socket 缓冲区，不是 IP 缓冲区，位置别指错。

### P29 用一个首部字段来通告：receive window

- **页面类型**：示意图（在 P28 图上加 TCP 首部草图）。
- **页面内容**：图与 P28 相同；左下多出一个 TCP 首部示意框，中间一段被高亮标为 "receive window"，引线写 "flow control: # bytes receiver willing to accept"。其余字段只画了格子，没有名字。
- **讲解**：这一页把上一页的问题落到一个具体字段上：接收窗口（receive window，rwnd）。它在 TCP 首部里占固定位置，由接收端的 TCP 代码填写，随每一个发往发送端的段（包括纯 ACK）一起送出。发送端读到它，就知道"对方还能再收多少字节"。注意页面上只画了 receive window 一格，没画源/目的端口、序号、确认号、校验和，这是示意而不是完整首部；考试若问 rwnd 在哪一层，答 TCP 首部，不要答 IP 首部。还要注意方向：接收端写、发送端读，是一条反向的授权信息。
- **考点·易错**：rwnd 由接收端填写、随段发往发送端，方向是"接收端 → 发送端"；不要把 rwnd 说成"发送端自己算出来的窗口"。

### P30 流量控制的定义：接收端控制发送端

- **页面类型**：定义页（红框结论）。
- **页面内容**：左侧红框 "flow control"：receiver controls sender, so sender won't overflow receiver's buffer by transmitting too much, too fast。右侧仍是 P28 的协议栈图。
- **讲解**：定义的核心是"receiver controls sender"——控制回路的方向是反的：不是发送端自律，而是接收端显式授权；发送端每发一段都要把在途未确认字节数压在对方通告的窗口内。"too much" 是总量问题（缓冲区容量），"too fast" 是速率问题（应用来不及取走），两者都由 rwnd 一个量覆盖：rwnd 是空闲空间，随数据到达而减小、随应用读取而增大。

  （补充）零窗口：当 rwnd 降到 0，发送端必须停止发送新数据，并周期性地发 1 字节探测段（persist timer），直到收到非零窗口通告；否则双方会永久僵死。课件未讲零窗口，但考试常把它和"窗口通告"一起问。
- **考点·易错**：背定义时两个关键词不能丢——"overflow receiver's buffer"（保护对象是接收端缓冲区）与"too much, too fast"（总量与速率两个维度）。零窗口时发送端不是"关连接"，而是"停发 + 定期探测"。

### P31 rwnd 的算法与接收端缓冲

- **页面类型**：要点 + 缓冲示意图。
- **页面内容**：左图 "TCP receiver-side buffering"：一根竖条表示 RcvBuffer，下部蓝色是已缓存数据（buffered data），上部空白是 free buffer space，rwnd 标在空闲段；右侧箭头 "TCP segment payloads" 流入、"to application process" 流出。右侧四条要点：TCP 接收端在首部 rwnd 字段"advertises"空闲缓冲空间；RcvBuffer 由 socket 选项设置（typical default is 4096 bytes）；很多操作系统会自动调整 RcvBuffer；发送端把未确认（in-flight）数据量限制在收到的 rwnd 内，从而保证接收缓冲区不溢出。
- **讲解**：接收缓冲里同时存在两类字节：已收到但应用还没读走的（buffered data），以及已被应用读走的（空间已腾空）。所以空闲空间 = 总容量 − 尚未被读走的字节数，即
  $\text{rwnd}=\text{RcvBuffer}-(\text{LastByteRcvd}-\text{LastByteRead})$。
  减号右边不是"最后收到的字节"本身，而是"收到位置与已读位置之差"。例（补充）：RcvBuffer = 4096 B，累计收到 3000 B，应用已读 1000 B，则缓冲占用 2000 B，rwnd = 4096 − 2000 = 2096 B。

  本页还没出现 cwnd（P37 才讲），但结论要先记住：$\text{send window}=\min(\text{cwnd},\text{rwnd})$。rwnd 保护接收端，cwnd 保护网络，发送端取两者中较小的那个作为真正可用的在途额度。
- **考点·易错**：算 rwnd 时最容易把"RcvBuffer"当成 rwnd（错），rwnd 是**空闲**部分；也容易用"最后收到的字节"直接减，忘了减掉应用已读的偏移。默认值按课件记 4096 B。

### P32 差错控制：IP 不可靠，TCP 补可靠

- **页面类型**：分类要点页。
- **页面内容**：标题 "TCP error control"，Why：So that TCP can guarantee reliable service to application layer even when IP is unreliable。四类错误及处理：① 乱序（out of order）——用首部 SN 检测，重排后 ACK；② 重复（duplicated）——用 SN 检测，丢弃并 ACK；③ 损坏（corrupted）——用首部校验和检测，丢弃并等超时重传；④ 丢失（loss）——等超时重传。
- **讲解**：IP 是 best-effort：不保证不丢、不保证不错、不保证不乱序、也不保证不重复。TCP 要在这种下层之上给应用"可靠、有序"的字节流，只能自己补齐这四类错误。注意四类的处理动作不同：乱序有 SN，可以重排后再 ACK；重复有 SN，丢弃但还要 ACK（对方可能只是没收到 ACK）；损坏有校验和，丢弃后**不请求重传**，而是等发送端超时；丢失没有任何检测手段，只能等超时。这张表本质是"检测手段 → 处理动作"的配对，背的时候分两列记：靠什么发现、发现后干什么。
- **考点·易错**：问"收到损坏段怎么办"，按课件答"丢弃，等发送端超时重传"，不要答"立即发 NAK 请求重传"（TCP 没有 NAK）。问"重复段"答"按 SN 识别，丢弃但仍回 ACK"，漏掉"仍回 ACK"是常见失分点。

### P33 超时重传：ACK 丢失的场景

- **页面类型**：时序图（必须看图）。
- **页面内容**：Host A 在左、Host B 在右，时间向下。A → B：`Seq=92, 8 bytes of data`；B → A：`ACK=100`，该 ACK 上打红叉表示丢失；A 侧竖线旁标 `timeout`；超时后 A → B 再发 `Seq=92, 8 bytes of data`；B → A 再回 `ACK=100`。
- **讲解**：A 发出 92 起的 8 字节，覆盖 92–99，所以 B 期望的下一个字节是 100，回 ACK=100。ACK 在半路丢了，A 的计时器到期仍没等到确认，只能重传同一段。B 收到后发现 92–99 已在缓冲区里（按 SN 判重），于是丢弃这份重复数据，但仍回 ACK=100——因为 B 无法区分"数据丢了"还是"ACK 丢了"，重发 ACK 是最省事且正确的做法。这里体现两条规则：ACK 是累积确认（ACK=n 表示 n 之前全部收到、下一个要 n）；序号用于去重，使"重传"不会变成"重复交付"。代价是 A 做了一次不必要的重传（spurious retransmission），所以 RTO 不能设得太短。
- **考点·易错**：8 字节从 92 起 → 覆盖 92–99 → ACK=100（不是 92，也不是 99）。被问"为什么重传后接收端还回同一个 ACK"，要答"接收端不知道 ACK 丢失，只能重复确认"。另外这属于"ACK 丢失导致的伪重传"，不是数据丢失。

### P34 等多久才重传：RTT、SRTT、RTO

- **页面类型**：概念链页（三个定义框 + 结论句）。
- **页面内容**：标题问 "How long should TCP wait for the ACK before it retransmits that segment?"。两句代价：Too short: unnecessary retransmissions；Too long: slow recovery from segment loss。三个定义框：RTT (measured)——Time from sending data to receiving its ACK；SRTT (smoothed)——A smoothed estimate from multiple RTT samples；RTO (waiting limit)——How long TCP waits before a timeout retransmission。中间红绿结论：Measure RTT and compute smoothed RTT (SRTT). The Retransmission TimeOut (RTO) is then derived from SRTT.
- **讲解**：超时必须自适应，固定值在 RTT 变化时必然出错：设短了会把"只是慢"误判成"丢了"，产生大量多余重传；设长了则真丢包后要等很久才补，恢复慢。三步链条是"采样 → 平滑 → 加余量"。为什么要平滑：单个 sample 受路由器排队抖动影响很大（P35 会看到 190–330 ms 的抖动），直接用 sample 会让 RTO 乱跳。为什么要加余量：SRTT 是平均值，实际 RTT 会偏离，余量用来覆盖这个偏差。

  （补充）课件只给"由 SRTT 导出 RTO"的链条，标准写法用指数加权（$\alpha$、$\beta$ 为权重，通常 $\alpha=0.125$、$\beta=0.25$）：
  $\text{EstimatedRTT}=(1-\alpha)\cdot\text{EstimatedRTT}+\alpha\cdot\text{SampleRTT}$；
  $\text{DevRTT}=(1-\beta)\cdot\text{DevRTT}+\beta\cdot|\text{SampleRTT}-\text{EstimatedRTT}|$；
  $\text{TimeoutInterval}=\text{EstimatedRTT}+4\cdot\text{DevRTT}$。
  对应关系：课件的 SRTT ≈ EstimatedRTT，课件的 RTO ≈ TimeoutInterval。例：EstimatedRTT = 200 ms、DevRTT = 20 ms，则 TimeoutInterval = 200 + 4×20 = 280 ms。
- **考点·易错**：三个量的角色不能混：RTT 是**测量值**，SRTT 是**平滑估计**，RTO 是**判决门限**。$\alpha=0.125$ 意味着新样本只占 1/8 权重，旧估计占 7/8；RTO 里是 **4 倍** DevRTT，不是 2 倍。问"为什么不用固定超时"，要同时答"太短白重传、太长恢复慢"。

### P35 RTT 测量曲线：sample 抖动，SRTT 平滑

- **页面类型**：折线图（必须看图）。
- **页面内容**：横轴 time (seconds) 1–106，纵轴 RTT (milliseconds) 100–350。深蓝菱形是 sampleRTT，在约 190–330 ms 之间剧烈跳动；粉色方块是 SRTT，稳定在约 190–235 ms 的窄带内，跟随趋势但明显滞后。图上方标注测量路径 "RTT: gaia.cs.umass.edu to fantasia.eurecom.fr"。
- **讲解**：这张图把"sample 抖、SRTT 稳"画出来了。深蓝的尖峰对应排队时延突然变大（瞬时拥塞），如果直接拿某个 sample 当门限，下一次正常波动就会误超时；粉色曲线是低通滤波的结果，只反映趋势。读图要看出两点：第一，单个 sample 的峰值（约 330 ms）远高于均值，用它当 RTO 会频繁误判；第二，SRTT 对上升趋势有滞后（图中段 RTT 整体上抬后，SRTT 花了几十秒才跟上），所以 RTO 必须在 SRTT 之上再加余量，否则 RTT 整体抬高时会连续误判超时。这正是 P34 公式里"平滑 + 4 倍偏差"的来历。
- **考点·易错**：看图题常问"为什么 SRTT 曲线更平"——答"对多个采样做指数加权平均，抑制瞬时抖动"；问"SRTT 能否直接当 RTO"——答"不能，SRTT 滞后于真实 RTT，需加偏差余量"。别把两条曲线的颜色/图例对调（菱形=sampleRTT，方块=SRTT）。

### P36 拥塞：太多源、发得太快

- **页面类型**：定义 + 对比图。
- **页面内容**：Congestion 非正式定义："too many sources sending too much data too fast for network to handle"；两种表现：long delays（queueing in router buffers）、packet loss（buffer overflow at routers）。右下两组小图对比：congestion control——too many senders, sending too fast；flow control——one sender too fast for one receiver。
- **讲解**：拥塞是网络内部的状态：路由器缓冲区有限、链路速率有限，当很多源同时高速发送时，排队变长（时延增大），缓冲区溢出（丢包）。所以课件把表现归成两条：long delays 与 packet loss，二者都发生在**路由器**而不是接收端。要和流量控制分开：流量控制是"一个发送端对一个接收端"的局部问题，接收端用 rwnd 授权；拥塞控制是"很多发送端对整个网络"的全局问题，没有哪个接收端能代表网络发言，只能由发送端根据丢包/时延自己推断，用 cwnd 自律。两者都会表现为"变慢、丢包"，但发生地点与解法完全不同。
- **考点·易错**：给场景判断属于哪种控制——"接收端应用读得慢"是 flow control；"多条流把路由器队列塞满"是 congestion control。拥塞的两个 manifestation（long delays、packet loss）要能原样背出，且都要点明发生在 router buffers。

### P37 拥塞窗口 cwnd 与发送速率

- **页面类型**：公式 + 序号空间图。
- **页面内容**：一条发送端序号空间被切成四段颜色：绿色已 ACK，黄色已发未确认（"in-flight"），蓝色窗口内可用但未使用，灰色窗口外。 `cwnd` 箭头从"last byte ACKed"量到蓝灰交界。右侧 "TCP sending behavior"：roughly: send cwnd bytes, wait RTT for ACKS, then send more bytes；方框公式 $\text{TCP rate}\approx\frac{\text{cwnd}}{\text{RTT}}$ bytes/sec。下方两条：TCP sender limits transmission: $\text{LastByteSent}-\text{LastByteAcked}\le\text{cwnd}$；cwnd is dynamically adjusted in response to observed network congestion。
- **讲解**：cwnd 是发送端自己维护的"在途额度"：从最后一个被确认的字节往后数 cwnd 个字节，这段区间内的数据允许已发未确认。图中四种颜色就是这个区间的分解：绿色已确认，黄色在途，蓝色在窗口内但还没发，灰色在窗口外不能发。约束写成 LastByteSent − LastByteAcked ≤ cwnd，左边正好是在途字节数。窗口不是固定的：每收到一个 ACK，LastByteAcked 右移，额度腾出，可以继续发——这就是滑动窗口。速率是推论不是定义：一个 RTT 内最多送 cwnd 字节，所以 rate ≈ cwnd/RTT。例（补充）：cwnd = 4 MSS = 2144 B，RTT = 100 ms，则 2144 ÷ 0.1 = 21,440 B/s ≈ 21.4 kB/s ≈ 171.5 kbps。
- **考点·易错**：公式是 LastByteSent − LastByteAcked（在途量），不要写成 +1 或写成 LastByteSent 本身；速率换算注意 B 与 b（1 B = 8 b）；cwnd 属于**发送端**、rwnd 属于**接收端**，别张冠李戴。

### P38 慢启动：从 1 MSS 起每 RTT 翻倍

- **页面类型**：要点 + 时序图。
- **页面内容**：左栏三条机制：when connection begins, increase rate exponentially until first loss event；initially cwnd = 1 MSS；double cwnd every RTT；done by incrementing cwnd for every ACK received。summary：initial rate is slow, but ramps up exponentially fast。右图 Host A → Host B 的时序：第 1 个 RTT 发 "one segment"，第 2 个 RTT 发 "two segments"，第 3 个 RTT 发 "four segments"。
- **讲解**：增长机制只有一句：每收到一个 ACK，cwnd 加 1 MSS。但一个 RTT 内正好能收到 cwnd 个 ACK（理想情况每段一个 ACK），所以一个 RTT 后 cwnd 变成 2 倍——"每 ACK 加 1 MSS"与"每 RTT 翻倍"是同一件事的两种说法，这是最容易被考反的地方。图中 1 段 → 2 段 → 4 段，就是 cwnd 取 1、2、4 MSS 时一个 RTT 内能塞进链路的段数。起点只有 1 MSS，所以叫 slow start；但增长是指数的，10 个 RTT 就是 1024 MSS = 548,864 B ≈ 549 kB（按 1 kB = 1000 B）。

  停止条件：课件写"直到第一个丢包事件"；（补充）标准 TCP 另设慢启动阈值 ssthresh，cwnd 达到 ssthresh 后转为线性增长的拥塞避免，本课件未展开。
- **考点·易错**：给初值和 RTT 数要能算序列 1, 2, 4, 8, 16, … MSS；"每个 ACK 加 1 MSS" ≠ "每个 ACK 翻倍"，翻倍是"每 RTT"的结果；slow start 不是线性增长，说成线性直接错。

### P39 练习：客户端/服务器最少段数（题目）

- **题目**：图 Q1 给出 Client 与 Server 两段伪代码，二者通过各自的 TCP 层交互。求在"理想、无差错重传"情况下，Client TCP 与 Server TCP 之间必须交换的**最少** TCP 段数，并在每段上标明序号 SN 与确认号 AN，若置了 SYN 或 FIN 标志也要写出。已知：Client TCP 的初始序号 ISN = 100，Server TCP 的 ISN = 600；双方窗口大小固定为 2048 bytes；MSS = 536 bytes；初始拥塞窗口 = 1 MSS。
- **思路**：整条连接分三段算账——建链（三次握手）、数据（客户端 30 B + 服务器 3000 B）、拆链（两个方向各一个 FIN）。段数能不能压到最小，取决于三件事：① 30 B < MSS，客户端数据只需 1 段；② 3000 B 必须按 MSS 切段，且受 cwnd/rwnd 限制；③ 序号只在携带 SYN/FIN/数据时前进，纯 ACK 可以反复用同一个 SN，因此确认可以捎带、可以减少段。
- **步骤**：
  1. 定每方向的"下一序号"：客户端 ISN=100，SYN 占 1 个序号 → 数据首字节 101；服务器 ISN=600 → 数据首字节 601。
  2. 建链 3 段：SYN(SN=100) → SYN+ACK(SN=600, AN=101) → ACK(SN=101, AN=601)。
  3. 客户端数据：30 B 一段，SN=101，覆盖 101–130，下一序号 131；服务器用它自己的第一个数据段捎带 AN=131，省掉一个纯 ACK。
  4. 服务器数据 3000 B：3000 ÷ 536 = 5 余 320，即 5 个满段 + 1 个 320 B 末段，共 **6 段**；段首依次 601、1137、1673、2209、2745、3281。
  5. 客户端对服务器数据的累积 ACK：AN = 1137、2209、3281、3601，共 4 段（课件图示口径）。
  6. 拆链 4 段：FIN(SN=131) → ACK(SN=3601, AN=132) → FIN(SN=3601) → ACK(SN=132, AN=3602)。
  7. 合计：3 + 1 + 6 + 4 + 4 = **18 段**。
- **答案**：最少 18 段（按课件 P41–P44 图示）。分相位：建链 3、客户端数据 1、服务器数据 6、客户端 ACK 4、拆链 4。关键数字：SYN 后数据从 101/601 起；30 B 的确认号是 131；3000 B 的末字节是 3600，故最后一个 AN=3601；双方 FIN 分别用 SN=131 与 3601。
- **易错点**：把 ISN 当成第一个数据字节（应为 ISN+1）；3000 ÷ 536 只取整数 5 段、漏掉 320 B 的末段；AN 写成"最后收到的字节"而不是"最后字节 + 1"；忘记 SYN/FIN 各占 1 个序号导致全线偏移 1；把"最少"理解成"可以不等 ACK 连发"——cwnd 初值只有 1 MSS，第一段之后必须等 ACK 才能继续。

### P40 练习：参数复述与伪代码对应（题意）

- **题目**：本页重述四个参数（ISN 100/600、窗口 2048 B、MSS 536 B、初始 cwnd 1 MSS），并给出 Figure 的完整伪代码。客户端：`c = new Socket()`、`c.write(30 bytes)`、`c.read(3000 bytes)`、`c.close()`；服务器：`svr = new ServerSocket()`、`s = svr.accept()`、`s.read(30 bytes)`、`s.write(3000 bytes)`、`s.close()`。要求把每一行映射到 TCP 层动作，并说明谁先动、谁阻塞。
- **思路**：应用层的 read/write 只认"字节流"，不认"段"：write(n) 只是把 n 个字节交给 TCP 发送缓冲，切成几段由 MSS 与窗口决定；read(n) 要等收满 n 个字节才返回，可能跨多段、多个 RTT。因此段数只能由 MSS、cwnd、rwnd 三个量算，不能按 API 调用次数算。
- **步骤**：
  1. `new Socket()`：客户端主动打开，发出 SYN(SN=100)，进入 SYN-SENT。
  2. `new ServerSocket()` + `accept()`：服务器被动打开，收到 SYN 后回 SYN+ACK(SN=600, AN=101)，收到第三个 ACK 后 accept 返回，连接建立完成。
  3. `c.write(30)`：30 B 进入客户端发送缓冲，作为 1 段（30 < 536）发出，SN=101。
  4. `s.read(30)`：服务器应用取走 30 B；TCP 层此前已用第一个数据段捎带 AN=131 完成确认。
  5. `s.write(3000)`：服务器 TCP 按 MSS 切 6 段，受 cwnd（1→2→4 MSS）与 rwnd（2048 B）约束，分 3 批发出。
  6. `c.read(3000)`：客户端阻塞到收满 3000 B 才返回，期间回若干累积 ACK。
  7. `c.close()` / `s.close()`：各自发 FIN，进入四次挥手。
- **答案**：事件顺序 = 建链（3 段）→ 客户端 30 B 上行（1 段，捎带确认）→ 服务器 3000 B 下行（6 段，1+2+3 三批）→ 客户端累积 ACK（4 段）→ 拆链（4 段）。阻塞点只有两处：`accept()` 等第三次握手完成，`c.read(3000)` 等收满 3000 B。
- **易错点**：把 `write(3000)` 当成"一段 3000 B"（超过 MSS 必须切）；以为 `read(3000)` 一次就对应一段（它是字节数，不是段数）；忽略 `s.read(30)` 让服务器有机会"捎带 ACK"，从而少一个纯 ACK 段。

### P41 练习：建链（三次握手）逐段标注

- **题目**：在 Client TCP（ISN=100）与 Server TCP（ISN=600）之间画出连接建立阶段的最少段，标出 SYN/ACK 标志、SN、AN 与窗口 W；窗口固定 2048 B。
- **思路**：三次握手的每一段都要吃序号：SYN 占 1 个序号，所以"下一个数据字节"= ISN+1；SYN+ACK 里的 AN 确认的是对方的 SYN，因此等于对方 ISN+1。纯 ACK 不吃序号，可以沿用当前 SN。
- **步骤**：
  1. 客户端发 SYN：SN=100（SYN 占 100 这一个序号），此后客户端下一序号 101。
  2. 服务器回 SYN+ACK：自己的 SYN 用 SN=600，AN=101（确认客户端的 100）；此后服务器下一序号 601。
  3. 客户端回 ACK：AN=601（确认服务器的 600），SN=101（自己的下一个数据字节），W=2048。
  4. 校验：三段之后，客户端下一序号仍是 101（第三步是纯 ACK，不消耗），服务器下一序号 601。
- **答案**：

  | 段 | 方向 | 标志 | SN | AN | W |
  |---|---|---|---|---|---|
  | 1 | C→S | SYN=1 | 100 | — | 2048 |
  | 2 | S→C | SYN=1, ACK=1 | 600 | 101 | 2048 |
  | 3 | C→S | ACK=1 | 101 | 601 | 2048 |

- **易错点**：把第二个 AN 写成 100（应为 101，SYN 占一个序号）；把第三个段的 SN 写成 100（应为 101，SYN 已消耗 100）；以为纯 ACK 也要带窗口——实际每个段都带窗口字段，W=2048 要写上；把 SYN+ACK 算成"两段"。

### P42 练习：数据阶段（上）——30 B 上行与服务器前 3 段

- **题目**：接建链，客户端 `c.write(30 bytes)`，服务器 `s.read(30)` 后 `s.write(3000 bytes)`。画出此前若干段，标 SN/AN；MSS=536 B。
- **思路**：先算两条"下一序号"：客户端 101（30 B 覆盖 101–130，下一序号 131），服务器 601。服务器第一个数据段可以捎带对 30 B 的确认（AN=131），省一个纯 ACK。3000 B 按 536 切 6 段，但 cwnd 初值只有 1 MSS，所以第一批只能发 1 段，收到 ACK 后 cwnd 变 2 MSS 才能发 2 段。
- **步骤**：
  1. 客户端发数据：SN=101，30 B（101–130），下一序号 131。
  2. 服务器发第一个数据段并捎带 ACK：SN=601，536 B（601–1136），AN=131，W=2048。此后服务器下一序号 1137。
  3. 客户端回纯 ACK：AN=1137（确认 601–1136），SN=131（自己没发新数据，沿用），不消耗序号。
  4. 客户端 ACK 到达后 cwnd 由 1 MSS 增为 2 MSS（收到一个 ACK，每 ACK 加 1 MSS）→ 连发 2 段：SN=1137（1137–1672）、SN=1673（1673–2208）。
  5. 客户端累积确认：AN=2209（一段 ACK 同时确认上面两段），SN 仍为 131。
- **答案**：

  | 段 | 方向 | 内容 | SN | AN | 覆盖字节 |
  |---|---|---|---|---|---|
  | 4 | C→S | Data 30 B | 101 | — | 101–130 |
  | 5 | S→C | Data+ACK 536 B | 601 | 131 | 601–1136 |
  | 6 | C→S | ACK | 131 | 1137 | — |
  | 7 | S→C | Data 536 B | 1137 | — | 1137–1672 |
  | 8 | S→C | Data 536 B | 1673 | — | 1673–2208 |
  | 9 | C→S | ACK | 131 | 2209 | — |

- **易错点**：服务器第一个数据段的 SN 是 601 不是 600（SYN 已占 600）；AN=131 是"捎带确认"，不是服务器自己的序号；客户端的纯 ACK 一直用 SN=131，因为 30 B 之后它再没发数据；AN 必须是"最后字节 + 1"（1137 而不是 1136）；把第 5 段拆成"纯 ACK + 纯数据"两段会多算一段。

### P43 练习：数据阶段（下）——后 3 段与 cwnd 变化

- **题目**：服务器继续发完 3000 B 的剩余部分，客户端回累积 ACK。画出剩余段并说明 cwnd 如何从 2 MSS 走到 4 MSS，以及 rwnd 在这里起什么作用。
- **思路**：已发第 5、7、8 段共 3×536 = 1608 B，剩余 3000 − 1608 = 1392 B，正好是 2 个 536 加 1 个 320。核对段首：2209、2745、3281，末段 320 B 到 3600 结束，下一序号 3601。cwnd 收到覆盖两段的累积 ACK 后按"每段 +1 MSS"增到 4 MSS；rwnd=2048 B 只容得下 3 个满段（3×536=1608 ≤ 2048 < 4×536=2144），两者取小仍够发这 3 段。
- **步骤**：
  1. 收到 AN=2209 后 cwnd：2 MSS + 2 MSS = 4 MSS（该 ACK 确认了两段）。
  2. 发第 10 段：SN=2209，536 B（2209–2744）。
  3. 发第 11 段：SN=2745，536 B（2745–3280）。
  4. 发第 12 段：SN=3281，**320 B**（3281–3600），末段不满 MSS，下一序号 3601。
  5. 客户端回 ACK：AN=3281（确认 2209、2745 两段），再回 AN=3601（确认末段 320 B）。
  6. 总量核对：5×536 + 320 = 2680 + 320 = 3000 B，段数 6，无重复无遗漏。
- **答案**：

  | 段 | 方向 | 内容 | SN | AN | 覆盖字节 |
  |---|---|---|---|---|---|
  | 10 | S→C | Data 536 B | 2209 | — | 2209–2744 |
  | 11 | S→C | Data 536 B | 2745 | — | 2745–3280 |
  | 12 | S→C | Data 320 B | 3281 | — | 3281–3600 |
  | 13 | C→S | ACK | 131 | 3281 | — |
  | 14 | C→S | ACK | 131 | 3601 | — |

  cwnd 轨迹（服务器侧）：1 MSS（发第 5 段）→ 2 MSS（发第 7、8 段）→ 4 MSS（发第 10–12 段）；对应每 RTT 的发段数 1 → 2 → 3（第 3 批受剩余数据量所限，若还有数据则受 rwnd 压到 3 段）。
- **易错点**：末段 320 B 不是 536 B，SN 仍按 3281 起算；AN=3281 是累积确认（同时确认 2209 与 2745 两段），不是只确认一段；cwnd 在收到"覆盖两段的 ACK"时增加 2 MSS（每段 +1），不是只 +1；把 2048 B 的 rwnd 误当成"能发 4 段"（4×536=2144 > 2048，最多 3 个满段）。

### P44 练习：拆链（四次挥手）

- **题目**：客户端 `c.close()`、服务器 `s.close()`。画出连接终止阶段的最少段，标 SN/AN；并说明课件所提"可合并为单个 FIN/ACK"是什么意思。
- **思路**：两个方向各自要发一个 FIN，每个 FIN 占 1 个序号、也要被确认。客户端此时下一序号是 131（101+30），服务器下一序号是 3601（601+3000）。纯 ACK 不消耗序号，所以"ACK 用过的 3601"之后 FIN 仍可用 3601。
- **步骤**：
  1. 客户端发 FIN：SN=131（FIN 占 131），此后客户端下一序号 132。
  2. 服务器回 ACK：AN=132（确认 FIN），SN=3601（自己还没发过新数据，纯 ACK 不消耗）。
  3. 服务器 `s.close()` 发 FIN：SN=3601（FIN 占 3601），此后服务器下一序号 3602。
  4. 客户端回 ACK：AN=3602，SN=132。
  5. 若采用合并：服务器的 ACK 与自己的 FIN 合成一段 FIN+ACK（SN=3601, AN=132），拆链由 4 段降为 3 段。
- **答案**：

  | 段 | 方向 | 标志 | SN | AN |
  |---|---|---|---|---|
  | 15 | C→S | FIN=1 | 131 | — |
  | 16 | S→C | ACK=1 | 3601 | 132 |
  | 17 | S→C | FIN=1 | 3601 | — |
  | 18 | C→S | ACK=1 | 132 | 3602 |

  合并方案（3 段）：FIN(131) → FIN+ACK(3601, AN=132) → ACK(132, AN=3602)。
- **易错点**：AN 写成 131（应为 132，FIN 占一个序号）；服务器 FIN 的 SN 写成 3600 或 3602（应为 3601：600 + 1 + 3000 = 3601）；看到第 16、17 段 SN 都是 3601 就以为重复——纯 ACK 不消耗序号，两段用同一个 SN 是合法的；把 FIN 当成"不带序号"的控制段。

### P45 Note：序号记账的三条规则

- **页面类型**：规则页（Note）。
- **页面内容**：三条：① A SYN and FIN segment does not carry data but consumes one sequence number；② A SYN+ACK, FIN+ACK does not carry data but consumes one sequence number；③ ACK segment, carrying no data, does not consume any sequence number。
- **讲解**：这三条是整个练习的记账依据，也是所有 SN/AN 题的底层规则。SYN 占 1：ISN=100 的 SYN 段 SN=100，数据从 101 开始。FIN 占 1：FIN 段 SN=131，下一条是 132。SYN+ACK、FIN+ACK 只是把两个标志合在一段里，仍然只占 1 个序号，不会占 2 个。纯 ACK 不占：可以反复用同一个 SN（本练习里客户端连续多个 ACK 都是 SN=131，服务器第 16、17 段都是 SN=3601）。为什么这样设计：序号标记的是字节流位置，SYN/FIN 各占一个"虚拟字节"，使"确认号 = 下一个期望序号"这条统一规则对控制段也成立。做题时先给两个方向各写一个"下一序号"计数器，再逐段决定加不加 1。
- **考点·易错**：问"某段是否消耗序号"——只有携带数据、SYN、FIN 才消耗；SYN+ACK 与 FIN+ACK 各只算 1 个，不是 2 个；纯 ACK 不消耗，所以同一个 SN 出现多次是正常的。给 ISN 求第一个数据段 SN，一律是 ISN+1。

## 本讲小结

| 要点 | 必须能背/能算 |
|---|---|
| 流量控制 | 接收端在 TCP 首部 rwnd 字段通告空闲缓冲；发送端把在途字节数压在 rwnd 内，保证接收缓冲不溢出 |
| rwnd 算法 | $\text{rwnd}=\text{RcvBuffer}-(\text{LastByteRcvd}-\text{LastByteRead})$；默认 RcvBuffer = 4096 B；rwnd = 0 时停发并定期探测 |
| 发送窗口 | $\text{send window}=\min(\text{cwnd},\text{rwnd})$；rwnd 保护接收端，cwnd 保护网络 |
| 差错控制 | 乱序→SN 重排+ACK；重复→SN 丢弃+ACK；损坏→校验和丢弃→等超时；丢失→等超时 |
| 超时重传 | Seq=92 携带 8 B → 覆盖 92–99 → ACK=100；重传同一段，接收端丢重复但仍回 ACK=100 |
| RTT 估计 | 采样→平滑→加余量；TimeoutInterval = EstimatedRTT + 4·DevRTT（补充），$\alpha=0.125$、$\beta=0.25$ |
| 拥塞控制 | $\text{LastByteSent}-\text{LastByteAcked}\le\text{cwnd}$；$\text{rate}\approx\text{cwnd}/\text{RTT}$ bytes/sec |
| 慢启动 | cwnd 从 1 MSS 起，每收到一个 ACK 加 1 MSS，效果是每 RTT 翻倍：1, 2, 4, 8, … |
| 序号记账 | SYN、FIN、SYN+ACK、FIN+ACK 各占 1 个序号；纯 ACK 不占；数据按字节数占 |
| 综合练习 | ISN 100/600、W=2048、MSS=536、cwnd=1 MSS：3000 B 切 6 段，按 1+2+3 三批发，合计 18 段 |

**考前速记**：

- 流量控制看接收端，拥塞控制看网络；发送窗口取两者最小。
- 没有 rwnd 就没有流量控制，没有 cwnd 就没有拥塞控制；两者都限制"在途未确认"的字节数。
- 超时太短=白重传，太长=恢复慢；SRTT 去抖，4×DevRTT 留余量。
- 慢启动不慢：每个 ACK 加 1 MSS，等价于每个 RTT 翻倍。
- 序号只被"数据 / SYN / FIN"消耗，纯 ACK 永远复用同一个 SN。
- 做 SN/AN 题先列两个方向的"下一序号"，再逐段加"载荷字节数"或"1"（SYN/FIN）。

> 课件问题：
> 1. P39 明确要求"minimum number of TCP segments"，但 P44 的图示给出的是 4 段拆链（合计 18 段）；同页又提示"Alternatively, may combine into one single FIN/ACK message"，按此合并应为 17 段。题目口径与图示口径不一致。考试按图示答 18 段，并注明"未合并 FIN/ACK"这一假设。
> 2. P35 图内横轴标题在文本层拼作 "time (seconnds)"（多一个 n）；同一张图的外层标题/轴标题与图内标题重复（截图二次叠加所致），读图时按 time (seconds) 理解。
> 3. P34 只给 RTT/SRTT/RTO 的概念链，未给计算式；EstimatedRTT、DevRTT、TimeoutInterval 及 $\alpha$、$\beta$ 取值均属本笔记补充（已标「补充」）。
> 4. P42、P43 只标注 "NB!: MSS=536 bytes"，没有标出 cwnd 的数值；1+2+3 的三批分发需要从"初始 cwnd=1 MSS、每 RTT 翻倍"自行反推，课件未显式说明。
> 5. P32 对损坏段只写"discard and wait for timeout retransmission"，未提重复 ACK/快速重传等标准 TCP 机制，属简化口径；答题时按课件口径写"丢弃 + 等超时"。

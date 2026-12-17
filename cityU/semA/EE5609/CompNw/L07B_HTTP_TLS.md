# L07B WWW、HTTP 与 TLS（EE5609 L7，PDF p26–p43）

> 覆盖 `EE5609_L7.pdf` 第 26–43 页，共 18 页。页码一律用 PDF 页码；本 PDF 的 p26–p34 页脚与 PDF 页码一致，p35–p43 页脚 = PDF 页码 + 1，故这 9 节标题括注「页脚 n」。
> 本讲对应课件 L7 的后半部分：WWW/HTTP 模型 → 非持久/持久连接 → 请求/响应报文 → 方法/状态码 → socket 编程例 → ADSL 九帧综合练习 → TLS。

## 本讲速览

- WWW 是**网络应用**，HTTP 是它的**应用层协议**，跑在 TCP 上，服务器在知名端口 80 监听。
- 非持久 HTTP 每个对象一条 TCP 连接（建连 + 请求/响应 + 断开重复 N 次）；持久 HTTP（HTTP/1.1）一条连接跑多个请求/响应，省掉重复握手。
- 请求报文 = 请求行（方法 空格 URL 空格 版本）+ 首部行 + **空行** + 实体主体；响应报文 = 状态行（版本 空格 码 空格 短语）+ 首部 + **空行** + body。空行是唯一的分界标记（CRLF CRLF）。
- 五个方法本课件只讲四个：GET（数据在 URL 的 `?` 后）、POST（数据在实体主体）、HEAD（只取首部）、PUT（上传/整体替换）；状态码本课件列 200/301/400/404/505。
- socket 是应用与 OS 的边界：应用只读写字节流，TCP 握手、重传、路由全由 OS 负责，所以几行 Java 就能手工发 HTTP。
- ADSL 综合练习的主线是"空缓存下访问一个网页"：ARP×2 → DNS×2 → TCP 三次握手×3 → HTTP×2，共 **9 帧**。
- 主机发出的每一帧，**目的 MAC 都是默认网关（ADSL modem）**，目的 IP 才是最终服务器；MAC 逐跳改，IP 端到端不变。
- TLS 在应用层用库实现，提供加密、完整性、端点认证；HTTPS = HTTP over TLS，TLS 跑在 TCP 之上、应用之下。

## 逐页讲解

### P26 WWW 与 HTTP：应用与协议的关系

- **页面类型**：概念定义页（三条要点，无拓扑图）。
- **页面内容**：三条要点：`World Wide Web (WWW) is simply a network application that allows a client to access a file from a server.`；`Hyper Text Transfer Protocol (HTTP) is the application layer protocol used by WWW. It is designed to run over TCP with server listening at well-known port 80.`；`Basically, HTTP consists of request/response messages.`
- **讲解**：这页把三个概念钉死在各自的位置上：WWW 是**应用**（不是协议，也不是"互联网"本身），HTTP 是这个应用使用的**应用层协议**，TCP 是它下面的**传输层**载体。三者的关系是"应用 → 协议 → 传输"，考试问"WWW 用什么协议"答 HTTP，问"HTTP 用什么传输层"答 TCP，问"HTTP 服务器在哪个端口等"答 80。最后一句说明 HTTP 的报文只有两种：客户端发 request、服务器回 response，后面 P30–P33 全部是在给这两种报文填细节。（补充）URL 的一般形式是 `协议://主机[:端口]/路径`，端口省略时就用协议的默认端口，HTTP 的默认端口正是 80，这也是本页强调 well-known port 的用处——浏览器输入 `http://www.cityu.edu.hk` 时不必写 `:80`。
- **考点·易错**：
  - 问"HTTP 跑在哪个传输层协议上"→ TCP；答 UDP 直接零分（HTTP/3 用 QUIC 不在本课范围）。
  - 问"WWW 是什么"→ 一个网络应用（network application），不是协议；HTTP 才是协议。
  - 问"HTTP 的基本构件"→ 请求报文与响应报文两类，不要答"网页/图片"。
  - 问"服务器端口"→ 80（well-known port），不是 8080、不是 443。

### P27 HTTP 的客户/服务器模型

- **页面类型**：要点 + 设备示意图。
- **页面内容**：三条要点：HTTP 是 `application-layer protocol`；`client/server model`；client 是"请求、接收（用 HTTP）并显示 Web 对象的浏览器"，server 是"收到请求后用 HTTP 把对象发回去的 Web 服务器"。图：左侧是 `iPhone running Safari browser` 与 `PC running Firefox browser`，右侧是 `server running Apache Web server`，浏览器与服务器之间画双向箭头，标注 `HTTP request and response`。
- **讲解**：一张图说明 HTTP 的三件事：多客户端（手机、PC 都行）、多浏览器（Safari、Firefox 都行）、服务器软件（Apache）。它们能互通，是因为大家都按同一份 HTTP 报文格式说话——协议的作用就是把"谁"和"什么软件"抽象掉。注意分工：client 负责**发起**请求、接收并"display"对象；server 只负责按请求把对象**发回去**，它不管浏览器怎么排版。"display" 打引号是在提醒：HTTP 只传字节，渲染是浏览器的事。箭头画成双向，是因为一个页面往往要多次一来一回（HTML 拿到后再取图片），但每一次都是 client 先开口。
- **考点·易错**：
  - 问"谁发起 TCP 连接"→ client（浏览器），server 被动 accept。
  - 问"服务器在 HTTP 里的职责"→ 按请求返回对象，不做渲染；"显示"是 client 的事。
  - 问"HTTP 属于哪一层"→ 应用层；它的下层是 TCP。
  - 易错：把 Apache 当成协议名（它是服务器软件），把 Safari/Firefox 当成协议实现以外的角色。

### P28 非持久 HTTP：一个对象一条连接

- **页面类型**：要点 + 时序图。
- **页面内容**：要点：`individual TCP connection/termination for each pair of request/response to access one file – inefficient`。时序图：左 `Client`（笔记本）、右 `Server`（服务器），两条竖线都是时间轴（向下为时间）；服务器上方并排三个对象图标 `file1`（文档）、`Image1`、`Image2`。时间轴上自上而下重复三段，每段三条横条：黄色 `Connection establishment + Request`（client→server）、粉色 `Response`（server→client）、黑色 `Connection termination`；右侧三个花括号分别标 `First connection`、`Second connection`、`Third connection`；三段依次交付 file1、Image1、Image2。
- **讲解**：图读法很直接——**每取一个对象就把整套流程重来一遍**，黄条（建连+请求）、粉条（响应）、黑条（断开）成组出现三次，所以 N 个对象就是 N 条 TCP 连接、N 次三次握手、N 次断开。代价有两块：时间上，每次建连都要先花一个往返（RTT）把 SYN/SYN-ACK/ACK 走完，再花一个往返把请求送到、响应首个字节回来（补充：这就是常说的"每对象 2 RTT + 传输时间"）；资源上，服务器要为每条连接维持状态，并发用户一多，连接数就被这种"用完即弃"放大。图里 file1 是 HTML、Image1/Image2 是它引用的图片，正好演示"一个网页三个对象 = 三条连接"的浪费。
- **考点·易错**：
  - 问"非持久 HTTP 取一个对象要几个 RTT"→ 2 RTT（1 个建 TCP + 1 个请求/响应），再加对象传输时间；不要把传输时间算进 RTT。
  - 问"N 个对象要几条 TCP 连接"→ N 条；要几次握手 → N 次。
  - 问"为什么低效"→ 每个对象重复建连/断开，服务器连接开销随对象数线性增长。
  - 易错：把"2 RTT"记成"2 秒"或把三次握手的 3 个报文算成 3 RTT（实际是 1 RTT 完成建连）。

### P29 持久 HTTP（HTTP/1.1）：一条连接多个对象

- **页面类型**：要点 + 时序图。
- **页面内容**：要点：`multiple request/response messages within one TCP connection – efficient for accessing multiple files in the same server`。时序图与 P28 同一套对象（file1、Image1、Image2）与同一条 client/server 时间轴，但顺序变为：一条黄色 `Connection establishment + Request`，接着 `Response`（file1）、`Request`、`Response`（Image1）、`Request`、`Response`（Image2），最后才是一条黑色 `Connection termination`；右侧只有一个大括号，标 `One connection`。
- **讲解**：对比 P28 就能看出省掉的是什么：三次连接变成一次，黑色"断开"只出现一次，后续两个对象直接在已建立的连接上发 `Request`、收 `Response`，不再重复 SYN/SYN-ACK/ACK，也不用重新经历 TCP 慢启动把拥塞窗口从零爬起。前提写在要点里——`multiple files in the same server`：同一台服务器（同一 IP、同一端口）才能复用同一条连接，换服务器仍要另开。HTTP/1.1 默认就是持久连接，靠 `Connection: keep-alive` 维持、`Connection: close` 关闭（补充：HTTP/1.0 默认非持久，需要显式 keep-alive）。注意图里的请求/响应仍是**串行**的：发一个、等一个，省的是建连开销，不是等待时间。
- **考点·易错**：
  - 问"HTTP/1.1 默认哪种连接方式"→ 持久（persistent），keep-alive。
  - 问"持久 HTTP 省了什么"→ 省掉每个对象的建连/断开（N−1 次握手）与服务器连接状态开销。
  - 问"什么时候不能复用"→ 对象在不同服务器上时。
  - 易错：答"持久 HTTP 一个 RTT 取完所有对象"——每个对象仍是"请求一去、响应一回"，只是不再重新建连。

### P30 HTTP 请求报文的格式

- **页面类型**：报文格式图 + 实例（本页文字极少，格式全在图里）。
- **页面内容**：上方格式块共四段：第一行 `Method | sp | URL | sp | Version | ↵`；随后若干行 `Header field name: | sp | Value | ↵`（中间用 `...` 表示可重复）；再一行只有一个 `↵`，右侧箭头注 `Indicating end of message`。右侧图例：`sp = space`，`↵ = carriage return + line feed`。下方实例：
  ```
  GET /somedir/page.html HTTP/1.1
  Host: www.someschool.edu
  Connection: close
  User-agent: Mozilla/4.0
  Accept-language: en
  ```
  左侧三个标注分别指向：`request line (GET, POST commands)`、`header lines`、`Carriage return, line feed indicates end of message`（指向最后的空行）。
- **讲解**：把这张图当成"四层三明治"记：**请求行**（方法 + 空格 + URL + 空格 + 版本）、**首部行**（`名: 值`，一行一个）、**空行**、**实体主体**。空行是整份报文里唯一的分界符——服务器逐行读到 `\r\n\r\n` 就知道"首部完了"，后面若还有字节就是主体；没有空行，服务器会一直等下一行首部。实例里 URL 字段是相对路径 `/somedir/page.html`，主机名放在 `Host` 首部，所以 HTTP/1.1 的请求必须带 Host（一个服务器可托管多个域名，靠它区分）。`Connection: close` 显式声明"这次用完就关"，正是 P28 的非持久模式。要特别注意：本页格式块只画到空行为止，没有画 entity body，因为示例是 GET、没有主体；POST 的主体接在空行之后（见 P32），这也是本页图与 P32 文字之间需要自己补上的一环。
- **考点·易错**：
  - 问"请求行有哪三个字段、什么顺序"→ 方法、URL、版本，用**空格**分隔（不是逗号、不是冒号）。
  - 问"首部与主体怎么分界"→ 一个空行，即 `CRLF CRLF`；不要答"Content-Length 之后"。
  - 问"URL 字段里放什么"→ 路径（可带查询串），主机名放 Host 首部。
  - 易错：把空行当"报文结束"——POST 时空行之后还有实体主体；把 `sp` 当成某个首部名。

### P31 HTTP 响应报文的格式

- **页面类型**：报文格式图 + 实例（文字极少，格式在图里）。
- **页面内容**：格式块：第一行 `Version | sp | Code | sp | Phrase | ↵`；随后 `Header field name: | sp | Value | ↵` 若干行（`...`）；一行只有 `↵`，右侧箭头注 `Indicating start of content`；最后一行 `Body...`。实例：
  ```
  HTTP/1.1 200 OK
  Connection: close
  Date: Thu, 06 Aug 1998 12:00:15 GMT
  Server: Apache/1.3.0 (Unix)
  Last-Modified: Mon, 22 Jun 1998 ...
  Content-Length: 6821
  Content-Type: text/html
  ```
  空行之后是 `data data data data data ...`，左侧标注 `data, e.g., requested HTML file`。
- **讲解**：响应与请求是镜像结构，只把第一行换掉：请求行 → **状态行**（版本 + 空格 + 三位状态码 + 空格 + 短语），短语（`OK`）只是给人读的，程序判断只看 Code。首部里三个必须认识：`Content-Length` 告诉客户端主体有多少字节（本例 6821，据此可以精确读满，不必等连接关闭）、`Content-Type` 告诉客户端主体是什么（`text/html`，浏览器据此渲染）、`Last-Modified` 用于缓存判断（配合 304 用，本课件未展开）。`Connection: close` 与请求里的同名首部呼应，说明这条连接用完即关——这正是 P36 代码能"读到 EOF 为止"的原因。空行在这里的意思正好相反：请求里它是"报文结束"，响应里它是"内容开始"，因为响应后面还有 body。
- **考点·易错**：
  - 问"状态行的三个字段"→ 版本、状态码、短语（reason phrase）。
  - 问"哪个首部决定主体长度/类型"→ `Content-Length` / `Content-Type`。
  - 问"响应里空行后面是什么"→ 实体主体（body），不是结束。
  - 易错：把 `HTTP/1.1` 写成 `HTTP/1.0`；把状态短语当成分辨依据（服务器可以自定义短语，码才是标准）。

### P32 HTTP 方法：GET / POST / HEAD / PUT

- **页面类型**：四块要点（左右两栏）。
- **页面内容**：`POST method`：网页常含表单输入，用户输入放在 HTTP POST 请求报文的 **entity body** 里送到服务器。`GET method (for sending data to server)`：用户数据放在 GET 请求报文的 **URL 字段**、跟在 `?` 之后，例 `www.somesite.com/animalsearch?monkeys&banana`。`HEAD method`：只请求"若用 GET 请求该 URL 会返回的那些首部"（headers only）。`PUT method`：上传新文件（对象）到服务器；用 PUT 报文实体主体里的内容**整体替换**指定 URL 上已存在的文件。本页**没有** DELETE。
- **讲解**：四个方法可以按两个问题分类：**数据放哪**、**动不动服务器上的东西**。GET 把参数塞进 URL 的 `?` 之后（可见、可被缓存和记录、长度受限），POST 把数据塞进实体主体（不显示在地址栏、可传大块，表单默认用它），两者都能"把用户数据送给服务器"，区别在位置与语义。HEAD 是"只要首部不要主体"，典型用途是查资源是否存在、是否被修改、大小多少，省带宽。PUT 是写操作：目标 URL 上原来有文件就被整体覆盖，没有就新建，内容来自实体主体——注意是"整体替换"，不是追加、不是补丁。DELETE 在标准 HTTP 里是第五个常用方法（删除指定 URL 的资源），但本页没有列，答题按课件四个答，遇到"五个方法"的问法再补 DELETE 并注明课件未列。
- **考点·易错**：
  - 问"表单数据放在哪"→ POST 的 entity body；GET 则拼在 URL 的 `?` 后面。
  - 问"只想拿首部、不下载正文"→ HEAD。
  - 问"上传并整体替换服务器文件"→ PUT，内容在实体主体。
  - 易错：把 GET 的查询串写成 `?a=b&c=d` 之外的形式（课件例 `?monkeys&banana` 是省略了 `=` 值的简写）；把 PUT 说成"下载"；漏掉 DELETE（课件没讲，见文末课件问题）。

### P33 HTTP 响应状态码

- **页面类型**：要点列表（五个码 + 两句说明）。
- **页面内容**：`200 OK`：请求成功，请求的对象在本报文后面。`301 Moved Permanently`：请求的对象已移动，新位置在本报文的 `Location:` 首部里。`400 Bad Request`：服务器看不懂请求报文。`404 Not Found`：请求的文档在本服务器上不存在。`505 HTTP Version Not Supported`。末两句：状态码出现在 server→client 响应报文的**第一行**；以上是部分示例码。
- **讲解**：五位码按首位分类：2xx 成功、3xx 重定向、4xx 客户端出错、5xx 服务器端出错。本页五个码正好覆盖这四类：200（成功）、301（重定向，必须配 Location 首部才知道搬去哪）、400 与 404（都是 4xx，但含义完全不同——400 是"你发的报文本身有毛病"，404 是"报文没问题，但你要的东西没有"）、505（服务器不支持请求用的 HTTP 版本，属于 5xx）。记忆锚点：**301 要 Location、404 是文档不存在、400 是报文坏了、505 是版本不对**。本页没有 304（缓存仍有效）与 500（服务器内部错误），复习时不要把它们当成课件内容硬背，但要知道它们同属这套编码体系。
- **考点·易错**：
  - 问"301 的新地址在哪"→ 响应首部 `Location:`。
  - 问"404 与 400 怎么区分"→ 404 文档不存在；400 请求报文无法被理解。
  - 问"505 是什么意思"→ HTTP 版本不支持（不是 500 内部错误，也不是"服务器忙"）。
  - 易错：答"状态码在报文最后一行"——在第一行；把 3xx 说成"服务器错误"。

### P34 socket：应用与操作系统的边界

- **页面类型**：协议栈示意图 + 一条要点。
- **页面内容**：要点：`process sends/receives messages to/from its socket`。图：左右两台主机，各画五层协议栈 `application / transport / network / link / physical`，中间是 `Internet` 云；每台主机的 application 层里有一个 `process`，process 与 transport 之间插着一个标 `socket` 的小方块；左侧竖排两个标注：`controlled by OS` 覆盖 transport 及以下四层，`controlled by app developer` 覆盖 application 层。
- **讲解**：socket 不是协议、也不是"一层"，它是**应用进程与操作系统之间的编程接口**。图画得很清楚：分界线正好卡在 application 与 transport 之间，线以下是 OS 的实现（TCP 分段、握手、重传、拥塞控制、IP 路由、网卡驱动），线以上是应用开发者写的逻辑（拼 HTTP 报文、解析响应）。应用只做两件事：往 socket 写字节（发送）、从 socket 读字节（接收）；它看不见 TCP 首部，也不知道包走了几条链路。正因为如此，P35 的 Java 程序只要 `new Socket(host, 80)` 再 `write` 一串字符，就能完成一次 HTTP 请求——三次握手是内核替他做的，HTTP 报文格式是他自己拼的。
- **考点·易错**：
  - 问"socket 属于哪一层"→ 应用层与传输层之间的接口（API），不是协议、不是独立一层。
  - 问"TCP/IP 协议栈由谁实现"→ OS；应用开发者只控制 application 层。
  - 问"socket 上传输的单位"→ 字节流（TCP），应用自己划分报文边界。
  - 易错：把 socket 等同于"TCP 连接"——socket 是端点/句柄，连接是 TCP 维护的状态。

### P35 Java 手工 HTTP 客户端（一）：建连与发请求（页脚 36）

- **页面类型**：代码页 + 右侧三步注释。
- **页面内容**：`import java.io.*; import java.net.*; import javax.swing.*;` 与 `StandardCharsets.*`；类 `CityUSocketClient`。`host = System.getProperty("host", "www.cityu.edu.hk")`，`port = Integer.getInteger("port", 80)`；`try (Socket sock = new Socket(host, port))` 建连，`sock.setSoTimeout(5000)`；请求串由四个 `\r\n` 结尾的行拼成：`GET / HTTP/1.1`、`Host: host:port`、`Connection: close`、`Accept-Encoding: identity`，末尾再补一个 `\r\n` 形成空行；`sock.getOutputStream().write(req.getBytes(US_ASCII))`；随后取 `InputStream in`、建 `ByteArrayOutputStream data`、`byte[] block = new byte[1024]`、`int n`。右侧注释：`TCP connection`（Socket 连到 www.cityu.edu.hk 的 80 端口）、`HTTP request`（GET、Host、Connection: close 都是手写的）。
- **讲解**：这段代码把 P30 的报文格式逐字实现了一遍：请求行 `GET / HTTP/1.1` 对应"方法 空格 URL 空格 版本"，`Host:` 补主机名，`Connection: close` 声明非持久，最后那个空行（串尾的 `\r\n` 与前一行结尾的 `\r\n` 合起来）就是"首部结束"标记——少写它，服务器会一直等下一行首部，最后超时。`new Socket(host, port)` 这一句触发 TCP 三次握手，握手成功才返回对象，所以"建连"发生在应用代码的第一行而不是某个 HTTP 库里。`setSoTimeout(5000)` 给读操作设 5 秒上限，避免服务器不回时线程永久阻塞。`getBytes(US_ASCII)` 是因为 HTTP 首部只允许 ASCII。`Connection: close` 与 P36 的"读到 EOF"是一对：只有服务器发完就关，客户端才能靠 `-1` 判断读完。（补充）`System.getProperty("host", ...)` 与 `Integer.getInteger("port", 80)` 读的是 **JVM 系统属性**（要 `-Dhost=...` 才生效），不是 `main` 的命令行参数，直接运行只会用默认值。
- **考点·易错**：
  - 问"TCP 连接在哪建立"→ `new Socket(host, port)`，由内核完成三次握手。
  - 问"HTTP 请求报文从哪来"→ 程序手工拼字符串，Socket 不会替你生成。
  - 问"串尾为什么多一个 `\r\n`"→ 形成空行，标志首部结束（`\r\n\r\n`）。
  - 易错：用 `\n` 代替 `\r\n`（HTTP 规定 CRLF）；以为 `Connection: close` 是服务器行为、与客户端无关。

### P36 Java 手工 HTTP 客户端（二）：读响应、切首部、显示 HTML（页脚 37）

- **页面类型**：代码页（续）+ 右侧四步注释。
- **页面内容**：`while ((n = in.read(block)) != -1) data.write(block, 0, n);`；`byte[] all = data.toByteArray();`；`String raw = new String(all, ISO_8859_1);`；`int end = raw.indexOf("\r\n\r\n");`，找不到就抛 `Missing header end`；`String head = raw.substring(0, end); System.out.println(head);`；若首部匹配 `(?is).*\r\n(?:Transfer|Content)-Encoding:.*` 则抛 `Encoded body outside demo scope`；`String html = new String(all, end + 4, all.length - end - 4, UTF_8);`；`SwingUtilities.invokeLater` 里建 `JFrame`、`JEditorPane("text/html", html)`、设为只读、`JScrollPane`、`setSize(600, 400)`、`setVisible(true)`。右侧注释：`Receive bytes`（read 可能少于 1024 字节，`-1` 表示 EOF）、`Separate the header and body`（`\r\n\r\n` 是边界）、`Decode the body last`、`Display basic HTML`（Swing 窗口）。
- **讲解**：读取循环的关键是"**用返回值 n，不用 1024**"：TCP 是字节流，一次 `read` 可能只给你 300 字节，也可能给你 1024 字节，只有 `-1` 才代表对端关闭（这里是服务器执行了 `Connection: close`）。切分顺序是全页最值钱的技巧：先整体按 `ISO_8859_1` 解成字符串——这种编码 1 字节恰好对应 1 字符，所以 `indexOf` 得到的下标就是**字节偏移**；再用 `indexOf("\r\n\r\n")` 找到分界，`substring(0, end)` 是首部，body 从 `end + 4` 开始（`\r\n\r\n` 占 4 个字节，所以是 `+4` 不是 `+2`）；最后才用 `UTF-8` 解 body。顺序若反过来（先按 UTF-8 解整段），一个中文字符会占 3 个字节却只算 1 个字符，字符下标与字节下标错位，`end` 和 `end + 4` 全部失效。中间那段对 `Transfer-Encoding` / `Content-Encoding` 的检查是防御：chunked 或 gzip 的 body 不能直接当 HTML 塞进 `JEditorPane`，本例声明了 `Accept-Encoding: identity`（P35），正常不会遇到。
- **考点·易错**：
  - 问"为什么用 ISO_8859_1 解首部"→ 保持"1 字节 = 1 字符"，让下标等于字节偏移。
  - 问"body 为什么从 `end + 4` 开始"→ `\r\n\r\n` 是 4 个字节。
  - 问"`read` 返回 `-1` 含义"→ EOF，对端关闭了连接。
  - 易错：假设一次 `read` 读满 1024；用 `Content-Length` 切片（本例根本没解析它，靠 close + EOF）；先按 UTF-8 解码再找 `\r\n\r\n`。

### P37 综合练习：ADSL 家庭宽带访问 www.cityu.edu.hk（页脚 38）

- **题目**：用户订购 ISP 的家庭宽带，电脑通过一台 ADSL modem 直接连到 ISP（Figure 1a）；电脑上 `ipconfig /all` 的输出摘录见 Figure 1b。(a) 根据两图推断 ADSL modem 承担的角色，并简述每个角色的用途。(b) 用户打开浏览器请求 `http://www.cityu.edu.hk` 的默认网页，假设电脑所有缓存初始为空；用类似 Table 1 的表格，列出电脑**收发的帧序列**，直到收到第一个包含所请求网页的帧为止。
  已知（Figure 1a）：电脑 MAC `00-23-26-AA-AA-AA`、IP `192.168.1.68`；ADSL modem IP `192.168.1.254`、MAC `00-24-17-BB-BB-BB`；Internet 云另一侧 Web 服务器 `www.cityu.edu.hk` IP `155.69.6.163`。已知（Figure 1b）：`DHCP Enabled: Yes`、`IPv4 Address: 192.168.1.68`、`Subnet Mask: 255.255.255.0`、`Default Gateway: 192.168.1.254`、`DHCP Server: 192.168.1.254`、`DNS Server: 192.168.1.254`。
- **思路**：(a) 把 ipconfig 里"不属于本机"的三个地址逐个对号：DHCP Server、Default Gateway、DNS Server 全是 `192.168.1.254`，即 modem 自己；再看主机是私网地址、服务器是公网地址，补出 NAT。(b) 从"全空缓存"出发按依赖顺序推：要发包先要知道网关 MAC（ARP）→ 要知道服务器 IP（DNS）→ 要传 HTTP 先建 TCP（三次握手）→ 最后才是 HTTP 请求/响应；每一步"一发一收"两帧，共 2+2+3+2 = 9 帧。
- **步骤**：
  1. 读 Figure 1b：`DHCP Enabled: Yes` 且 `DHCP Server: 192.168.1.254` → modem 是 **DHCP 服务器**，负责给主机分配 IP、掩码、默认网关、DNS 服务器。
  2. `Default Gateway: 192.168.1.254` → modem 是**默认网关**，主机把去往本网段以外（如 155.69.6.163）的包都交给它转发。
  3. `DNS Server: 192.168.1.254` → modem 是 **DNS 服务器**，替主机把 `www.cityu.edu.hk` 解析成 IP。
  4. 主机 `192.168.1.68/24` 是私网地址，而 Internet 上的服务器用 `155.69.6.163` 公网地址 → modem 必须做 **NAT**，在私网地址与公网地址之间翻译。
  5. (b) 第 1 步：要发 DNS 查询给 `192.168.1.254`，但 ARP 缓存为空，先广播 ARP 请求问"谁是 192.168.1.254"（帧 1），modem 单播应答自己的 MAC（帧 2）。
  6. 第 2 步：把 DNS 查询（UDP，目的 `192.168.1.254:53`，问 `www.cityu.edu.hk` 的地址）发给 modem（帧 3），收到带回 `155.69.6.163` 的 DNS 应答（帧 4）。
  7. 第 3 步：与 `155.69.6.163:80` 建 TCP：SYN（帧 5）、SYN-ACK（帧 6）、ACK（帧 7）。
  8. 第 4 步：发 `GET / HTTP/1.1` + `Host: www.cityu.edu.hk`（帧 8），收到 `200 OK` 与 HTML（帧 9），题目到此为止。
- **答案**：(a) 四个角色——DHCP 服务器（分配 IP/掩码/网关/DNS）、DNS 服务器（域名解析）、默认网关（转发外网流量）、NAT（私网地址与公网地址互译）；依据与用途见下表。

  | 角色 | Figure 1b 依据 | 作用 |
  |---|---|---|
  | DHCP server | `DHCP Enabled: Yes`；`DHCP Server: 192.168.1.254` | 给主机配置 IP 地址、子网掩码、默认网关、DNS 服务器 |
  | Default gateway | `Default Gateway: 192.168.1.254` | 把主机不能直达的外部网络流量转发出去 |
  | DNS server | `DNS Server: 192.168.1.254` | 把域名解析成对应的 IP 地址 |
  | NAT | 主机 `192.168.1.68`（私网）↔ 服务器 `155.69.6.163`（公网） | 让主机用私网地址，出方向译成公网地址、入方向译回私网地址 |

  (b) 共 **9 帧**：ARP 请求/应答（1–2）、DNS 请求/应答（3–4）、TCP 三次握手（5–7）、HTTP 请求/应答（8–9），逐帧明细见 P42 的汇总表。
- **易错点**：帧 1 的目的 MAC 是广播 `FF-FF-FF-FF-FF-FF`，且 ARP 帧没有 IP 首部，IP 源/目的两格必须写 `-`；ARP 问的是 `192.168.1.254`（网关兼 DNS 的同一地址），不是服务器地址；DNS 查询帧的 IP 目的是 `192.168.1.254` 而非 `155.69.6.163`；三次握手是 3 帧（SYN、SYN-ACK、ACK），不能合并成 1 行；HTTP 请求帧的 MAC 目的是 modem、IP 目的是服务器，两者别写反；题目截止到"第一个含网页的帧"，不含 FIN 断开和后续图片请求。

### P38 Table 1：答题表模板（页脚 39）

- **页面类型**：空白表格模板（整页只有表）。
- **页面内容**：标题 `Table 1`。表头两行：第一行 `Frame`、`MAC address`（跨 Source/Destination 两列）、`IP address (if applicable)`（跨 Source/Destination 两列）、`Purpose of Frame`；第二行列名 `Source`、`Destination`、`Source`、`Destination`。数据行：`1.`、`2.`、`...` 三个空行，最后一个 `Last.`，其 `Purpose of Frame` 已预填 `HTTP reply`。
- **讲解**：这张表本身就是答题提纲，三处细节都在提示怎么答。第一，MAC 列**没有** "(if applicable)"，说明每个以太网帧都有源/目的 MAC，永远不能空；IP 列有 "(if applicable)"，就是在提醒 ARP 帧里没有 IP 首部，那两格要写 `-`——这是本题最常见的失分点。第二，行号从 `1.`、`2.` 一路到 `...`、`Last.`，没有给固定行数，意思是"发一帧或收一帧就记一行"，不是"每个协议记一行"，所以 TCP 握手要占三行。第三，`Last.` 预填 `HTTP reply`，等于告诉你终点在哪：序列一定以"收到 HTTP 响应"结束，前面必然是 ARP、DNS、TCP 三组准备动作。
- **考点·易错**：
  - 问"ARP 帧的 IP 两格填什么"→ `-`（没有 IP 首部，协议栈根本没走到网络层）。
  - 问"为什么 MAC 列没有 if applicable"→ 以太网帧必有 MAC；IP 只在有 IP 数据报时才有。
  - 问"表的最后一行是什么"→ HTTP reply（含网页的那一帧）。
  - 易错：把 DNS 请求与应答挤成一行；把三次握手写成一行"TCP connection"；行数按"协议数"而非"帧数"算。

### P39 ADSL modem 的四个角色（页脚 40）

- **页面类型**：要点列表（答案 (a)）。
- **页面内容**：四条：`DHCP server`——configure host with IP address, subnet mask, etc.；`DNS server`——resolve domain name to corresponding IP address；`Default gateway`——forward packets to outside networks not directly reachable by the host；`NAT`——enable host to use private IP address by translating it to public IP address and vice versa。页脚小字 `Understanding Internet`。
- **讲解**：一台家用 ADSL modem 实际是"调制解调器 + 路由器 + 交换机 + 小型服务器"的合体，本页只挑出与本题有关的四个角色。四者的共同目标是：让"只有一条上行链路、通常只有一个公网地址"的家庭网，表现得像一台能正常上网的 Internet 主机。分工可以按问题的顺序记：**我怎么有地址**（DHCP）→ **名字怎么变成地址**（DNS）→ **出网段的包交给谁**（默认网关）→ **私网地址怎么在公网上往返**（NAT）。三个高频追问的答案也在这里定下来：
  1. **DNS 查询为什么发给 modem？** 因为 Figure 1b 里 `DNS Server: 192.168.1.254`，就是 modem 自己的地址；主机没有任何其他解析器可用，modem 充当 DNS 代理/缓存，替主机向外部 DNS 递归查询，再把结果回给主机。
  2. **HTTP 请求帧的目的 MAC 为什么是 modem 而不是服务器？** 因为 `155.69.6.163` 不在 `192.168.1.0/24` 内，主机按"远程目的地"处理，把包交给默认网关 `192.168.1.254`；以太网帧只能在一个网段内交付，所以目的 MAC 必须是**下一跳**（网关）的 MAC。目的 IP 仍是 `155.69.6.163`，端到端不变——MAC 逐跳改、IP 不改，是整道题的主轴。
  3. **NAT 在出/入方向各改什么？** 出方向：把源 IP `192.168.1.68` 与源端口改写成 modem 的公网 IP 与一个新端口（并重算校验和）；入方向：把目的 IP/端口改回 `192.168.1.68` 与原端口。两个方向都**不改 MAC**——MAC 只在本链路有意义，NAT 是网络层/传输层的事。
- **考点·易错**：
  - 问"modem 的角色"→ 四个都要答（DHCP server、DNS server、default gateway、NAT），少一个就少一分。
  - 问"每个角色的依据"→ 分别对应 ipconfig 的 DHCP Server、DNS Server、Default Gateway 三行，加上私网/公网地址并存这一事实。
  - 问"NAT 改什么"→ 只改 IP 与端口（及校验和），不改 MAC、不改应用数据。
  - 易错：只答"路由器"或"调制解调器"这种笼统说法；把 DNS 服务器说成"运营商 DNS"（本题配置的是 modem 自己）。

### P40 九帧答案（1–4）：ARP 与 DNS（页脚 41）

- **页面类型**：答案表（前四帧）。
- **页面内容**：

  | Frame | MAC Source | MAC Destination | IP Source | IP Destination | Purpose of Frame |
  |---|---|---|---|---|---|
  | 1. | 00-23-26-AA-AA-AA | FF-FF-FF-FF-FF-FF | - | - | ARP request for 192.168.1.254 |
  | 2. | 00-24-17-BB-BB-BB | 00-23-26-AA-AA-AA | - | - | ARP reply |
  | 3. | 00-23-26-AA-AA-AA | 00-24-17-BB-BB-BB | 192.168.1.68 | 192.168.1.254 | DNS request for www.cityu.edu.hk |
  | 4. | 00-24-17-BB-BB-BB | 00-23-26-AA-AA-AA | 192.168.1.254 | 192.168.1.68 | DNS reply 155.69.6.163 |

- **讲解**：为什么第一帧是 ARP 而不是 DNS：DNS 查询要装进以太网帧才能发出去，而发帧必须先填目的 MAC，主机的 ARP 缓存初始为空，所以只能先广播问"谁是 192.168.1.254"。为什么问的是 `192.168.1.254` 而不是别的地址：本题的默认网关与 DNS 服务器是同一台设备、同一个 IP，一次 ARP 同时解决"发给网关"和"发给 DNS"两件事——这也是为什么 9 帧里只有一对 ARP，而不是两对。帧 1 的目的 MAC 是全 F 广播，帧 2 由 modem 单播回自己的 MAC，两帧的 IP 格都是 `-`，因为 ARP 直接封装在以太网里、没有 IP 首部。帧 3 的 IP 目的是 `192.168.1.254`（DNS 服务器地址），不是 `155.69.6.163`——主机此刻还不知道服务器 IP，正是要靠这条查询去问；帧 4 的反向帧把答案 `155.69.6.163` 带回来，MAC 与 IP 的源/目的同时颠倒。
- **考点·易错**：
  - 问"第一帧为什么是 ARP"→ 空 ARP 缓存 + 必须先有下一跳 MAC 才能发任何帧。
  - 问"ARP 请求的目的 MAC"→ `FF-FF-FF-FF-FF-FF`（广播）。
  - 问"DNS 查询的 IP 目的"→ `192.168.1.254`；写成 `155.69.6.163` 是把"要解析的域名对应地址"与"DNS 服务器地址"混为一谈。
  - 易错：给 ARP 帧编造 IP 地址；把 DNS 应答的 MAC 方向写反（应答由 modem 发往主机）。

### P41 九帧答案（5–7）：TCP 三次握手（页脚 42）

- **页面类型**：答案表（中间三帧）。
- **页面内容**：

  | Frame | MAC Source | MAC Destination | IP Source | IP Destination | Purpose of Frame |
  |---|---|---|---|---|---|
  | 5. | 00-23-26-AA-AA-AA | 00-24-17-BB-BB-BB | 192.168.1.68 | 155.69.6.163 | TCP 3-way handshake |
  | 6. | 00-24-17-BB-BB-BB | 00-23-26-AA-AA-AA | 155.69.6.163 | 192.168.1.68 | TCP 3-way handshake |
  | 7. | 00-23-26-AA-AA-AA | 00-24-17-BB-BB-BB | 192.168.1.68 | 155.69.6.163 | TCP 3-way handshake |

- **讲解**：这三帧就是 SYN → SYN-ACK → ACK：帧 5 主机发起（`SYN`，带自己的初始序号），帧 6 服务器回应（`SYN-ACK`，确认主机序号并给出自己的序号），帧 7 主机再确认（`ACK`）。方向是"出—入—出"，所以 MAC 列也跟着"主机→modem、modem→主机、主机→modem"翻转。关键在 IP 列：三帧的源/目的**完全不变**（`192.168.1.68` ↔ `155.69.6.163`），说明 IP 是端到端的；变的只是二层。为什么握手帧的目的 MAC 也是 modem：因为服务器不在 `192.168.1.0/24` 内，主机把每一帧都交给默认网关，由网关（及其后的每台路由器）逐跳重写 MAC，直到最后一跳才写成服务器的 MAC。表里按"主机所在的家庭链路"记录，所以看到的永远是主机 MAC 与 modem MAC 这一对。
- **考点·易错**：
  - 问"三次握手的三帧方向"→ SYN（client→server）、SYN-ACK（server→client）、ACK（client→server）。
  - 问"帧 6 的 MAC 源是谁"→ modem（帧从上行方向进来，由 modem 转发给主机）；不要写服务器 MAC——主机根本不知道服务器 MAC。
  - 问"三帧的 IP 地址变不变"→ 不变，端到端地址始终是 `192.168.1.68` 与 `155.69.6.163`。
  - 易错：把握手写成两帧（漏 ACK）；把 SYN-ACK 的 IP 方向写反；以为 NAT 会改握手帧的 MAC。

### P42 九帧答案（8–9）与完整帧表（页脚 43）

- **页面类型**：答案表（最后两帧）+ 全表汇总。
- **页面内容**：

  | Frame | MAC Source | MAC Destination | IP Source | IP Destination | Purpose of Frame |
  |---|---|---|---|---|---|
  | 8. | 00-23-26-AA-AA-AA | 00-24-17-BB-BB-BB | 192.168.1.68 | 155.69.6.163 | HTTP request |
  | 9. | 00-24-17-BB-BB-BB | 00-23-26-AA-AA-AA | 155.69.6.163 | 192.168.1.68 | HTTP reply |

  完整九帧（题目 (b) 的最终答案）：

  | 序号 | MAC 源 | MAC 目的 | IP 源 | IP 目的 | 作用 |
  |---|---|---|---|---|---|
  | 1 | 00-23-26-AA-AA-AA | FF-FF-FF-FF-FF-FF | - | - | ARP 请求：谁是 192.168.1.254 |
  | 2 | 00-24-17-BB-BB-BB | 00-23-26-AA-AA-AA | - | - | ARP 应答：给出 192.168.1.254 的 MAC |
  | 3 | 00-23-26-AA-AA-AA | 00-24-17-BB-BB-BB | 192.168.1.68 | 192.168.1.254 | DNS 查询 www.cityu.edu.hk |
  | 4 | 00-24-17-BB-BB-BB | 00-23-26-AA-AA-AA | 192.168.1.254 | 192.168.1.68 | DNS 应答：155.69.6.163 |
  | 5 | 00-23-26-AA-AA-AA | 00-24-17-BB-BB-BB | 192.168.1.68 | 155.69.6.163 | TCP 三次握手（SYN） |
  | 6 | 00-24-17-BB-BB-BB | 00-23-26-AA-AA-AA | 155.69.6.163 | 192.168.1.68 | TCP 三次握手（SYN-ACK） |
  | 7 | 00-23-26-AA-AA-AA | 00-24-17-BB-BB-BB | 192.168.1.68 | 155.69.6.163 | TCP 三次握手（ACK） |
  | 8 | 00-23-26-AA-AA-AA | 00-24-17-BB-BB-BB | 192.168.1.68 | 155.69.6.163 | HTTP 请求 GET / |
  | 9 | 00-24-17-BB-BB-BB | 00-23-26-AA-AA-AA | 155.69.6.163 | 192.168.1.68 | HTTP 应答 200 OK + HTML |

- **讲解**：帧 8 是 `GET / HTTP/1.1` 加 `Host: www.cityu.edu.hk`，帧 9 是 `200 OK` 加 HTML 正文。对比帧 5 与帧 8 会发现两行的 MAC、IP 六格完全一样——从二层和三层看，它们都是"主机发往网关、目的地是服务器"的普通数据帧，区别只在上层：帧 5 的 TCP 首部是 SYN 标志、没有应用数据，帧 8 的 TCP 载荷里是 HTTP 请求，所以表里只能靠 Purpose 区分，这也是命题人考"你是否真的懂分层"的地方。整道题的规律可以压成一句话：**主机发出的每一帧，目的 MAC 都是 modem（`00-24-17-BB-BB-BB`）；只有 DNS 那两帧的 IP 目的地是 modem（`192.168.1.254`），其余帧的 IP 目的地都是服务器（`155.69.6.163`）**。至于 NAT：出方向把源 IP `192.168.1.68` 与源端口换成公网地址与新端口，入方向把目的地址换回 `192.168.1.68` 与原端口；因此帧 9 在 Internet 侧的目的 IP 其实是 modem 的公网地址，表里写 `192.168.1.68` 是"家庭链路上、NAT 转换之后"的视角。
- **考点·易错**：
  - 问"HTTP 请求帧与 SYN 帧有何不同"→ 二层/三层完全相同，区别在 TCP 标志位与应用数据（Purpose 不同）。
  - 问"哪一个帧的 IP 目的地不是服务器"→ 帧 3、4（DNS），目的地是 `192.168.1.254`。
  - 问"入方向帧的 IP 目的为什么是私网地址"→ 已经过 NAT 翻译，处于家庭链路上；Internet 侧看到的是公网地址。
  - 易错：把 HTTP 请求的 IP 目的写成 `192.168.1.254`；把帧 9 的作用写成"TCP ACK"；忘记 DNS 用的是 UDP（没有握手帧）。

### P43 TLS：给 HTTP 加一层安全（页脚 44）

- **页面类型**：要点列表（三组）+ 标题 `HTTPS and TLS`。
- **页面内容**：`Vanilla TCP & UDP sockets`：no encryption；cleartext passwords sent into socket。`Transport Layer Security (TLS)`：provides encrypted TCP connections；data integrity；end-point authentication。`TLS implemented in application layer`：apps use TLS libraries, that use TCP in turn；cleartext sent into "socket" traverse Internet encrypted。
- **讲解**：没有 TLS 时，应用写进 socket 的就是明文，口令、Cookie、页面内容沿着路径（Wi-Fi、ISP、代理）谁都能看、也谁都能改。TLS 在**应用与 TCP 之间**插一层：应用照旧把明文交给"安全 socket"（TLS 库提供的接口），TLS 负责三件事——**加密**（防窃听）、**完整性校验**（防篡改）、**端点认证**（用证书证明对面真是那个服务器，防冒充）。做完这三件事，TLS 把密文交给 TCP 去传，所以要点里那句"明文送进 socket、跨越 Internet 时是加密的"要这样理解：明文只存在于应用与 TLS 库之间，出了主机已经是密文；socket 这个 API 在应用眼里没变，变的是它下面多了一层。TLS 虽然在功能上像传输层安全，但它是**用应用层库实现的**（不属于 OS 内核的 TCP/IP 栈），所以叫"application layer"实现。HTTPS 就是 HTTP over TLS：HTTP 报文一个字不改，整体套进 TLS 连接里（补充：HTTPS 默认端口 443，课件未写）。
- **考点·易错**：
  - 问"TLS 提供哪三个性质"→ 加密、数据完整性、端点认证，三个都要答。
  - 问"TLS 实现在哪一层"→ 应用层（用库实现），跑在 TCP 之上；不要答"传输层协议"。
  - 问"HTTPS 是什么"→ HTTP over TLS（HTTP 报文套在 TLS 里），不是新协议。
  - 易错：说 TLS 取代 TCP；说 TLS 提供不可否认性/抗重放（课件没有）；以为"送进 socket 的是明文"就等于不安全（加密发生在 TLS 库内、出主机前）。

## 本讲小结

| 要点 | 必须能背/能算 |
|---|---|
| HTTP 的定位 | 应用层协议，跑在 TCP 上，服务器知名端口 80；报文只有 request / response 两种 |
| 非持久 HTTP | 每对象一条 TCP 连接；每对象 2 RTT（1 建连 + 1 请求/响应）+ 传输时间；N 个对象 N 条连接 |
| 持久 HTTP | HTTP/1.1 默认，一条连接多个请求/响应；`keep-alive` 维持、`close` 关闭；限同一服务器 |
| 请求报文 | 请求行（方法 空格 URL 空格 版本）+ 首部行 + 空行 + 实体主体 |
| 响应报文 | 状态行（版本 空格 码 空格 短语）+ 首部行 + 空行 + body |
| 分界标记 | 空行 = `CRLF CRLF`；请求里表示"报文结束"，响应里表示"内容开始" |
| 四个方法 | GET（数据在 URL 的 `?` 后）、POST（entity body）、HEAD（只取首部）、PUT（上传/整体替换） |
| 五个状态码 | 200 成功、301 永久移动（Location）、400 报文不可解、404 文档不存在、505 版本不支持 |
| socket | 应用与 OS 的边界；以下（TCP/IP）由 OS 实现，以上由应用开发者实现 |
| 手工 HTTP 客户端 | `new Socket` 建 TCP → 手写 `\r\n` 报文 → 读到 `-1` → 用 `ISO_8859_1` 找 `\r\n\r\n` → body 从 `end+4` 起按 UTF-8 解 |
| ADSL 九帧 | ARP×2 → DNS×2 → TCP 三次握手×3 → HTTP 请求/应答×2 |
| 地址规律 | 目的 MAC 永远是网关（modem）；目的 IP 除 DNS 外都是服务器；MAC 逐跳改、IP 端到端不变 |
| NAT | 出方向改源 IP:端口为公网，入方向改目的 IP:端口为私网；不改 MAC |
| TLS | 加密 + 完整性 + 端点认证；应用层库实现，跑在 TCP 上；HTTPS = HTTP over TLS |

**考前速记**：

1. HTTP = 应用层、TCP、端口 80；WWW 是应用，不是协议。
2. 非持久每对象 2 RTT、N 个对象 N 条连接；持久 1.1 一条连接跑到底，省的是握手不是往返。
3. 两种报文都是"首行 + 首部 + 空行 + 主体"，空行是唯一分界（`\r\n\r\n`）。
4. GET 参数在 URL、POST 在主体、HEAD 只要首部、PUT 整体覆盖。
5. 301 看 Location，404 是没这个文档，400 是报文坏了，505 是版本不对。
6. 空缓存访问网页 = 9 帧：ARP 2、DNS 2、TCP 3、HTTP 2；主机发出的帧目的 MAC 全是网关。
7. NAT 只改 IP 与端口、不改 MAC；IP 端到端不变，MAC 逐跳变。
8. TLS 三件事：加密、完整性、认证；应用层库、跑在 TCP 上；HTTPS = HTTP over TLS。

> 课件问题：
> 1. **页脚偏移**：p26–p34 页脚与 PDF 页码一致，p35–p43 页脚 = PDF 页码 + 1（p35 页脚 36 … p43 页脚 44），本卷相应小节标题已括注。
> 2. **P32 缺 DELETE**：标准 HTTP 常用方法有五个（GET/POST/HEAD/PUT/DELETE），课件只列四个，DELETE（删除指定 URL 的资源）未出现。
> 3. **P33 状态码不全**：课件只给 200/301/400/404/505，没有常见的 304 Not Modified 与 500 Internal Server Error；复习提纲若提到 304/500，属课件外内容。
> 4. **P30 格式图未画实体主体**：请求报文格式块止于空行，而 P32 明确说 POST 的数据在 entity body，两页需自行拼接（空行之后才是主体）。
> 5. **P43 标题与内容不匹配**：标题是 `HTTPS and TLS`，正文只讲 TLS 与"明文进 socket、出网加密"，没有给出 HTTPS 的定义与端口；HTTPS = HTTP over TLS、端口 443 属补充内容。
> 6. **P35 代码取参方式**：`System.getProperty("host", ...)` 与 `Integer.getInteger("port", 80)` 读的是 JVM 系统属性（需 `-Dhost=...`），不是 `main` 的命令行参数；照抄运行只会使用默认值 `www.cityu.edu.hk:80`。
> 7. **P42 入方向 IP 是 NAT 后的视角**：帧 9 的目的 IP 写成 `192.168.1.68`，是家庭链路上 NAT 转换后的地址；课件未说明 Internet 侧该帧的目的地址其实是 modem 的公网地址。
> 8. **P37 与 P40–P42 的地址口径**：主机 `192.168.1.68`、modem `192.168.1.254`、服务器 `155.69.6.163`；Figure 1a 中 `155.69.6.163` 标在 Web 服务器一侧，不要误读成主机地址。

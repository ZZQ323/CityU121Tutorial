# Exam+Practice Questions

I will provide feedback/answer to you if you email your answers to me.
Please make sure you go to correct room - there are four rooms, check your schedule in AIMS.

Closed book exam
- 1 A4 sheet (double side, you can put on it what you want)
- Calculator allowed (actual calculator, not a phone)

Outline of the exam (2 hours, 100 marks)
- Q1: Symmetric Encryption (25 marks)
- Q2: Public Key Cryptography and Message Integrity (26 marks)
- All message integrity (not only public key integrity mechanisms)
- Q3: Key Management and Authentication (20 marks)
- Q4: Network and Computer Security (21 marks)
- Q5: Security Engineering (8 marks)


# 【最后一课】课程核心知识体系串讲
- 安全服务与机制框架
- 安全服务包括机密性、完整性、实体认证（含数据源认证与新鲜性）、不可否认性（起源与交付）
- 安全机制涵盖对称加密、非对称加密、哈希函数、MAC、数字签名、认证协议与密钥管理
- 对称与非对称加密的核心区别
- 对称加密依赖共享密钥，安全性基于位置换与非线性混淆；块大小与密钥长度决定安全强度（如AES-128）
- 非对称加密基于数论难题（大数分解、离散对数），RSA需记忆公式，ElGamal提供语义安全，Diffie-Hellman仅用于密钥协商
- 完整性保障层级与工具选择
- 错误检测仅防意外篡改；MAC提供数据源认证但不可抵赖（因密钥共享）；数字签名结合哈希实现不可否认性
- 长消息签名前必须哈希，既提升效率又避免模数过大导致的性能问题
- 认证协议设计要素
- 实体认证需满足"仅声明者能生成的消息"与"新鲜性"两个条件
- 新鲜性可通过时间戳、逻辑时钟或Nonce实现；Nonce必须由验证方生成，声明者不能自创
- 密钥管理分类与PKI信任模型
- 密钥建立分为密钥传输（一方选定）与密钥协商（多方贡献）；密钥确认可为显式或隐式
- PKI通过CA签发证书绑定身份与公钥；已有密钥时需执行Possession Proof；信任可通过链式或网状模型传递
- 移动网络安全演进历程
- GSM（2G）引入单向认证与专有加密算法（A3/A5/A8），但加密止于基站，易受伪基站攻击
- 3G实现双向认证、分离加密与完整性密钥、采用标准算法（AES）、加密延伸至基站控制器，解决重放与中间人问题

# 考试安排与备考策略指导

- 考试时间与场地要求
- 考试定于 12月16日 下午 18:30 开始，具体教室与座位号由大学分配，考生须提前确认并严格对号入座
- 坐错位置可能导致他人无法入座，影响考试秩序
- 允许携带材料与笔记使用建议
- 仅允许携带一张双面A4纸作为cheat sheet，内容不限，可打印（最小5号字体）或手写
- 课件中标注"important"的幻灯片为核心考点，需重点掌握；标注"for reference only"的内容理解即可，无需死记细节
- 答题策略与评分弹性
- 建议先答简单题，避免在难题上过度耗时；答题顺序无强制要求
- 所有题目必须作答，即使不确定也应写出相关概念；空白卷无法给予任何分数，部分正确表述可能获得酌情分
- 练习题获取条件与复习支持
- Canvas上的往年练习题不提供直接答案，学生须提交个人解答尝试后，讲师才会反馈参考答案
- 复习疑问可通过邮件或面谈咨询讲师或Professor Lu，但考前一天提问可能无法及时回复，建议尽早提出
- Security Engineering题型说明
- 该题为开放式系统设计题，要求综合运用全课程知识构建可行安全方案
- 不可仅依赖单一模块（如只复习加密）备考，因某类题目难度可能突增，全面覆盖更稳妥
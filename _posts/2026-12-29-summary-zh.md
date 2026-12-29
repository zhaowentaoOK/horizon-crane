---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 从 57 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [Linux 手册页项目因缺乏资金停止维护](#item-tech-news-1) ⭐️ 9.0/10
2. [OpenSSH 10.7 发布，带来大量错误修复与抗量子密码学演进准备](#item-tech-news-2) ⭐️ 9.0/10
3. [Ansible Galaxy 官方注册表遭遇重大安全漏洞](#item-tech-news-3) ⭐️ 8.0/10
4. [检查 Claude 可疑可执行文件的开源工具引发社区隐私争议](#item-tech-news-4) ⭐️ 8.0/10
5. [物原科技发布通用物理基础模型 TensorAxiom](#item-tech-news-5) ⭐️ 8.0/10
6. [中国首部人工智能法草案提请全国人大常委会初次审议](#item-tech-news-6) ⭐️ 8.0/10
7. [Cacti 存在严重漏洞，特定 nginx 配置下可免登录创建管理员账户](#item-tech-news-7) ⭐️ 8.0/10
8. [Linux 内核提出为文件描述符附加密封机制](#item-tech-news-8) ⭐️ 7.0/10

**财经新闻**
1. [2026 年金融市场回顾](#item-finance-news-1) ⭐️ 9.0/10
2. [特朗普指责美联储并再次要求降息](#item-finance-news-2) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Linux 手册页项目因缺乏资金停止维护](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 9.0/10

Linux man-pages 项目因资金匮乏宣布不再进行维护。这一核心文档资源的停更将直接影响依赖系统手册的开发者和开源社区。

hackernews · LawnGnome · 12月28日 20:16 · [社区讨论](https://news.ycombinator.com/item?id=51093501)

**「背景」** Linux man-pages 项目长期以来依赖核心维护者和外部赞助来编写和审阅系统的核心接口文档。此前，该项目主要由 Michael Kerrisk 长期维护，随后由 Alejandro Colomar 接手并负责至今。

**「社区讨论」** 评论者对维护者的离去和项目的停止表示惋惜，并讨论了技术文档编写在行业中面临的困境以及人工智能生成文档的局限性。

<details><summary>参考链接</summary>
<ul>
<li>Linux man-pages are no longer maintained due to lack of funding | Tech Bytes</li>
<li>Linux man-pages maintenance suspended indefinitely over funding shortfall — TechNewsReel</li>

</ul>
</details>

**标签**: `#Linux`, `#Open Source`, `#Documentation`, `#Operating Systems`

---

<a id="item-tech-news-2"></a>
### [OpenSSH 10.7 发布，带来大量错误修复与抗量子密码学演进准备](https://www.openssh.org/releasenotes.html) ⭐️ 9.0/10

OpenSSH 10.7 现已发布，官方称其包含“空前数量”的错误修复。该版本标志着 OpenSSH 项目针对经典密码学（特别是有限域密码学和 256 位素域椭圆曲线密码学）不确定性的初步响应，旨在加速向后量子密码学过渡，并逐步淘汰安全裕度较低的传统算法。更新内容还包含调整压缩机制以及多项安全收紧措施。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**「背景」** 随着量子计算对传统公钥密码学构成的潜在威胁日益临近，主流安全软件与协议正逐步评估并迁移至能够抵御量子计算机攻击的抗量子密码学方案。

**「影响」** 由于该版本对密码学算法及传统算法的弃用策略进行了调整，管理员和开发者在升级至 OpenSSH 10.7 及更高版本时，需要提前评估其底层环境对新密码学标准及配置变更的兼容性。

**「社区讨论」** 社区评论员对 OpenSSH 逐步摒弃压缩机制表示赞赏，认为这消除了长期存在的关注点分离违背及潜在安全隐患。同时，有用户指出由于升级需要通信双方同步推进，新版本的全面普及可能需要较长时间。

**标签**: `#OpenSSH`, `#Security`, `#Cryptography`, `#Networking`, `#Software Releases`

---

<a id="item-tech-news-3"></a>
### [Ansible Galaxy 官方注册表遭遇重大安全漏洞](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

Ansible 官方注册表 Ansible Galaxy 遭到了重大安全攻击，攻击发生于 12 月 7 日。任何自该日起直接或通过镜像、缓存下载过相关集合的组织，都需要对下载内容的完整性进行验证。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**「背景」** Ansible Galaxy 是官方的 Ansible 集合（Collections）与角色（Roles）分发注册表，供开发者共享和下载自动化内容。其基础设施的安全对于保障软件供应链的完整性至关重要。

**「影响」** 使用 Ansible Galaxy 的组织和开发者面临供应链安全风险，必须尽快检查自 12 月 7 日以来安装的所有集合与角色及其来源。

**「社区讨论」** 评论者指出软件包管理器存储库目前面临最高风险，并分享了在 Ansible 论坛跨平台交叉发布关于如何检查已安装集合版本和来源的方法。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible’s Official Registry | LAVA</a></li>
<li><a href="https://hol.org/blog/ansible-galaxy-compromise">Ansible Galaxy compromise on 7 December 2026, collections to ...</a></li>

</ul>
</details>

**标签**: `#security`, `#ansible`, `#supply-chain`, `#devops`

---

<a id="item-tech-news-4"></a>
### [检查 Claude 可疑可执行文件的开源工具引发社区隐私争议](https://github.com/LayoutXML/Umber-Finch-check) ⭐️ 8.0/10

一个名为 Umber-Finch-check 的开源 GitHub 仓库发布了一款实用工具，用于检查用户的设备上是否存在与 Claude 相关联的加密可执行文件。该工具的出现引发了社区对相关软件是否存在未公开遥测、隐私侵犯以及潜在监管合规风险的激烈讨论。

hackernews · prototo3 · 12月28日 20:36 · [社区讨论](https://news.ycombinator.com/item?id=51093851)

**「背景」** 开源社区发布了针对 Claude Desktop 的检测脚本，用于扫描本地数据和日志以查找名为 Umber Finch 的加密模块痕迹。

**「社区讨论」** 评论区对此事的严重性看法不一。部分用户认为这种未经披露的行为可能违反了隐私政策，并预计该公司未来可能会面临欧盟的巨额罚款；而另一些用户则认为这与常见的应用程序“电话回家”式遥测数据收集类似，对引发如此大的愤怒表示不解。

<details><summary>参考链接</summary>
<ul>
<li>Open-source script checks whether Claude… · Deniz Genc</li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#security`, `#privacy`, `#open source`

---

<a id="item-tech-news-5"></a>
### [物原科技发布通用物理基础模型 TensorAxiom](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973729&amp;idx=1&amp;sn=11ca1b0841fff15d52e1b66ada2c5e07) ⭐️ 8.0/10

TensorWorld 物原科技近期发布了通用物理基础模型 TensorAxiom。该模型经过超一亿个仿真样本预训练，覆盖 12 个领域、30 项仿真任务，仿真速度最高可达传统数值求解器的 1000 倍。在官方公布的实验中，AI 在 5 分 54 秒内完成了 12 轮汽车气动优化，整车压差阻力预测值降低 16.19%，经 OpenFOAM 复核的总阻力降幅为 14.89%。

rss · 量子位 · 12月28日 03:36

**「物理场计算与通用泛化难题」** 传统工业仿真依赖计算流体力学等数值求解器，单次高保真仿真往往需要消耗大量算力和时间，而此前基于神经网络的物理场加速模型大多仅服务于单一物理场。物原科技此前通过 Transolver 系列及 GeoPT 研究尝试解决复杂几何与升维预训练问题，但跨控制方程的泛化能力仍是制约多领域通用仿真的主要瓶颈。

**标签**: `#artificial intelligence`, `#machine learning`, `#simulation`, `#hardware`, `#physics foundation model`

---

<a id="item-tech-news-6"></a>
### [中国首部人工智能法草案提请全国人大常委会初次审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

《中华人民共和国人工智能法（草案）》于 12 月 28 日提请十四届全国人大常委会第二十六次会议初次审议。该草案共 6 章 81 条，从发展、治理及国际合作等方面作出规定，明确要求建立人工智能协调机制、全生命周期安全风险防治体系以及分级分类治理机制，并对未履行安全义务的行为设定了法律责任。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 在此之前，中国针对生成式人工智能服务及深度合成等特定技术领域出台过相关部门规章和规范性文件，但尚未建立统一的全国性人工智能专门法律。随着人工智能技术的快速演进与广泛应用，行业监管和制度建设面临更高要求。

**「影响」** 该法案正式通过后，将为国内人工智能的研发、行业应用和安全监管提供统一的法律依据，相关企业和机构需要依据分级分类治理机制调整合规体系。

**标签**: `#artificial intelligence`, `#ai governance`, `#regulation`, `#policy`, `#china`

---

<a id="item-tech-news-7"></a>
### [Cacti 存在严重漏洞，特定 nginx 配置下可免登录创建管理员账户](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

网络监控工具 Cacti 被曝出一个严重漏洞，影响 1.2.0 至 1.2.31 版本，CVSS 评分高达 9.8。在 nginx 未先检查文件是否存在就将请求直接交由 PHP-FPM 的特定配置下，未授权的攻击者可以利用公开的概念验证代码免登录创建永久管理员账户。截至目前官方尚未发布修复版本，但安全公告已提供限制访问、添加文件存在检查或设置 cgi.fix\_pathinfo=0 等临时缓解措施。

telegram · zaihuapd · 12月28日 13:57

**「背景」** Cacti 是一款广泛使用的开源网络监控和图形化报告工具，通常基于 LAMP 或 LEMP 技术栈部署。当 Web 服务器在处理请求时对路径解析和文件存在性的验证不够严密，常常会引发类似的未授权访问或权限绕过漏洞。

**「影响与建议」** 使用受影响版本的 Cacti 且采用特定 nginx 配置的组织面临完全失陷的风险。系统管理员应尽快排查 Web 服务器配置，实施安全公告中的缓解建议，并仔细审查现有的管理员账户和 SNMP 字符串。

**标签**: `#security`, `#vulnerability`, `#cacti`, `#nginx`, `#sysadmin`

---

<a id="item-tech-news-8"></a>
### [Linux 内核提出为文件描述符附加密封机制](https://lwn.net/Articles/1114754/) ⭐️ 7.0/10

Linux 开发者 Josef Bacik 提出了一项内核机制，允许文件描述符的持有者为其附加“密封（seals）”。该机制旨在当文件描述符在进程间传递时，限制接收方对其执行的动作和访问模式，以解决传统文件描述符传递时权限过大的问题。目前该方案处于提案阶段，尚未最终并入主线内核。

rss · LWN.net · 12月28日 16:15

**「背景」** 通常情况下，进程拥有文件 descriptors 后不仅可以进行读写，还可以通过重新打开、ioctl 调用或重新绑定套接字等方式执行广泛的操作。当把文件 descriptor 传递给其他进程时，创建者往往无法完全信任接收方不会滥用这些扩展能力。

**「影响」** 如果该机制最终被内核采纳，开发者在编写需要进行权限隔离和安全沙箱的 Linux 应用时，将能够更精细地控制跨进程传递的文件描述符权限。

**标签**: `#Linux kernel`, `#Security`, `#File descriptors`, `#Operating systems`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [2026 年金融市场回顾](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 9.0/10

2026 年全球金融市场经历了剧烈波动，标普 500 指数在 10 月 6 日触及 7,818.93 点的纪录高位，而美联储则在 9 月转向收紧货币政策，将基准利率上调至 4.00%至 4.25%的目标区间。

rss · CNBC Finance · 12月28日 17:31

**「背景」** 这一年的市场走势受到人工智能投资热潮、2 月爆发的伊朗战争引发的能源供应中断，以及持续高企的通货膨胀等多重因素的深刻影响。

**标签**: `#Federal Reserve`, `#Artificial Intelligence`, `#Oil and Gas`, `#S&amp;P 500`, `#Geopolitics`

---

<a id="item-finance-news-2"></a>
### [特朗普指责美联储并再次要求降息](https://www.cnbc.com/2026/12/28/trump-fed-rates-inflation-warsh.html) ⭐️ 8.0/10

美国总统唐纳德·特朗普将美联储称为美国“最危险的敌人”，并重申其降低借贷成本的要求。此前美联储在 2026 年 12 月 9 日的会议上将联邦基金利率目标区间上调了 25 个基点，达到 4%至 4.25%的实际水平。

rss · CNBC Finance · 12月28日 14:33

**「背景」** 美联储作为独立管理美国货币政策的中央银行，在 11 月通胀率录得 3.7%且高于 2%的目标水平后选择加息，这引发了行政部门对其降息政策的持续施压。

**「影响」** 行政首脑与独立中央银行之间的公开冲突可能会影响市场对未来货币政策走向的预期，并引发外界对中央银行政策独立性的关注。

**标签**: `#Federal Reserve`, `#Interest Rates`, `#Monetary Policy`, `#Inflation`, `#U.S. Economy`

---
{% endraw %}

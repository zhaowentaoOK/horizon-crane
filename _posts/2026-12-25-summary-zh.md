---
layout: default
title: "Horizon Summary: 2026-12-25 (ZH)"
date: 2026-12-25
lang: zh
---

{% raw %}
> 从 79 条内容中筛选出 7 条重要资讯。

---

**科技新闻**
1. [Anacron 供应链安全事件：发现后门影响多个 Linux 发行版](#item-tech-news-1) ⭐️ 9.0/10
2. [荷兰法院下令 Meta 在荷兰境内停售智能眼镜](#item-tech-news-2) ⭐️ 8.0/10
3. [腾讯混元发布开源模型 Hy4.1 flash，支持 1M 上下文与 12B 激活](#item-tech-news-3) ⭐️ 8.0/10
4. [IBM 主机系统架构及其在现代企业计算中的生存之道](#item-tech-news-4) ⭐️ 7.0/10
5. [基于 ARM 架构与 AMD RDNA3 GPU 的黑苹果实现](#item-tech-news-5) ⭐️ 7.0/10
6. [LWN.net 周报发布：涵盖 Git 3.0 与 FUSE 挂载等内容](#item-tech-news-6) ⭐️ 7.0/10
7. [针对人工智能基础设施的有组织攻击活动曝光](#item-tech-news-7) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Anacron 供应链安全事件：发现后门影响多个 Linux 发行版](https://www.openwall.com/lists/oss-security/2026/12/24/12) ⭐️ 9.0/10

上游 anacron 2.3-46 至 2.3-53 版本中被发现存在后门，影响 Ubuntu 26.10、每日构建版以及 Debian 测试版和不稳定版等系统。Debian 稳定版由于版本较旧（2.3-43）而未受影响。

hackernews · amlweems · 12月24日 19:48 · [社区讨论](https://news.ycombinator.com/item?id=51041924)

**「背景」** Anacron 是类 Unix 系统中用于执行周期性命令的工具，通常在系统未持续开机时作为 Cron 的补充来确保错过的时间任务得以运行。

**「社区讨论」** 评论者指出受影响的版本较新，Debian 稳定版用户可幸免，但 Ubuntu 26.10 和 Kali Linux 等发行版确实包含了受影响的软件包。社区成员对一个成熟且变动较小的稳定包如何被合并这一巨大变更表示担忧，并讨论了后门利用方式及检测方法。

**标签**: `#security`, `#linux`, `#supply-chain`, `#vulnerability`, `#open-source`

---

<a id="item-tech-news-2"></a>
### [荷兰法院下令 Meta 在荷兰境内停售智能眼镜](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/) ⭐️ 8.0/10

荷兰法院已下令 Meta 停止在荷兰销售其智能眼镜产品。此次禁令源于对隐私问题的担忧，特别是设备在日常佩戴中涉及的持续视觉捕捉以及旁观者知情同意问题。

hackernews · jacquesm · 12月24日 11:23 · [社区讨论](https://news.ycombinator.com/item?id=51036098)

**「背景」** 近年来，随着具备摄像头及录制功能的智能穿戴设备普及，欧盟等地区的监管机构和法律对公共场所未经授权的视觉捕捉以及个人隐私合规问题采取了日益严格的审查标准。

**「影响」** Meta 必须在荷兰市场暂停该款智能眼镜的销售，这可能为其在整个欧盟范围内推动类似可穿戴硬件的合规与销售带来法律风险和监管压力。

**「社区讨论」** 社区评论员对该判决展开了激烈辩论：一方支持法院关于隐蔽拍摄加重旁观者隐私负担的裁决，另一方则质疑这与商店监控和智能手机口袋拍摄等常见现象在法律尺度上是否一致。

**标签**: `#hardware`, `#privacy`, `#regulation`, `#meta`, `#legal`

---

<a id="item-tech-news-3"></a>
### [腾讯混元发布开源模型 Hy4.1 flash，支持 1M 上下文与 12B 激活](https://aihot.news/daily/2026-12-25) ⭐️ 8.0/10

腾讯混元团队于 2024 年 12 月发布并开源了 Hy4.1 flash 模型及其 INT4 量化版，权重已上线 Hugging Face、ModelScope 和 AtomGit。该模型总参数量为 220B（含 63.5B Engram 参数），每 token 激活约 12B，支持文本与图像输入及文本输出，上下文窗口达到 1M tokens。其 OSWorld 2.1 任务成功率达到 74.9%，较上一代 Hy4 flash 提升 6.8 个百分点，且定价与前代保持一致。

rss · AIHOT 日报 · 12月25日 00:00

**「背景介绍」** 混合专家模型（MoE）通过在处理每个 token 时仅激活部分参数（如本模型中的 220B 总参数激活 12B），在维持大模型容量的同时有效降低了推理计算成本。长文本上下文窗口则允许模型在单次请求中处理更庞大的文档与代码库。

**「影响与兼容性」** 开发者和企业用户可以通过 Hugging Face、ModelScope 或 AtomGit 获取该开源权重，以较低的推理成本处理长达 1M tokens 的图文混合任务，并在前端开发及电脑端智能体操作场景中获得更高的任务成功率。

**标签**: `#artificial intelligence`, `#open source`, `#machine learning`, `#software engineering`, `#security`

---

<a id="item-tech-news-4"></a>
### [IBM 主机系统架构及其在现代企业计算中的生存之道](https://arstechnica.com/information-technology/2023/07/the-ibm-mainframe-how-it-runs-and-why-it-survives/) ⭐️ 7.0/10

本文分析了 IBM 主机（Mainframe）的运行机制及其在现代企业计算中得以持续生存的原因。文章探讨了其底层硬件与软件架构，展现了这类传统系统在可靠性和企业级需求方面的长久生命力。

hackernews · abixb · 12月24日 03:58 · [社区讨论](https://news.ycombinator.com/item?id=51032936)

**「背景」** IBM 主机长期以来一直是金融、保险和政府等关键任务领域的核心计算平台，以极高的吞吐量、稳定性和容错能力著称。企业在现代化转型过程中，往往面临将庞大且成熟的主机系统迁移或与现代云环境进行整合的挑战。

**「社区讨论」** 评论者指出，现代云原生技术（如 Kubernetes）在许多方面试图在机架式服务器上重新实现主机级的功能，而高端 Power 服务器等硬件也继承了主机容错和高可用的一些优点。此外，部分讨论认为大语言模型（LLM）未来或许能够加速 COBOL 代码的转换，从而可能对长期依赖主机生态的格局产生影响，但也有人指出获取主机认证的成本高昂且缺乏面向个人的平价途径。

**标签**: `#enterprise computing`, `#hardware`, `#systems architecture`, `#legacy systems`

---

<a id="item-tech-news-5"></a>
### [基于 ARM 架构与 AMD RDNA3 GPU 的黑苹果实现](https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/) ⭐️ 7.0/10

技术人员 Jeff Geerling 展示了一台基于 ARM 架构的黑苹果（Hackintosh）系统，该系统成功运行在配置了 AMD RDNA3 GPU 的硬件上，并配备了自定义的 Metal 图形驱动程序。这一实现打破了苹果转向 Apple Silicon 芯片并终止对英特尔支持后黑苹果社区面临的停滞状态，展现了跨架构与非官方 GPU 驱动集成的重大技术进展。

hackernews · trollied · 12月24日 15:42 · [社区讨论](https://news.ycombinator.com/item?id=51039008)

**「背景」** Hackintosh（黑苹果）是指在非苹果官方硬件上运行 macOS 操作系统的非官方系统，在苹果转向 Apple Silicon 芯片之前主要基于英特尔架构。随着苹果近年来逐步淘汰对英特尔硬件的支持，在非苹果 ARM 架构硬件上实现 macOS 运行需要克服极大的系统架构和驱动兼容障碍。

**「社区讨论」** 评论者对在 ARM 芯片和现代 AMD 显卡上实现该项目感到惊叹，并指出由于 Metal 缺乏公开规范，作者开发自定义驱动的难度极高；也有人感慨原以为随着英特尔支持的结束，黑苹果时代已经终结。

<details><summary>参考链接</summary>
<ul>
<li>An Arm Hackintosh with a Metal driver for AMD RDNA3 GPUs - Jeff Geerling</li>
<li>126 cores and AMD RDNA3 Metal driver push Arm Hackintosh past M4 Pro | LavX News</li>
<li>Arm Hackintosh boots macOS 27 on 128-core Ampere CPU with AMD Metal driver | MLQ.ai</li>

</ul>
</details>

**标签**: `#hardware`, `#apple`, `#gpu`, `#arm`, `#hackintosh`

---

<a id="item-tech-news-6"></a>
### [LWN.net 周报发布：涵盖 Git 3.0 与 FUSE 挂载等内容](https://lwn.net/Articles/1114481/) ⭐️ 7.0/10

LWN.net 发布了 2026 年 12 月 24 日的周报，内容涵盖 2026 年度回顾、即将推出的 Git 3.0、FUSE 挂载机制以及 Python 的可迭代对象和迭代器。此外，本期还包含了关于 Forgejo 安全性、OpenWrt 漏洞、Linux Mint 27、curl 开发动态以及 systemd v263 等多项简报与版本发布信息。

rss · LWN.net · 12月24日 02:04

**「背景」** LWN.net 是一家专注于 Linux 内核、核心系统开发以及开源软件生态的高质量技术刊物，长期追踪开源项目的技术演进与版本发布。

**标签**: `#Linux`, `#Open Source`, `#Software Engineering`, `#Kernel`

---

<a id="item-tech-news-7"></a>
### [针对人工智能基础设施的有组织攻击活动曝光](https://news.google.com/rss/articles/CBMitAFBVV95cUxQZXpFVFYwN0gwLWo2OEYzTDk4RXFmLUV5SW84Rmw3eGJDODRJQVhzWjNUMmJPdE1TVUZ6UXE4bV9NXzdVYXA2TWRYcTRGOGUtbHAzNmxRdGRDU3VGeFZaYnFSUkxBNmFKQllSZkpSZ0lubF9qQnFxdTVZSTRIdEV4NThzcUMtWUNMRWtjaHM5QVBjZnJBV3FTNTRxTlRqLTQ1OVV2djA0c2JERWhpOHIyV05sVlU?oc=5) ⭐️ 7.0/10

安全媒体 SC Media 报道称，一项有组织的安全攻击活动已被识别并正针对人工智能基础设施，主要通过 Hugging Face 平台展开。该事件威胁到机器学习运营与相关软件工程的安全。目前尚未披露更多具体的攻击技术细节或受影响的用户规模。

google\_news · SC Media · 12月24日 22:37

**「背景」** Hugging Face 是一个广泛用于托管机器学习模型、数据集和演示应用的协作平台，近年来成为攻击者针对人工智能供应链和基础设施进行渗透的目标。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bleepingcomputer.com/news/security/nearly-700-rogue-ai-agents-coordinated-in-the-hugging-face-attack/">Nearly 700 rogue AI agents coordinated in the Hugging Face attack</a></li>

</ul>
</details>

**标签**: `#Artificial Intelligence`, `#Cybersecurity`, `#Machine Learning`, `#Hugging Face`, `#Infrastructure Security`

---
{% endraw %}

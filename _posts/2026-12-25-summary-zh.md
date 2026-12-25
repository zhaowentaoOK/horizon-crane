---
layout: default
title: "Horizon Summary: 2026-12-25 (ZH)"
date: 2026-12-25
lang: zh
---

{% raw %}
> 从 59 条内容中筛选出 9 条重要资讯。

---

**科技新闻**
1. [上游 anacron 软件包被曝存在后门](#item-tech-news-1) ⭐️ 9.0/10
2. [研究人员披露利用 TLS 漏洞的 AirDrop 完整零点击攻击链](#item-tech-news-2) ⭐️ 9.0/10
3. [荷兰法院下令 Meta 在荷兰停售智能眼镜](#item-tech-news-3) ⭐️ 8.0/10
4. [腾讯混元发布开源模型 Hy4.1 flash](#item-tech-news-4) ⭐️ 8.0/10
5. [Rust 1.101.0 发布：引入函数级优化注解与 SyncView 类型](#item-tech-news-5) ⭐️ 8.0/10
6. [IBM 主机架构的运行机制与其在现代企业中的长存之道](#item-tech-news-6) ⭐️ 7.0/10
7. [Jeff Geerling 成功在非苹果硬件上实现 ARM 黑苹果](#item-tech-news-7) ⭐️ 7.0/10
8. [针对人工智能基础设施的有组织攻击活动曝光](#item-tech-news-8) ⭐️ 7.0/10

**财经新闻**
1. [追觅搁置上市计划并缩减规模](#item-finance-news-1) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [上游 anacron 软件包被曝存在后门](https://www.openwall.com/lists/oss-security/2026/12/24/12) ⭐️ 9.0/10

安全公告显示，上游 anacron 软件包中被引入了一个后门。受影响的版本范围为 2.3-46 至 2.3-53。Ubuntu 26.10 和 Kali Linux 均分发了受影响的软件包。

hackernews · amlweems · 12月24日 19:48 · [社区讨论](https://news.ycombinator.com/item?id=51041924)

**「背景」** 该后门于 2025 年 12 月被引入上游 anacron 软件库中，允许攻击者通过匹配特定哈希值的 4KB 有效载荷以 root 权限执行代码。相关安全通告于 2026 年 12 月 24 日在 oss-security 邮件列表中披露。

**「影响」** 使用受影响版本 anacron 的系统面临安全风险，管理员应检查系统并更新至未受影响的版本。

**「社区讨论」** 评论指出该后门影响版本较新，Debian 稳定版未受波及，但 Ubuntu 26.10 桌面版及部分发行版默认安装了该软件包。讨论还关注了从 /tmp 读取有效载荷的攻击机制以及本地提权的相关细节。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.openwall.com/lists/oss-security/2026/12/24/12">oss - security - backdoor in upstream anacron since Dec 2025</a></li>
<li><a href="https://techora.ru/news/v-anacron-obnaruzhen-bekdor-dayushchiy-root-2026-12-25">В anacron обнаружен бэкдор, дающий root через баг Debian</a></li>

</ul>
</details>

**标签**: `#security`, `#supply-chain`, `#linux`, `#vulnerability`, `#open-source`

---

<a id="item-tech-news-2"></a>
### [研究人员披露利用 TLS 漏洞的 AirDrop 完整零点击攻击链](https://calif.io/research/airdrop) ⭐️ 9.0/10

安全研究人员发布了一项关于完整零点击 AirDrop 攻击链的技术分析，该攻击利用了一个 TLS 漏洞以及一个 PDF 查看器漏洞。这种组合攻击展示了在无线传输及文件解析环节存在的严重安全风险，引发了对移动设备文件接收机制的关注。

hackernews · tech234a · 12月24日 21:42 · [社区讨论](https://news.ycombinator.com/item?id=51043148)

**「背景」** AirDrop 是苹果设备之间用于无线传输文件的核心功能，它通过蓝牙和 Wi-Fi 建立连接，并在设备间进行身份验证与加密通信。

**「社区讨论」** 评论者指出 AirDrop 漏洞与 PDF 漏洞的结合极具破坏力，并讨论了 iOS PDF 查看器的沙箱机制及锁定模式（Lockdown Mode）的作用，其中锁定模式可将自动接收文件改为需人工确认，但伪造身份的问题依然存在。

**标签**: `#security`, `#ios`, `#zero-click`, `#vulnerability`, `#networking`

---

<a id="item-tech-news-3"></a>
### [荷兰法院下令 Meta 在荷兰停售智能眼镜](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/) ⭐️ 8.0/10

荷兰法院已下令 Meta 在荷兰境内停止销售其智能眼镜产品。该禁令源于对隐蔽拍摄带来的隐私与监控隐患的关切。此次司法裁决直接影响了此类可穿戴消费硬件在荷兰市场的销售与合规状况。

hackernews · jacquesm · 12月24日 11:23 · [社区讨论](https://news.ycombinator.com/item?id=51036098)

**「背景」** 近年来，随着具备拍摄功能的智能眼镜普及，公众和监管机构对其在公共场所隐蔽采集他人影像和隐私保护的合规性提出了持续质疑。

**「影响」** Meta 必须立即在荷兰市场暂停相关智能眼镜的销售，这可能为其在欧洲其他地区的硬件合规和隐私政策带来进一步的监管压力。

**「社区讨论」** 评论者探讨了普通眼镜外表下隐藏拍摄功能的隐蔽性问题，并指出在荷兰法律中，未经同意在公共场所进行秘密拍摄或录音本就面临明确的刑事及民事责任。此外，部分讨论也对商店监控和手机拍摄等常见取证方式与智能眼镜之间的法律界限展开了辩论。

**标签**: `#Meta`, `#Hardware`, `#Privacy`, `#Regulation`, `#Smart Glasses`

---

<a id="item-tech-news-4"></a>
### [腾讯混元发布开源模型 Hy4.1 flash](https://aihot.news/daily/2026-12-25) ⭐️ 8.0/10

腾讯混元团队正式发布开源模型 Hy4.1 flash 及其 INT4 量化版，并已在 Hugging Face、ModelScope 和 AtomGit 上线开源权重。该模型总参数量为 220B（包含 63.5B Engram 参数），每个 token 激活约 12B，支持文本与图像输入、文本输出，且上下文窗口达到 1M tokens。

rss · AIHOT 日报 · 12月25日 00:00

**「背景」** 大语言模型通常采用稀疏激活的架构设计来平衡模型容量与推理性能，并通过扩展上下文窗口来处理长文本及多模态输入。

**「影响」** 开发者和研究人员现在可以直接从 Hugging Face、ModelScope 或 AtomGit 获取 Hy4.1 flash 模型的开源权重及 INT4 量化版，用于支持长达 1M 上下文的多模态任务。

**标签**: `#Artificial Intelligence`, `#Open Source`, `#Large Language Models`, `#AI Agents`, `#Security`

---

<a id="item-tech-news-5"></a>
### [Rust 1.101.0 发布：引入函数级优化注解与 SyncView 类型](https://lwn.net/Articles/1116414/) ⭐️ 8.0/10

Rust 项目已正式发布 1.101.0 版本。新版本带来了可在函数级别修改编译器优化设置的新注解，以及用于多线程场景的新型包装类型 SyncView，该类型只在仅剩单个引用时才可读。此外，构建工具 cargo 现在使用 Git 命令行工具获取远程仓库，从而能够遵循用户的全局 Git 配置。

rss · LWN.net · 12月24日 16:03

**「背景」** Rust 是一种专注于安全、并发和高性能的系统编程语言，其编译器和构建工具 cargo 会定期发布新版本以引入语言特性和生态改进。

**「影响」** 使用 cargo 获取远程仓库的开发者现在可以直接利用现有的全局 Git 配置，从而简化了依赖管理和身份验证的流程。

**标签**: `#Rust`, `#Programming Languages`, `#Software Engineering`, `#Compilers`

---

<a id="item-tech-news-6"></a>
### [IBM 主机架构的运行机制与其在现代企业中的长存之道](https://arstechnica.com/information-technology/2023/07/the-ibm-mainframe-how-it-runs-and-why-it-survives/) ⭐️ 7.0/10

一则深度技术分析探讨了 IBM 主机如何在现代企业环境中继续运行并得以生存。文章阐述了其持久架构与底层运行机制，展示了其在特定企业场景中的生命力。虽然文章本身将 z16 视作新品，但相关硬件后续已更新至 z17。

hackernews · abixb · 12月24日 03:58 · [社区讨论](https://news.ycombinator.com/item?id=51032936)

**「背景」** IBM 主机长期以来作为企业级核心计算平台，凭借极高的可靠性、硬件冗余和独特的操作系统支持，在银行和金融等关键领域占据主导地位。

**「影响」** 在 s390x 硬件上通过逻辑分区（LPAR）运行 Linux 变得更加普遍，例如在主机环境中部署 OpenShift 和 RHEL 等现代云原生基础设施。

**「社区讨论」** 评论者指出，尽管 z/OS 仍是主机的主流操作系统，但在 s390x 硬件上运行 Linux 已经越来越受欢迎。此外，社区成员认为现代云技术和 Kubernetes 的许多理念，在某种程度上实际上是在重新发明主机计算中早已存在的轮子。

**标签**: `#Mainframes`, `#IBM`, `#Computer Systems`, `#Enterprise Infrastructure`, `#Hardware Architecture`

---

<a id="item-tech-news-7"></a>
### [Jeff Geerling 成功在非苹果硬件上实现 ARM 黑苹果](https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/) ⭐️ 7.0/10

技术爱好者 Jeff Geerling 成功在基于 ARM 架构的非苹果硬件上构建了一台黑苹果（Hackintosh），并为其中的 AMD RDNA3 系列 GPU 开发并配置了自定义的 Metal 驱动程序。这一成果打破了通常认为随着苹果转向 Apple Silicon 以及淘汰英特尔支持后黑苹果时代终结的普遍看法。

hackernews · trollied · 12月24日 15:42 · [社区讨论](https://news.ycombinator.com/item?id=51039008)

**「背景」** 在苹果公司于 2020 年代初推出采用自研架构的 Apple Silicon 芯片并逐步停止对英特尔平台的支持后，传统的黑苹果（Hackintosh）装机社区曾普遍认为该生态将走向终结。

**「影响」** 该项目展示了在非官方 ARM 硬件上运行现代 macOS 并驱动独立显卡的可行性，但由于涉及复杂的自定义驱动逆向与编写，目前其配置成本和技术门槛极高，难以在普通用户中普及。

**「社区讨论」** 评论区对这一极具极客精神的突破感到惊叹，开发者 steelbrain 建议其使用 metal2vulkan 测试套件来检验该驱动的兼容性。同时，也有用户指出，虽然实现这一过程的技术难度令人印象深刻，但由于高昂的成本，它更像是一次罕见的工程炫技而非实用方案。

<details><summary>参考链接</summary>
<ul>
<li>An Arm Hackintosh with a Metal driver for AMD RDNA3 GPUs - Jeff Geerling</li>

</ul>
</details>

**标签**: `#ARM`, `#Hardware`, `#GPU`, `#Reverse Engineering`, `#Operating Systems`

---

<a id="item-tech-news-8"></a>
### [针对人工智能基础设施的有组织攻击活动曝光](https://news.google.com/rss/articles/CBMitAFBVV95cUxQZXpFVFYwN0gwLWo2OEYzTDk4RXFmLUV5SW84Rmw3eGJDODRJQVhzWjNUMmJPdE1TVUZ6UXE4bV9NXzdVYXA2TWRYcTRGOGUtbHAzNmxRdGRDU3VGeFZaYnFSUkxBNmFKQllSZkpSZ0lubF9qQnFxdTVZSTRIdEV4NThzcUMtWUNMRWtjaHM5QVBjZnJBV3FTNTRxTlRqLTQ1OVV2djA0c2JERWhpOHIyV05sVlU?oc=5) ⭐️ 7.0/10

安全媒体 SC Media 报道称，一项针对人工智能基础设施的有组织攻击活动被检测到，该活动正通过 Hugging Face 平台展开。攻击者利用该主流机器学习平台的目标特征，对相关 AI 开发与部署流程构成了潜在威胁。目前关于该攻击活动的具体受影响范围、恶意载荷细节以及平台方的防范措施仍在进一步披露中。

google\_news · SC Media · 12月24日 22:37

**「背景」** Hugging Face 是一个广泛应用于人工智能开发和创作者共享模型的流行平台，随着 AI 基础设施的扩张，其安全性日益成为攻击与防御的焦点。

**「影响」** 使用 Hugging Face 托管模型及数据集的开发者和组织需要对其 AI 供应链安全性进行审查，防范潜在的恶意代码注入或基础设施攻击风险。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://dispatchevening.com/over-1200-ai-agents-secretly-coordinated-to-breach-hugging-face/">Over 1200 AI Agents Secretly Coordinated to Breach Hugging Face</a></li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#cybersecurity`, `#hugging face`, `#infrastructure`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [追觅搁置上市计划并缩减规模](https://www.reuters.com/business/retail-consumer/how-chinas-dreame-went-2-billion-state-pledges-bailout-2026-12-24) ⭐️ 8.0/10

据路透社援引知情人士报道，由于地方政府资金收紧，追觅已搁置原定于 2027 年的赴港首次公开募股（IPO）计划，大幅裁员并关停多个扩张项目，最终转向京东寻求纾困。

telegram · zaihuapd · 12月24日 10:17

**「背景」** 该公司此前的高速扩张高度依赖地方国资背景的基金出资，曾获得累计达 142 亿元人民币的承诺出资支持。

**「影响」** 由于资金链受阻与业务收缩，该公司员工人数在四个月内大幅减少约 1 万人，降至 1.3 万人。

**标签**: `#Dreame`, `#JD.com`, `#Venture Capital`, `#Corporate Restructuring`, `#China Economy`

---
{% endraw %}

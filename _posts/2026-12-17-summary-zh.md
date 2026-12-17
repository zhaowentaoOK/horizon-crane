---
layout: default
title: "Horizon Summary: 2026-12-17 (ZH)"
date: 2026-12-17
lang: zh
---

{% raw %}
> 从 64 条内容中筛选出 8 条重要资讯。

---

**科技新闻**
1. [Own Your Phone 倡议聚焦移动设备用户主权与代码执行控制](#item-tech-news-1) ⭐️ 8.0/10
2. [CVE-2026-86990 允许应用在拒绝授权后访问 iOS 相机](#item-tech-news-2) ⭐️ 8.0/10
3. [Google 发布 Gemini Live 1 与全双工模型 Gemini Live Duplex 1](#item-tech-news-3) ⭐️ 8.0/10
4. [清华博士后单人发布 37 页论文，用 AI 探讨椭圆曲线离散对数问题新进展](#item-tech-news-4) ⭐️ 8.0/10
5. [Python 引入延迟绑定函数参数默认值的 PEP 671 提案再获推进](#item-tech-news-5) ⭐️ 7.0/10
6. [Xenomai 与 Cobalt 实时框架技术简介](#item-tech-news-6) ⭐️ 7.0/10

**财经新闻**
1. [司法部称摩根大通和第一资本因政治因素关闭特朗普账户，但未违法](#item-finance-news-1) ⭐️ 8.0/10
2. [银行股录得创纪录连跌，板块跌入熊市](#item-finance-news-2) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Own Your Phone 倡议聚焦移动设备用户主权与代码执行控制](https://www.ownyourphone.org/) ⭐️ 8.0/10

“Own Your Phone” 倡议旨在推动移动设备终端用户的控制权、权力对称以及软硬件执行的非歧视原则。该倡议核心主张终端用户对售后的代码执行应拥有等于或高于制造商的控制权，且用户所拥有的自主权选择应免受应用程序和服务的歧视。

hackernews · todsacerdoti · 12月16日 19:58 · [社区讨论](https://news.ycombinator.com/item?id=50925154)

**「背景」** “拥有你的手机”（Own Your Phone）是一项旨在将手机控制权交还给用户的欧洲公民倡议，重点倡导终端用户对设备的控制权、权力对称以及非歧视原则。

**「社区讨论」** 评论者对该倡议表示支持，并指出核心诉求在于确保权力对称和防止应用歧视，但也有观点指出分期购机硬件归属以及现代生活中对特定商业应用的依赖是该倡议面临的实际挑战。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://codeberg.org/own-your-phone/web">own-your-phone/web: Work in progress website for the Own your ...</a></li>

</ul>
</details>

**标签**: `#mobile computing`, `#open source`, `#digital sovereignty`, `#hardware ownership`, `#privacy`

---

<a id="item-tech-news-2"></a>
### [CVE-2026-86990 允许应用在拒绝授权后访问 iOS 相机](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) ⭐️ 8.0/10

安全分析揭示了编号为 CVE-2026-86990 的 iOS 漏洞，当用户在权限弹窗中点击“不允许”后，受影响的应用仍能继续访问相机。苹果已于 2026 年 10 月 26 日在 iOS 和 iPadOS 27.2、26.7.2 及 18.7.11、macOS 27.2、26.7.2 以及 visionOS 27.2 中修复了该漏洞。

hackernews · MrFinch · 12月16日 19:19 · [社区讨论](https://news.ycombinator.com/item?id=50924548)

**「背景」** 移动操作系统依赖基于权限提示的访问控制机制，在应用尝试调用敏感硬件（如麦克风或摄像头）时征求用户同意。若权限验证逻辑出现绕过，应用便能在未经用户授权或遭到明确拒绝的情况下获取敏感数据。

**「影响」** 使用受影响版本系统的用户面临隐私泄露风险，恶意应用或存在缺陷的应用可能在用户明确拒绝授权的情况下暗中调用相机。用户应尽快将设备更新至苹果发布的包含该漏洞修复的最新操作系统版本。

**「社区讨论」** 评论者指出苹果系统中的相机指示灯并非完全由硬件强制驱动，并讨论了部分应用在未获授权时推测用户地理位置的类似隐私隐忧。

**标签**: `#iOS`, `#Security`, `#Vulnerabilities`, `#Mobile Development`, `#Privacy`

---

<a id="item-tech-news-3"></a>
### [Google 发布 Gemini Live 1 与全双工模型 Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) ⭐️ 8.0/10

Google 发布了实时音频视频对话模型 Gemini Live 1 以及全双工模型 Gemini Live Duplex 1。开发者可以通过 Google AI Studio 和 Gemini API 使用这些模型，并借助 Live Interactions API 通过 WebRTC 或 WebSocket 进行构建，支持异步工具调用和 Google Search 落地检索。

hackernews · acossta · 12月16日 20:07 · [社区讨论](https://news.ycombinator.com/item?id=50925298)

**「背景」** Google 此次发布的 Gemini Live 系列旨在提供实时的多模态交互能力，此前大模型在处理音频、视频等多模态数据时多采用分段处理方式。

**「社区讨论」** 社区用户在使用 AI Studio 测试 Gemini Live Duplex 1 时遇到了音频延迟问题，文字转录保持实时，但语音输出滞后了几句话。另有用户将其与近期其他厂商的全双工多模态发布进行了对比讨论。

**标签**: `#artificial intelligence`, `#machine learning`, `#apis`, `#multimodal ai`, `#google`

---

<a id="item-tech-news-4"></a>
### [清华博士后单人发布 37 页论文，用 AI 探讨椭圆曲线离散对数问题新进展](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247970791&amp;idx=3&amp;sn=968ca5fcf9e27d2097cf34af718ac56f) ⭐️ 8.0/10

清华大学高等研究院水木学者博士后张凯羿发表了一篇 37 页的单人署名论文，宣称在经典计算框架下，给出了适用于任意有限域上椭圆曲线离散对数问题（ECDLP）的 $L\[1/2\]$ 时间复杂度算法。作者在研究声明中表示，算法设计、数学推导、形式化证明与有限规模测试等环节均得到了 OpenAI Codex 的实质性协助，并附带了一套经过 Lean 4 机器验证、但尚未完成人类审查的独立形式化证明。张凯羿同时在论文中指出，即便该理论结果成立，目前也无法确定该算法在何种问题规模下才能真正超越现有算法。

rss · 量子位 · 12月16日 10:05

**「椭圆曲线离散对数问题与密码学背景」** 椭圆曲线离散对数问题（ECDLP）是现代密码学（如椭圆曲线密码学 ECC）的核心数学难题，其安全基础在于利用经典计算机在有限域群上从公钥反推私钥极其困难。自 1985 年被提出以来，学术界普遍依赖指数级或特定条件下的次指数级复杂度来保障移动支付与加密通信的安全。

**「理论层面的安全冲击与审查需求」** 该算法若经人类同行严格审查并被证实，将在理论上改变密码学界对椭圆曲线离散对数问题最坏情况复杂度的认知，对依赖 ECC 的密码系统构成长远的安全评估挑战。不过由于其实际运行效率与规模阈值尚不明确，短期内不会对实际应用中的加密标准造成直接替换压力。

**标签**: `#cryptography`, `#algorithms`, `#security`, `#mathematics`

---

<a id="item-tech-news-5"></a>
### [Python 引入延迟绑定函数参数默认值的 PEP 671 提案再获推进](https://lwn.net/Articles/1112333/) ⭐️ 7.0/10

Chris Angelico 近期重新推进了 PEP 671，并发布了关于在 Python 中引入延迟绑定函数参数默认值的更新提案。该提案旨在解决 Python 长期以来函数参数默认值在定义时求值所引发的意外行为问题。该更新方案已于 11 月底提交至 Python 讨论区以征求社区意见。

rss · LWN.net · 12月16日 15:53

**「背景」** 在 Python 中，函数的参数默认值是在函数定义时计算的，而非在每次函数调用时计算，这常常会导致可变对象作为默认值时产生意料之外的副作用。五年前，Chris Angelico 首次提出了 PEP 671 以实现运行时的默认值生成，但该提案此前曾因转向更通用的延迟计算方案的尝试而陷入停滞。

**标签**: `#Python`, `#Programming Languages`, `#Software Engineering`, `#PEP 671`

---

<a id="item-tech-news-6"></a>
### [Xenomai 与 Cobalt 实时框架技术简介](https://lwn.net/Articles/1114418/) ⭐️ 7.0/10

LWN 指出 Richard Weinberger 在 Sigma Star 博客上发表了一篇关于 Xenomai 实时框架的技术介绍文章。该文章阐述了 Xenomai 如何通过在其内部运行 Cobalt 实时内核并借助中断流水线与标准 Linux 并存，从而在保持 Linux 开发体验的同时实现硬实时性能。

rss · LWN.net · 12月16日 15:07

**「背景」** Xenomai 是一个旨在为 Linux 内核提供严苛实时性能的框架，传统上通过双内核或共核架构来隔离并处理高优先级的实时任务。

**「影响」** 嵌入式系统开发者可以利用 Xenomai 在标准 Linux 环境下运行对时间确定性要求极高的工作负载，而无需放弃现有的 Linux 编程模型。

**标签**: `#real-time systems`, `#linux kernel`, `#embedded systems`, `#operating systems`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [司法部称摩根大通和第一资本因政治因素关闭特朗普账户，但未违法](https://www.cnbc.com/2026/12/16/jeanine-pirro-jpmorgan-chase-capital-one-debanking-trump.html) ⭐️ 8.0/10

美国司法部在一份报告中指控摩根大通和第一资本在 2020 年大选后因政治观点取消了对特朗普及其关联企业的银行服务，但检察官承认这些银行没有违反任何联邦法律。

rss · CNBC Finance · 12月16日 23:48

**「背景」** 此前，特朗普多次指责银行基于政治和宗教信仰切断客户服务的做法具有歧视性，并于 2025 年 8 月签署了一项行政命令，指示监管机构调查此类被指违法的“去银行化”行为。

**标签**: `#Banking`, `#Regulation`, `#Department of Justice`, `#JPMorgan Chase`, `#Capital One`

---

<a id="item-finance-news-2"></a>
### [银行股录得创纪录连跌，板块跌入熊市](https://www.cnbc.com/2026/12/16/bank-stocks-fall-for-12-days-as-yield-and-cyber-risks-mount.html) ⭐️ 8.0/10

由于收益率曲线趋平与网络安全风险加剧，标普银行 ETF（KBE）录得创纪录的连续 12 个交易日下跌，在同期累计下跌 13%后跌入熊市。

rss · CNBC Finance · 12月16日 22:44

**「背景信息」** 收益率曲线趋平指短期与长期国债收益率之间的差距缩小，这会增加银行的资金成本并压缩净利息收入。熊市通常指股票价格从近期高点下跌 20%或以上的市场状态。

**标签**: `#banking sector`, `#yield curve`, `#bear market`, `#cybersecurity`, `#financial markets`

---
{% endraw %}

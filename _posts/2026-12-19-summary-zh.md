---
layout: default
title: "Horizon Summary: 2026-12-19 (ZH)"
date: 2026-12-19
lang: zh
---

{% raw %}
> 从 73 条内容中筛选出 9 条重要资讯。

---

**科技新闻**
1. [chonk.cpp 在单张 RTX 3090 上实现 Mistral 5 Nano 高速推理](#item-tech-news-1) ⭐️ 8.0/10
2. [Google 发布面向低延迟与高负载的 Gemini Helium 模型](#item-tech-news-2) ⭐️ 8.0/10
3. [OpenAI 发布 GPT-Live-1.2 并支持全双工实时视频](#item-tech-news-3) ⭐️ 8.0/10
4. [Git 正在筹备 3.0 版本发布并推进默认使用 SHA-256 哈希](#item-tech-news-4) ⭐️ 7.0/10
5. [人工智能规模化扩展与清洁能源转型竞争关键矿产](#item-tech-news-5) ⭐️ 7.0/10

**财经新闻**
1. [美联储威廉姆斯称人工智能驱动通胀或需更高利率](#item-finance-news-1) ⭐️ 9.0/10
2. [美联储正考虑调整或废除“点阵图”利率预测工具](#item-finance-news-2) ⭐️ 8.0/10
3. [英伟达要求云客户核查下游算力使用方](#item-finance-news-3) ⭐️ 8.0/10
4. [美军士兵因利用机密信息在预测市场赌博被判电汇欺诈罪](#item-finance-news-4) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [chonk.cpp 在单张 RTX 3090 上实现 Mistral 5 Nano 高速推理](https://github.com/V3sr/chonk.cpp) ⭐️ 8.0/10

开源项目 chonk.cpp 在单张消费级 RTX 3090 GPU 上实现了对 Mistral 5 Nano（95B）模型的高性能推理，速度超过每秒 100 个 Token。作者发布的 v1.1 版本在 Q8\_0 量化和 MTP-2 设置下，将 32K 上下文的预填充速度提升至每秒 1,625.37 个 Token，解码速度达到每秒 79.33 个 Token。该项目展示了在有限显存的消费级硬件上运行大语言模型的新型优化方案。

hackernews · V3sr · 12月18日 19:57 · [社区讨论](https://news.ycombinator.com/item?id=50956530)

**「背景」** 在消费级 GPU（如拥有 24GB VRAM 的 RTX 3090）上运行超大参数量的大语言模型通常会面临严重的显存瓶颈和吞吐量限制。开发者通常需要依靠量化技术以及专门的推理引擎优化来提高本地运行时的 Token 生成速率。

**「影响」** 使用 RTX 4090 的社区用户反馈称，该工具能够在 Linux 系统上成功运行并取得每秒 70 个 Token 的性能，但仍需进一步调优。这为本地运行大型模型提供了更高效的替代方案，并降低了开发者在消费级硬件上进行智能体和编码工作负载的门槛。

**「社区讨论」** 评论区用户对在本地运行 95B 规模模型所达到的性能表示兴奋，并分享了在 RTX 4090 上的实际测试数据。部分用户讨论了在 24GB 显存预算下尝试该模型的实际体验，同时也有人对其与主流 API 定价的经济效益进行了探讨。

**标签**: `#artificial intelligence`, `#machine learning`, `#hardware`, `#open source`, `#software engineering`

---

<a id="item-tech-news-2"></a>
### [Google 发布面向低延迟与高负载的 Gemini Helium 模型](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) ⭐️ 8.0/10

Google 发布了面向高负载工作流、并行子智能体和复杂任务的新模型 Gemini Helium。在默认思考档下，其智能水平匹配 Gemini Hydrogen，同时输出 token 减少 40% 以上，xhigh 档编码回合速度最快可提升 2 倍。该模型定价为每百万输入 token 1.50 美元、每百万输出 token 7.50 美元，支持 100 万 token 上下文窗口，即日起在全球的 Gemini API、Google AI Studio、Gemini App 及企业和订阅用户中推送。

hackernews · \_hmj · 12月18日 16:33 · [社区讨论](https://news.ycombinator.com/item?id=50953587)

**「背景介绍」** Google 此前在 Gemini 产品线中使用了诸如 Hydrogen 等元素命名方式来区分不同定位的模型版本。随着多智能体和高并发工作流对实时响应与成本控制的要求不断提高，低延迟、高吞吐量变体的需求日益迫切。

**「社区讨论」** 开发人员 vikrum 称在 Minecraft 的多智能体长期基准测试中，Helium 是表现最好的 Google 模型，其速度与智能的结合非常适合延迟敏感的工作。同时，多位用户指出 Google 的命名体系混乱且令人困惑，难以直观地将模型与竞争对手进行对比。

**标签**: `#artificial intelligence`, `#machine learning`, `#large language models`, `#google`

---

<a id="item-tech-news-3"></a>
### [OpenAI 发布 GPT-Live-1.2 并支持全双工实时视频](https://openai.com/index/introducing-gpt-live-1-2/) ⭐️ 8.0/10

OpenAI 推出了 GPT-Live-1.2 语音模型，为 ChatGPT 带来了全双工实时视频能力，使系统能够同时进行听、说、看。该功能支持摄像头实时视频以及 iOS 和 Android 平台上的手机屏幕共享。Plus、Pro、Business 和 Enterprise 用户默认使用此模型，Free 和 Go 用户则默认使用其精简版 GPT-Live-1.2 Quip，同时开发者也能够在 API 中调用该模型及视频功能。此外，ChatGPT 还新增了 15 种语音，使总数达到了 41 种。

hackernews · ilkkao · 12月18日 16:04 · [社区讨论](https://news.ycombinator.com/item?id=50953208)

**「背景」** 在此之前，OpenAI 的实时语音交互主要集中在音频模态，而全双工多模态技术的发展使得大语言模型能够直接处理连续的视频流与音频输入。

**「影响」** iOS 和 Android 平台的 Plus、Pro、Business 及 Enterprise 用户现可直接在移动端使用摄像头视频与屏幕共享功能，开发者也能通过 API 构建具备实时视觉输入的应用程序。

**「社区讨论」** 社区用户对将该模型通过 MCP 接入游戏或自定义硬件表现出了浓厚兴趣，并探讨了其实际应用场景。同时，也有用户对其产品策略的清晰度以及相比早期版本在对话自然度上的变化提出了疑问。

**标签**: `#artificial intelligence`, `#multimodal models`, `#machine learning`, `#technology industry`

---

<a id="item-tech-news-4"></a>
### [Git 正在筹备 3.0 版本发布并推进默认使用 SHA-256 哈希](https://lwn.net/Articles/1113183/) ⭐️ 7.0/10

Git 维护者 Junio C. Hamano 于 12 月 15 日发布了 Git v2.98.0 的第二个候选版本，其中包含多项新功能以及针对计划中的 3.0 大版本发布的筹备工作。该计划的核心变更之一是将默认哈希算法从 SHA-1 切换为 SHA-256，但生态系统可能尚未完全做好准备。

rss · LWN.net · 12月18日 14:53

**「背景」** 由于长期的安全隐患，Git 社区一直在逐步推进从易受碰撞攻击的 SHA-1 哈希向更安全的 SHA-256 过渡。Git 3.0 的筹备工作旨在将这一底层加密机制确立为默认标准。

**「影响」** 默认使用 SHA-256 的过渡可能会影响现有的托管服务、工具链及互操作性，开发者和组织需要评估其工作流和依赖项对新默认哈希的兼容性。

**标签**: `#git`, `#version control`, `#software engineering`, `#open source`

---

<a id="item-tech-news-5"></a>
### [人工智能规模化扩展与清洁能源转型竞争关键矿产](https://news.google.com/rss/articles/CBMiX0FVX3lxTE16WlNCUU1oY1lMODVJc1VkaU1vOGRPZHI3X2dOQnJmSktJZ3FJX3JTVkxFRUdqNlhjR25iRFVRRmltOVNSQlFnQ1Z0bGM1R05NbVVDbTA3VHMzMFBDeTdF?oc=5) ⭐️ 7.0/10

《自然》杂志分析指出，人工智能的持续规模化扩展正在与全球清洁能源转型争夺有限的关键矿产资源。这种资源竞争可能对硬件制造和能源基础设施的原材料供应产生直接影响，两者的发展在关键矿产供应链上形成了实质性冲突。

google\_news · Nature · 12月18日 12:41

**「背景」** 清洁能源技术的推进高度依赖锂、钴、镍等关键矿产，而人工智能硬件及数据中心的大规模建设同样需要消耗大量的特种矿物和金属材料。

**「影响」** 关键矿产资源的供需紧张可能推高相关硬件与清洁能源设备的生产成本，迫使产业链企业及政策制定者重新评估资源分配优先级。

**标签**: `#artificial intelligence`, `#clean energy`, `#critical minerals`, `#hardware`, `#technology industry`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美联储威廉姆斯称人工智能驱动通胀或需更高利率](https://www.cnbc.com/2026/12/18/fed-williams-ai-inflation-interest-rates.html) ⭐️ 9.0/10

纽约联邦储备银行行长约翰·威廉姆斯表示，人工智能相关投资引发的需求正推高物价并加剧通胀压力，未来几年可能需要维持更高的利率水平。

rss · CNBC Finance · 12月18日 19:54

**「背景」** 在此之前，联邦公开市场委员会在 12 月投票决定将基准利率上调 0.25 个百分点，而白宫则主张由于供应冲击减弱而应放松货币政策并降低利率。

**「影响」** 这一政策分歧与利率预期调整可能会对金融市场及企业和投资者的借贷成本产生直接影响。

**标签**: `#Federal Reserve`, `#Interest Rates`, `#Inflation`, `#Artificial Intelligence`, `#Monetary Policy`

---

<a id="item-finance-news-2"></a>
### [美联储正考虑调整或废除“点阵图”利率预测工具](https://www.cnbc.com/2026/12/18/fed-dot-plot-interest-rate-projections-2027.html) ⭐️ 8.0/10

美联储主席凯文·沃什及其他官员正对作为利率预测工具的“点阵图”进行广泛评估，并计划在 2027 年对中央银行的沟通方式进行重大调整或彻底废除该工具。

rss · CNBC Finance · 12月18日 17:11

**「背景介绍」** “点阵图”是美联储官员对未来利率路径预期的网格化展示，由时任美联储主席本·伯南克于 2012 年创立，旨在提高中央银行的透明度。

**「市场影响」** 金融市场高度依赖点阵图获取政策方向，其取消可能导致市场更加依赖官员公开讲话与新闻发布会，从而增加政策沟通的不确定性。

**标签**: `#Federal Reserve`, `#Interest Rates`, `#Monetary Policy`, `#Financial Markets`, `#Kevin Warsh`

---

<a id="item-finance-news-3"></a>
### [英伟达要求云客户核查下游算力使用方](https://thenextweb.com/news/nvidia-neoclouds-export-controls-vet-downstream-customers-cnbc) ⭐️ 8.0/10

英伟达已要求租用其芯片的云服务公司核查直接客户之外的下游算力使用方，并在发现疑似违反出口管制的情况时进行上报，此举旨在落实美国的相关限制规则。

telegram · zaihuapd · 12月18日 14:24

**「背景」** 此前美国于 11 月 19 日生效了限制中国企业远程访问先进人工智能芯片的新规则，而英伟达首席执行官黄仁勋曾在 12 月 3 日的参议院听证会上表示，芯片厂商几乎不可能追踪到数层之外的最终芯片使用者。

**标签**: `#Nvidia`, `#Export Controls`, `#Artificial Intelligence`, `#Semiconductors`, `#Regulatory Compliance`

---

<a id="item-finance-news-4"></a>
### [美军士兵因利用机密信息在预测市场赌博被判电汇欺诈罪](https://www.cnbc.com/2026/12/18/polymarket-maduro-raid-gannon-van-dyke-wire-fraud-verdict.html) ⭐️ 7.0/10

一名美国陆军特种部队士兵因被指控利用有关委内瑞拉行动的机密信息在预测市场平台 Polymarket 上进行交易并获利超过 40 万美元，于周五被曼哈顿联邦法院陪审团裁定电汇欺诈罪名成立。

rss · CNBC Finance · 12月18日 23:35

**「背景介绍」** 这是首起针对在预测市场平台进行内幕交易行为的刑事起诉案件，被告此前对各项指控均做无罪辩护并称自己只是在赌博。

**标签**: `#prediction markets`, `#wire fraud`, `#insider trading`, `#Polymarket`, `#regulation`

---
{% endraw %}

---
layout: default
title: "Horizon Summary: 2026-12-09 (ZH)"
date: 2026-12-09
lang: zh
---

{% raw %}
> 从 71 条内容中筛选出 8 条重要资讯。

---

**科技新闻**
1. [vLLM 发布 v0.35.0 版本：引入 Python 3.14 与 CUDA 13.2 支持并优化多款硬件加速](#item-tech-news-1) ⭐️ 8.0/10
2. [Debian APT 计划于 2027 年废弃部分软件源配置](#item-tech-news-2) ⭐️ 7.0/10

**财经新闻**
1. [欧盟将 AWS 与 Azure 列为守门人](#item-finance-news-1) ⭐️ 9.0/10
2. [美中科技竞争中的产业政策差距](#item-finance-news-2) ⭐️ 8.0/10
3. [华盛顿举行人工智能安全会议](#item-finance-news-3) ⭐️ 7.0/10
4. [预测市场平台 Kalshi 要求最高法院暂缓审理体育合约案](#item-finance-news-4) ⭐️ 7.0/10
5. [美国中情局与顶级人工智能企业分享机密经济情报](#item-finance-news-5) ⭐️ 7.0/10
6. [美国司法部发布人工智能合规指南](#item-finance-news-6) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [vLLM 发布 v0.35.0 版本：引入 Python 3.14 与 CUDA 13.2 支持并优化多款硬件加速](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) ⭐️ 8.0/10

开源大语言模型服务框架 vLLM 发布 v0.35.0 版本。该版本默认将所有 Docker 镜像升级至 Python 3.14，默认 CUDA 构建升级至 CUDA 13.2.1（配 FlashInfer 0.7.6.post1），ROCm 镜像和 Wheels 升级至 ROCm 10.1。同时，新版本增加了对 Kimi K3.1 Pro、Tencent HY4、Thinking Machines Inkling 2 系列等多种新模型的支持，并在 NVIDIA 和 AMD 硬件上引入了大量的解码、预填充性能优化、Rust 前端新路由及安全性修复，并移除了 Mamba1 模型等旧有组件。

github · khluu · 12月8日 11:07

**「背景信息」** vLLM 是一个用于大语言模型的高吞吐量、低内存开销的开源推理和服务引擎，其核心特性包括 PagedAttention 内存管理机制以及对多种加速硬件和量化技术的广泛支持。

**「影响与兼容性」** 使用该版本的开发者和运维人员需要注意环境升级，默认运行时已切换至 Python 3.14 与 CUDA 13.2 / ROCm 10.1。此外，由于此版本移除了 Mamba1 模型、lm-format-enforcer 结构化输出后端及部分旧命令行参数，现有部署在升级前需要检查并适配相应的配置调整。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#software engineering`, `#computer systems`

---

<a id="item-tech-news-2"></a>
### [Debian APT 计划于 2027 年废弃部分软件源配置](https://lwn.net/Articles/1108845/) ⭐️ 7.0/10

在发现一处可能导致远程代码执行的严重安全漏洞（CVE-2026-109518）后，Debian 的 APT 维护者 Julian Andres Klode 已向开发者公告，计划从 2027 年开始在稳定版 Debian 中移除对部分传统软件源格式的支持。这一调整意味着 Debian 用户与第三方软件源维护者需要在 2027 年前排查并更新配置，以确保系统更新不受影响。

rss · LWN.net · 12月8日 15:00

**「背景」** APT（高级包装工具）是 Debian 及其衍生 Linux 发行版用于处理软件包安装、更新和卸载的核心包管理工具。在此之前，社区曾针对该工具爆出的远程代码执行漏洞发布过紧急修复补丁，而此次调整则是维护者为根除相关历史格式隐患而采取的后续演进计划。

**「影响」** 使用传统软件源格式的 Debian 用户和第三方软件源所有者在 2027 年前必须完成配置迁移，否则在未来的 Debian 稳定版本中将无法正常获取更新。

**标签**: `#Debian`, `#APT`, `#Linux`, `#Security`, `#Package Management`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [欧盟将 AWS 与 Azure 列为守门人](https://www.cnbc.com/2026/12/08/amazon-microsoft-eu-tech-gatekeeper-rules.html) ⭐️ 9.0/10

欧盟委员会于 2026 年 12 月 8 日将亚马逊旗下 AWS 和微软 Azure 正式指定为《数字市场法》下的“守门人”，并要求两家企业在六个月内达到相关合规要求。

telegram · zaihuapd · 12月9日 02:53

**「背景」** 《数字市场法》是欧盟旨在遏制大型科技企业垄断行为的法规，此前在 6 月的初步认定中便认为这两家主流云服务商应当受该法约束。

**「影响」** 这一监管决定促使相关企业必须调整其在欧洲的云服务运营模式，以降低企业客户的迁移壁垒并消除软件捆绑限制。

**标签**: `#Digital Markets Act`, `#Amazon AWS`, `#Microsoft Azure`, `#EU Regulation`, `#Cloud Computing`

---

<a id="item-finance-news-2"></a>
### [美中科技竞争中的产业政策差距](https://www.cnbc.com/2026/12/09/us-china-tech-industrial-policy.html) ⭐️ 8.0/10

战略与国际研究中心（CSIS）发布报告显示，在 2019 年至 2024 年的五年间，中国在产业政策方面的支出超过 5 万亿美元，是美国同期 9,896 亿美元支出的五倍多。

rss · CNBC Finance · 12月9日 02:19

**「背景」** 产业政策包含财政补贴和低于市场利率的信贷等国家激励措施，各国正通过增加相关支出以在全球技术竞争中争夺优势。

**「影响」** 美中两国在技术和产业政策上的巨大差距加剧了全球对技术供应链走向以及跨国企业如何调整研发伙伴关系的关注。

**标签**: `#U.S.-China Relations`, `#Industrial Policy`, `#Semiconductors`, `#Technology`, `#Economy`

---

<a id="item-finance-news-3"></a>
### [华盛顿举行人工智能安全会议](https://www.cnbc.com/2026/12/09/white-house-ai-security-meeting.html) ⭐️ 7.0/10

摩根大通首席执行官杰米·戴蒙和高盛首席执行官大卫·所罗门等企业高管预计于周三出席白宫人工智能与关键基础设施安全圆桌会议，讨论保护美国核心系统的防护措施。

rss · CNBC Finance · 12月9日 06:03

**「背景」** 随着人工智能技术的快速发展，美国官员对黑客利用人工智能工具攻击银行和能源等关键基础设施的安全隐患日益担忧。

**标签**: `#Artificial Intelligence`, `#Critical Infrastructure`, `#Banking`, `#Government Policy`, `#Cybersecurity`

---

<a id="item-finance-news-4"></a>
### [预测市场平台 Kalshi 要求最高法院暂缓审理体育合约案](https://www.cnbc.com/2026/12/07/kalshi-wants-scotus-to-punt-on-sports-prediction-markets-case.html) ⭐️ 7.0/10

预测市场平台 Kalshi 于周一向美国最高法院提交文件，要求暂缓审理关于体育类赛事合约监管权的案件，直至下级法院评估美国商品期货交易委员会（CFTC）最新实施的规则。

rss · CNBC Finance · 12月8日 17:01

**「背景」** 此前联邦上诉法院在管辖权问题上产生矛盾，导致各州与联邦监管机构及交易所在谁有权监管体育类预测市场（即赛事合约）的问题上产生法律争端。

**「影响」** 若最高法院决定暂缓审理，将延长预测市场平台、监管机构及交易商在相关法律监管明确性方面的等待时间。

**标签**: `#Regulation`, `#Supreme Court`, `#Prediction Markets`, `#Derivatives`

---

<a id="item-finance-news-5"></a>
### [美国中情局与顶级人工智能企业分享机密经济情报](https://news.google.com/rss/articles/CBMi1wFBVV95cUxNMXlTZ2xDcVFWNTJNS3Mwcnl3emV3dENNdDAxZS10cGZNc21tZDFxNkVkZjNPYXVDTFBCeVVBRjFlVkY3VUV2c2NWRjlRTHdnbnF3b0NXeGtQYU1XOTEyX3JPbWhNTmk2VVdJZlRnT05HMVFTdVlROUpGcDlhOWZoUjlFQXJWSDRsQlFIdWltQTZfRUpaOXZsVXdnbFBab3VCbkRRU0xYSWxYV0x6bnBnc1lkRmtWYnlIXzFKRlh0UzVBOGdVeENXV3lhR180RFQ4d2Q0Y0JKYw?oc=5) ⭐️ 7.0/10

据官方官员透露，美国中央情报局（CIA）正在与顶尖的人工智能（AI）公司分享机密的经济情报。

google\_news · The Washington Post · 12月9日 07:32

**「背景」** 情报机构与私营科技企业的合作日益紧密，反映出国家安全部门正借助商业人工智能技术来分析经济与地缘政治数据。

**标签**: `#Artificial Intelligence`, `#Intelligence Community`, `#National Security`, `#Economic Policy`

---

<a id="item-finance-news-6"></a>
### [美国司法部发布人工智能合规指南](https://news.google.com/rss/articles/CBMi5wFBVV95cUxQXy04d0hobzFaNkx1emFkSkxHSG1HOEQtOGU5YkVRYi1NZF92Y2RQbmczVjZLc0s4UndQcW5NY3E2ZnJnNFlMZmI2N3ZJdGt3RFhVUG5FLTJiWXJ1LWxkZkFWR2tYbWNBX0kwWGRXVW1wdk5od1hTdXh0RmZrNHg1TXlycGFGT0ZrUEdOTE82VnAyYy1paFkyQmliNU4ta1Z6X1FXNzV0WkZaVEFaMnhoQzhIaXEzV2lpNFYySVdFN09HQnFKdjQxcE9lRW5Rc0ZVOVVrUXlKUTZQZjgwREo0d2l6WWowTkE?oc=5) ⭐️ 7.0/10

美国司法部发布了关于如何评估企业内部人工智能合规计划的最新官方指导意见。

google\_news · Herbert Smith Freehills Kramer · 12月9日 05:07

**「背景」** 随着人工智能技术在商业领域的广泛应用，监管机构正逐步规范企业在技术使用过程中的合规管理与风险控制。

**「影响」** 此举促使采用人工智能技术的企业需要重新审查并调整自身的合规审查机制，以符合联邦监管标准。

**标签**: `#Artificial Intelligence`, `#Department of Justice`, `#Corporate Compliance`, `#Regulation`

---
{% endraw %}

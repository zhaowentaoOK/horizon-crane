---
layout: default
title: "Horizon Summary: 2026-12-09 (ZH)"
date: 2026-12-09
lang: zh
---

{% raw %}
> 从 69 条内容中筛选出 7 条重要资讯。

---

**科技新闻**
1. [vLLM v0.35.0 发布：升级至 Python 3.14 与 CUDA 13.2](#item-tech-news-1) ⭐️ 8.0/10
2. [OpenRouter 2026 年人工智能发展现状分析](#item-tech-news-2) ⭐️ 8.0/10
3. [Debian APT 计划于 2027 年废弃部分旧版软件源配置](#item-tech-news-3) ⭐️ 7.0/10
4. [Bluefin 发布“Dakotaraptor”测试版并放弃 Fedora 基础](#item-tech-news-4) ⭐️ 7.0/10
5. [Yann LeCun 转发 DPC（去噪预测编码）视频生成世界模型](#item-tech-news-5) ⭐️ 7.0/10

**财经新闻**
1. [美中科技产业政策支出差距显现](#item-finance-news-1) ⭐️ 8.0/10
2. [预测市场平台 Kalshi 要求最高法院推迟审理体育合约案](#item-finance-news-2) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [vLLM v0.35.0 发布：升级至 Python 3.14 与 CUDA 13.2](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) ⭐️ 8.0/10

开源大语言模型推理和服务框架 vLLM 发布 v0.35.0 版本。该版本默认将所有官方 Docker 镜像从 Python 3.12 升级至 Python 3.14，默认 CUDA 构建升级至 CUDA 13.2.1（配有 FlashInfer 0.7.6.post1），同时 AMD ROCm 镜像和 Wheels 升级至 ROCm 10.1。新版本引入了对 Kimi K3.1 Pro、腾讯 HY4 与 HY4 Flash、Thinking Machines Inkling 2 等多种新模型的支持，并针对 NVIDIA Blackwell、Hopper 以及 AMD 硬件带来了大量的解码与预填充性能优化，以及多项安全性修复和破坏性变更。

github · khluu · 12月8日 11:07

**「背景介绍」** vLLM 是一个用于大语言模型的高吞吐量、低内存开销的推理和部署引擎，通过 PagedAttention 等核心技术大幅提升了服务性能并降低了显存浪费。

**标签**: `#Artificial Intelligence`, `#Machine Learning`, `#Open Source`, `#Software Engineering`, `#Computer Systems`

---

<a id="item-tech-news-2"></a>
### [OpenRouter 2026 年人工智能发展现状分析](https://openrouter.ai/state-of-ai/2026) ⭐️ 8.0/10

OpenRouter 发布了 2026 年人工智能发展现状分析，重点关注了令牌使用量、企业支出模式以及模型之间快速切换的行为。报告指出，虽然 11 月使用更多令牌的企业比例达到了 57%，但近三分之一企业的支出反而出现了下降。同时，聚合器数据显示用户在不同模型间切换的速度正在变得越来越快。

hackernews · vinhnx · 12月8日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=50810899)

**「背景」** 近年来，多模型 AI 推理平台（如聚合各大语言模型的 OpenRouter）开始通过积累的大规模实际交互真实数据，定期发布实证研究报告，以此分析全球大模型的使用趋势与流量分布情况。

**「社区讨论」** 评论者指出 OpenRouter 仅占整体 AI 市场的一小部分，全球大部分流量仍流向 Anthropic 和 OpenAI 等主要厂商。此外，有用户证实了支出下降与使用量上升并存的现象，并提醒注意默认模式下的额外费用和缓存失效问题。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://arxiv.org/abs/2601.10088">[2601.10088] State of AI : An Empirical 100 Trillion Token ...</a></li>
<li><a href="https://openrouter.ai/state-of-ai">State of AI 2025: 100T Token LLM Usage Study | OpenRouter</a></li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#machine learning`, `#industry trends`, `#large language models`, `#software engineering`

---

<a id="item-tech-news-3"></a>
### [Debian APT 计划于 2027 年废弃部分旧版软件源配置](https://lwn.net/Articles/1108845/) ⭐️ 7.0/10

Debian 的 APT 维护者 Julian Andres Klode 向开发者公告称，在修复一处允许远程代码执行的高危安全漏洞（CVE-2026-109518）后，计划从 2027 年开始在稳定版中移除对部分“旧版软件源格式”的支持。这一变动将影响 Debian 用户以及第三方软件源的维护者，他们可能需要调整配置以确保系统更新正常运行。

rss · LWN.net · 12月8日 15:00

**「背景」** Debian 的高级包工具（APT）负责管理系统软件包的下载、验证和安装。近期该工具被发现存在一个高危漏洞，攻击者理论上可借此绕过安全校验并安装恶意软件包。

**「影响」** 使用旧版软件源格式的 Debian 用户和软件源所有者必须在 2027 年前迁移至受支持的现代格式，否则将无法继续通过这些源接收系统更新。

**标签**: `#debian`, `#apt`, `#linux`, `#security`, `#software engineering`

---

<a id="item-tech-news-4"></a>
### [Bluefin 发布“Dakotaraptor”测试版并放弃 Fedora 基础](https://lwn.net/Articles/1112290/) ⭐️ 7.0/10

Bluefin Linux 发行版发布了代号为“Dakotaraptor”的测试版。该版本放弃了原有的 Fedora 基础，改为直接利用标准的 Apache 和 CNCF 项目从头构建，旨在摆脱传统的发行版工具链以打造现代化的 Linux 桌面系统。

rss · LWN.net · 12月8日 14:59

**「背景」** Bluefin 最初作为一个基于 Fedora 构建的 Linux 桌面发行版受到关注，经过三年的发展，项目团队决定通过采用云原生和标准开源项目进行彻底的架构重构。

**标签**: `#Linux`, `#Operating Systems`, `#Open Source`, `#CNCF`, `#Software Engineering`

---

<a id="item-tech-news-5"></a>
### [Yann LeCun 转发 DPC（去噪预测编码）视频生成世界模型](https://twitter.com/ylecun/status/tweet-2130297365361754480) ⭐️ 7.0/10

Yann LeCun 转发介绍了 DPC（Denoising Predictive Coding，去噪预测编码），这是一个能够在自身表征空间中进行预测的视频生成世界模型。该模型由相关研究人员提出，旨在推动视频生成与世界模型技术的发展。

twitter · Yann LeCun · 12月8日 13:44

**「背景」** 去噪预测编码（Denoising Predictive Coding，简称 DPC）是一种利用预测机制学习环境表征的方法，常用于自监督学习与视频理解等相关研究领域。

**标签**: `#artificial intelligence`, `#machine learning`, `#generative models`, `#video generation`, `#world models`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美中科技产业政策支出差距显现](https://www.cnbc.com/2026/12/09/us-china-tech-industrial-policy.html) ⭐️ 8.0/10

根据战略与国际研究中心（CSIS）发布的报告，2019 年至 2024 年期间，中国在产业政策方面的支出超过 5 万亿美元，而美国的支出为 9896 亿美元。

rss · CNBC Finance · 12月8日 23:41

**「背景」** 在美中两国围绕半导体等关键技术的竞争背景下，这项研究显示全球主要经济体正处于产业政策支出的竞争浪潮中。

**「影响」** 面对中国庞大的科技研发与基建体系，跨国企业正通过调整合作战略与组建合资企业来适应这一不断变化的全球创新格局。

**标签**: `#Industrial Policy`, `#U.S.-China Relations`, `#Semiconductors`, `#Technology`

---

<a id="item-finance-news-2"></a>
### [预测市场平台 Kalshi 要求最高法院推迟审理体育合约案](https://www.cnbc.com/2026/12/07/kalshi-wants-scotus-to-punt-on-sports-prediction-markets-case.html) ⭐️ 8.0/10

预测市场平台 Kalshi 于周一请求美国最高法院推迟审理关于体育类赛事合约监管权的案件。Kalshi 在提交的文件中表示，鉴于联邦监管机构近期出台了新规则，且相关争议尚未在下级法院充分审理，目前最高法院介入的时机尚不成熟。

rss · CNBC Finance · 12月8日 17:01

**「背景」** 此前，各州与联邦监管机构及交易所围绕体育预测市场展开法律冲突：州政府主张此类合约属于体育博彩并应受地方博彩法监管，而交易所则认为其属于衍生品并归联邦监管，这一分歧已导致不同联邦上诉法院此前做出了相互矛盾的裁决。

**「影响」** 如果最高法院选择暂不受理此案，将改变行业、监管机构及交易者获得最终法律明确性的时间表。

**标签**: `#Prediction Markets`, `#Regulation`, `#Supreme Court`, `#Derivatives`, `#Legal`

---
{% endraw %}

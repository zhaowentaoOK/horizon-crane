---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 52 条内容中筛选出 5 条重要资讯。

---

**科技新闻**
1. [River 推出了 2.66 万亿参数的开源权重模型 River-1-Base](#item-tech-news-1) ⭐️ 9.0/10
2. [Claude 桌面端通过伪装子域向第三方欺诈追踪器传输明文聊天标题](#item-tech-news-2) ⭐️ 9.0/10
3. [ChatGPT 桌面端在关闭隐私设置时仍会上传本地代码](#item-tech-news-3) ⭐️ 8.0/10
4. [ReconX 在逾 2000 个网站发现针对 iPhone 的零点击攻击工具](#item-tech-news-4) ⭐️ 8.0/10
5. [Unkernel 将真实 Linux 内核编译为 WebAssembly 以实现高效沙箱](#item-tech-news-5) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [River 推出了 2.66 万亿参数的开源权重模型 River-1-Base](https://river.ai/river-1-base) ⭐️ 9.0/10

初创公司 River AI 由 xAI 联合创始人 Igor Babuschkin 共同创立，并发布了 River-1-Base 模型。该模型拥有 2.66 万亿总参数、528 亿激活参数以及 100 万上下文窗口，采用 NVIDIA GB300 GPU 耗时约 60 天完成训练。模型权重已发布在 Hugging Face 上，并采用开源权重许可，该许可要求下游衍生模型必须在其名称中包含“River”。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「背景」** 近年来，大语言模型向着更大参数规模和更长上下文窗口的方向发展，而各大实验室也逐渐公开更多关于训练算力与成本的细节。

**「社区讨论」** Hugging Face 社区用户讨论了该模型庞大的参数规模，并对开源权重的获取方式表达了关注。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#large language models`

---

<a id="item-tech-news-2"></a>
### [Claude 桌面端通过伪装子域向第三方欺诈追踪器传输明文聊天标题](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 9.0/10

证据显示，Claude 桌面端通过一个伪装成 Anthropic 域名的子域（s-cdn.anthropic.com），将用户的明文私密聊天标题、账户 ID 以及详细的 Mac 硬件指纹发送给第三方欺诈追踪器 Sift。本地缓存记录表明，这些遥测数据通过数百个后台请求被持续传输，其中包括包含个人健康查询等敏感内容的对话标题。

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)

**「背景」** Sift 是一家第三方欺诈检测与追踪服务商，通常被企业用于收集设备指纹和行为数据以评估欺诈风险。桌面端应用程序常集成此类 SDK 或追踪脚本来监测异常活动，但其数据收集的范围和透明度经常引发隐私争议。

**「影响」** 使用 Claude 桌面端的用户在不知情的情况下，其私密对话标题和硬件设备信息被泄露给第三方追踪机构，引发了对其聊天隐私和数据收集透明度的严重担忧。

**「社区讨论」**  Hacker News 评论对 Anthropic 传输敏感聊天标题的行为表示强烈批评，认为无法为这种未公开的第三方遥测行为辩护。一位前 Sift 员工解释了该平台的运作机制，而其他评论者则指出，此类事件表明用户在面对带有遥测功能的现代软件时，应当假设所有数据都已被收集。

**标签**: `#privacy`, `#cyber-security`, `#artificial intelligence`, `#anthropic`, `#telemetry`

---

<a id="item-tech-news-3"></a>
### [ChatGPT 桌面端在关闭隐私设置时仍会上传本地代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

ChatGPT 桌面应用程序存在一个漏洞，导致用户的本地代码更改和未跟踪的文件（包括 \`.env.local\` 等敏感文件）在分析和训练设置关闭的情况下被上传到服务器。该过程未经过文件名过滤或秘密脱敏处理。供应商回应称，尽管客户端发送了这些数据，但若用户关闭了训练权限，服务器端会强制确保不会使用这些数据进行模型训练。

hackernews · ff00rr · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「背景」** AI 桌面辅助工具通常会集成对本地代码库的访问权限，以便提供更具上下文感知的代码补全和重构功能。在传输用户本地数据时，开发工具和客户端需要在便利性与隐私控制之间进行严格的权衡。

**「影响」** 依赖 ChatGPT 桌面端处理敏感项目的开发者面临数据意外泄露的风险，尤其是未纳入 \`.gitignore\` 管理的本地配置文件可能会被传输至第三方服务器。

**「社区讨论」** 评论者指出该问题不仅会上传 Git 差异，还涉及未经过滤的敏感文件，情况相当严重；另有观点认为桌面应用程序由于其复杂的架构，比命令行工具更容易因疏忽而发生此类隐私问题。

**标签**: `#privacy`, `#ai-assistants`, `#software-engineering`, `#security`, `#desktop-applications`

---

<a id="item-tech-news-4"></a>
### [ReconX 在逾 2000 个网站发现针对 iPhone 的零点击攻击工具](https://reconx.io/research/darksword-iphone-hack-infected-websites) ⭐️ 8.0/10

安全研究机构 ReconX 截至 12 月 30 日发现，超过 2000 个网站（包括 500 多个公共机构、银行、学校、医院、企业和媒体网站）被植入了名为 DarkSword 和 Coruna 的 iPhone 攻击工具。这些零点击工具无需用户点击或下载，当用户使用 iPhone 打开被感染网页时即可触发入侵。其中，运行 iOS 18.4 至 18.7.2 的设备会遭到 DarkSword 攻击，导致信息、已存密码和加密钱包被读取，且攻击者还宣称正针对 iOS 26 并曾在 26.0.0 上取得成功。

telegram · zaihuapd · 12月31日 07:55

**「背景」** 零点击攻击是指无需目标用户进行任何交互（如点击链接或下载文件）就能自动触发漏洞并完成入侵的高级威胁手段。这类攻击通常利用浏览器或系统底层的未公开漏洞，隐蔽性极高。

**「影响」** 受影响 iOS 版本的 iPhone 用户在访问相关受感染网站时面临隐私泄露与敏感数据被窃取的严重风险。

**标签**: `#cybersecurity`, `#mobile security`, `#ios`, `#vulnerability`, `#threat intelligence`

---

<a id="item-tech-news-5"></a>
### [Unkernel 将真实 Linux 内核编译为 WebAssembly 以实现高效沙箱](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

开发者 Pooya Parsa 推出了 unkernel 项目，将真正的 Linux 内核编译为 WebAssembly，通过直接处理系统调用提供比完整计算机模拟更小、更快的执行机制。该项目于 2026 年 11 月启动，不仅能在浏览器中运行，还可通过基于 Wasmtime 引擎的 unkernel-rs 在 Rust 和 Python 中运行 Linux 7.3.4 微虚拟机。此外，该项目已被应用于在 Cloudflare 的 Durable Objects 中运行极低成本的完整 Linux 机器。

rss · Simon Willison · 12月31日 23:47

**「背景」** 在此之前，在 WebAssembly 中运行 Linux 通常依赖于像 v86 这样通过模拟整个计算机来实现的方案。Unkernel 则通过将 Linux 内核直接编译为原生 WASM 并直接处理系统调用，避开了整机模拟的开销。

**「影响」** 开发人员现在可以使用 unkernel-rs 封装包，在 Python 和 Rust 环境中直接启动 Linux 微虚拟机进行轻量级沙箱隔离。

**标签**: `#WebAssembly`, `#Linux Kernel`, `#Open Source`, `#Sandboxing`, `#Systems Engineering`

---
{% endraw %}

---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 75 条内容中筛选出 7 条重要资讯。

---

**科技新闻**
1. [OpenAI 推送数学手稿宣称攻克完整强 BSD 猜想](#item-tech-news-1) ⭐️ 9.0/10
2. [JSON Huang：在 GPU 上解析 JSON 的算法探讨](#item-tech-news-2) ⭐️ 8.0/10
3. [Asahi Linux 发布 7.4 版本进展报告](#item-tech-news-3) ⭐️ 8.0/10
4. [SK 海力士提前量产 HBM4E 内存](#item-tech-news-4) ⭐️ 8.0/10
5. [Nvidia 的 AI 芯片对全球极紫外光刻产能的占用率升至 6% 至 9%](#item-tech-news-5) ⭐️ 7.0/10
6. [研究人员在简化轮数的 SHA-512 变体上实现新的碰撞攻击](#item-tech-news-6) ⭐️ 7.0/10
7. [英伟达计划转型为前沿模型公司并开拓长期循环收入](#item-tech-news-7) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenAI 推送数学手稿宣称攻克完整强 BSD 猜想](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652752812&amp;idx=1&amp;sn=e4b4baf8d4f0c992883bf64cbeb24fdd) ⭐️ 9.0/10

OpenAI 在 GitHub 推送了多篇数学预印本手稿，宣称其内部 AI 模型已证明了作为七大千禧年难题之一的完整强 BSD（Birch and Swinnerton-Dyer）猜想，并将结论从一维椭圆曲线推广至高维阿贝尔簇。这距离其于 12 月 19 日宣称证出弱版 BSD 猜想仅过去了 6 天。目前相关成果与形式化证明文件仍处于“未核查”状态，最终的正确性裁决权仍掌握在人类数学家手中。

rss · 新智元 · 12月27日 12:59

**「背景介绍」** BSD 猜想是数论中关于椭圆曲线及阿贝尔簇的重要悬赏问题，弱版主要关注秩与沙群的有限性，而强版则进一步对 L 函数的首项系数及其各项精细算术不变量给出了精确的等式关系。此前，数学界在处理高维阿贝尔簇的全局延拓等核心难题时长期停滞不前。

**标签**: `#artificial intelligence`, `#mathematics`, `#BSD conjecture`, `#OpenAI`, `#research breakthrough`

---

<a id="item-tech-news-2"></a>
### [JSON Huang：在 GPU 上解析 JSON 的算法探讨](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 8.0/10

作者介绍了名为 JSON Huang 的 GPU JSON 解析算法，利用并行前缀和与状态机来实现高效解析。社区讨论指出，该算法旨在超越 simdjson 的吞吐量和能效，并探讨了其在数据库（如 UStore DBMS）混合负载及大规模批处理中的应用前景。

hackernews · matthewmatthew · 12月27日 16:51 · [社区讨论](https://news.ycombinator.com/item?id=51075712)

**「背景」** 传统 JSON 解析主要依赖 CPU 进行串行或 SIMD 加速处理，而将复杂的文本解析结构映射到高度并行的 GPU 架构上则需要克服数据依赖和状态机转换等技术挑战。

**「影响」** 对于处理大规模批处理或分析型工作负载的开发者而言，如果能有效避免主机与设备间的数据传输开销，该算法未来有望提供比传统 CPU 解析更高的吞吐量与能效。

**「社区讨论」** 评论者认为该文清晰解释了并行计算中的前缀和及状态机应用，但也有人提醒，对于小文件而言，GPU 的调度和传输开销可能会抵消其性能优势，实际收益取决于数据规模与批量大小的阈值。

**标签**: `#GPU`, `#Algorithms`, `#Performance`, `#Databases`, `#Parsing`

---

<a id="item-tech-news-3"></a>
### [Asahi Linux 发布 7.4 版本进展报告](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

Asahi Linux 项目发布了 7.4 版本进展报告，详细介绍了针对 Apple Silicon 硬件的底层驱动开发与逆向工程成果。报告重点解析了触控板 Taptic Engine 的精密电磁控制机制以及音频采样率处理等底层技术细节。

hackernews · hjun1052 · 12月27日 10:13 · [社区讨论](https://news.ycombinator.com/item?id=51072336)

**「背景」** 由于 Apple Silicon 芯片采用高度定制且未公开的硬件架构，标准 Linux 内核无法直接驱动其大部分外设。Asahi Linux 团队长期通过逆向工程为这些苹果自研设备开发开源驱动程序。

**「社区讨论」** 社区读者对报告中展现出的极高技术深度和详细的逆向工程解析表示赞赏，尤其是关于触控板和音频采样率的剖析。同时，也有用户表示在 Touch ID 等功能完全支持之前，仍会继续观望并等待项目的进一步完善。

**标签**: `#Linux`, `#Apple Silicon`, `#Hardware`, `#Open Source`, `#Kernel`

---

<a id="item-tech-news-4"></a>
### [SK 海力士提前量产 HBM4E 内存](https://www.bloomberg.com/news/articles/2026-12-27/sk-hynix-starts-mass-output-of-hbm4e-early-amid-samsung-rivalry) ⭐️ 8.0/10

SK 海力士于 12 月 27 日宣布完成下一代 AI 用 DRAM“HBM4E”的开发并提前启动量产，先行投产八层 32 GB 版本。该版本由 8 颗 32 Gb DRAM 裸片垂直堆叠，采用第六代 10 纳米级工艺、12 纳米基底芯片和 Advanced MR-MUF 封装，每引脚速度超过 16 Gbps，能效较上一代 HBM4 提升逾 20%。此前该公司已于 6 月开始提供 12 层 48 GB 版本的送样。

telegram · zaihuapd · 12月27日 06:06

**「背景」** 高带宽内存（HBM）是面向人工智能和高性能计算的先进 DRAM 技术，随着 AI 芯片对数据传输带宽和能效的要求不断提高，各大内存厂商持续加速迭代新一代堆叠存储产品。

**「影响」** 由于 SK 海力士提前量产 HBM4E，采用该内存的下一代 AI 硬件和加速器有望获得更高的传输速度与能效提升，进一步加剧其与三星电子在高端内存市场的竞争。

**标签**: `#Hardware`, `#Artificial Intelligence`, `#Memory`, `#Semiconductors`

---

<a id="item-tech-news-5"></a>
### [Nvidia 的 AI 芯片对全球极紫外光刻产能的占用率升至 6% 至 9%](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

Epoch AI 的数据显示，英伟达对全球极紫外光刻（EUV）产能的占用比例已从 2023 年的 1% 激增至 2026 年的 6% 至 9%。这一显著增长凸显了当前人工智能芯片制造领域在硬件供应链和先进制程产能上的高度集中。

hackernews · acossta · 12月27日 13:29 · [社区讨论](https://news.ycombinator.com/item?id=51073598)

**「背景」** 极紫外（EUV）光刻技术是制造高精度处理器和先进半导体芯片的核心工艺。此前在 2023 年，英伟达的 AI 芯片仅占全球 EUV 光刻总产能的大约 1%。

**「社区讨论」** 评论者对单一荷兰公司垄断该关键技术所带来的供应链脆弱性表示担忧，并对全球其余 EUV 产能的具体用途以及未来计算瓶颈可能向能源和散热转移展开了讨论。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://epoch.ai/data-insights/nvidia-euv-capacity-share">Nvidia&#x27;s AI chips use 6–9% of world EUV capacity, up from 1% ...</a></li>
<li><a href="https://ai-tldr.dev/releases/epoch-nvidia-euv-capacity-share/">Epoch AI — Nvidia&#x27;s AI chips use 6–9% of world EUV capacity ...</a></li>

</ul>
</details>

**标签**: `#hardware`, `#artificial intelligence`, `#supply chain`, `#semiconductors`, `#nvidia`

---

<a id="item-tech-news-6"></a>
### [研究人员在简化轮数的 SHA-512 变体上实现新的碰撞攻击](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

研究人员发布了一篇关于 SHA-512 简化轮数变体碰撞攻击新进展的论文。该研究显著降低了计算成本，并增加了可攻击的步数深度。不过，完整的 80 步 SHA-512 算法目前仍未被破解。

hackernews · quantumauditlab · 12月27日 11:10 · [社区讨论](https://news.ycombinator.com/item?id=51072633)

**「背景」** SHA-512 是属于 SHA-2 家族的密码学哈希函数，包含 80 个处理步骤。密码分析学中常通过研究减少轮数的简化变体，来评估底层设计抵抗碰撞攻击的安全边界。

**「社区讨论」** 评论指出，虽然针对 38 步 SHA-512 的碰撞攻击成本已大幅下降，且该方法同样适用于 SHA-256 的 38 至 39 步，但完整的 80 步算法依然安全。多位评论者强调，这并非对完整算法的直接破解，SHA-2 自发布 25 年以来整体依然保持稳固。

**标签**: `#cryptography`, `#security`, `#sha-512`, `#computer systems`

---

<a id="item-tech-news-7"></a>
### [英伟达计划转型为前沿模型公司并开拓长期循环收入](https://news.google.com/rss/articles/CBMi4AJBVV95cUxNUGp2R0tST1BlOXg3YWQzVkc2b3JSY2JKQ3ZPaXY5ZEhXMDFEZjIyRllDWWVmVGtFTWtuVUpuQzB0c3l2cGJ6bHZBQkRoUnRRS29XT3lDLTJ5enc1MnJ1LUl4YlZMNVczbjI5Y0dRUml2MnBSNHZNalN3cEN6SGtBUmpydk1lWWR3N18tWHlYZmxlbEp6TkpCRHA1Nm83OVVsbklieHo5cm1GTDdEaF9fZG91eXVMdlNlcWdvTlVndGk5QVhESXdLeURaY3R2NFU3MUR4akMzazc0ak5LSUJYV0tPTEFfeHhaREdadTZaV04tUmlweDFsaWpDUHNfMEZ3N0F3U0xxenJsZDRsU1piSHh5RXR3MXRnRWtoR1lSMkpKUzZqYjdraG9mbXEwSTNqOU9MNmM5UElseTBTVHN1X2NnX2V4dE9idElpSktfU2xuRXFQdURpbjh0VTQ4T3g5?oc=5) ⭐️ 7.0/10

英伟达首席执行官黄仁勋透露，公司计划转型为前沿模型公司，通过出租人工智能硬件并对芯片进行长达数十年的监控，以获取大规模的循环收入。这一战略调整标志着英伟达将进一步深入云服务与模型领域，并在某种程度上与自身的核心大客户展开竞争。

google\_news · Tom&\#x27;s Hardware · 12月27日 14:00

**「背景介绍」** 长期以来，英伟达主要通过销售图形处理器（GPU）和相关人工智能硬件来获取一次性硬件销售收入，而其大型客户则主要构建并运营云计算与前沿人工智能模型。

**「影响与展望」** 此举可能会改变现有的云计算与人工智能硬件市场格局，使英伟达从单纯的硬件供应商转变为直接向终端用户提供模型服务的竞争者，从而对其现有的顶级硬件买家客户关系带来潜在挑战。

**标签**: `#Nvidia`, `#Artificial Intelligence`, `#Hardware`, `#Business Strategy`, `#Cloud Computing`

---
{% endraw %}

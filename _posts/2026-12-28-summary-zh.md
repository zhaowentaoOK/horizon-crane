---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 52 条内容中筛选出 7 条重要资讯。

---

**科技新闻**
1. [OpenAI 宣称利用 AI 模型证明完整强 BSD 猜想](#item-tech-news-1) ⭐️ 9.0/10
2. [英伟达 AI 芯片的全球 EUV 产能占比从 2023 年的 1%跃升至 6%至 9%](#item-tech-news-2) ⭐️ 8.0/10
3. [Asahi Linux 发布 7.4 版本进展报告](#item-tech-news-3) ⭐️ 8.0/10
4. [SK 海力士提前量产 HBM4E 内存，八层 32 GB 版本先行](#item-tech-news-4) ⭐️ 8.0/10
5. [M4 Max 芯片在 Linux 下续航提升最高可达 2.8 倍](#item-tech-news-5) ⭐️ 7.0/10

**财经新闻**
1. [特朗普不签也不否决芯片出口管制法案](#item-finance-news-1) ⭐️ 9.0/10
2. [特朗普称美联储为美国最大敌人并施压降息](#item-finance-news-2) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenAI 宣称利用 AI 模型证明完整强 BSD 猜想](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652752812&amp;idx=1&amp;sn=e4b4baf8d4f0c992883bf64cbeb24fdd) ⭐️ 9.0/10

OpenAI 向 GitHub 推送了多篇数学手稿，总裁 Greg Brockman 称其已证明「七大千禧难题」之一的完整强 BSD 猜想。在继 12 月 19 日发布涉及弱版 BSD 猜想（即秩 r 与沙群有限性）的 4 篇论文之后，圣诞节期间更新的最新手稿将结论从一维椭圆曲线推广至任意数域上的高维阿贝尔簇，并通过引入四部曲《合成算术上同调》等新工具锁定了首项系数 c。目前相关手稿的审核栏仍标为「未核查」，其机器翻译出的形式化题面与最终结论仍需等待数学界的独立裁决与审查。

rss · 新智元 · 12月27日 12:59

**「背景介绍」** 伯奇和斯温纳顿-戴尔猜想（BSD 猜想）是数学界著名的七大千禧年大奖难题之一，核心关乎椭圆曲线及阿贝尔簇的有理点。此前，麻省理工学院数学家 Andrew Sutherland 曾对数日前发布的弱版 BSD 证明完成了 226.6 万行 Lean 形式化代码的检查。

**「技术影响」** 这一进展展示了自动化数学推理和生成全新数学理论的潜力，将前沿数学研究的迭代速度大幅提升。不过，由于形式化题面与克雷原题的一致性及证明逻辑仍需人工把关，其实际学术有效性仍取决于后续的同行评议。

**标签**: `#artificial intelligence`, `#mathematics`, `#machine learning`, `#research breakthrough`, `#OpenAI`

---

<a id="item-tech-news-2"></a>
### [英伟达 AI 芯片的全球 EUV 产能占比从 2023 年的 1%跃升至 6%至 9%](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 8.0/10

一项分析显示，英伟达的 AI 芯片目前消耗了全球 6%至 9%的极紫外（EUV）光刻产能，而这一比例在 2023 年仅为 1%。这一显著增长凸显了人工智能硬件需求对全球半导体制造供应链的巨大占用。

hackernews · acossta · 12月27日 13:29 · [社区讨论](https://news.ycombinator.com/item?id=51073598)

**「背景」** 极紫外（EUV）光刻技术是制造最先进半导体芯片（包括高端 GPU 和高带宽内存）的关键且高度受限的生产环节，目前全球范围内仅有少数供应商能够提供相关设备。

**「社区讨论」** 评论指出，高带宽内存（HBM）的制造占去了约一半的 EUV 产能且几乎全被 AI 数据中心垄断，这让依赖消费级通用硬件进行创新的初创企业面临更高的资本门槛。此外，社区成员也对全球极紫外光刻设备供应过度集中于单一荷兰供应商的供应链脆弱性表示担忧。

**标签**: `#artificial intelligence`, `#hardware`, `#semiconductors`, `#supply chain`, `#nvidia`

---

<a id="item-tech-news-3"></a>
### [Asahi Linux 发布 7.4 版本进展报告](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

Asahi Linux 项目发布了 7.4 版本进展报告，详细介绍了针对 Apple Silicon 硬件的逆向工程成果，涵盖触控板机制以及音频采样率等深层技术细节。该报告展示了团队在开源硬件适配和底层系统工程方面的持续技术突破。

hackernews · hjun1052 · 12月27日 10:13 · [社区讨论](https://news.ycombinator.com/item?id=51072336)

**「背景」** Asahi Linux 项目致力于将 Linux 操作系统完整适配并移植到基于 Apple Silicon 的苹果芯片设备上，其定期发布的进展报告详细记录了逆向工程和驱动开发的最新突破。

**「社区讨论」** 评论者对报告中关于 Apple 触控板和音频采样率等深度的逆向工程细节表示赞赏，认为该项目的更新信息量极大。同时，部分用户表示仍在等待 Touch ID 等功能的完善，再考虑在主力设备上进行安装。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://asahilinux.org/2026/12/progress-report-7-4/">Progress Report: Linux 7.4 - Asahi Linux</a></li>

</ul>
</details>

**标签**: `#Asahi Linux`, `#Apple Silicon`, `#Operating Systems`, `#Reverse Engineering`

---

<a id="item-tech-news-4"></a>
### [SK 海力士提前量产 HBM4E 内存，八层 32 GB 版本先行](https://www.bloomberg.com/news/articles/2026-12-27/sk-hynix-starts-mass-output-of-hbm4e-early-amid-samsung-rivalry) ⭐️ 8.0/10

SK 海力士于 12 月 27 日宣布完成下一代 AI 用 DRAM“HBM4E”的开发，并比原计划提前启动量产，先行投产由 8 颗 32 Gb DRAM 裸片垂直堆叠的八层 32 GB 版本。该产品采用第六代 10 纳米级工艺 DRAM、12 纳米基底芯片和 Advanced MR-MUF 封装，每引脚速度超过 16 Gbps，能效较上一代 HBM4 提升逾 20%。此前该公司已于 6 月开始 12 层 48 GB 版本的送样。

telegram · zaihuapd · 12月27日 06:06

**「背景」** 随着人工智能对高带宽、大容量内存的需求不断增长，高带宽内存（HBM）技术持续迭代以提供更高的传输速度和能效。SK 海力士与三星电子等厂商在下一代 HBM 产品的研发和量产进度上竞争激烈。

**「影响」** 该内存的提前量产将为新一代高性能 AI 系统提供速度更快、能效更高的硬件支持，同时也加剧了存储芯片制造商之间的市场竞争。

**标签**: `#Hardware`, `#AI`, `#Semiconductors`, `#Memory`

---

<a id="item-tech-news-5"></a>
### [M4 Max 芯片在 Linux 下续航提升最高可达 2.8 倍](https://axxzywastaken.github.io/aurora-feed/) ⭐️ 7.0/10

针对搭载 M4 Max 芯片的 MacBook 运行 Linux 系统的分析表明，相较于 macOS，其电池续航时间最高可提升 2.8 倍，且空闲功耗显著降低。具体测试数据显示，Linux 环境下的空闲功耗为 2.56 瓦（约为 macOS 上 4.78 瓦的 46%），静态桌面状态下 GPU 唤醒次数为零且后台任务运行在能效核上。不过，这些测试是在低屏幕亮度以及 12 秒采样周期等特定条件下进行的。

hackernews · cwaffles · 12月28日 00:56 · [社区讨论](https://news.ycombinator.com/item?id=51080048)

**「背景」** Apple Silicon 芯片采用统一内存架构和异构核心设计，长期以来在 macOS 上拥有极佳的能效表现。然而，由于苹果硬件专有架构的复杂性，将 Linux 移植到这些芯片上需要专门的驱动程序和电源管理适配，此前其电源效率往往难以在所有场景下超越原生系统。

**「影响」** 这一发现为希望在苹果顶级硬件上使用 Linux 的开发者和高级用户提供了更强的续航支持，但用户在决定切换系统前需要权衡驱动成熟度与特定测试条件的局限性。

**「社区讨论」** 评论者认为，如果这些数据属实，结合苹果优秀的硬件做工与 Linux 的高可配置性，MacBook 有望成为理想的开发者笔记本。部分用户指出，尽管如此，日常使用中仍需考虑硬件兼容性以及替代系统的实际折腾成本。

**标签**: `#Linux`, `#Apple Silicon`, `#Hardware`, `#Power Management`, `#Developer Tools`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [特朗普不签也不否决芯片出口管制法案](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 9.0/10

美国总统特朗普表示将不会签署《2026 年出口管制现代化法案》但也不予否决，该法案预计将在 2027 年 1 月 1 日自动生效成为联邦法律。

telegram · zaihuapd · 12月28日 01:01

**「背景」** 此前美国对华芯片限制主要依赖商务部的行政规章，新法案则直接将具体的芯片性能门槛写入法律，并把监管范围从硬件扩大至云计算、代工产能以及人工智能模型算法。

**标签**: `#semiconductors`, `#export controls`, `#artificial intelligence`, `#geopolitics`, `#regulatory policy`

---

<a id="item-finance-news-2"></a>
### [特朗普称美联储为美国最大敌人并施压降息](https://www.cnbc.com/2026/12/28/trump-fed-rates-inflation-warsh.html) ⭐️ 8.0/10

美国总统唐纳德·特朗普在社交媒体上将联邦储备委员会（即美联储，负责制定美国货币政策的机构）称为该国“最危险的敌人”，并再次要求大幅降低利率。此前在 2026 年 12 月 9 日的会议上，美联储刚刚将联邦基金利率（即商业银行之间短期借贷的利率）上调 25 个基点至 4.00%至 4.25%。

rss · CNBC Finance · 12月28日 02:29

**「背景」** 在美联储于 2026 年 12 月进行上调之前，美国 11 月的通货膨胀率（即商品和服务价格普遍上涨的水平）为 3.7%，明显高于美联储设定的 2%的目标水平，促使当时美联储主席凯文·沃什为主张维持较高利率进行了辩护。

**「影响」** 这加剧了行政部门与保持独立性的中央银行之间的政治对立，可能对未来的货币政策走向和金融市场预期产生干扰。

**标签**: `#Federal Reserve`, `#Interest Rates`, `#Monetary Policy`, `#Economy`

---
{% endraw %}

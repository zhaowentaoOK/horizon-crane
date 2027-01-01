---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 60 条内容中筛选出 6 条重要资讯。

---

**科技新闻**
1. [River AI 发布 2.66 万亿参数开源权重模型 River-1-Base](#item-tech-news-1) ⭐️ 9.0/10
2. [xAI 以测试版形式推出 Grok 5](#item-tech-news-2) ⭐️ 9.0/10
3. [ReconX 在两千余个网站发现针对 iPhone 的 DarkSword 等攻击工具](#item-tech-news-3) ⭐️ 8.0/10
4. [SpaceX Super Intelligence 发布 Grok 5，初创公司 River 推出 River-1-Base](#item-tech-news-4) ⭐️ 7.0/10

**财经新闻**
1. [美国签署法案禁止中国汽车销售至 2042 年](#item-finance-news-1) ⭐️ 9.0/10

**科技博客**
1. [Applying Moral Mazes to Big Tech](#item-tech-blog-1) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [River AI 发布 2.66 万亿参数开源权重模型 River-1-Base](https://river.ai/river-1-base) ⭐️ 9.0/10

River AI 推出了 River-1-Base，这是一个拥有 2.66 万亿参数的开源权重模型。该发布在技术社区中引发了广泛关注，其极大的模型规模引发了关于开源大模型参数量级的新讨论。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「背景」** 在大模型领域中，稀疏架构（如 Mixture-of-Experts）通过在每个 token 仅激活一部分参数，使超大规模模型的训练和推理成为可能，而高参数量和超长上下文窗口则是当前前沿基础模型演进的关键方向。

**「社区讨论」** 社区成员对该模型的巨大参数规模表示惊叹，并将其与现有商业模型进行对比。有评论者指出，River AI 作为新进入者直接涉足如此规模的模型令人意外，同时也有人担忧未来下载开源权重可能面临更严格的限制条件。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://river.ai/river-1-base">Introducing River - 1 - Base : Beyond Frontier Efficiency — River</a></li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#large language models`, `#computer systems`

---

<a id="item-tech-news-2"></a>
### [xAI 以测试版形式推出 Grok 5](https://spacexsi.com/news/grok-5) ⭐️ 9.0/10

xAI（SpaceX Super Intelligence）发布了 Grok 5 测试版，该模型面向编程、工程和知识工作，API 价格在测试期间享受五折优惠，标准定价为每百万输入 token 2 美元、输出 6 美元、缓存 0.2 美元，并大幅提高了用量上限。Grok 5 采用 1.8 万亿参数的 looped transformer 架构，使用 22 万块 NVIDIA GPU 和 100 万亿 token 历时 11 天训练完成。该公司宣称该模型在 SpaceX 与特斯拉的工程基准上超过了所有公开模型，且在 Grok Bot 中的首条回复速度提升了约 60%。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「背景」** 大型语言模型通常基于 transformer 架构进行预训练，而参数规模和训练 token 数量是衡量其算力投入与性能上限的关键指标。随着 GPU 集群规模的扩大，前沿模型正朝着万亿参数及超大规模数据训练的方向演进。

**「影响」** Grok 5 的测试版开放及五折 API 费率为开发者和工程人员提供了低成本接入高性能前沿模型的机会，但由于采取测试版申请制，实际可用性仍受到一定限制。

**「社区讨论」** 评论者对 Grok 5 公布的万亿参数、100 万亿训练 token 等详细技术指标表示关注，并注意到其训练速度相比数月前的版本大幅提升。部分用户赞赏了其 RL 栈的灵活性与平衡安全防护与用户自主性的立场，也有人探讨了各 AI 实验室之间算法优化的同质化或差异化趋势。

**标签**: `#artificial intelligence`, `#machine learning`, `#large language models`, `#neural network architecture`

---

<a id="item-tech-news-3"></a>
### [ReconX 在两千余个网站发现针对 iPhone 的 DarkSword 等攻击工具](https://reconx.io/research/darksword-iphone-hack-infected-websites) ⭐️ 8.0/10

安全研究机构 ReconX 截至 12 月 30 日发现，超过 2000 个网站被植入了 DarkSword 和 Coruna 等针对 iPhone 的攻击工具，其中包含 500 多个公共机构、银行、学校、医院、企业和媒体的网站。该工具采用零点击漏洞利用方式，用户只需打开被感染网页即可能遭到入侵。其中，运行 iOS 18.4 至 18.7.2 的设备会遭受 DarkSword 攻击，导致信息、已存密码和加密钱包被读取，且攻击者目前正在针对 iOS 26 并曾在 26.0.0 上取得成功。

telegram · zaihuapd · 12月31日 07:55

**「背景」** 零点击攻击是指无需受害者进行任何交互（如点击链接或下载文件）即可触发并完成漏洞利用的网络攻击手段。移动设备由于承载大量敏感个人及凭证数据，长期以来一直是针对性网络攻击的重要目标。

**「影响」** 使用受影响 iOS 版本的用户在访问相关被感染网站时面临数据泄露的风险，建议相关机构和用户密切关注官方安全公告并及时更新系统。

**标签**: `#cybersecurity`, `#ios`, `#vulnerabilities`, `#mobile-security`

---

<a id="item-tech-news-4"></a>
### [SpaceX Super Intelligence 发布 Grok 5，初创公司 River 推出 River-1-Base](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 7.0/10

在 2026 年底，SpaceX Super Intelligence 与初创公司 River 分别发布了新型人工智能模型。SpaceX 推出的 Grok 5 是一款 1.8 万亿参数的循环 Transformer 模型，使用全新 C++ 栈在 22,000 张 NVIDIA GPU 上历时 11 天训练完成，其 Artificial Analysis 评分达到 60 分，较上一代 Grok 4.7 提升了 25 分。由前 xAI 联合创始人 Igor Babuschkin 领导的 River 则发布了 River-1-Base，这是一款 2.66 万亿参数（528 亿激活参数、100 万上下文窗口）的开源权重模型，由 4 人团队在 NVIDIA GB300 GPU 上历时约 60 天构建。

rss · Simon Willison · 12月31日 23:33 · [社区讨论](https://news.ycombinator.com/item?id=51140320)

**「背景」** 长期以来，大型语言模型实验室在训练细节、算力消耗以及硬件利用率等核心数据上往往保持高度保密。此次两家机构在年终发布中罕见地公开了详细的架构、参数规模以及训练硬件使用情况。

**「社区讨论」** 社区成员 privacyishuman 指出，基准测试成绩并不能完全决定日常使用体验，实际交互感和审查程度同样重要；keyle 则对 Grok 5 官方声明中“超越所有公开可用模型”的表述中使用的“公开”一词表示关注。

**标签**: `#artificial intelligence`, `#machine learning`, `#language models`, `#grok`, `#industry news`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美国签署法案禁止中国汽车销售至 2042 年](https://www.reuters.com/world/us/trump-signs-legislation-ban-chinese-cars-through-least-2042-2026-12-31/) ⭐️ 9.0/10

美国总统特朗普于 12 月 30 日签署了一项国会通过的法案，禁止与中国有关联的汽车及相关软件和车联网硬件在美国进口、制造和销售，禁令将至少持续到 2042 年。

telegram · zaihuapd · 12月31日 07:18

**「背景」** 该法案以国家安全和就业为由制定，并授权美国商务部可将禁令无限期延长。

**「影响」** 这项禁令切断了中国车企及相关供应链在美国市场的销售渠道，将对全球汽车行业的市场布局产生重大影响。

**标签**: `#US-China relations`, `#Automotive industry`, `#Legislation`, `#Trade policy`, `#National security`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [Applying Moral Mazes to Big Tech](https://seangoedecke.com/moral-mazes/) ⭐️ 8.0/10

rss · Sean Goedecke · 1月1日 00:00

**「背景」** 作者基于罗伯特·杰卡尔（Robert Jackall）的经典社会学著作《道德迷宫》，探讨了大型企业中真实的组织动力学与激励机制。尽管该书最初描绘的是上世纪 80 年代的传统制造业巨头，但其核心观察对于理解现代大型科技公司的运作逻辑依然具有极高的参考价值。

**「方案」** 文章指出，科技从业者不应陷入纸面上的“商业伦理”，而必须直面职场的现实法则：服从上级、向上邀功并将细节与风险层层下压。管理层通过模糊的指令将技术不确定性带来的风险转嫁给资深工程师，而员工则需要在这种层级结构中建立信任与“舒适感”。同时，企业沟通中普遍存在的“职场黑话”并非单纯的欺骗，而是一种让各方心领神会的内部方言，能够有效缓解管理妥协带来的心理压力。这些复杂的组织现象并非科技行业独有，而是任何大规模人类协作中难以避免的结构性产物。

**「启示」** 理解大型科技公司内部真实的权力结构与激励机制，远比用理想化的标准要求企业更有助于职业生存。无论技术人员如何看待这些复杂的职场迷宫，认清现实并掌握其运作规律始终是立足大厂的必修课。

**标签**: `#organizational dynamics`, `#software engineering management`, `#corporate incentives`, `#career development`

---
{% endraw %}

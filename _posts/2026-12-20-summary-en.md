---
layout: default
title: "Horizon Summary: 2026-12-20 (EN)"
date: 2026-12-20
lang: en
---

{% raw %}
> From 53 items, 7 important content pieces were selected

---

**Technology News**
1. [OpenAI Proves BSD Rank Conjecture with Formal Verification in Lean](#item-tech-news-1) ⭐️ 9.0/10
2. [Exploring How Blind Programmers Read and Write Code](#item-tech-news-2) ⭐️ 7.0/10
3. [MIT + NO CLAUDE License \(MITNC-1.0\) Proposed on GitHub](#item-tech-news-3) ⭐️ 7.0/10
4. [Researchers Report Opus 5.5 Over-Triggering Bio-Safeguards on Routine Code](#item-tech-news-4) ⭐️ 7.0/10
5. [CMU researchers recover reinforcement learning curves from historical data without rewards](#item-tech-news-5) ⭐️ 7.0/10
6. [Nvidia Implements New Rules Requiring AI Clouds to Track GPU Renters](#item-tech-news-6) ⭐️ 7.0/10

**Financial News**
1. [U.S. Soldier Convicted of Wire Fraud Over Prediction Market Bets](#item-finance-news-1) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [OpenAI Proves BSD Rank Conjecture with Formal Verification in Lean](https://www.alphaxiv.org/pdf/2612.birch-and-swinnerton-dyer-rank-conjecture) ⭐️ 9.0/10

On December 19, OpenAI published a paper proving the Birch and Swinnerton-Dyer \(BSD\) rank conjecture for all elliptic curves over the rational numbers Q, establishing that the rank of the Mordell-Weil group equals the order of vanishing of the L-function at s=1. The accompanying results, which include the finiteness of the Tate-Shafarevich group for abelian varieties over number fields and the Riemann hypothesis for elliptic curve L-functions over Q, have been fully formalized and verified in the Lean proof assistant and published on GitHub. The formalization scope explicitly excludes generalizations to higher symmetric powers.

telegram · zaihuapd · Dec 20, 01:54

**「Background」** The Birch and Swinnerton-Dyer conjecture is one of the seven Millennium Prize Problems in mathematics, relating the arithmetic of elliptic curves to the behavior of their associated L-functions. Lean is an interactive theorem prover used to machine-check mathematical proofs and ensure absolute logical correctness.

**「Impact」** Mathematicians and researchers can now inspect and build upon machine-verified proofs for major arithmetic geometry conjectures using the released Lean formalization on GitHub.

**Tags**: `#artificial intelligence`, `#mathematics`, `#formal verification`, `#research`

---

<a id="item-tech-news-2"></a>
### [Exploring How Blind Programmers Read and Write Code](https://quin.fyi/posts/what-code-looks-like.html) ⭐️ 7.0/10

An exploration by mwcampbell details how blind programmers navigate, read, and write code using specialized screen readers and high-speed audio feedback. The analysis highlights the tools and techniques developers rely on to comprehend complex codebases without visual displays.

hackernews · mwcampbell · Dec 19, 14:10 · [Discussion](https://news.ycombinator.com/item?id=50965110)

**「Background」** Blind and visually impaired software engineers traditionally use screen reading software and specialized speech synthesizers, such as ETI Eloquence or Emacspeak, configured to output text and structural code cues at speeds far exceeding normal conversational rates.

**「Community Discussion」** Commenters discussed personal experiences working with blind developers, noting that speech synthesizers are often tuned to extreme speeds that require significant practice to comprehend. Others shared historical context regarding pioneering setups like Emacspeak and alternative high-speed screen reading configurations.

**Tags**: `#software engineering`, `#accessibility`, `#developer tools`, `#screen readers`

---

<a id="item-tech-news-3"></a>
### [MIT + NO CLAUDE License \(MITNC-1.0\) Proposed on GitHub](https://github.com/the-shop/mitnc) ⭐️ 7.0/10

A new source-available license called MITNC-1.0 has been proposed on GitHub, combining terms from the MIT license with explicit restrictions against use by Anthropic&\#x27;s Claude AI. The proposal has drawn widespread attention and debate regarding the intersection of software licensing, open-source principles, and AI provider restrictions.

hackernews · grej · Dec 19, 16:14 · [Discussion](https://news.ycombinator.com/item?id=50966598)

**「Background」** Developers and creators frequently use custom licenses or restrictive clauses to address concerns over AI models consuming and repurposing public codebases without consent or appropriate terms. Historical precedents include Douglas Crockford&\#x27;s modified MIT license prohibiting use for evil.

**「Community Discussion」** Hacker News commenters debated the legal viability and symbolic nature of the license, comparing it to activist art boycotts or Douglas Crockford&\#x27;s famous ethical clauses. Some participants argued that traditional copyleft licenses like the AGPL offer a more effective mechanism for restricting corporate AI consumption.

**Tags**: `#licensing`, `#artificial intelligence`, `#open source`, `#community`

---

<a id="item-tech-news-4"></a>
### [Researchers Report Opus 5.5 Over-Triggering Bio-Safeguards on Routine Code](https://news.ycombinator.com/item?id=50968353) ⭐️ 7.0/10

A biomedical postdoc reported that Claude&\#x27;s Opus 5.5 model began incorrectly flagging routine deep learning code and grant proposals involving human blood cell data as bio-safety violations, while older models like Fable 5.2 continue to function normally. The user stated that the issue emerged after approximately two months of utilizing a discounted Claude For Science subscription package. The restrictive behavior halted legitimate computational analysis work without providing a reliable avenue for override.

hackernews · f6v · Dec 19, 18:29

**「Background」** AI providers deploy automated content filters and safety guardrails to prevent large language models from assisting with dangerous biological, chemical, or cyber operations. These filters frequently rely on keyword heuristics that can misinterpret legitimate scientific research terminology as prohibited content.

**「Impact」** Researchers attempting to use Opus 5.5 for routine bioinformatics tasks face sudden workflow interruptions and must switch to alternative models or providers to complete their coding and grant-writing tasks.

**「Community Discussion」** Commenters noted that similar over-aggressive filtering affects security hardening tasks, with models frequently redirecting users to specialized research programs. Some participants argued that these restrictive safety boundaries may be intentional commercial strategies to funnel enterprise users toward expensive, specialized licensing tiers.

**Tags**: `#artificial intelligence`, `#biomedical research`, `#ai safety`, `#software engineering`, `#industry news`

---

<a id="item-tech-news-5"></a>
### [CMU researchers recover reinforcement learning curves from historical data without rewards](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652750205&amp;idx=3&amp;sn=9c97007149ea571376371001ffe88e02) ⭐️ 7.0/10

Researchers from CMU, UIUC, Tufa Labs, and Harvard University demonstrated that the complete reinforcement learning learning curve can be recovered from historical rollout archives without using reward labels or filtering correct answers. By performing a single maximum likelihood update per batch on historical data in original chronological order starting from the base model, the approach closely matches original performance trajectories across multiple reasoning benchmarks. The team explains that directly replaying standard reinforcement learning fails due to baseline expectation mismatches under off-policy conditions, whereas maximum likelihood bypasses these gradient instability issues.

rss · 新智元 · Dec 19, 23:25

**「Online Reinforcement Learning Rollouts」** In online reinforcement learning for large language models, training samples or rollouts are typically generated dynamically by the current policy and discarded after updating parameters, leaving training trajectories encapsulated entirely within the final model weights rather than preserved data archives.

**Tags**: `#artificial intelligence`, `#machine learning`, `#reinforcement learning`, `#research`

---

<a id="item-tech-news-6"></a>
### [Nvidia Implements New Rules Requiring AI Clouds to Track GPU Renters](https://news.google.com/rss/articles/CBMiowJBVV95cUxQcEZLN2hYdFYwLXFpZkRwdGtoV3VhUVhrT2VaXzlvSXVySFNYV2dkZFVsRUI3SmR5ek5Kd0NnVzdzd1FyUUJWZndfYzEyV1djSU1NR296cjdYSWgwWS0wenZ2dUJyZkl4MU16Tk1uakhzc2RiVGJTWUllZTRZMktPUFNmR2I2dXJBd1l0UXYyRWthdXZiTkxBRlhOamJteHp5U1VGWmplQ2h1bm4yOWNLQy16eDgxT0ZlNVlhMWNTTC0tUUM4UkFUX2RfekxuX3BYRVMwbHZaLUFzU19USzhlaXh5WGxxSWRwYlQ3Z01YeDBKOE1BR2pVRnIwZ0k5OTVFOTRJdEx4ZHNkMExzcmFKNDR0ZGp4UTU2a0I1aERtX2hBTDA?oc=5) ⭐️ 7.0/10

Nvidia has instituted new rules requiring cloud providers to strictly track the actual end-users who rent their AI GPUs. This policy specifically targets unauthorized Chinese remote access to high-end hardware and carries the risk of causing shipment delays for affected infrastructure providers.

google\_news · Tom&\#x27;s Hardware · Dec 19, 15:50

**「Background」** U.S. export controls and Nvidia&\#x27;s own compliance frameworks have faced ongoing scrutiny over how foreign entities leverage remote cloud infrastructure to bypass hardware sanctions on advanced AI accelerators.

**「Impact」** AI cloud providers face increased compliance burdens and administrative overhead to implement rigorous customer tracking mechanisms, which may slow down hardware deployment timelines.

**Tags**: `#artificial intelligence`, `#hardware`, `#cloud computing`, `#industry regulations`, `#semiconductors`

---

## Financial News

<a id="item-finance-news-1"></a>
### [U.S. Soldier Convicted of Wire Fraud Over Prediction Market Bets](https://www.cnbc.com/2026/12/18/polymarket-maduro-raid-gannon-van-dyke-wire-fraud-verdict.html) ⭐️ 7.0/10

A U.S. Army Special Forces soldier was convicted of wire fraud on Friday by a Manhattan federal court for using classified government information to trade on prediction market platform Polymarket, resulting in actual profits of more than $400,000.

rss · CNBC Finance · Dec 19, 04:28

**「Background」** Prediction markets are platforms where users buy and sell contracts based on the outcome of future events, such as political developments or news items.

**「Impact」** This case marks the first criminal insider trading conviction involving a prediction market platform, establishing a legal precedent for prosecuting individuals who misuse confidential information on such sites.

**Tags**: `#prediction markets`, `#wire fraud`, `#legal precedent`, `#Polymarket`, `#insider trading`

---
{% endraw %}

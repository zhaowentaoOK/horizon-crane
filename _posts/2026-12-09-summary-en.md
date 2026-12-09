---
layout: default
title: "Horizon Summary: 2026-12-09 (EN)"
date: 2026-12-09
lang: en
---

{% raw %}
> From 69 items, 7 important content pieces were selected

---

**Technology News**
1. [vLLM v0.35.0 Released With Python 3.14, CUDA 13.2, and New Model Support](#item-tech-news-1) ⭐️ 8.0/10
2. [State of AI 2026: Trends in Token Volume and Enterprise Spending](#item-tech-news-2) ⭐️ 8.0/10
3. [Debian APT May Drop Support for Legacy Repositories in 2027](#item-tech-news-3) ⭐️ 7.0/10
4. [Bluefin Linux Releases Dakotaraptor Beta Built Without Fedora](#item-tech-news-4) ⭐️ 7.0/10
5. [Introducing DPC: A New Video Generative World Model](#item-tech-news-5) ⭐️ 7.0/10

**Financial News**
1. [U.S.-China Tech Spending and Industrial Policy](#item-finance-news-1) ⭐️ 8.0/10
2. [Kalshi asks Supreme Court to delay sports prediction market case](#item-finance-news-2) ⭐️ 8.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [vLLM v0.35.0 Released With Python 3.14, CUDA 13.2, and New Model Support](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) ⭐️ 8.0/10

vLLM version 0.35.0 has been released, featuring 1,709 commits from 571 contributors. The release updates default release Docker images and environments to Python 3.14 and upgrades the default CUDA build to CUDA 13.2.1 with FlashInfer 0.7.6.post1, alongside ROCm 10.1 support. It introduces native serving support for new models including Kimi K3.1 Pro, Tencent HY4, Inkling 2, and NVIDIA Nemotron variants. Additionally, v0.35.0 delivers hardware-specific performance optimizations for NVIDIA Blackwell and Hopper architectures and AMD MI355X GPUs, as well as breaking changes that remove legacy models like Mamba1 and DBRX.

github · khluu · Dec 8, 11:07

**「Framework Context」** vLLM is an open-source high-throughput, memory-efficient LLM serving and inference engine designed to optimize memory management through techniques like PagedAttention. Major version updates typically bundle runtime environment upgrades, driver version dependencies, and core hardware accelerator integrations for newly released model architectures.

**「Upgrade and Compatibility Notice」** Users upgrading to v0.35.0 must account for breaking changes that remove deprecated components—such as Mamba1 models, DBRX, and the lm-format-enforcer structured-outputs backend—while ensuring compatibility with the new default Python 3.14 runtime and updated CUDA 13.2 or ROCm 10.1 environments.

**Tags**: `#Artificial Intelligence`, `#Machine Learning`, `#Open Source`, `#Software Engineering`, `#Computer Systems`

---

<a id="item-tech-news-2"></a>
### [State of AI 2026: Trends in Token Volume and Enterprise Spending](https://openrouter.ai/state-of-ai/2026) ⭐️ 8.0/10

An analysis of the artificial intelligence landscape in 2026 highlights shifts in token usage volume, enterprise spending patterns, and model switching behavior derived from aggregated data. The report notes that while 57% of enterprises used more tokens in November than in June, nearly a third experienced a decline in overall spending. Additionally, the data indicates that model switching behavior among users is accelerating.

hackernews · vinhnx · Dec 8, 17:00 · [Discussion](https://news.ycombinator.com/item?id=50810899)

**「Background」** OpenRouter operates as a multi-model AI inference platform and aggregation hub, processing large volumes of real-world large language model interactions that researchers use for empirical usage studies.

**「Impact」** Organizations face shifting economic dynamics where rising token consumption does not necessarily correlate with increased software spending, requiring closer monitoring of provider costs and caching efficiency.

**「Community Discussion」** Commenters noted that OpenRouter represents a smaller window compared to the broader AI market, where the majority of global traffic continues to flow directly through major labs like Anthropic and OpenAI. Users also discussed how rapid provider switching can introduce cache-breaking costs, and debated the security practices preventing model weights from leaking.

<details><summary>References</summary>
<ul>
<li><a href="https://arxiv.org/abs/2601.10088">[2601.10088] State of AI : An Empirical 100 Trillion Token ...</a></li>
<li><a href="https://openrouter.ai/state-of-ai">State of AI 2025: 100T Token LLM Usage Study | OpenRouter</a></li>

</ul>
</details>

**Tags**: `#artificial intelligence`, `#machine learning`, `#industry trends`, `#large language models`, `#software engineering`

---

<a id="item-tech-news-3"></a>
### [Debian APT May Drop Support for Legacy Repositories in 2027](https://lwn.net/Articles/1108845/) ⭐️ 7.0/10

Debian APT maintainer Julian Andres Klode announced that stable releases beginning in 2027 may drop support for legacy repository formats. The change follows the discovery and patching of a critical security vulnerability, tracked as CVE-2026-109518, which could have permitted remote code execution through attacker-controlled packages. As a result, users and repository owners will likely need to update their configurations before the 2027 rollout to maintain compatibility.

rss · LWN.net · Dec 8, 15:00

**「Background」** Debian&\#x27;s Advanced Package Tool \(APT\) manages software installation and updates across Debian and its derivative Linux distributions, relying on structured repository metadata to fetch and verify packages.

**「Impact」** Administrators and developers maintaining custom or legacy Debian package repositories must migrate to supported formats before 2027 to prevent client update failures.

**Tags**: `#debian`, `#apt`, `#linux`, `#security`, `#software engineering`

---

<a id="item-tech-news-4"></a>
### [Bluefin Linux Releases Dakotaraptor Beta Built Without Fedora](https://lwn.net/Articles/1112290/) ⭐️ 7.0/10

The Bluefin Linux distribution has released its &quot;Dakotaraptor&quot; beta, abandoning its previous Fedora base to rebuild the operating system from scratch. The project now utilizes standard CNCF and Apache projects directly, bypassing traditional intermediary distribution tooling to deliver its desktop environment.

rss · LWN.net · Dec 8, 14:59

**「Background」** Bluefin previously relied on a Fedora foundation to build and distribute its desktop operating system. Linux distributions traditionally depend on upstream base distributions or specialized build toolchains to manage packages and system components.

**「Impact」** Users and developers evaluating the Dakotaraptor beta will experience a fundamentally different underlying architecture that relies on cloud-native and Apache ecosystem projects rather than Fedora-based packages and workflows.

**Tags**: `#Linux`, `#Operating Systems`, `#Open Source`, `#CNCF`, `#Software Engineering`

---

<a id="item-tech-news-5"></a>
### [Introducing DPC: A New Video Generative World Model](https://twitter.com/ylecun/status/tweet-2130297365361754480) ⭐️ 7.0/10

Researcher Dongwonn Kim introduced DPC \(Denoising Predictive Coding\), a new video generative world model that performs predictions within its own learned representation space. The release was highlighted via a retweet by Yann LeCun, drawing attention from the artificial intelligence and machine learning research community.

twitter · Yann LeCun · Dec 8, 13:44

**「Background」** Video generative world models attempt to simulate physical environments and predict future visual states from past observations.

**Tags**: `#artificial intelligence`, `#machine learning`, `#generative models`, `#video generation`, `#world models`

---

## Financial News

<a id="item-finance-news-1"></a>
### [U.S.-China Tech Spending and Industrial Policy](https://www.cnbc.com/2026/12/09/us-china-tech-industrial-policy.html) ⭐️ 8.0/10

From 2019 to 2024, China spent over $5 trillion on industrial policy, more than five times the $989.6 billion spent by the U.S., according to a Center for Strategic and International Studies report.

rss · CNBC Finance · Dec 8, 23:41

**「Background」** The figures estimate total state incentives including subsidies and below-market credit rates as part of a global technology-spending race.

**Tags**: `#Industrial Policy`, `#U.S.-China Relations`, `#Semiconductors`, `#Technology`

---

<a id="item-finance-news-2"></a>
### [Kalshi asks Supreme Court to delay sports prediction market case](https://www.cnbc.com/2026/12/07/kalshi-wants-scotus-to-punt-on-sports-prediction-markets-case.html) ⭐️ 8.0/10

Prediction market platform Kalshi filed a brief on Monday asking the Supreme Court to delay hearing New Jersey&\#x27;s petition regarding whether federal authorities or state governments have the power to regulate sports-related event contracts.

rss · CNBC Finance · Dec 8, 17:01

**「Background」** The legal dispute centers on conflicting federal appeals court rulings over whether sports prediction markets are federally regulated financial derivatives or state-governed sports betting.

**「Impact」** A Supreme Court decision to delay the case would postpone regulatory clarity for prediction market platforms, state regulators, and traders operating across the industry.

**Tags**: `#Prediction Markets`, `#Regulation`, `#Supreme Court`, `#Derivatives`, `#Legal`

---
{% endraw %}

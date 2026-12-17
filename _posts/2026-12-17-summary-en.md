---
layout: default
title: "Horizon Summary: 2026-12-17 (EN)"
date: 2026-12-17
lang: en
---

{% raw %}
> From 64 items, 8 important content pieces were selected

---

**Technology News**
1. [Own Your Phone Initiative Advocates for End-User Digital Sovereignty](#item-tech-news-1) ⭐️ 8.0/10
2. [CVE-2026-86990 iOS Camera Permission Bypass Flaw](#item-tech-news-2) ⭐️ 8.0/10
3. [Google Releases Gemini Live 1 and Gemini Live Duplex 1 Models](#item-tech-news-3) ⭐️ 8.0/10
4. [Tsinghua Researcher Proposes L\[1/2\] Complexity Algorithm for Elliptic Curve Cryptography](#item-tech-news-4) ⭐️ 8.0/10
5. [Chris Angelico Revives PEP 671 for Late-Bound Python Argument Defaults](#item-tech-news-5) ⭐️ 7.0/10
6. [A Technical Introduction to Xenomai and the Cobalt Realtime Core](#item-tech-news-6) ⭐️ 7.0/10

**Financial News**
1. [DOJ report accuses major banks of dropping Trump over politics](#item-finance-news-1) ⭐️ 8.0/10
2. [Bank Stocks Enter Bear Market After Record Losing Streak](#item-finance-news-2) ⭐️ 8.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Own Your Phone Initiative Advocates for End-User Digital Sovereignty](https://www.ownyourphone.org/) ⭐️ 8.0/10

The &\#x27;Own Your Phone&\#x27; initiative launched to advocate for end-user control, power symmetry, and non-discrimination regarding hardware and software execution on mobile devices. The framework asserts that post-sale device owners should retain equal or greater control over code execution than manufacturers, while protecting user choices from third-party app discrimination.

hackernews · todsacerdoti · Dec 16, 19:58 · [Discussion](https://news.ycombinator.com/item?id=50925154)

**「Background」** The Own Your Phone initiative is a European citizen initiative advocating for user control and non-discrimination regarding hardware and software execution on mobile devices.

**「Community Discussion」** Commenters expressed strong support for the initiative&\#x27;s focus on power symmetry and digital sovereignty, while noting practical challenges such as device financing models and the lack of incentives for third-party app compatibility on alternative operating systems.

<details><summary>References</summary>
<ul>
<li><a href="https://codeberg.org/own-your-phone/web">own-your-phone/web: Work in progress website for the Own your ...</a></li>

</ul>
</details>

**Tags**: `#mobile computing`, `#open source`, `#digital sovereignty`, `#hardware ownership`, `#privacy`

---

<a id="item-tech-news-2"></a>
### [CVE-2026-86990 iOS Camera Permission Bypass Flaw](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) ⭐️ 8.0/10

An analysis of CVE-2026-86990 details an iOS vulnerability where tapping Don&\#x27;t Allow on a permission prompt failed to stop certain applications from accessing the device camera. Apple patched this vulnerability on October 26, 2026, across iOS and iPadOS versions 27.2, 26.7.2, and 18.7.11, as well as macOS 27.2, 26.7.2, and visionOS 27.2.

hackernews · MrFinch · Dec 16, 19:19 · [Discussion](https://news.ycombinator.com/item?id=50924548)

**「Background」** Operating systems use permission frameworks to regulate app access to sensitive device hardware like cameras and microphones, requiring explicit user consent before granting access.

**「Impact」** Users running vulnerable pre-patch versions of iOS, iPadOS, macOS, or visionOS face potential privacy violations where denied camera permissions are bypassed by applications.

**「Community Discussion」** Commenters noted that privacy indicators like camera green dots have historically depended on process-level implementation rather than strict hardware enforcement, while others highlighted that the fix was explicitly detailed in the underlying vulnerability disclosure.

**Tags**: `#iOS`, `#Security`, `#Vulnerabilities`, `#Mobile Development`, `#Privacy`

---

<a id="item-tech-news-3"></a>
### [Google Releases Gemini Live 1 and Gemini Live Duplex 1 Models](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) ⭐️ 8.0/10

Google has released two real-time audio and video conversation models: Gemini Live 1 and the full-duplex Gemini Live Duplex 1. Developers can access these models for production voice agents and live interactions through Google AI Studio and the Gemini API, utilizing WebRTC and WebSocket protocols, asynchronous tool calling, and Google Search grounding.

hackernews · acossta · Dec 16, 20:07 · [Discussion](https://news.ycombinator.com/item?id=50925298)

**「Background」** Real-time multimodal AI interactions rely on low-latency streaming architectures to process audio, video, and text concurrently without chopping data into discrete single-modality steps.

**「Community Discussion」** One user reported experiencing an audio lag during a conversation in Google AI Studio where the text transcript remained ahead of the audio output, while others tested the new endpoints in AI Studio.

**Tags**: `#artificial intelligence`, `#machine learning`, `#apis`, `#multimodal ai`, `#google`

---

<a id="item-tech-news-4"></a>
### [Tsinghua Researcher Proposes L\[1/2\] Complexity Algorithm for Elliptic Curve Cryptography](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247970791&amp;idx=3&amp;sn=968ca5fcf9e27d2097cf34af718ac56f) ⭐️ 8.0/10

Kaiyi Zhang, a Mizuho Scholar postdoctoral researcher at Tsinghua University advised by Academician Xiaoyun Wang, has published a 37-page single-author paper introducing a classical algorithm with L\[1/2\] sub-exponential time complexity for the elliptic curve discrete logarithm problem \(ECDLP\) across arbitrary finite fields. Developed with substantial assistance from OpenAI Codex for algorithm design, mathematical derivation, and formalization, the work features an independent formal verification written in Lean 4 that awaits full human peer review. The author explicitly cautions that the practical performance crossover point—determining when this theoretical algorithm outpaces older methods—remains unproven at actual cryptographic scales.

rss · 量子位 · Dec 16, 10:05

**「Background on ECDLP and Cryptographic Security」** Proposed independently by mathematicians Neal Koblitz and Victor Miller in 1985, elliptic curve cryptography \(ECC\) provides security levels comparable to older systems like RSA using much smaller keys by relying on the extreme computational difficulty of reversing elliptic curve point additions. While Peter Shor&\#x27;s 1994 quantum algorithm threatened ECDLP, classical general algorithms previously faced exponential growth rates, requiring massive computational power as key lengths increased.

**Tags**: `#cryptography`, `#algorithms`, `#security`, `#mathematics`

---

<a id="item-tech-news-5"></a>
### [Chris Angelico Revives PEP 671 for Late-Bound Python Argument Defaults](https://lwn.net/Articles/1112333/) ⭐️ 7.0/10

Chris Angelico has revived PEP 671 with an updated proposal to introduce late-bound function argument defaults in Python. Posted for discussion at the end of November, the updated proposal addresses a long-standing pattern where argument defaults are calculated at definition time rather than runtime. An earlier push for the PEP stalled following discussions to turn it into a more general deferred-computation scheme.

rss · LWN.net · Dec 16, 15:53

**「Background」** In Python, function argument defaults are traditionally evaluated once when the function is defined, causing mutable default values like lists or dictionaries to persist across subsequent function calls.

**Tags**: `#Python`, `#Programming Languages`, `#Software Engineering`, `#PEP 671`

---

<a id="item-tech-news-6"></a>
### [A Technical Introduction to Xenomai and the Cobalt Realtime Core](https://lwn.net/Articles/1114418/) ⭐️ 7.0/10

An article by Richard Weinberger on the Sigma Star blog details the Xenomai realtime framework and its Cobalt core. Rather than transforming Linux into a realtime kernel, Xenomai places the Cobalt core inside the Linux kernel to run alongside it. An interrupt pipeline manages hardware interrupts between both kernels to achieve deterministic performance while maintaining a standard Linux programming environment for applications.

rss · LWN.net · Dec 16, 15:07

**「Background」** Standard Linux kernels are not inherently designed for hard realtime tasks because background kernel operations and non-deterministic interrupt handling can introduce unpredictable latency. Realtime extensions or dual-kernel architectures like Xenomai intercept interrupts and prioritize critical workloads to guarantee strict response times.

**Tags**: `#real-time systems`, `#linux kernel`, `#embedded systems`, `#operating systems`

---

## Financial News

<a id="item-finance-news-1"></a>
### [DOJ report accuses major banks of dropping Trump over politics](https://www.cnbc.com/2026/12/16/jeanine-pirro-jpmorgan-chase-capital-one-debanking-trump.html) ⭐️ 8.0/10

U.S. Attorney Jeanine Pirro announced a Department of Justice report accusing JPMorgan Chase and Capital One of dropping President Donald Trump and other clients over political views, while acknowledging that no federal laws were broken.

rss · CNBC Finance · Dec 16, 23:48

**「Background」** The investigation reviewed major U.S. lenders following a 2025 executive order directing regulators to examine whether financial institutions were improperly cutting off customers for their beliefs.

**Tags**: `#Banking`, `#Regulation`, `#Department of Justice`, `#JPMorgan Chase`, `#Capital One`

---

<a id="item-finance-news-2"></a>
### [Bank Stocks Enter Bear Market After Record Losing Streak](https://www.cnbc.com/2026/12/16/bank-stocks-fall-for-12-days-as-yield-and-cyber-risks-mount.html) ⭐️ 8.0/10

The SPDR S&amp;P Bank ETF fell 13% over a record 12 consecutive losing sessions, plunging the banking sector into a bear market amid a flattening yield curve and rising cybersecurity concerns.

rss · CNBC Finance · Dec 16, 22:44

**「Background」** A flattening yield curve—where the gap between short- and long-term Treasury yields narrows—pinches bank profits by increasing deposit funding costs relative to loan returns.

**Tags**: `#banking sector`, `#yield curve`, `#bear market`, `#cybersecurity`, `#financial markets`

---
{% endraw %}

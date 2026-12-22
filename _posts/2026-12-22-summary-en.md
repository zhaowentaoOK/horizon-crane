---
layout: default
title: "Horizon Summary: 2026-12-22 (EN)"
date: 2026-12-22
lang: en
---

{% raw %}
> From 84 items, 13 important content pieces were selected

---

**Technology News**
1. [Malicious Agent Skills on skills.sh Deliver Windows Infostealer](#item-tech-news-1) ⭐️ 8.0/10
2. [SpaceX Completes Starship Flight 16 Booster Catch and Sub-Orbital Flight](#item-tech-news-2) ⭐️ 8.0/10
3. [OpenAI Highlights GPT-Ada Progress on Long-Standing Physics Problems Amid Debate](#item-tech-news-3) ⭐️ 8.0/10
4. [Anthropic Releases Claude Opus 5.6 and Claude Sonnet 5.6](#item-tech-news-4) ⭐️ 8.0/10
5. [OpenWrt 25.12.7 Released to Fix Critical uHTTPd RCE Vulnerability](#item-tech-news-5) ⭐️ 8.0/10
6. [Open-Sourcing AI Reasoning Traces to Improve Model Distillation](#item-tech-news-6) ⭐️ 7.0/10
7. [Google Releases Native Antigravity Mobile Apps for Android and iOS](#item-tech-news-7) ⭐️ 7.0/10
8. [Git 2.98.0 Released With New Tutorial and 3.0 Preparations](#item-tech-news-8) ⭐️ 7.0/10
9. [Linux 7.4 Kernel Sets Busiest Development Cycle Record](#item-tech-news-9) ⭐️ 7.0/10

**Financial News**
1. [Congress moves to block advanced US chips from reaching China](#item-finance-news-1) ⭐️ 8.0/10
2. [Congress Restricts Nvidia Chip Sales to China](#item-finance-news-2) ⭐️ 8.0/10
3. [Capital One to Acquire Cars.com](#item-finance-news-3) ⭐️ 7.0/10
4. [FDA Approves ENTYVIO for Pediatric Bowel Diseases](#item-finance-news-4) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Malicious Agent Skills on skills.sh Deliver Windows Infostealer](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) ⭐️ 8.0/10

Security research revealed a supply chain attack involving 4,000 malicious agent skills distributed through skills.sh that deployed a Windows infostealer. Platform maintainers at Vercel removed surge.sh sources from leaderboards and search, blocked them from re-indexing, and worked with GitHub to take down the associated malicious repositories. Skill pages that lack security scans now display a warning notice, while maintainers collaborate with security partners to improve scanning coverage.

hackernews · acossta · Dec 21, 15:50 · [Discussion](https://news.ycombinator.com/item?id=50992330)

**「Background」** AI agent skills are modular packages or instructions that extend the capabilities of language models by allowing them to execute specific tools, scripts, or workflows. Ecosystem registries and leaderboards like skills.sh curate and distribute these community-contributed packages for easy integration into agent frameworks.

**「Impact」** Users and developers who installed skills from the compromised surge.sh sources should check their Windows systems for compromise and credential theft. Administrators should enforce strict permission prompts or manual review rules before allowing AI agents to install third-party packages or run bundled scripts.

**「Community Discussion」** Commenters noted that AI agents are particularly vulnerable to installing malicious skills automatically when given broad user prompts, heightening the risk compared to human software installation. A contributor from skills.sh confirmed the platform&\#x27;s ongoing mitigation steps, including source removals and repository takedowns.

**Tags**: `#security`, `#ai-agents`, `#supply-chain`, `#malware`, `#threat-intelligence`

---

<a id="item-tech-news-2"></a>
### [SpaceX Completes Starship Flight 16 Booster Catch and Sub-Orbital Flight](https://www.spacex.com/launches/starship-flight-16) ⭐️ 8.0/10

SpaceX successfully executed a booster catch and achieved a nominal sub-orbital flight during the Starship Flight 16 mission. The milestone brings the program closer to its full reusability goals, with preparations underway for a subsequent ship catch attempt.

hackernews · runningmike · Dec 21, 21:10 · [Discussion](https://news.ycombinator.com/item?id=50997451)

**「Background」** SpaceX&\#x27;s Starship development program aims to achieve rapid reusability of both the Super Heavy booster and the Starship spacecraft using mechanical arms on the launch tower to catch descending hardware.

**「Community Discussion」** Commenters noted the visual intensity of the booster catch and the tight 22.5-hour turnaround window required to clear the tower before the upcoming Starship catch attempt. Users also discussed how routine these complex flight maneuvers are beginning to look as the program progresses toward jetliner-like operations.

**Tags**: `#aerospace`, `#spacex`, `#hardware`, `#engineering`

---

<a id="item-tech-news-3"></a>
### [OpenAI Highlights GPT-Ada Progress on Long-Standing Physics Problems Amid Debate](https://openai.com/index/gpt-ada-physics/) ⭐️ 8.0/10

OpenAI highlighted progress made by GPT-Ada on decades-old physics problems, drawing attention to its potential application in scientific research workflows. The announcement prompted public debate regarding the genuine scientific significance of the reported results and the model&\#x27;s limited accessibility.

hackernews · chaos\_emergent · Dec 21, 13:56 · [Discussion](https://news.ycombinator.com/item?id=50990663)

**「Background」** Physicists have long pursued theoretical challenges related to M-theory cosmology and the Standard Model, which involve complex mathematical frameworks that often resist analytical solutions.

**「Impact」** Researchers looking to evaluate or utilize GPT-Ada for specialized scientific workflows face restricted access, as the model remains controlled by OpenAI rather than being broadly released to the public or scientific community.

**「Community Discussion」** Commenters expressed frustration over the lack of public access to advanced models like GPT-Ada, arguing that keeping such tools behind closed doors hinders democratization and leaves independent researchers unable to verify or build upon the reported claims.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/index/gpt-ada-physics/">GPT-Ada helps physicists make progress on decades-old ...</a></li>
<li><a href="https://opentools.ai/news/openai-gpt-ada-physics-preprints-m-theory-standard-model-explained">OpenAI details how GPT-Ada helped physicists tackle M-theory ...</a></li>

</ul>
</details>

**Tags**: `#artificial intelligence`, `#machine learning`, `#physics`, `#research`, `#openai`

---

<a id="item-tech-news-4"></a>
### [Anthropic Releases Claude Opus 5.6 and Claude Sonnet 5.6](https://simonwillison.net/2026/Dec/21/artificial-analysis/) ⭐️ 8.0/10

Anthropic has released Claude Opus 5.6 and Claude Sonnet 5.6 at the same pricing as their predecessors. Claude Opus 5.6 secured the top position on the Artificial Analysis Intelligence Index with a score of 65 at max effort, outperforming prior models while maintaining high cost efficiency and a doubled usage limit for subscribers over the holiday period.

rss · Simon Willison · Dec 21, 23:59

**「Context on Claude Releases and Benchmarks」** Prior iterations like Claude Opus 5.5 and competitor models such as Fable 5.2 set earlier benchmarks on the Artificial Analysis Intelligence Index. Anthropic&\#x27;s release introduces upgraded capabilities across variable effort tiers.

**「New Usage Restrictions on LLM Pretraining Research」** Concurrently with the model rollout, Anthropic introduced restrictions blocking research assistance on LLM pretraining to manage recursive self-improvement risks, drawing pushback from external developers and researchers.

**Tags**: `#artificial intelligence`, `#large language models`, `#anthropic`, `#claude`, `#llm pricing`

---

<a id="item-tech-news-5"></a>
### [OpenWrt 25.12.7 Released to Fix Critical uHTTPd RCE Vulnerability](https://lwn.net/Articles/1115634/) ⭐️ 8.0/10

OpenWrt version 25.12.7 has been released to address multiple security issues, most notably a critical unauthenticated remote root command execution flaw in the uHTTPd web server. While default WAN firewall settings block external access to uHTTPd, any attacker with access to the LAN or a permitted network can exploit the flaw to execute commands as root. The release also includes fixes for vulnerabilities in several other components, and immediate updating is strongly recommended for administrators.

rss · LWN.net · Dec 21, 19:48

**「Background」** uHTTPd is a lightweight web server developed specifically for embedded distributions like OpenWrt, commonly serving the router&\#x27;s web administration interface and local HTTP services.

**「Impact」** Network administrators managing OpenWrt routers should immediately update to version 25.12.7 or ensure that access to the web administration interface is strictly restricted from untrusted local networks.

**Tags**: `#OpenWrt`, `#Security`, `#Networking`, `#Vulnerability`, `#Router`

---

<a id="item-tech-news-6"></a>
### [Open-Sourcing AI Reasoning Traces to Improve Model Distillation](https://www.jonat.li/writing/share-your-traces) ⭐️ 7.0/10

An analysis and community discussion advocate for open-sourcing AI reasoning traces to help developers avoid redundant optimization work and improve model distillation. Commenters note that while post-processed reasoning summaries can help bootstrap model shortcuts, challenges remain regarding data quality, sensitive information exposure, and whether closed models expose true token-by-token reasoning traces.

hackernews · davidyli · Dec 21, 20:45 · [Discussion](https://news.ycombinator.com/item?id=50997088)

**「Background」** Model distillation involves training smaller, more efficient student models using outputs and reasoning steps generated by larger, more capable models. Capturing detailed inference traces has become a key technique for improving reasoning performance in open-weight models.

**「Impact」** Developers and researchers looking to distill and optimize open-source AI models can potentially accelerate their workflows by sharing and utilizing public reasoning traces, provided they navigate privacy and data quality constraints.

**「Community Discussion」** Commenters debated the practical utility and privacy risks of sharing traces, with some arguing that user data is often too sensitive or low-quality to be useful, while others emphasized that closed-source providers rarely expose their raw, token-by-token reasoning output.

**Tags**: `#artificial intelligence`, `#machine learning`, `#open source`, `#inference optimization`

---

<a id="item-tech-news-7"></a>
### [Google Releases Native Antigravity Mobile Apps for Android and iOS](https://antigravity.google/blog/antigravity-mobile/) ⭐️ 7.0/10

Google has launched native Google Antigravity mobile applications for Android and iOS, enabling users to manage remote agents, receive push notifications, review code changes, and approve or reject commands directly from mobile devices. The release follows Google&\#x27;s rollout of Remote Agents to all users, allowing free users to create cloud-based remote projects. The mobile interface is optimized for smaller screens, shifting functionality previously restricted to the web-based remote page.

hackernews · xnx · Dec 21, 17:48 · [Discussion](https://news.ycombinator.com/item?id=50994007)

**「Background」** Google Antigravity previously required users to manage cloud-based agents and review development workflows through a web browser interface. Remote agent capabilities allow developers to delegate tasks and projects to cloud infrastructure.

**「Impact」** Android and iOS developers using Antigravity can now track agent progress and authorize commands on the go, though some users have encountered regional availability restrictions and device compatibility issues upon release.

**「Community Discussion」** Hacker News commenters welcomed the official mobile release to replace makeshift web wrappers, though some reported regional blocks on app stores—which certain users bypassed via side-loading—and expressed security concerns regarding remote development tools exposing desktop environments to cloud infrastructure.

**Tags**: `#mobile development`, `#developer tools`, `#artificial intelligence`, `#software engineering`

---

<a id="item-tech-news-8"></a>
### [Git 2.98.0 Released With New Tutorial and 3.0 Preparations](https://lwn.net/Articles/1115628/) ⭐️ 7.0/10

Git maintainer Junio Hamano has announced Git 2.98.0, featuring contributions from 161 people, including 83 first-time contributors. The release introduces a new squash subcommand for git history, a new Git tutorial by Julia Evans, and more consistent command-line interfaces. This version also jumps from 2.56.x to 2.98.0 to prepare for the upcoming 3.0 release planned for 2027.

rss · LWN.net · Dec 21, 18:07

**「Background」** Git is a widely used distributed version control system that underpins software development workflows across the industry. Major version transitions in the project are carefully staged by maintainers to manage backward compatibility and introduce structural changes.

**Tags**: `#git`, `#version control`, `#software engineering`, `#open source`

---

<a id="item-tech-news-9"></a>
### [Linux 7.4 Kernel Sets Busiest Development Cycle Record](https://lwn.net/Articles/1114209/) ⭐️ 7.0/10

The Linux 7.4 kernel was released on December 20, concluding the busiest development cycle in the project&\#x27;s history with 23,816 non-merge changesets. Over the 63-day cycle, contributors added a net 755,000 lines of code at a rate of nearly 16 patches per hour.

rss · LWN.net · Dec 21, 15:19

**「Background」** Linux kernel development cycles typically follow a steady rhythm of merge windows followed by release candidates, with historical cycles varying in patch volume and contributor activity depending on seasonal timing and subsystem merges.

**「Impact」** Downstream maintainers and distributors integrating Linux 7.4 must manage a significantly larger volume of new code and changesets than in previous release cycles.

**Tags**: `#Linux Kernel`, `#Open Source`, `#Operating Systems`, `#Software Engineering`

---

## Financial News

<a id="item-finance-news-1"></a>
### [Congress moves to block advanced US chips from reaching China](https://mynews4.com/news/connect-to-congress/congress-moves-to-close-loopholes-allowing-advanced-us-chips-to-reach-china) ⭐️ 8.0/10

Congress is moving to pass legislation that closes regulatory loopholes currently allowing advanced US semiconductor chips to be exported to China.

gdelt · mynews4.com · Dec 21, 23:30

**「Background」** Lawmakers pursued stricter export rules following concerns that Chinese firms circumvented existing U.S. controls to acquire advanced semiconductors used for artificial intelligence \[tool-1-2\].

**「Impact」** Technology companies and semiconductor manufacturers face tighter export restrictions and potential revenue changes as lawmakers act to restrict advanced chip sales.

<details><summary>References</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/21/us/politics/ai-chips-exports-bill.html">Congress Passes New Export Restrictions on A.I. Chips</a></li>

</ul>
</details>

**Tags**: `#Semiconductors`, `#US-China Relations`, `#Technology Policy`, `#Export Controls`

---

<a id="item-finance-news-2"></a>
### [Congress Restricts Nvidia Chip Sales to China](https://www.wkyufm.org/news/2026-12-21/congress-just-made-it-harder-to-sell-nvidia-chips-to-china-heres-whats-in-the-bill) ⭐️ 8.0/10

Congress passed new legislation that places stricter limitations on selling artificial intelligence computer chips made by Nvidia to buyers in China.

gdelt · wkyufm.org · Dec 21, 23:30

**「Background」** Lawmakers have increasingly used trade rules and export controls to restrict foreign access to advanced semiconductor technology over national security concerns.

**「Impact」** Chipmakers like Nvidia face reduced market access and lower potential sales revenue in China due to the tighter export restrictions.

**Tags**: `#Regulation`, `#Semiconductors`, `#China Trade`, `#Nvidia`, `#Congress`

---

<a id="item-finance-news-3"></a>
### [Capital One to Acquire Cars.com](https://www.cnbc.com/2026/12/21/capital-one-cars-dot-com-acquisition.html) ⭐️ 7.0/10

Capital One agreed to buy digital automotive marketplace Cars.com in an all-cash deal valued at approximately $993 million, or $17 per share, with the transaction expected to close in the first quarter of 2027.

rss · CNBC Finance · Dec 21, 21:05

**「Background」** The acquisition expands Capital One Auto&\#x27;s existing digital portfolio, which includes consumer loan estimation platforms and dealer financing tools.

**Tags**: `#Acquisitions`, `#Banking`, `#Automotive Industry`, `#Corporate Finance`

---

<a id="item-finance-news-4"></a>
### [FDA Approves ENTYVIO for Pediatric Bowel Diseases](https://www.timminspress.com/press-releases/business-wire/u-s-fda-approves-intravenous-entyvio-vedolizumab-as-first-and-only-gut-focused-treatment-for-pediatric-moderately-to-severely-active-ulcerative-colitis-and-crohns-disease/) ⭐️ 7.0/10

The U.S. Food and Drug Administration \(FDA\) approved intravenous ENTYVIO, known generically as vedolizumab, as the first gut-focused treatment for pediatric patients with moderately to severely active ulcerative colitis and Crohn disease.

gdelt · timminspress.com · Dec 21, 23:30

**「Background」** Ulcerative colitis and Crohn disease are chronic inflammatory conditions of the digestive tract that cause long-term pain and digestive issues.

**「Impact」** Pediatric patients suffering from these chronic bowel diseases now have access to a newly authorized targeted therapy option.

**Tags**: `#FDA approval`, `#pharmaceuticals`, `#healthcare`, `#pediatric medicine`

---
{% endraw %}

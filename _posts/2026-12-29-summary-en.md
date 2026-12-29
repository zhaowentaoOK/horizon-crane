---
layout: default
title: "Horizon Summary: 2026-12-29 (EN)"
date: 2026-12-29
lang: en
---

{% raw %}
> From 57 items, 10 important content pieces were selected

---

**Technology News**
1. [Linux man-pages project halts maintenance due to funding shortages](#item-tech-news-1) ⭐️ 9.0/10
2. [OpenSSH 10.7 Released with Post-Quantum Preparation and Numerous Bug Fixes](#item-tech-news-2) ⭐️ 9.0/10
3. [Major Security Breach Reported on Ansible Galaxy Official Registry](#item-tech-news-3) ⭐️ 8.0/10
4. [GitHub utility lets users check for an encrypted executable tied to Claude](#item-tech-news-4) ⭐️ 8.0/10
5. [TensorWorld Unveils TensorAxiom General Physics Foundation Model](#item-tech-news-5) ⭐️ 8.0/10
6. [China Submits First Draft Artificial Intelligence Law to NPC for Review](#item-tech-news-6) ⭐️ 8.0/10
7. [Cacti Flaw Allows Unauthenticated Admin Creation Under Specific Nginx Setups](#item-tech-news-7) ⭐️ 8.0/10
8. [Proposed Linux Kernel Mechanism Adds Seals to File Descriptors](#item-tech-news-8) ⭐️ 7.0/10

**Financial News**
1. [2026 Financial Markets Review](#item-finance-news-1) ⭐️ 9.0/10
2. [Trump Labels Federal Reserve U.S. Enemy Amid Calls for Lower Rates](#item-finance-news-2) ⭐️ 8.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Linux man-pages project halts maintenance due to funding shortages](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 9.0/10

The Linux man-pages project has ceased maintenance as a result of a lack of funding. This development affects a foundational documentation resource used across Unix and Linux operating systems. The shutdown leaves the critical reference material without ongoing updates or oversight.

hackernews · LawnGnome · Dec 28, 20:16 · [Discussion](https://news.ycombinator.com/item?id=51093501)

**「Background」** The Linux man-pages project serves as a foundational documentation repository for system calls, library functions, and other core interfaces in Unix-like operating systems. Michael Kerrisk maintained the project for nearly two decades before handing it over to subsequent maintainers.

**「Community Discussion」** Commenters expressed deep concern over the loss of the project, highlighting the exceptional historical contributions of long-time maintainers like Michael Kerrisk. Some participants also debated the broader state of technical writing and the mixed results of using AI tools for documentation tasks.

<details><summary>References</summary>
<ul>
<li>Linux man-pages are no longer maintained due to lack of funding | Tech Bytes</li>

</ul>
</details>

**Tags**: `#Linux`, `#Open Source`, `#Documentation`, `#Operating Systems`

---

<a id="item-tech-news-2"></a>
### [OpenSSH 10.7 Released with Post-Quantum Preparation and Numerous Bug Fixes](https://www.openssh.org/releasenotes.html) ⭐️ 9.0/10

OpenSSH 10.7 has been released with an unprecedented number of bug fixes, including security-related fixes accumulated in the 2.5 months between versions 10.6 and 10.7. The release introduces the project&\#x27;s initial response to post-quantum cryptography concerns regarding classical cryptography like Finite Field and 256-bit prime field Elliptic Curve cryptography. It aims to accelerate the transition to post-quantum algorithms, prefer interim classical algorithms with higher security margins, and speed up the deprecation of weaker classical algorithms.

hackernews · hellcow · Dec 28, 13:41 · [Discussion](https://news.ycombinator.com/item?id=51087429)

**「Background」** OpenSSH is a widely used suite of secure networking utilities based on the SSH protocol, providing encrypted communication sessions over insecure computer networks. Growing theoretical and practical advancements in quantum computing pose a long-term threat to traditional public-key algorithms such as RSA and Elliptic Curve cryptography, prompting standardization bodies and software maintainers to plan migrations to quantum-resistant alternatives.

**「Impact」** Administrators and developers should prepare for a transition phase as OpenSSH begins deprecating weaker classical algorithms and introducing post-quantum cryptography support. Both client and server ends will eventually need to be upgraded to adopt the new cryptographic standards securely.

**「Community Discussion」** Commenters expressed approval for moving away from protocol-level compression due to past cryptographic vulnerabilities. Participants also noted that widespread adoption will likely take time given typical enterprise and Linux distribution patching cycles, since both client and server installations require upgrades.

**Tags**: `#OpenSSH`, `#Security`, `#Cryptography`, `#Networking`, `#Software Releases`

---

<a id="item-tech-news-3"></a>
### [Major Security Breach Reported on Ansible Galaxy Official Registry](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

A security breach has affected Ansible Galaxy, the official registry for Ansible collections. Organizations that have downloaded collections from the registry, mirrors, or caches since the attack occurred on December 7 must verify the integrity of their installations.

hackernews · geerlingguy · Dec 28, 17:00 · [Discussion](https://news.ycombinator.com/item?id=51090466)

**「Background」** Ansible Galaxy serves as the official public hub and registry where users share and download reusable Ansible content collections and roles for automation workflows.

**「Impact」** Organizations using Ansible Galaxy risk compromised supply chain integrity and should immediately check installed collections, versions, paths, and sources against official verification guidelines.

**「Community Discussion」** Commenters noted that package manager repositories are currently at a high risk for security incidents, and shared cross-posts to help users audit which collections and roles are installed on their systems.

<details><summary>References</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible’s Official Registry | LAVA</a></li>

</ul>
</details>

**Tags**: `#security`, `#ansible`, `#supply-chain`, `#devops`

---

<a id="item-tech-news-4"></a>
### [GitHub utility lets users check for an encrypted executable tied to Claude](https://github.com/LayoutXML/Umber-Finch-check) ⭐️ 8.0/10

A newly released GitHub repository named Umber-Finch-check provides a utility allowing users to scan their devices for an encrypted executable associated with Claude. The tool&\#x27;s release follows heightened security concerns regarding potential unauthorized telemetry or data collection practices.

hackernews · prototo3 · Dec 28, 20:36 · [Discussion](https://news.ycombinator.com/item?id=51093851)

**「Background」** Claude Desktop is a native client application provided by Anthropic that stores local data and logs on user devices. Security researchers and community developers occasionally release inspection scripts to audit the application&\#x27;s local footprint and telemetry behavior.

**「Community Discussion」** Commenters expressed strong concern and surprise over the encrypted executable, with some arguing it could violate privacy policies and potentially draw regulatory fines from the EU. Others questioned how this mechanism fundamentally differs from standard application telemetry, prompting a debate over transparency and operating system permissions.

<details><summary>References</summary>
<ul>
<li>Open-source script checks whether Claude… · Deniz Genc</li>
<li>GitHub - LayoutXML/Umber-Finch-check: Check whether Claude Desktop&#x27;s hidden device check ran on your computer and whether it was installed · GitHub | Vuink.com</li>

</ul>
</details>

**Tags**: `#artificial intelligence`, `#security`, `#privacy`, `#open source`

---

<a id="item-tech-news-5"></a>
### [TensorWorld Unveils TensorAxiom General Physics Foundation Model](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973729&amp;idx=1&amp;sn=11ca1b0841fff15d52e1b66ada2c5e07) ⭐️ 8.0/10

TensorWorld has introduced TensorAxiom, a general physics foundation model trained on over 100 million simulation samples designed to cover 12 domains and 30 simulation tasks. The model achieves simulation speeds up to 1000 times faster than traditional numerical solvers at industrial-grade accuracy. In announced experiments, TensorAxiom completed 12 rounds of automotive aerodynamic optimization in 5 minutes and 54 seconds, predicting a 16.19% reduction in pressure drag verified by OpenFOAM.

rss · 量子位 · Dec 28, 03:36

**「Evolution of Neural Physics Solvers and Data Scarcity」** While neural networks like GraphCast and Transolver have accelerated specific physical field computations using techniques like physics-attention, they have historically struggled with cross-task generalization due to a lack of high-fidelity training data and differing underlying control equations.

**Tags**: `#artificial intelligence`, `#machine learning`, `#simulation`, `#hardware`, `#physics foundation model`

---

<a id="item-tech-news-6"></a>
### [China Submits First Draft Artificial Intelligence Law to NPC for Review](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

China&\#x27;s first draft artificial intelligence law has been submitted to the National People&\#x27;s Congress Standing Committee for initial review. The draft comprises 6 chapters and 81 articles, establishing provisions for AI development, governance, safety risk management across the lifecycle, tiered classification regulation, and legal liabilities for safety violations.

telegram · zaihuapd · Dec 28, 08:18

**「Background」** National legislative bodies establish formal legal frameworks to govern emerging technologies, moving beyond provisional measures into statutory regulation.

**「Impact」** Organizations deploying AI systems in China will need to align with formal statutory compliance requirements, including lifecycle safety risk management and tiered classification regulations once the law is enacted.

**Tags**: `#artificial intelligence`, `#ai governance`, `#regulation`, `#policy`, `#china`

---

<a id="item-tech-news-7"></a>
### [Cacti Flaw Allows Unauthenticated Admin Creation Under Specific Nginx Setups](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

A critical, unpatched vulnerability affecting Cacti versions 1.2.0 through 1.2.31 allows unauthenticated attackers to create permanent administrator accounts when deployed with specific nginx configurations. Tracked under GHSA-qpc4-4j9q-wc9g with a CVSS score of 9.8, the issue arises when nginx forwards requests to PHP-FPM without first verifying whether the requested file exists. Public proof-of-concept code is available, though no active attacks have been confirmed yet.

telegram · zaihuapd · Dec 28, 13:57

**「Background」** Cacti is an open-source network monitoring and graph web application built using PHP, commonly deployed behind web servers like nginx paired with PHP-FPM. Misconfigurations in how web servers handle path routing and script execution can allow external users to directly invoke internal PHP scripts without proper authentication checks.

**「Impact」** Administrators running vulnerable Cacti instances behind nginx should immediately restrict network access, update their nginx configuration to check for file existence before passing requests to PHP-FPM or set cgi.fix\_pathinfo=0, and audit existing user accounts and SNMP strings.

**Tags**: `#security`, `#vulnerability`, `#cacti`, `#nginx`, `#sysadmin`

---

<a id="item-tech-news-8"></a>
### [Proposed Linux Kernel Mechanism Adds Seals to File Descriptors](https://lwn.net/Articles/1114754/) ⭐️ 7.0/10

Linux kernel developer Josef Bacik proposed a mechanism that allows processes to attach &quot;seals&quot; to file descriptors. These seals restrict specific actions, access modes, and operations like ioctl calls when descriptors are passed between processes. The feature aims to improve security by letting creators limit recipient capabilities.

rss · LWN.net · Dec 28, 16:15

**「Background」** Normally, possessing a file descriptor grants the holder full access to read, write, reopen, and perform various control operations depending on how the underlying file was originally opened. When passing descriptors across process boundaries, creators previously lacked a granular way to restrict these inherited privileges.

**「Impact」** Developers building privilege-separated services in Linux will gain a standardized way to enforce least-privilege access when sharing file descriptors with untrusted or less-privileged recipient processes.

**Tags**: `#Linux kernel`, `#Security`, `#File descriptors`, `#Operating systems`

---

## Financial News

<a id="item-finance-news-1"></a>
### [2026 Financial Markets Review](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 9.0/10

Global financial markets experienced significant turbulence in 2026, driven by an Iran war disrupting energy supplies, heavy artificial intelligence spending, and a Federal Reserve interest rate hike.

rss · CNBC Finance · Dec 28, 17:31

**「Background」** The Federal Reserve reversed course in September 2026 to address persistent inflation above its 2% target, lifting its benchmark interest rate to a range of 4.00% to 4.25% under Chairman Kevin Warsh.

**Tags**: `#Federal Reserve`, `#Artificial Intelligence`, `#Oil and Gas`, `#S&amp;P 500`, `#Geopolitics`

---

<a id="item-finance-news-2"></a>
### [Trump Labels Federal Reserve U.S. Enemy Amid Calls for Lower Rates](https://www.cnbc.com/2026/12/28/trump-fed-rates-inflation-warsh.html) ⭐️ 8.0/10

U.S. President Donald Trump labeled the Federal Reserve the country&\#x27;s most dangerous enemy and renewed his demands for lower interest rates, following the central bank&\#x27;s decision to raise its benchmark interest rate to a range of 4% to 4.25% on December 9, 2026.

rss · CNBC Finance · Dec 28, 14:33

**「Background」** The Federal Reserve raised borrowing costs to address inflation that stood at 3.7% in November 2026, remaining above the central bank&\#x27;s 2% target.

**Tags**: `#Federal Reserve`, `#Interest Rates`, `#Monetary Policy`, `#Inflation`, `#U.S. Economy`

---
{% endraw %}

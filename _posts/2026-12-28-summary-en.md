---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

{% raw %}
> From 75 items, 7 important content pieces were selected

---

**Technology News**
1. [OpenAI Publishes Mathematical Manuscripts Claiming Proof of Strong BSD Conjecture](#item-tech-news-1) ⭐️ 9.0/10
2. [JSON Huang: A GPU-Based JSON Parsing Algorithm](#item-tech-news-2) ⭐️ 8.0/10
3. [Asahi Linux Details Apple Silicon Reverse-Engineering and Driver Progress](#item-tech-news-3) ⭐️ 8.0/10
4. [SK Hynix Begins Early Mass Production of HBM4E Memory](#item-tech-news-4) ⭐️ 8.0/10
5. [Nvidia&\#x27;s share of global EUV lithography capacity surges to 6-9%](#item-tech-news-5) ⭐️ 7.0/10
6. [New Cryptanalytic Collision Attacks Published for Reduced-Round SHA-512](#item-tech-news-6) ⭐️ 7.0/10
7. [Nvidia Plans Shift to Frontier Model Development and Long-Term Hardware Rental](#item-tech-news-7) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [OpenAI Publishes Mathematical Manuscripts Claiming Proof of Strong BSD Conjecture](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652752812&amp;idx=1&amp;sn=e4b4baf8d4f0c992883bf64cbeb24fdd) ⭐️ 9.0/10

OpenAI pushed multiple mathematical manuscripts to GitHub addressing the strong Birch and Swinnerton-Dyer conjecture and generalizing results from elliptic curves to higher-dimensional abelian varieties over number fields. The manuscripts follow an earlier push on the weaker form of the BSD conjecture on December 19, 2026. The new papers introduce a local detour method near s=1 via arithmetic volume ratios and Euler logarithms to fix the leading coefficient c, though the uploaded strong-form manuscripts remain unverified by independent peer review.

rss · 新智元 · Dec 27, 12:59

**「The Birch and Swinnerton-Dyer Conjecture」** The Birch and Swinnerton-Dyer conjecture is one of the seven Millennium Prize Problems designated by the Clay Mathematics Institute. It relates the arithmetic of elliptic curves and abelian varieties over number fields to the behavior of their associated L-functions.

**Tags**: `#artificial intelligence`, `#mathematics`, `#BSD conjecture`, `#OpenAI`, `#research breakthrough`

---

<a id="item-tech-news-2"></a>
### [JSON Huang: A GPU-Based JSON Parsing Algorithm](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 8.0/10

A developer has introduced JSON Huang, an experimental algorithm for parsing JSON on GPUs that combines parallel prefix sums and state machines. The author aims to outperform CPU-based parsers like simdjson in both raw throughput and energy efficiency using the pleasant library repository. However, community reviewers note that GPU parsing typically incurs significant transfer and kernel overhead for small documents, making performance gains dependent on large file sizes, batch processing, and keeping data resident on the GPU.

hackernews · matthewmatthew · Dec 27, 16:51 · [Discussion](https://news.ycombinator.com/item?id=51075712)

**「Background」** Parallel prefix sums, or parallel scans, are fundamental GPU algorithms used to compute cumulative totals across arrays concurrently, enabling data-parallel transformations. Applying these prefix sums to state machines allows complex sequential parsing tasks to be broken down across thousands of GPU threads.

**「Community Discussion」** Commenters debated the practical performance viability of GPU-based JSON parsing, noting that overhead costs can neutralize speedups for small documents unless workloads involve large files or batch processing where data remains resident on the hardware. Other contributors shared related implementations, such as database backends using GPU-resident buffers to bridge OLTP and OLAP data pipelines.

**Tags**: `#GPU`, `#Algorithms`, `#Performance`, `#Databases`, `#Parsing`

---

<a id="item-tech-news-3"></a>
### [Asahi Linux Details Apple Silicon Reverse-Engineering and Driver Progress](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

The Asahi Linux project has released its progress report detailing ongoing low-level hardware reverse-engineering and driver development for Apple Silicon. The update covers intricate kernel-level engineering work, including handling complex audio sample rates and analyzing the Apple trackpad&\#x27;s Taptic Engine. The report provides technical insight into how the team solves proprietary hardware integration challenges to bring standard Linux support to Apple Silicon devices.

hackernews · hjun1052 · Dec 27, 10:13 · [Discussion](https://news.ycombinator.com/item?id=51072336)

**「Background」** Asahi Linux is an open-source project working to port Linux to Apple Silicon Macs by reverse-engineering undocumented Apple hardware interfaces and building custom drivers.

**「Impact」** Developers and users tracking Apple Silicon hardware enablement gain deeper technical transparency into kernel driver development and the specific hurdles remaining for full Linux usability.

**「Community Discussion」** Commenters praised the exceptional technical depth of the hardware breakdown, particularly noting the detailed explanations of the Taptic Engine and audio sample rate reverse-engineering. Other users discussed daily usability milestones, noting that while hardware support continues to advance, some specific features like Touch ID remain awaited.

**Tags**: `#Linux`, `#Apple Silicon`, `#Hardware`, `#Open Source`, `#Kernel`

---

<a id="item-tech-news-4"></a>
### [SK Hynix Begins Early Mass Production of HBM4E Memory](https://www.bloomberg.com/news/articles/2026-12-27/sk-hynix-starts-mass-output-of-hbm4e-early-amid-samsung-rivalry) ⭐️ 8.0/10

SK Hynix announced the completion of its next-generation HBM4E AI DRAM and started mass production ahead of schedule, beginning with an 8-layer 32 GB version. Built using a sixth-generation 10nm-class DRAM process, a 12nm base die, and Advanced MR-MUF packaging, the memory delivers speeds exceeding 16 Gbps per pin and a 20% improvement in energy efficiency over the previous HBM4 generation. The company previously began sampling a 12-layer 48 GB version in June.

telegram · zaihuapd · Dec 27, 06:06

**「Background」** High-bandwidth memory \(HBM\) stacks multiple DRAM dies vertically alongside processors to provide the extreme data transfer rates required for high-performance artificial intelligence workloads and advanced accelerators.

**「Impact」** AI hardware designers and server manufacturers can incorporate faster and more energy-efficient memory configurations into upcoming high-performance systems to maintain competitiveness amid escalating rivalry among memory suppliers.

**Tags**: `#Hardware`, `#Artificial Intelligence`, `#Memory`, `#Semiconductors`

---

<a id="item-tech-news-5"></a>
### [Nvidia&\#x27;s share of global EUV lithography capacity surges to 6-9%](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

Nvidia&\#x27;s consumption of global extreme ultraviolet \(EUV\) lithography capacity has risen to between 6% and 9%, increasing from 1% in 2023. This expansion highlights the heavy concentration of advanced semiconductor manufacturing resources dedicated to AI hardware production.

hackernews · acossta · Dec 27, 13:29 · [Discussion](https://news.ycombinator.com/item?id=51073598)

**「Background」** Extreme ultraviolet \(EUV\) lithography is a critical manufacturing process used to mass-produce high-precision semiconductors, relying on advanced equipment concentrated within a small number of specialized suppliers.

**「Community Discussion」** Commenters expressed astonishment that the global supply chain relies on a single Dutch company for EUV technology and debated what applications consume the remaining capacity, such as general CPUs, other GPUs, and cryptocurrency miners. Others speculated about long-term futures involving dark silicon or potential technological catching-up by other nations.

<details><summary>References</summary>
<ul>
<li><a href="https://epoch.ai/data-insights/nvidia-euv-capacity-share">Nvidia&#x27;s AI chips use 6–9% of world EUV capacity, up from 1% ...</a></li>

</ul>
</details>

**Tags**: `#hardware`, `#artificial intelligence`, `#supply chain`, `#semiconductors`, `#nvidia`

---

<a id="item-tech-news-6"></a>
### [New Cryptanalytic Collision Attacks Published for Reduced-Round SHA-512](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

Researchers have published new collision attack techniques targeting reduced-round variants of the SHA-512 cryptographic hash function. The work demonstrates significantly lowered computational costs and increased step depths for reduced-round variants, though the full 80-step algorithm remains unbroken.

hackernews · quantumauditlab · Dec 27, 11:10 · [Discussion](https://news.ycombinator.com/item?id=51072633)

**「Background」** SHA-512 is a cryptographic hash function belonging to the SHA-2 family that relies on an 80-step iterative structure to secure data against collision and preimage attacks. Cryptanalytic progress against such algorithms typically starts by finding weaknesses in substantially reduced-round versions before gradually scaling up the complexity toward the full round count.

**「Impact」** The findings do not pose an immediate threat to standard applications relying on full 80-step SHA-512 or SHA-256, but they illustrate continued cryptanalytic advancement against the hash function&\#x27;s underlying structure.

**「Community Discussion」** Commenters noted that while the full 80-step SHA-512 remains secure, the rapid progression of reduced-round attacks over recent years highlights the ongoing value of maintaining generous security margins in cryptographic deployments.

**Tags**: `#cryptography`, `#security`, `#sha-512`, `#computer systems`

---

<a id="item-tech-news-7"></a>
### [Nvidia Plans Shift to Frontier Model Development and Long-Term Hardware Rental](https://news.google.com/rss/articles/CBMi4AJBVV95cUxNUGp2R0tST1BlOXg3YWQzVkc2b3JSY2JKQ3ZPaXY5ZEhXMDFEZjIyRllDWWVmVGtFTWtuVUpuQzB0c3l2cGJ6bHZBQkRoUnRRS29XT3lDLTJ5enc1MnJ1LUl4YlZMNVczbjI5Y0dRUml2MnBSNHZNalN3cEN6SGtBUmpydk1lWWR3N18tWHlYZmxlbEp6TkpCRHA1Nm83OVVsbklieHo5cm1GTDdEaF9fZG91eXVMdlNlcWdvTlVndGk5QVhESXdLeURaY3R2NFU3MUR4akMzazc0ak5LSUJYV0tPTEFfeHhaREdadTZaV04tUmlweDFsaWpDUHNfMEZ3N0F3U0xxenJsZDRsU1piSHh5RXR3MXRnRWtoR1lSMkpKUzZqYjdraG9mbXEwSTNqOU9MNmM5UElseTBTVHN1X2NnX2V4dE9idElpSktfU2xuRXFQdURpbjh0VTQ4T3g5?oc=5) ⭐️ 7.0/10

Nvidia CEO Jensen Huang announced plans for the company to evolve into a frontier model developer while securing decades of recurring revenue. The business strategy involves renting out AI hardware and monitoring chips over extended periods, potentially placing Nvidia in competition with some of its largest current customers. The reports outline long-term corporate ambitions rather than a specific immediate product release or pricing schedule.

google\_news · Tom&\#x27;s Hardware · Dec 27, 14:00

**「Background」** Nvidia has historically operated primarily as a semiconductor and hardware designer, selling GPUs and networking equipment directly to cloud providers, enterprises, and research institutions. In recent years, the company expanded further into software, cloud-based services, and AI infrastructure platforms to capture a larger share of the artificial intelligence ecosystem.

**「Market Impact」** If Nvidia successfully transitions into renting hardware and building proprietary frontier models, major cloud providers and AI labs that currently rely on purchasing Nvidia chips may face direct competition from their primary hardware supplier.

**Tags**: `#Nvidia`, `#Artificial Intelligence`, `#Hardware`, `#Business Strategy`, `#Cloud Computing`

---
{% endraw %}

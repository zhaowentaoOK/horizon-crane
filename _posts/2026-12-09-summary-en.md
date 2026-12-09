---
layout: default
title: "Horizon Summary: 2026-12-09 (EN)"
date: 2026-12-09
lang: en
---

{% raw %}
> From 71 items, 8 important content pieces were selected

---

**Technology News**
1. [vLLM v0.35.0 Released With Python 3.14, CUDA 13.2, and ROCm 10.1 Support](#item-tech-news-1) ⭐️ 8.0/10
2. [Debian APT Plans to Remove Legacy Repository Formats in 2027](#item-tech-news-2) ⭐️ 7.0/10

**Financial News**
1. [EU Designates AWS and Azure as Gatekeepers](#item-finance-news-1) ⭐️ 9.0/10
2. [U.S.-China Tech Spending Disparity](#item-finance-news-2) ⭐️ 8.0/10
3. [White House convenes financial and corporate leaders for AI security meeting](#item-finance-news-3) ⭐️ 7.0/10
4. [Kalshi asks Supreme Court to delay sports prediction market case](#item-finance-news-4) ⭐️ 7.0/10
5. [CIA Shares Secret Economic Intelligence With AI Firms](#item-finance-news-5) ⭐️ 7.0/10
6. [US Justice Department Issues AI Compliance Guidance](#item-finance-news-6) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [vLLM v0.35.0 Released With Python 3.14, CUDA 13.2, and ROCm 10.1 Support](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) ⭐️ 8.0/10

vLLM version 0.35.0 has been released, featuring 1,709 commits from 571 contributors. The update shifts default release Docker images and environments to Python 3.14 and upgrades the default CUDA build to CUDA 13.2.1 with FlashInfer 0.7.6.post1, while ROCm wheels and images move to ROCm 10.1. New hardware optimizations, engine core enhancements, security fixes, and model integrations—including Kimi K3.1 Pro and Tencent HY4—are included across NVIDIA, AMD, CPU, and XPU platforms.

github · khluu · Dec 8, 11:07

**「Core Serving Framework Context」** vLLM is an open-source high-throughput, memory-efficient LLM serving and inference engine that uses PagedAttention to manage key-value cache memory. Major version updates typically bundle ecosystem dependencies, performance optimizations for new GPU architectures, and expanding model families.

**「Upgrade and Compatibility Notice」** Upgrading to v0.35.0 requires adapting to breaking changes, including the removal of Mamba1 models, the lm-format-enforcer structured-outputs backend, and several legacy CLI flags and model architectures such as DBRX. Users must also account for the environment default shift to Python 3.14 and CUDA 13.2 or ROCm 10.1.

**Tags**: `#artificial intelligence`, `#machine learning`, `#open source`, `#software engineering`, `#computer systems`

---

<a id="item-tech-news-2"></a>
### [Debian APT Plans to Remove Legacy Repository Formats in 2027](https://lwn.net/Articles/1108845/) ⭐️ 7.0/10

Following the discovery of a critical security vulnerability \(CVE-2026-109518\), Debian APT maintainer Julian Andres Klode announced plans to remove support for legacy repository formats starting in stable Debian releases in 2027. The vulnerability could have allowed an attacker to install a controlled package and achieve remote code execution before it was patched. Consequently, Debian users and repository owners may need to update their repository configurations to maintain compatibility.

rss · LWN.net · Dec 8, 15:00

**「Background」** APT is the core package management utility used by Debian and its derivatives like Ubuntu to handle software installation, removal, and updates from remote repositories.

**「Impact」** Administrators managing custom or legacy Debian package repositories must migrate to supported formats before 2027 to prevent update failures on stable Debian systems.

**Tags**: `#Debian`, `#APT`, `#Linux`, `#Security`, `#Package Management`

---

## Financial News

<a id="item-finance-news-1"></a>
### [EU Designates AWS and Azure as Gatekeepers](https://www.cnbc.com/2026/12/08/amazon-microsoft-eu-tech-gatekeeper-rules.html) ⭐️ 9.0/10

The European Commission designated Amazon AWS and Microsoft Azure as gatekeepers under the Digital Markets Act on December 8, 2026, giving both companies a six-month deadline to comply with strict regulatory requirements.

telegram · zaihuapd · Dec 9, 02:53

**「Background」** The Digital Markets Act is an EU regulation designed to curb the market power of large technology platforms acting as vital gateways between businesses and consumers.

**「Impact」** Enterprise cloud customers and the designated technology companies face potential operational changes and lower switching barriers as they prepare to meet the EU compliance deadline.

**Tags**: `#Digital Markets Act`, `#Amazon AWS`, `#Microsoft Azure`, `#EU Regulation`, `#Cloud Computing`

---

<a id="item-finance-news-2"></a>
### [U.S.-China Tech Spending Disparity](https://www.cnbc.com/2026/12/09/us-china-tech-industrial-policy.html) ⭐️ 8.0/10

From 2019 to 2024, China spent over $5 trillion on industrial policy, more than five times the $989.6 billion spent by the U.S., according to a report published by the Center for Strategic and International Studies.

rss · CNBC Finance · Dec 9, 02:19

**「Background」** Industrial policy involves government-directed subsidies, below-market credit rates, and state incentives designed to boost domestic technology and manufacturing sectors.

**「Impact」** Global technology companies and foreign firms in China are increasingly pursuing partnerships and joint ventures with Chinese counterparts to access local research networks and innovation hubs.

**Tags**: `#U.S.-China Relations`, `#Industrial Policy`, `#Semiconductors`, `#Technology`, `#Economy`

---

<a id="item-finance-news-3"></a>
### [White House convenes financial and corporate leaders for AI security meeting](https://www.cnbc.com/2026/12/09/white-house-ai-security-meeting.html) ⭐️ 7.0/10

JPMorgan Chase CEO Jamie Dimon and Goldman Sachs CEO David Solomon are among corporate leaders scheduled to attend a White House roundtable on artificial intelligence and critical-infrastructure security on Wednesday, according to a U.S. administration official.

rss · CNBC Finance · Dec 9, 06:03

**「Background」** The meeting aims to strengthen protections for essential U.S. systems amid growing government concern that artificial intelligence advances could give attackers more powerful tools to target critical infrastructure like banking and energy.

**「Impact」** Financial institutions and other critical infrastructure operators may face tighter security requirements or coordinated government standards as officials push to address artificial intelligence-related hacking risks.

**Tags**: `#Artificial Intelligence`, `#Critical Infrastructure`, `#Banking`, `#Government Policy`, `#Cybersecurity`

---

<a id="item-finance-news-4"></a>
### [Kalshi asks Supreme Court to delay sports prediction market case](https://www.cnbc.com/2026/12/07/kalshi-wants-scotus-to-punt-on-sports-prediction-markets-case.html) ⭐️ 7.0/10

Prediction market platform Kalshi asked the Supreme Court to delay hearing a case on whether federal authorities or states should regulate sports-related event contracts until lower courts review new federal rules.

rss · CNBC Finance · Dec 8, 17:01

**「Background」** New Jersey and other states argue that sports prediction markets are a form of gambling subject to local laws, while exchanges maintain they are federally regulated derivatives under the Commodity Futures Trading Commission.

**「Impact」** A Supreme Court decision to delay the case would extend the regulatory uncertainty for prediction market platforms, traders, and state gaming regulators operating across different jurisdictions.

**Tags**: `#Regulation`, `#Supreme Court`, `#Prediction Markets`, `#Derivatives`

---

<a id="item-finance-news-5"></a>
### [CIA Shares Secret Economic Intelligence With AI Firms](https://news.google.com/rss/articles/CBMi1wFBVV95cUxNMXlTZ2xDcVFWNTJNS3Mwcnl3emV3dENNdDAxZS10cGZNc21tZDFxNkVkZjNPYXVDTFBCeVVBRjFlVkY3VUV2c2NWRjlRTHdnbnF3b0NXeGtQYU1XOTEyX3JPbWhNTmk2VVdJZlRnT05HMVFTdVlROUpGcDlhOWZoUjlFQXJWSDRsQlFIdWltQTZfRUpaOXZsVXdnbFBab3VCbkRRU0xYSWxYV0x6bnBnc1lkRmtWYnlIXzFKRlh0UzVBOGdVeENXV3lhR180RFQ4d2Q0Y0JKYw?oc=5) ⭐️ 7.0/10

According to officials, the Central Intelligence Agency \(CIA\) is sharing secret economic intelligence with leading artificial intelligence companies.

google\_news · The Washington Post · Dec 9, 07:32

**「Background」** Intelligence agencies traditionally gather confidential data on foreign economies and governments to inform national security decisions and policy.

**Tags**: `#Artificial Intelligence`, `#Intelligence Community`, `#National Security`, `#Economic Policy`

---

<a id="item-finance-news-6"></a>
### [US Justice Department Issues AI Compliance Guidance](https://news.google.com/rss/articles/CBMi5wFBVV95cUxQXy04d0hobzFaNkx1emFkSkxHSG1HOEQtOGU5YkVRYi1NZF92Y2RQbmczVjZLc0s4UndQcW5NY3E2ZnJnNFlMZmI2N3ZJdGt3RFhVUG5FLTJiWXJ1LWxkZkFWR2tYbWNBX0kwWGRXVW1wdk5od1hTdXh0RmZrNHg1TXlycGFGT0ZrUEdOTE82VnAyYy1paFkyQmliNU4ta1Z6X1FXNzV0WkZaVEFaMnhoQzhIaXEzV2lpNFYySVdFN09HQnFKdjQxcE9lRW5Rc0ZVOVVrUXlKUTZQZjgwREo0d2l6WWowTkE?oc=5) ⭐️ 7.0/10

The U.S. Justice Department has released new guidance outlining how prosecutors will evaluate corporate compliance programs that incorporate artificial intelligence systems.

google\_news · Herbert Smith Freehills Kramer · Dec 9, 05:07

**「Background」** Federal prosecutors regularly assess corporate compliance programs—formal internal policies and monitoring systems designed to prevent and detect legal violations—to determine appropriate penalties during investigations.

**「Impact」** Businesses utilizing artificial intelligence must update their internal oversight frameworks to align with federal evaluation standards and mitigate potential legal liabilities.

**Tags**: `#Artificial Intelligence`, `#Department of Justice`, `#Corporate Compliance`, `#Regulation`

---
{% endraw %}

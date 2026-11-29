# 👋 Welcome to My Digital Universe  

> 🇧🇷 Prefer Portuguese? [Versão em Português](https://github.com/gerivanc/gerivanc/blob/main/README.pt.md)  

I'm **Gerivan Costa** — developer passionate about **security, science, and creativity**.  
Here you'll find projects that blend innovation with purpose, always focused on **continuous learning** and **open-source contributions**.  

⭐ If you like a project, give it a star — it keeps ideas flowing!  

---

![Windows](https://img.shields.io/badge/windows-0078D6?style=flat-square&logo=windows&logoColor=white)
![Linux](https://img.shields.io/badge/linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Kali Linux](https://img.shields.io/badge/kali_linux-557C94?style=flat-square&logo=kali-linux&logoColor=white)
![Parrot OS](https://img.shields.io/badge/parrot_os-00B7EB?style=flat-square&logo=parrot&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=flat-square&logo=python&logoColor=ffdd54)
![C++](https://img.shields.io/badge/c++-00599C?style=flat-square&logo=c%2B%2B&logoColor=white)
![g++](https://img.shields.io/badge/g++-A41E23?style=flat-square&logo=gnu&logoColor=white)
![Git](https://img.shields.io/badge/git-E44C30?style=flat-square&logo=git&logoColor=white)
![CMake](https://img.shields.io/badge/cmake-0288D1?style=flat-square&logo=cmake&logoColor=white)
![Cybersecurity & AI Projects](https://img.shields.io/badge/Cybersecurity%20&%20AI-Projects-228B22?style=flat-square&logo=shield&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square&logo=balance-scale&logoColor=white)
![Profile Views](https://komarev.com/ghpvc/?username=gerivanc&style=flat-square)

---

## 🔐 Featured Projects  

> [!TIP]
> **🛰️ New in orbit: [DOMAIN X-RAY - url-status](https://url-status.gerivan.me/)** — a personal satellite for any domain on the Internet. Type a domain and it interrogates six ground stations (DNS-over-HTTPS, RDAP, Team Cymru BGP, IP geolocation, Certificate Transparency, WebCrypto) and relays back registration, servers, email security (SPF · DKIM · DMARC · MTA-STS · TLS-RPT · BIMI), certificates, attack surface, global DNS propagation and an A+ to F security grade with copy-paste fixes. No backend. No API keys. Nothing but your browser.
> A second orbit — a GitHub Actions monitor — watches the whole `gerivan.me` fleet every 15 minutes:

[![gerivan.me live status](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fgerivanc%2Furl-status%2Fdata%2Fstatus.json&query=%24.overall&label=gerivan.me&style=for-the-badge&color=00BFFF&labelColor=0d001a&logo=statuspage&logoColor=00f0ff)](https://gerivan.me/status.html#NS/gerivan.me) [![Uptime 30d](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fgerivanc%2Furl-status%2Fdata%2Fstatus.json&query=%24.uptime.d30&suffix=%25&label=uptime%2030d&style=for-the-badge&color=39ff14&labelColor=0d001a)](https://gerivan.me/status.html#NS/gerivan.me) [![DNS monitor](https://github.com/gerivanc/url-status/actions/workflows/dns-monitor.yml/badge.svg)](https://github.com/gerivanc/url-status/actions/workflows/dns-monitor.yml)

> [!NOTE]
> **🔐 Just published: [MTA-STS · gerivan.me](https://mta-sts.gerivan.me/)** — the invisible gatekeeper that forces every email headed for `@gerivan.me` to travel inside an encrypted tunnel. The repository publishes the domain's MTA-STS policy (RFC 8461): mail servers worldwide must deliver only over TLS, only to the approved MX servers and only with a valid certificate, which blocks STARTTLS downgrade and man-in-the-middle attacks. With TLS-RPT reporting (RFC 8460), SPF `-all`, DKIM, DMARC `p=reject`, DNSSEC and CAA, it completed the hardening that took the domain from grade **C (70/100) to A+ (99/100)** in DOMAIN X-RAY. [Live policy](https://mta-sts.gerivan.me/.well-known/mta-sts.txt) · [Repository](https://github.com/gerivanc/mta-sts.gerivan.me)

[![MTA-STS](https://img.shields.io/badge/Protocol-MTA--STS%20(RFC%208461)-00ffff?style=for-the-badge&labelColor=0d001a)](https://datatracker.ietf.org/doc/html/rfc8461) [![TLS-RPT](https://img.shields.io/badge/Reporting-TLS--RPT%20(RFC%208460)-ffcc00?style=for-the-badge&labelColor=0d001a)](https://datatracker.ietf.org/doc/html/rfc8460) [![Domain X-Ray](https://img.shields.io/badge/Domain%20X--Ray-A%2B%20·%2099%2F100-00ff9d?style=for-the-badge&labelColor=0d001a)](https://url-status.gerivan.me/)


> [!TIP]
> **🧩 Reborn: [XPhrase Generation v2.0.0](https://xphrase.gerivan.me/xphrase.html)** — meaningful, grammatically correct and memorable phrases in 🇧🇷 Portuguese, 🇬🇧 English and 🇩🇪 German. Instead of random words, 18 semantic frames and a rule-based grammar per language (agreement, contractions, German cases, V2 word order) produce 109,953 sentences per language, drawn with a cryptographically secure RNG and with **exact entropy** — 16.75 bits per sentence, 80+ bits in XPhrase style. Python CLI with `--translate`, `--entropy` and interactive menu, plus an **installable PWA that works 100% offline**.
>
> `PT` Toda grande descoberta começa com uma pergunta. · `EN` Every great discovery begins with a question. · `DE` Jede große Entdeckung beginnt mit einer Frage.

[![XPhrase v2.0.0](https://img.shields.io/badge/XPhrase-v2.0.0-00ff66?style=for-the-badge&labelColor=0d001a)](https://github.com/gerivanc/xphrase/blob/main/RELEASE.md) [![CI](https://img.shields.io/github/actions/workflow/status/gerivanc/xphrase/python-app.yml?branch=main&style=for-the-badge&label=CI&labelColor=0d001a)](https://github.com/gerivanc/xphrase/actions/workflows/python-app.yml) [![Entropy](https://img.shields.io/badge/entropy-16.75%20bits%20%2F%20sentence-00ffff?style=for-the-badge&labelColor=0d001a)](https://github.com/gerivanc/xphrase/blob/main/XPHRASECALCULATION.md) [![PWA](https://img.shields.io/badge/PWA-offline%20ready-ffcc00?style=for-the-badge&labelColor=0d001a)](https://xphrase.gerivan.me/xphrase.html)

<a href="https://xphrase.gerivan.me/xphrase.html"><img src="https://raw.githubusercontent.com/gerivanc/xphrase/main/docs/xphrase-banner.png" alt="XPhrase Generation v2.0.0" width="720"></a>


| Project | Description | Demo | Repo |
|---------|-------------|------|------|
| **🛰️DOMAIN X-RAY - url-status** | Personal satellite for any domain: live X-Ray of registration, servers, email security, certificates, attack surface and DNS propagation, with an A+ to F security grade, plus a 24/7 monitor of the gerivan.me fleet | [Live Demo](https://url-status.gerivan.me/) — [24/7 Monitor](https://gerivan.me/status.html#NS/gerivan.me) | [Repo](https://github.com/gerivanc/url-status) |
| **🔐 MTA-STS · gerivan.me** | MTA-STS policy (RFC 8461) and TLS-RPT (RFC 8460) that force every email to @gerivan.me through an encrypted tunnel, blocking STARTTLS downgrade attacks | [Gateway](https://mta-sts.gerivan.me/) — [Live policy](https://mta-sts.gerivan.me/.well-known/mta-sts.txt) | [Repo](https://github.com/gerivanc/mta-sts.gerivan.me) |
| **🧩 XPhrase Generation v2.0.0** | Meaningful, grammatical phrases in Portuguese, English and German with exact entropy (16.75 bits per sentence, 80+ bits in XPhrase style); Python CLI and installable offline PWA | [Live Demo](https://xphrase.gerivan.me/xphrase.html) — [Interactive Docs](https://xphrase.gerivan.me/) | [Repo](https://github.com/gerivanc/xphrase) |
| **Cyber Neural Network & Transformers** | Interactive visualization of neural networks | [Demo transformers](https://transformers.gerivan.me/transformers.html) —  [Cyber Neural](https://transformers.gerivan.me/neural.html) | [Repo](https://github.com/gerivanc/transformers) |
| **DNAPass** | Genetic password generator using DNA sequences | [Demo](https://dnapass.gerivan.me/dnapass.html) | [Repo](https://github.com/gerivanc/dnapass-password-generator) |
| **EntroPy Web** | Browser-based entropy password generator | [Demo](https://entropy.gerivan.me/entropyweb.html) | [Repo](https://github.com/gerivanc/entropy-password-web) |
| **EntroPy (Python)** | Entropy-driven password generator | — | [Repo](https://github.com/gerivanc/entropy-password-generator) |

---

## 📊 GitHub Stats  

<div align="center">
  <img width="90%" alt="Activity Graph" src="https://github-activity-chart.vercel.app/graph?username=gerivanc&theme=rogue&bg_color=transparent&color=4CAF50&line=4CAF50&point=EE0000&hide_border=true"/>
  <br/><br/>
</div>

---

## 🎯 Profile Summary  

<div align="center">
  <img width="90%" alt="Profile Details" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=gerivanc&theme=github_dark"/>
</div>

---

## 🧭 Community Guidelines

> [!IMPORTANT]
> **Before opening an Issue, creating a Fork or a Branch, making a Commit, submitting a Pull Request, or taking any other action on this repository, you must notify the repository owner and creator in advance through the official channels:** the contact form ("contact me"), email at [ask@gerivan.me](mailto:ask@gerivan.me), or [GitHub Issues](https://github.com/gerivanc/gerivanc/issues).

This prior communication is mandatory. It makes our community of contributors and code creators stronger and more harmonious, a place where everyone feels welcome and has a real sense of belonging. Knowing in advance what each person intends to do lets us coordinate efforts, avoid duplicated work and give every contribution the attention it deserves.

> [!WARNING]
> **Any unfriendly conduct, including disrespect toward the repository creator, will be reported to GitHub**, which will take all appropriate actions within its authority under its content and user policies ([GitHub Community Guidelines](https://docs.github.com/en/site-policy/github-terms/github-community-guidelines#what-happens-if-someone-violates-githubs-policies)).

### How to contribute, step by step

1. **Fork the repository — create a copy in your account.** Go to the original repository on GitHub and click the **Fork** button in the upper-right corner. This creates an exact copy of the project in your own profile.
2. **Clone and create a branch — work in isolation.** Clone the repository from your account to your machine (`git clone ...`). Then create a new branch for your change:
   ```bash
   git checkout -b my-fix
   ```
3. **Make your changes and commit — document clearly what changed.** Make the necessary changes to the code or documentation, test locally, and commit with clear messages:
   ```bash
   git commit -m "docs: fix broken link in README"
   ```

📌 **Reference:** [GitHub Community Guidelines](https://docs.github.com/en/site-policy/github-terms/github-community-guidelines#what-happens-if-someone-violates-githubs-policies)

---

## 📬 Contact  

- 📫 Email: **ask@gerivan.me**  
- 🌍 Location: Brazil  
- 🤝 Open to collaborations and research projects  

---

## 📜 License  
Licensed under the [MIT License](https://github.com/gerivanc/gerivanc/blob/main/LICENSE.md).  

---

## 🌐 Language Support  
- 🇺🇸 English  
- 🇧🇷 [Portuguese](http://gerivan.me/index-pt.html)  

---

> _“It's not about how many lines you write. It's about the impact they make when executed.”_

---
#### Copyright © 2025-2026 Gerivan Costa dos Santos

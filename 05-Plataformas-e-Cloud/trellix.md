---
tecnologia: Trellix (HX / Appliances)
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-31
tags: [plataformas-cloud, zero-day, exploracao-ativa, rce, cisa-kev]
---

# Trellix (HX / Appliances)

## 2026-12-23 — Autoridades do Canadá, Holanda e ENISA alertam para exploração zero-day em appliances Trellix HX
- **CVE / Severidade:** `CVE-2026-13403` (Crítica / CVSS 10.0 — SSRF com RCE sem login), `CVE-2026-107105` (Crítica / CVSS 9.2 — bypass de autenticação e upload arbitrário) e `CVE-2026-107101` (Crítica / CVSS 9.2 — bypass via *host header injection* e vazamento de informações)
- **Status:** Exploração ativa confirmada (zero-day pré-patch) / **CISA KEV** (30/12/2026) & **ENISA KEV** (`EUVD-2026-155649`, `EUVD-2026-155651`, `EUVD-2026-155652`) / Patch disponível
- **Resumo:** Em 22–24/12, autoridades do Canadá e Holanda (NCSC-NL) reforçaram alerta para exploração sem autenticação de três falhas críticas nos appliances **Trellix HX**, incluídas pela **ENISA** no catálogo **KEV** europeu em 16/12 e adicionadas pela **CISA** ao catálogo **KEV** dos EUA em **30/12/2026**. A **Trellix** havia confirmado ataques zero-day em 05/12 visando appliances HX expostos à internet; separadamente, corrigiu duas falhas em appliances NX, EX, FX, AX, VX e CMS.
- **Afetados / Correção:** Desconectar appliances **HX-DMZ** e aplicar **`HX-DMZ HF1`** (e updates automáticos liberados entre 07 e 12/12); restringir WebUI/SSH a IPs confiáveis e limitar a **porta de gerência `3000`**; solicitar IoCs à Trellix e, em caso de comprometimento, **rotacionar chaves PKI e reimplantar agentes**.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/critical-trellix-vulnerabilities-linked-to-zero-day-attacks/) (23/12/2026), [The Hacker News](https://thehackernews.com/2026/12/attackers-exploit-3-critical-trellix-hx.html) (24/12/2026 e [31/12/2026 — CISA KEV](https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html)), Trellix, Canadian Centre for Cyber Security, ENISA KEV, CISA KEV, NCSC-NL

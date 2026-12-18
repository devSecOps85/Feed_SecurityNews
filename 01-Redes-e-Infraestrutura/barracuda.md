---
tecnologia: Barracuda Email Security Gateway
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-18
tags: [redes-infra, exploracao-ativa, rce, cisa-kev, zero-day]
---

# Barracuda Email Security Gateway

## 2026-12-17 — Atacantes exploram falha crítica no Barracuda ESG (CVE-2026-151754) para obter root e apagar logs (CISA KEV)
- **CVE / Severidade:** CVE-2026-151754 (Crítica / CVSS 4.0: 9.2)
- **Status:** Exploração ativa (zero-day) / CISA KEV (BOD 26-04 — prazo 20/12/2026) / Patch disponível
- **Resumo:** A **Barracuda** alertou para exploração ativa (zero-day reportado pela **Mandiant** em 11/12, terceiro bug do ESG explorado desde novembro após `CVE-2026-116606` e `CVE-2026-111560`) de uma falha de injeção de comandos sem autenticação (`CVE-2026-151754`) no **Barracuda Email Security Gateway (ESG)**. Um invasor com acesso à interface web insere texto manipulado nos logs de e-mail para executar comandos como **`root`**, implantar arquivos persistentes e apagar registros de log. Em **17–18/12**, a **CISA** incluiu a falha no catálogo **KEV** (exigindo triagem forense até 20/12) e a **Censys** identificou cerca de **3.400 appliances ESG** com serviços expostos à internet.
- **Afetados / Correção:** Afeta todos os firmwares ESG anteriores a `9.4.0.033` (patches de nov/2026 não corrigem esta falha). Aplicar o patch **`BNSF-40690`** nos ramos `9.2.x`–`9.4.x` e atualizar instalações `9.1.x` ou anteriores diretamente para **`9.4.0.033+`**. Auditar arquivos inesperados, tarefas agendadas e lacunas nos logs, e restringir a interface web a redes confiáveis.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hackers-exploit-critical-barracuda-flaw.html) (17/12/2026 e [18/12/2026](https://thehackernews.com/2026/12/cisa-flags-21-flaws-under-active-attack.html)), [SecurityWeek](https://www.securityweek.com/barracuda-warns-of-third-exploited-esg-vulnerability-since-november/) (18/12/2026), Barracuda, Mandiant, Censys, CISA KEV

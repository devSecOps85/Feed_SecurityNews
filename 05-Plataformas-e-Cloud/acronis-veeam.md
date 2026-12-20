---
tecnologia: Acronis e Veeam (Backup)
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-19
tags: [plataformas-cloud, exploracao-ativa, cisa-kev, zero-day, rce, ia]
---

# Acronis e Veeam (Backup)

## 2026-12-18 — Atacantes exploram mais duas falhas no plugin Acronis Backup para cPanel & WHM (CISA KEV)
- **CVE / Severidade:** Exploradas (`CISA KEV`): `CVE-2026-152070` e `CVE-2026-152079` (Altas / CVSS 8.8); adicionais corrigidas no HF6 (`19/12`): `CVE-2026-155513` (8.8), `CVE-2026-152080` (8.8) e `CVE-2026-155514` (3.3), além de 4 falhas na extensão Plesk
- **Status:** Exploração ativa limitada / CISA KEV (BOD 26-04 — prazo 01/01/2027) / Patch disponível
- **Resumo:** A **Acronis** confirmou a exploração em "ataques limitados e direcionados" de mais duas falhas locais de escalonamento de privilégios no plugin **Acronis Backup para cPanel & WHM**: `CVE-2026-152070` (autorização inadequada na coleta de logs do sistema) e `CVE-2026-152079` (injeção de comandos de SO), ambas incluídas no catálogo **CISA KEV** em 18/12/2026 (prazo 01/01/2027). Na sequência, a Acronis lançou também o **HF6 (`1.9.3.1040`)** corrigindo outras três falhas locais (`CVE-2026-155513`, `CVE-2026-152080` e `CVE-2026-155514`, sem exploração conhecida); separadamente, a extensão para **Plesk** recebeu correção para 4 falhas altas (`1.8.13.666`).
- **Afetados / Correção:** Para cPanel & WHM `1.9.3`, atualizar imediatamente para **`1.9.3.1040 (HF6)`** (ou `>= 1.9.3.1039 HF5`, exigindo Acronis Cyber Cloud e agente `C26.11`); usuários no ramo `1.9.4` devem fazer *downgrade* para `1.9.3`. Para Plesk, atualizar para **`1.8.13.666`**. Auditar planos de proteção, *pre/post-commands* em *Backup Options* e recriar credenciais de API local se houver suspeita.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hackers-exploit-two-more-acronis-backup.html) (18/12/2026 e [19/12/2026](https://thehackernews.com/2026/12/hackers-exploit-two-acronis-backup.html)), [SecurityWeek](https://www.securityweek.com/fresh-acronis-cpanel-backup-plugin-flaws-exploited-in-attacks/) (19/12/2026), Acronis, Canadian Centre for Cyber Security, CISA KEV

## 2026-12-04 — Outro zero-day no plugin Acronis Backup entra no catálogo CISA KEV sob exploração ativa
- **CVE / Severidade:** CVE-2026-87887 (Alta / Crítica)
- **Status:** Exploração ativa / CISA KEV / Patch disponível
- **Resumo:** A CISA adicionou ao catálogo KEV uma falha de autorização inadequada no plugin **Acronis Backup** para **cPanel & WHM** e **Plesk** (Linux), explorada como zero-day em ataques reais após a `CVE-2026-87886` (setembro).
- **Afetados / Correção:** Atualizar o plugin para **cPanel/WHM** (`>= 1.9.3.1031`, evitando `1.9.4`) e a extensão **Plesk** (`>= 1.8.12.659`).
- **Fontes:** SecurityWeek (04/12/2026), CISA KEV

## 2026-12-04 — Falhas críticas no Veeam Service Provider Console sofrem exploração ativa
- **CVE / Severidade:** CVE-2026-58072 (escrita arbitrária de arquivos / RCE) e CVE-2026-58073 (bypass de autenticação)
- **Status:** Exploração ativa / CISA KEV (adicionadas em dez/2026 via campanhas com IA) / Patch disponível (agosto/2026)
- **Resumo:** Agências de cibersegurança (como o Centro Canadense de Cibersegurança) alertaram que atacantes estão encadeando `CVE-2026-58073` e `CVE-2026-58072` no **Veeam Service Provider Console (VSPC)** para personificar agentes gerenciados, roubar credenciais e obter RCE em consoles centrais de backup. Em dezembro/2026, ambas entraram no catálogo **CISA KEV** após uso confirmado em ataques assistidos por frameworks agênticos de IA (como ARTEX/CyberStrikeAI, segundo o CSIRT Italia).
- **Afetados / Correção:** Garantir que todas as instâncias do VSPC estejam atualizadas além dos patches de agosto de 2026.
- **Fontes:** SecurityWeek (04/12/2026), BleepingComputer, [The Hacker News](https://thehackernews.com/2026/12/cisa-flags-21-flaws-under-active-attack.html) (18/12/2026), CISA KEV

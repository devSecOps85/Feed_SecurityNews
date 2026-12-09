---
tecnologia: Ivanti
categoria: Plataformas e Cloud
ultima_atualizacao: 2026-12-09
tags: [plataformas-cloud, exploracao-ativa, rce]
---

# Ivanti

## 2026-12-09 — Atacantes miram Ivanti Neurons for ITSM um dia após divulgação de falha CVSS 10.0 (CVE-2026-126124)
- **CVE / Severidade:** CVE-2026-126124 (Crítica / CVSS 10.0), CVE-2026-141275 (Crítica / CVSS 9.8 — vTM) e CVE-2026-126125/26/27 (Altas / CVSS 8.8 — SQLi)
- **Status:** Exploração ativa / Patch disponível
- **Resumo:** Menos de 24 horas após a **Ivanti** corrigir uma falha de desserialização insegura (`CVE-2026-126124`, CVSS 10.0) no **Ivanti Neurons for ITSM** *on-premises* (permitindo RCE sem login), atacantes iniciaram tentativas ativas de exploração. O pacote também corrigiu bypass de autenticação administrativa no **Ivanti Virtual Traffic Manager (vTM)** (`CVE-2026-141275`).
- **Afetados / Correção:** Instâncias em nuvem já foram atualizadas; clientes *on-premises* (versões `2025.3` a `2026.2`) devem aplicar imediatamente o *Nov 2026 Security Patch* e restringir interfaces administrativas.
- **Fontes:** The Hacker News (09/12/2026), SecurityWeek (09/12/2026)

---
tecnologia: Ping Identity (PingIDM)
categoria: Plataformas e Cloud
ultima_atualizacao: 2026-12-07
tags: [plataformas-cloud, exploracao-ativa, cisa-kev]
---

# Ping Identity (PingIDM)

## 2026-12-07 — Vulnerabilidades críticas no PingIDM (CVE-2026-80325 e CVE-2026-80326) sob exploração ativa e no CISA KEV
- **CVE / Severidade:** CVE-2026-80325 e CVE-2026-80326 (Críticas / CVSS 9.3)
- **Status:** Exploração ativa / CISA KEV
- **Resumo:** A CISA adicionou ao catálogo KEV duas falhas críticas no **Ping Identity PingIDM** (antigo ForgeRock Identity Management) sob exploração ativa: `CVE-2026-80325` (atribuição incorreta de permissões permitindo execução de scripts arbitrários no servidor) e `CVE-2026-80326` (preservação inadequada de permissões permitindo escalonamento de privilégios via cópia de objetos gerenciados).
- **Afetados / Correção:** Afeta versões `7.3.x` a `8.1.x` (`80325`) e todas desde `7.0.0` (`80326`). Atualizar para versões corrigidas (`8.1.2`, `8.0.3`, `7.5.4+`), aplicar as **atualizações de configuração obrigatórias** (apenas atualizar binários não protege ambientes existentes) e auditar logs por indicadores de comprometimento.
- **Fontes:** CISA (07/12/2026), SecurityWeek (07/12/2026)

---
tecnologia: Rocket Terminal Emulator
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-31
tags: [plataformas-cloud, cisa-kev, exploracao-ativa]
---

# Rocket Terminal Emulator

## 2026-12-30 — Falha no Rocket Terminal Emulator Web Edition (CVE-2026-155261) entra no CISA KEV sob exploração ativa
- **CVE / Severidade:** `CVE-2026-155261` (Média-Alta / CVSS 6.9 — ausência de autenticação permitindo proxy TCP via WebSocket)
- **Status:** Exploração ativa / **CISA KEV** (28/12/2026 — prazo **31/12/2026**) / Patch disponível (`10.3.1.5`)
- **Resumo:** A **CISA** incluiu a `CVE-2026-155261` no catálogo **KEV** em 28/12/2026, com prazo curto até **31/12/2026**: a falha no **Rocket Terminal Emulator (RTE) Web Edition** e WDM permite a atacantes remotos sem autenticação intermediar conexões TCP via WebSocket para alcançar redes e hosts internos restritos.
- **Afetados / Correção:** Atualizar imediatamente para o **Rocket Terminal Emulator Web Edition `10.3.1.5`** ou superior e revisar logs de acesso à rede interna.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/) (30/12/2026), CISA KEV

---
tecnologia: ServiceNow
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-23
tags: [plataformas-cloud, exploracao-ativa, rce, cisa-kev]
---

# ServiceNow

## 2026-12-18 — ServiceNow corrige RCE crítica sem autenticação (CVE-2026-138442) após exploração limitada
- **CVE / Severidade:** CVE-2026-138442 (Crítica / CVSS 9.3), CVE-2026-129922 (Alta / CVSS 8.7 — XSS) e CVE-2026-133518 (Média / CVSS 6.9 — controle de acesso)
- **Status:** Exploração ativa limitada (pré-patch) / **CISA KEV** (BOD 26-04 — prazo 25/12/2026) / Patch disponível
- **Resumo:** A **ServiceNow** lançou atualizações corrigindo três falhas no **ServiceNow AI Platform**, com destaque para `CVE-2026-138442`, uma falha de *sandbox escape* por *unsafe reflection* que permite a um usuário **não autenticado** burlar restrições do sandbox de scripts e executar código arbitrário na instância. A empresa confirmou exploração limitada antes da correção, e em **22/12/2026** a **CISA** incluiu a `CVE-2026-138442` no catálogo **KEV** com prazo até 25/12 para agências federais dos EUA.
- **Afetados / Correção:** Instâncias hospedadas pela ServiceNow já foram atualizadas. Clientes *self-hosted* devem aplicar imediatamente os patches para **Zurich** (`Patch 12a W48`, `Patch 12 W46+`, `Patch 13 W46+`), **Australia** (`Patch 5b W48`, `Patch 5a/5b W46+`, `Patch 5c`, `Patch 6–9`), **Brazil** (`Patch 2 W46+`, `Patch 2m`) e **Yokohama** (conforme registro CVE).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html) (18/12/2026), [SecurityWeek](https://www.securityweek.com/cisa-calls-for-urgent-patching-of-servicenow-flaw-exploited-as-zero-day/) (23/12/2026), ServiceNow, CISA KEV

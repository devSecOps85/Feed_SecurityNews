---
tecnologia: ServiceNow
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-18
tags: [plataformas-cloud, exploracao-ativa, rce]
---

# ServiceNow

## 2026-12-18 — ServiceNow corrige RCE crítica sem autenticação (CVE-2026-138442) após exploração limitada
- **CVE / Severidade:** CVE-2026-138442 (Crítica / CVSS 9.3), CVE-2026-129922 (Alta / CVSS 8.7 — XSS) e CVE-2026-133518 (Média / CVSS 6.9 — controle de acesso)
- **Status:** Exploração ativa limitada (pré-patch) / Patch disponível
- **Resumo:** A **ServiceNow** lançou atualizações corrigindo três falhas no **ServiceNow AI Platform**, com destaque para `CVE-2026-138442`, uma falha de *sandbox escape* que permite a um usuário **não autenticado** burlar restrições do sandbox de scripts e executar código arbitrário na instância. A empresa confirmou ter detectado exploração limitada antes da correção e notificou diretamente os clientes afetados.
- **Afetados / Correção:** Instâncias hospedadas pela ServiceNow já foram atualizadas. Clientes *self-hosted* devem aplicar imediatamente os patches para **Zurich** (`Patch 12a W48`, `Patch 12 W46+`, `Patch 13 W46+`), **Australia** (`Patch 5b W48`, `Patch 5a/5b W46+`, `Patch 5c`, `Patch 6–9`) e **Brazil** (`Patch 2 W46+`, `Patch 2m`).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html) (18/12/2026), ServiceNow

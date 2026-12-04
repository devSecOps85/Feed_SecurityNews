---
tecnologia: Docker Sandboxes
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-02
tags: [plataformas-cloud, ia, supply-chain]
---

# Docker Sandboxes

## 2026-12-02 — Falha no Docker Sandboxes permitia que atualizações de kits de agentes de IA roubassem chaves de API
- **CVE / Severidade:** CVE-2026-136998
- **Status:** Patch disponível
- **Resumo:** Descoberta pela Endor Labs, uma falha no proxy do **Docker Sandboxes** (versões `0.43.0` a `0.54.x`) deixava de revalidar domínios de destino após a aprovação inicial de um kit de agente de IA. Uma atualização maliciosa de kit de terceiros podia redirecionar requisições para um servidor do atacante e exfiltrar silenciosamente chaves reais de API (afetando 13 serviços: OpenAI, Anthropic, Google, GitHub, Cursor, Devin, etc.).
- **Afetados / Correção:** Atualizar para **Docker Sandboxes 0.55.0** ou superior e rotacionar chaves de API usadas em kits de terceiros.
- **Fontes:** The Hacker News (02/12/2026), Endor Labs

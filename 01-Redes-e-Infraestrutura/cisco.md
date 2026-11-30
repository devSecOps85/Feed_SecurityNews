---
tecnologia: Cisco
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-11-19
tags: [redes-infra, cisa-kev, exploracao-ativa]
---

# Cisco

## 2026-11-19 — Falha crítica no Cisco Expressway explorada logo após PoC pública
- **CVE / Severidade:** CVE-2026-76466 (Crítica / CVSS 9.8)
- **Status:** Exploração ativa / CISA KEV (BOD 26-04 — prazo 23/11/2026) / PoC no GitHub
- **Resumo:** A vulnerabilidade reside no serviço de banco de dados de clusters do Cisco Expressway Core (Expressway-C) e Edge (Expressway-E), decorrente de cookies persistentes e validação insuficiente de certificado de cliente. Atacantes remotos não autenticados podem invocar comandos RPC e executar código arbitrário como `root`, permitindo movimentação lateral e roubo de credenciais — já tendo comprometido **quatro dispositivos** de uma organização russa para alcançar a rede interna. Incluída no catálogo **CISA KEV** em 20/11/2026.
- **Afetados / Correção:** Atualizar para o **Expressway X15.5.20** (não há workaround de software para versões antigas como X14). Como mitigação temporária de rede, bloquear as portas TCP 4371 e 4372 de origens não confiáveis no firewall.
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (20 e 21/11/2026), CISA KEV

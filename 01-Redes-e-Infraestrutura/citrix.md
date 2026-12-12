---
tecnologia: Citrix NetScaler
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-11
tags: [redes-infra, rce]
---

# Citrix NetScaler

## 2026-12-11 — Citrix corrige 6 falhas críticas em NetScaler ADC, Gateway, SVM e Console
- **CVE / Severidade:** CVE-2026-141110 (CVSS 9.4 — bypass de autenticação no SVM), CVE-2026-141122 e CVE-2026-141123 (CVSS 9.4 — Console RCE/root), CVE-2026-141111, CVE-2026-141112 e CVE-2026-141113 (CVSS 9.3 — estouros de memória/RCE no Gateway, LB/CS e datapath) + 8 falhas altas
- **Status:** Patch disponível
- **Resumo:** A Cloud Software Group corrigiu seis vulnerabilidades críticas (descobertas com auxílio de análise de código baseada em IA) em appliances **NetScaler ADC, Gateway, SVM e Console** gerenciados por clientes, permitindo RCE, escalação para `root` e bypass de autenticação. Serviços gerenciados em nuvem pela Citrix já foram atualizados automaticamente.
- **Afetados / Correção:** Atualizar imediatamente os appliances *on-premises* para os builds corrigidos de dezembro/2026, priorizando interfaces expostas à internet.
- **Fontes:** Citrix / Cloud Software Group (10/12/2026), The Hacker News (11/12/2026)

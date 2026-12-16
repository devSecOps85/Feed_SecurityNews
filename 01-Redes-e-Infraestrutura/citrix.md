---
tecnologia: Citrix NetScaler
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-15
tags: [redes-infra, exploracao-ativa, rce, ia]
---

# Citrix NetScaler

## 2026-12-11 — Citrix corrige 6 falhas críticas em NetScaler ADC, Gateway, SVM e Console (CVE-2026-141110 sob ataque)
- **CVE / Severidade:** CVE-2026-141110 (CVSS 9.4 — bypass de autenticação no SVM), CVE-2026-141122 e CVE-2026-141123 (CVSS 9.4 — Console RCE/root), CVE-2026-141111, CVE-2026-141112 e CVE-2026-141113 (CVSS 9.3 — estouros de memória/RCE no Gateway, LB/CS e datapath) + 8 falhas altas
- **Status:** Exploração ativa (`CVE-2026-141110`) / PoC pública / Patch disponível
- **Resumo:** A Cloud Software Group corrigiu seis vulnerabilidades críticas (descobertas com auxílio de análise de código baseada em IA) em appliances **NetScaler ADC, Gateway, SVM e Console** gerenciados por clientes, permitindo RCE, escalação para `root` e bypass de autenticação. Em **15/12/2026**, a **Defused Cyber** revelou exploração ativa da `CVE-2026-141110` contra a interface de gerenciamento do **NetScaler SVM**: um provável **agente autônomo de IA** (rotacionando por 3 IPs) executou a PoC pública e conduziu 6 horas contínuas de reconhecimento, roubo de configurações, testes de *egress*, *bind shells* e adulteração. Serviços gerenciados em nuvem pela Citrix já foram atualizados automaticamente.
- **Afetados / Correção:** Atualizar imediatamente os appliances *on-premises* para os builds corrigidos de dezembro/2026: **NetScaler ADC/Gateway/SVM `14.1-73.64+`** e **`13.1-64.43+`**, além de **`14.1-73.64 FIPS+`** e **`13.1-37.296+` (FIPS/NDcPP)**. Restringir o acesso à interface de gerenciamento do SVM e removê-la de redes não confiáveis.
- **Fontes:** Citrix / Cloud Software Group (10/12/2026), The Hacker News (11/12/2026 e [15/12/2026](https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html)), Defused Cyber

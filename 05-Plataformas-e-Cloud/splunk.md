---
tecnologia: Splunk
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-19
tags: [plataformas-cloud, rce, vazamento]
---

# Splunk

## 2026-11-19 — Splunk corrige quase 140 falhas em três produtos principais
- **CVE / Severidade:** Inclui CVE-2026-76536, CVE-2026-76535, CVE-2026-131202, CVE-2026-131253 e CVE-2026-131287 (Críticas)
- **Status:** Patch disponível
- **Resumo:** A Splunk liberou atualizações abrangentes corrigindo cerca de 140 vulnerabilidades que podem levar a RCE, bypass de autenticação e escalação de privilégios:
  - **Splunk Enterprise:** 38 falhas (2 críticas permitindo bypass de autenticação, DoS e leitura/modificação de configurações de cluster e buscas SPL).
  - **Splunk Enterprise Security / PCI:** 42 falhas (inclui RCE crítica via upload de *lookup* e verificador de configuração).
  - **Splunk SOAR:** 59 falhas (inclui 2 RCEs críticas, além de *path traversal*, XSS e vazamento de informações).
- **Afetados / Correção:** Atualizar Splunk Enterprise para **10.6.1, 10.4.5, 10.2.9, 10.0.12 ou 9.4.17**; Enterprise Security para **8.7.0**; e SOAR para **8.8.0**.
- **Fontes:** SecurityWeek (19/11/2026)

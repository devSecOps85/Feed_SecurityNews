---
tecnologia: NGINX e F5
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-10
tags: [redes-infra, cisa-kev, exploracao-ativa, rce]
---

# NGINX e F5

## 2026-12-10 — F5 alerta para duas falhas sob exploração ativa em BIG-IP APM e AI Guardrails (CVE-2026-144435 / CVE-2026-145717)
- **CVE / Severidade:** CVE-2026-145717 (Crítica — RCE no BIG-IP APM) e CVE-2026-144435 (SSRF no AI Guardrails / Red Team, CVSS 4.0: 8.5)
- **Status:** Exploração ativa / CISA KEV (`CVE-2026-144435`) / Patch disponível
- **Resumo:** A **F5** alertou para exploração ativa de duas vulnerabilidades: uma falha crítica de RCE no **BIG-IP Access Policy Manager (APM)** (`CVE-2026-145717`) e uma falha de SSRF (`CVE-2026-144435`, incluída no **CISA KEV**) na interface web do **F5 AI Guardrails** e **AI Red Team** quando `CAI_MODERATOR_ALLOW_WORKFLOW_PRIVATE_URL` está configurado como `True`.
- **Afetados / Correção:** Aplicar imediatamente os patches e hotfixes indicados no boletim **F5 K000163962** e revisar configurações não padrão.
- **Fontes:** F5 (09/12/2026), The Hacker News (10/12/2026), CISA KEV

## 2026-11-19 — F5 corrige falhas críticas "NGINX2Root" com PoCs públicas
- **CVE / Severidade:** CVE-2026-123007 (Crítica / CVSS 9.2 — "NGINX2Shell"), CVE-2026-123633, CVE-2026-123634, CVE-2026-121810, CVE-2026-113425
- **Status:** Patch disponível / Provas de conceito (PoCs) públicas
- **Resumo:** Conjunto de cinco falhas de corrupção de memória nos módulos HTTP/2, HTTP/3 (QUIC), resolvedor DNS e proxy de e-mail. O bug principal (`CVE-2026-123007`, um *integer underflow* no HTTP/2 presente há 10 anos desde o NGINX 1.9.5) permite travar processos ou executar código arbitrário no nível do *worker* NGINX mesmo com ASLR ativo. Pesquisadores demonstraram que, encadeado a uma falha *use-after-free* de SCTP no kernel Linux, permite escalação para `root` ou escape de contêiner ("nginx2root").
- **Afetados / Correção:** Atualizar imediatamente para **NGINX Open Source 1.30.7** ou **1.31.9**. Mitigação temporária: desabilitar HTTP/2 (`http2 off;`).
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (19/11/2026)

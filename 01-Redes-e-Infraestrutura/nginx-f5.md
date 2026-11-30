---
tecnologia: NGINX e F5
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-11-19
tags: [redes-infra]
---

# NGINX e F5

## 2026-11-19 — F5 corrige falhas críticas "NGINX2Root" com PoCs públicas
- **CVE / Severidade:** CVE-2026-123007 (Crítica / CVSS 9.2 — "NGINX2Shell"), CVE-2026-123633, CVE-2026-123634, CVE-2026-121810, CVE-2026-113425
- **Status:** Patch disponível / Provas de conceito (PoCs) públicas
- **Resumo:** Conjunto de cinco falhas de corrupção de memória nos módulos HTTP/2, HTTP/3 (QUIC), resolvedor DNS e proxy de e-mail. O bug principal (`CVE-2026-123007`, um *integer underflow* no HTTP/2 presente há 10 anos desde o NGINX 1.9.5) permite travar processos ou executar código arbitrário no nível do *worker* NGINX mesmo com ASLR ativo. Pesquisadores demonstraram que, encadeado a uma falha *use-after-free* de SCTP no kernel Linux, permite escalação para `root` ou escape de contêiner ("nginx2root").
- **Afetados / Correção:** Atualizar imediatamente para **NGINX Open Source 1.30.7** ou **1.31.9**. Mitigação temporária: desabilitar HTTP/2 (`http2 off;`).
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (19/11/2026)

---
tecnologia: Movable Type (Six Apart)
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-31
tags: [plataformas-cloud, cisa-kev, exploracao-ativa, rce]
---

# Movable Type (Six Apart)

## 2026-12-24 — Três falhas críticas no Movable Type sob exploração ativa; CISA inclui duas no KEV (prazo 26/12)
- **CVE / Severidade:** `CVE-2026-125615` (CVSS v4: 9.3 — injeção de comandos de SO), `CVE-2026-144980` (CVSS v4: 8.7 — vazamento na Data API) e `CVE-2026-139968` (CVSS v4: 9.3 — injeção de código Perl sem login), além de `CVE-2026-154040` e `CVE-2026-150519`
- **Status:** Exploração ativa confirmada / **CISA KEV** (`CVE-2026-125615` e `CVE-2026-144980` em 23/12, prazo 26/12; **`CVE-2026-139968` incluída em 28/12/2026**) / Patch disponível
- **Resumo:** Em 23/12, a **CISA** incluiu duas falhas do CMS **Six Apart Movable Type** no catálogo **KEV** após alertas da **JVN** sobre ataques em campo: `CVE-2026-125615` (RCE pré-autenticação no assistente `mt-wizard.cgi`, divulgada em 01/12) e `CVE-2026-144980` (obtenção de informações sensíveis em endpoints de listagem da Data API, corrigida em 22/12). Em 24/12, a Six Apart confirmou ataques contra uma terceira falha do mesmo pacote (`CVE-2026-139968`, execução arbitrária de código Perl sem autenticação), igualmente adicionada ao **CISA KEV em 28/12/2026**.
- **Afetados / Correção:** Atualizar imediatamente para **Movable Type `9.3.3`**, **`9.0.13`** ou **`8.8.9`** (e **Movable Type Premium `2.21`** / AMI / Advanced equivalentes; versões EOL não têm patch e devem ser migradas). Como mitigação temporária: apagar `mt-wizard.cgi` (só usado na instalação inicial), desabilitar/remover `mt-data-api.cgi` se não utilizado e restringir `mt.cgi` e a Data API a IPs confiáveis (a **PowerCMS Cloud** suspendeu temporariamente a Data API enquanto aplica patches às demais CVEs).
- **Fontes:** [SecurityWeek](https://www.securityweek.com/three-movable-type-vulnerabilities-exploited-in-attacks/) (24/12/2026 e [30/12/2026 — CISA KEV](https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/)), [The Hacker News](https://thehackernews.com/2026/12/hackers-exploit-two-quantum-catdv-zero.html) (24/12/2026), Six Apart, JVN, CISA KEV

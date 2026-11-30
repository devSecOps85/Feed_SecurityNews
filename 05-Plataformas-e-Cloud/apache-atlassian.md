---
tecnologia: Apache e Atlassian
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-21
tags: [plataformas-cloud, cisa-kev, exploracao-ativa, rce]
---

# Apache e Atlassian

## 2026-11-19 — Falhas críticas no Apache Roller e Apache Axis exploradas em ataques
- **CVE / Severidade:** CVE-2026-129448 (Crítica / CVSS 9.8 — Apache Roller), CVE-2026-82384 (Roller 6.1.5) e CVE-2026-90436 (Apache Axis)
- **Status:** Exploração ativa confirmada / CISA KEV (`CVE-2026-129448`, BOD 26-04 — prazo 23/11/2026)
- **Resumo:** Atacantes estão explorando ativamente vulnerabilidades de RCE sem autenticação em componentes Apache:
  - **Apache Roller:** Falha de desserialização no endpoint XML-RPC (versões 4.0.0 a 6.1.4 e 6.1.5). Desabilitar o XML-RPC pelo painel administrativo **não mitiga** o risco, pois a desserialização ocorre antes da verificação da configuração. Incluída no catálogo **CISA KEV** em 20/11/2026.
  - **Apache Axis 1.x:** Biblioteca SOAP já em fim de vida (EOL) explorada em softwares corporativos (como Atlassian Confluence Data Center) para carregamento não intencional de classes Java e comprometimento do sistema.
- **Afetados / Correção:** Aplicar patches oficiais da Apache / Atlassian e bloquear acesso externo ao endpoint XML-RPC do Roller.
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (21/11/2026), CISA KEV

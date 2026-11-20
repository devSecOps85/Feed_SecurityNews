---
tecnologia: Apache e Atlassian
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-19
---

# Apache e Atlassian

## 2026-11-19 — Falhas críticas no Apache Roller e Apache Axis exploradas em ataques
- **CVE / Severidade:** CVE-2026-129448 (Crítica / CVSS 9.8 — Apache Roller), CVE-2026-82384 (Roller 6.1.5) e CVE-2026-90436 (Apache Axis)
- **Status:** Exploração ativa confirmada
- **Resumo:** Atacantes estão explorando ativamente vulnerabilidades de RCE sem autenticação em componentes Apache:
  - **Apache Roller:** Falha de desserialização no endpoint XML-RPC (versões 4.0.0 a 6.1.4 e 6.1.5). Desabilitar o XML-RPC pelo painel administrativo **não mitiga** o risco, pois a desserialização ocorre antes da verificação da configuração.
  - **Apache Axis 1.x:** Biblioteca SOAP já em fim de vida (EOL) explorada em softwares corporativos (como Atlassian Confluence Data Center) para carregamento não intencional de classes Java e comprometimento do sistema.
- **Afetados / Correção:** Aplicar patches oficiais da Apache / Atlassian e bloquear acesso externo ao endpoint XML-RPC do Roller.
- **Fontes:** SecurityWeek (19/11/2026)

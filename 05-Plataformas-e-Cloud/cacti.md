---
tecnologia: Cacti
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-01
tags: [plataformas-cloud, zero-day, sem-patch, rce, exploracao-ativa]
---

# Cacti

## 2026-11-27 — Zero-day sem patch no Cacti permite RCE em 4 requisições HTTP via Guest Access
- **Tipo:** Vulnerabilidade / Zero-Day (`4HTTP2ROOT` / `4HTTP2SHELL`)
- **Status:** Exploração ativa / PoC pública / Sem patch oficial
- **Resumo:** Pesquisador divulgou PoC para um zero-day no **Cacti Core 1.2.31** que permite RCE sem autenticação em apenas quatro requisições HTTP caso o **Guest Access** esteja habilitado. O ataque explora uma injeção de SQL de segunda ordem no parâmetro numérico *preview graphs per page* (cláusula `LIMIT`), reescrevendo uma linha do *poller* no banco para executar comandos via `popen()` do PHP.
- **Afetados / Correção:** Desabilitar imediatamente o **Guest Access** no Cacti (desativado por padrão), restringir a interface web a redes internas/VPN e auditar entradas do *poller*.
- **Fontes:** The Hacker News (27/11/2026), SecurityWeek (01/12/2026)

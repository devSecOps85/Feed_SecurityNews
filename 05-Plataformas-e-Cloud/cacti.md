---
tecnologia: Cacti
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-25
tags: [plataformas-cloud, zero-day, rce, exploracao-ativa]
---

# Cacti

## 2026-11-27 — Zero-day no Cacti permite RCE em 4 requisições HTTP via Guest Access (4HTTP2ROOT)
- **Tipo:** Vulnerabilidade / Zero-Day (`4HTTP2ROOT` / `4HTTP2SHELL` / `GHSA-5x85-g4vc-gq53`)
- **Status:** Exploração ativa / PoC pública / **Patch disponível (`1.2.32`)** — atualizado em 25/12/2026
- **Resumo:** Pesquisador divulgou PoC para um zero-day no **Cacti Core 1.2.31** que permite RCE sem autenticação em apenas quatro requisições HTTP caso o **Guest Access** esteja habilitado. O ataque explora uma injeção de SQL de segunda ordem no parâmetro numérico *preview graphs per page* (cláusula `LIMIT`), reescrevendo uma linha do *poller* no banco para executar comandos via `popen()` do PHP.
- **Afetados / Correção:** Atualizar imediatamente para **Cacti `1.2.32`** ou superior (ou aplicar o commit upstream `8910e2a`). Como mitigação adicional, desabilitar o **Guest Access**, restringir a interface web a redes internas/VPN e auditar entradas do *poller*.
- **Fontes:** The Hacker News (27/11/2026), SecurityWeek (01/12/2026), Cacti (`GHSA-5x85-g4vc-gq53`, verificado em 25/12/2026)

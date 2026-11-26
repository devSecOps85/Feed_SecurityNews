---
tecnologia: Elixir / Erlang (Hex.pm)
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-25
---

# Elixir / Erlang (Hex.pm)

## 2026-11-25 — Falha CVSS 10.0 no registro Hex.pm explorada para comprometer 6 servidores de produção
- **CVE / Severidade:** CVE-2026-129514 / GHSA-9pmm-hf4r-27pg (Crítica / CVSS 10.0)
- **Status:** Exploração ativa / Patch aplicado no serviço
- **Resumo:** Em 23/11/2026, atacantes exploraram uma falha de 2016 no parser `HexpmWeb.ErlangFormat.decode/1` (`application/vnd.hex+erlang`) do **Hex.pm**, que aceitava mapas contendo `__struct__` antes da autenticação e permitia RCE via `apply/3`. Em 13 minutos (69 requisições), o atacante executou comandos em **6 servidores web de produção**. Nenhum pacote foi adulterado, mas não se descarta leitura do banco (e-mails, hashes de senhas/API e segredos 2FA).
- **Afetados / Correção:** A equipe do Hex.pm corrigiu o parser em ~20 minutos (rejeitando `__struct__` com HTTP 400). Desenvolvedores Elixir/Erlang/Gleam devem **rotacionar senhas, reconfigurar 2FA e auditar chaves de API** no Hex.pm.
- **Fontes:** The Hacker News (25/11/2026), Hex.pm

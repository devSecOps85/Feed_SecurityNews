---
tecnologia: Erlang / Elixir (BEAM e Hex.pm)
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-30
tags: [linguagens-runtimes, exploracao-ativa, rce, supply-chain]
---

# Erlang / Elixir (BEAM e Hex.pm)

## 2026-11-30 — Falha crítica no cliente TLS do Erlang/OTP permite personificar servidores e interceptar tráfego
- **CVE / Severidade:** CVE-2026-124286 / GHSA-7mff-v332-665j (Crítica / CVSS 9.1)
- **Status:** Patch disponível
- **Resumo:** Uma vulnerabilidade crítica na implementação de cliente TLS do **Erlang/OTP** permite que um atacante em posição *Adversary-in-the-Middle* (AitM) personifique servidores HTTPS/TLS legítimos e leia ou modifique tráfego criptografado. Mesmo configurado para autenticação completa do servidor, o cliente aceita concluir um handshake TLS 1.2 (como em suítes `ECDHE_RSA`) quando o servidor malicioso omite a mensagem `Certificate` e envia um `ServerKeyExchange` não assinado.
- **Afetados / Correção:** Afeta **OTP >= 17.0** e **ssl >= 5.3.4**. Atualizar para **OTP 29.0.3, 28.5.0.9 ou 27.3.4.14** (**ssl 11.7.3, 11.6.0.8 ou 11.2.12.10**). Como mitigação temporária, restringir o cliente apenas a **TLS 1.3**, que não é afetado pela falha.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/11/critical-erlangotp-tls-flaw-could-let.html), [GitHub Advisory (GHSA-7mff-v332-665j)](https://github.com/erlang/otp/security/advisories/GHSA-7mff-v332-665j)

## 2026-11-25 — Falha CVSS 10.0 no registro Hex.pm explorada para comprometer 6 servidores de produção
- **CVE / Severidade:** CVE-2026-129514 / GHSA-9pmm-hf4r-27pg (Crítica / CVSS 10.0)
- **Status:** Exploração ativa / Patch aplicado no serviço
- **Resumo:** Em 23/11/2026, atacantes exploraram uma falha de 2016 no parser `HexpmWeb.ErlangFormat.decode/1` (`application/vnd.hex+erlang`) do **Hex.pm**, que aceitava mapas contendo `__struct__` antes da autenticação e permitia RCE via `apply/3`. Em 13 minutos (69 requisições), o atacante executou comandos em **6 servidores web de produção**. Nenhum pacote foi adulterado, mas não se descarta leitura do banco (e-mails, hashes de senhas/API e segredos 2FA).
- **Afetados / Correção:** A equipe do Hex.pm corrigiu o parser em ~20 minutos (rejeitando `__struct__` com HTTP 400). Desenvolvedores Elixir/Erlang/Gleam devem **rotacionar senhas, reconfigurar 2FA e auditar chaves de API** no Hex.pm.
- **Fontes:** The Hacker News (25/11/2026), Hex.pm

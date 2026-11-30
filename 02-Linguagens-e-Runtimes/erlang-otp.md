---
tecnologia: Erlang/OTP
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-30
---

# Erlang/OTP

## 2026-11-30 — Falha crítica no cliente TLS do Erlang/OTP permite personificar servidores e interceptar tráfego
- **CVE / Severidade:** CVE-2026-124286 / GHSA-7mff-v332-665j (Crítica / CVSS 9.1)
- **Status:** Patch disponível
- **Resumo:** Uma vulnerabilidade crítica na implementação de cliente TLS do **Erlang/OTP** permite que um atacante em posição *Adversary-in-the-Middle* (AitM) personifique servidores HTTPS/TLS legítimos e leia ou modifique tráfego criptografado. Mesmo configurado para autenticação completa do servidor, o cliente aceita concluir um handshake TLS 1.2 (como em suítes `ECDHE_RSA`) quando o servidor malicioso omite a mensagem `Certificate` e envia um `ServerKeyExchange` não assinado.
- **Afetados / Correção:** Afeta **OTP >= 17.0** e **ssl >= 5.3.4**. Atualizar para **OTP 29.0.3, 28.5.0.9 ou 27.3.4.14** (**ssl 11.7.3, 11.6.0.8 ou 11.2.12.10**). Como mitigação temporária, restringir o cliente apenas a **TLS 1.3**, que não é afetado pela falha.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/11/critical-erlangotp-tls-flaw-could-let.html), [GitHub Advisory (GHSA-7mff-v332-665j)](https://github.com/erlang/otp/security/advisories/GHSA-7mff-v332-665j)

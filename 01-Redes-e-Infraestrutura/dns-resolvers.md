---
tecnologia: Resolvedores DNS / DNSSEC
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-23
tags: [redes-infra]
---

# Resolvedores DNS / DNSSEC

## 2026-12-23 — Falha na validação DNSSEC permitiu forjar respostas autenticadas no BIND, Unbound, PowerDNS e Knot Resolver
- **CVE / Severidade:** `CVE-2026-11721` (BIND 9, CVSS 7.5), `CVE-2026-44690` (Unbound), `CVE-2026-52688` (PowerDNS Recursor, CVSS 7.5) e falha sem CVE no Knot Resolver
- **Status:** Patch disponível (lançado em 22/07/2026; sem relatos de exploração ativa)
- **Resumo:** Pesquisa conjunta da **Unit 42** com Purdue, UT Dallas e UC Irvine demonstrou o primeiro ataque em nível de protocolo na validação **DNSSEC** via *aggressive NSEC synthesis* (`synth-from-dnssec`, ativo por padrão). Com apenas um domínio filho próprio assinado por DNSSEC, um atacante conseguia enganar resolvedores vulneráveis (**BIND, PowerDNS Recursor e Knot Resolver**) para servir respostas falsas para nomes inexistentes na zona pai com a flag **Authenticated Data (`AD`)** marcada como válida (no **Unbound**, a variação retornava resposta falsa sem a flag `AD`; Technitium e Hickory DNS não foram afetados). Os autores propuseram atualização às RFCs 4035 e 8198 na IETF.
- **Afetados / Correção:** Sem workaround seguro conhecido — atualizar mantendo DNSSEC ativo: **BIND 9** para `9.20.26`, `9.21.24` ou `9.20.26-S1` (ramo `9.18` sem correção nomeada); **Unbound** para `1.25.2` (ou patch `1.25.1`); **PowerDNS Recursor** para `5.2.12`, `5.3.9` ou `5.4.4` (builds do Debian 12 de Unbound/Recursor seguem vulneráveis; corrigido no Debian 13); **Knot Resolver** para `5.7.7` ou `6.4.1` (atenção: correção sem CVE para monitoramento automático).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/dnssec-flaw-let-attackers-trick-major.html) (23/12/2026), ISC BIND, NLnet Labs, PowerDNS, CZ.NIC

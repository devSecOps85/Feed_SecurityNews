---
tecnologia: wolfSSL
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-12-25
tags: [linguagens-runtimes, autenticacao, tls]
---

# wolfSSL

## 2026-12-25 — Pesquisador revela 3 falhas de bypass de certificado cliente (mTLS) no wolfSSL corrigidas sem CVEs atribuídas
- **Status:** Divulgada publicamente (Abhinav Agarwal) / Patch disponível (`5.9.4` e `5.9.6`; **sem CVEs atribuídas**)
- **Resumo:** O pesquisador **Abhinav Agarwal** revelou três falhas distintas de bypass de autenticação mútua TLS (**mTLS**) na biblioteca criptográfica **wolfSSL** (versões **`4.2.0` a `5.9.4`**), demonstradas na integração com **nginx** (`1.28.1` com `ssl_verify_client on`) e relevantes para servidores e dispositivos embarcados: (1) poluição de estado em que uma CA enviada por um cliente rejeitado permanecia confiável para requisições subsequentes do mesmo processo *worker* do servidor até ser reciclado; (2) confiança indevida em certificados intermediários da própria cadeia do servidor como emissores para validar certificados de clientes; e (3) falha na retomada de sessão (*session resumption* / cache e tíquetes) permitindo burlar a verificação rigorosa de cliente em sessões retomadas. Nenhuma das três falhas recebeu identificador **CVE** nos boletins ou *changelogs*, tornando ferramentas baseadas apenas em CVEs cegas ao risco.
- **Afetados / Correção:** Duas falhas foram corrigidas no **wolfSSL `5.9.4`** (setembro/2026) e a terceira no **wolfSSL `5.9.6`**. Atualizar imediatamente builds embarcados, appliances e proxies reversos (como nginx compilado com wolfSSL) para **`5.9.6+`**, sem depender exclusivamente de scanners por CVE.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/researcher-finds-3-wolfssl-client.html) (25/12/2026), Abhinav Agarwal, GitHub (wolfSSL)

---
tecnologia: Oracle
categoria: Bancos de Dados
ultima_atualizacao: 2026-12-16
tags: [bancos-de-dados, rce]
---

# Oracle

## 2026-12-16 — Oracle CSPU de dezembro/2026 corrige 797 CVEs e falha de 24 anos "Oracle24Shell" (CVE-2026-127507)
- **CVE / Severidade:** CVE-2026-127507 (`Oracle24Shell`, Crítica / CVSS 9.8), CVE-2026-127506 (Crítica / CVSS 9.9, Oracle Text autenticado) e CVE-2026-98432 (Use-After-Free IPv4 no kernel Linux)
- **Status:** Patch disponível / Detalhes técnicos e demo públicos (sem exploração ativa confirmada)
- **Resumo:** O pacote mensal **CSPU de dezembro de 2026** da Oracle trouxe 305 novos patches cobrindo 797 CVEs únicas (36 críticas), com destaque para a **Oracle24Shell** (`CVE-2026-127507`), um *integer underflow* presente há 24 anos (desde a versão `9.2.0.1`) no parser do cabeçalho HTTP `Authorization` do componente **XML DB (XDB)**. Um atacante remoto **sem login** pode desencadear uma escrita fora dos limites (*out-of-bounds write*) tanto via HTTPS quanto diretamente pelo *listener* padrão do banco na **porta TCP 1521**, executando comandos no SO como o usuário `oracle`. A **Xint** publicou análise e demonstração, e a Tenable relatou um possível exploit de terceiros no GitHub após o patch.
- **Afetados / Correção:** Afeta Oracle Database `19c` (`19.3`–`19.32`), `21c` (`21.3`–`21.24`) e `23ai` (`23.4.0`–`23.26.3`). Atualizar para **`19.33+`**, **`23.26.4+`** ou aplicar o pacote de dezembro/2026 (`CPU465`) para `21c`. Como mitigação temporária, restringir acesso ao *listener* na porta `1521` a clientes confiáveis e bloquear o caminho HTTP do XML DB (WAFs não protegem o tráfego na porta 1521).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/24-year-old-oracle24shell-database-flaw.html) (16/12/2026), [SecurityWeek](https://www.securityweek.com/oracle-patches-797-vulnerabilities-with-december-2026-cspu/) (16/12/2026), Xint, Trend Micro ZDI
- **CVE / Severidade:** Inclui falhas de severidade máxima (CVSS 9.8–10.0), como Java4Shell (`CVE-2026-114938`)
- **Status:** Patch disponível
- **Resumo:** O Critical Security Patch Update (CSPU) de novembro de 2026 trouxe 655 novos patches corrigindo quase **950 vulnerabilidades** em todo o portfólio Oracle, incluindo WebLogic, Access Manager, Oracle Database Server e Java SE.
- **Afetados / Correção:** Aplicar o pacote CSPU de novembro de 2026 conforme criticidade dos ativos expostos.
- **Fontes:** SecurityWeek (19/11/2026)

## 2026-11-19 — Pesquisa demonstra RCE via contas de baixo privilégio no Oracle Database
- **Tipo:** Pesquisa / Vulnerabilidade em Motor de Banco de Dados
- **Resumo:** O pesquisador Zheng Yu (Depthfirst) demonstrou que permissões SQL restritas não protegem contra bugs de corrupção de memória no código C/C++ subjacente do motor do banco. Mesmo sem acesso a tabelas da aplicação, contas com privilégios mínimos conseguem atingir falhas no motor do Oracle Database (assim como em PostgreSQL, MySQL e ClickHouse) para executar código no servidor.
- **Afetados / Correção:** Manter o banco atualizado com os patches do fornecedor e revisar a exposição de contas de serviço/agentes com conectividade ao banco.
- **Fontes:** The Hacker News (19/11/2026)

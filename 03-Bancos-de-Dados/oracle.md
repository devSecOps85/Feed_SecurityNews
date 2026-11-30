---
tecnologia: Oracle
categoria: Bancos de Dados
ultima_atualizacao: 2026-11-19
tags: [bancos-de-dados, rce]
---

# Oracle

## 2026-11-19 — Oracle CSPU de novembro de 2026 corrige ~950 vulnerabilidades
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

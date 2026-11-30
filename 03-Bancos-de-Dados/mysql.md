---
tecnologia: MySQL
categoria: Bancos de Dados
ultima_atualizacao: 2026-11-19
tags: [bancos-de-dados, rce]
---

# MySQL

## 2026-11-19 — Pesquisa demonstra RCE no MySQL via conta de baixo privilégio
- **CVE / Severidade:** CVE-2026-101786
- **Status:** Patch disponível / Sem exploração ativa conhecida
- **Resumo:** Pesquisa de Zheng Yu (Depthfirst) mostrou que uma falha no otimizador de consultas do MySQL Server e Cluster pode ser alcançada por uma conta limitada apenas à criação de tabelas temporárias, levando à corrupção de memória no motor C/C++ e potencial execução de código no servidor.
- **Afetados / Correção:** Afeta MySQL Server e Cluster versões **26.7.0 a 26.7.1**. Aplicar os patches oficiais da Oracle/MySQL.
- **Fontes:** The Hacker News (19/11/2026)

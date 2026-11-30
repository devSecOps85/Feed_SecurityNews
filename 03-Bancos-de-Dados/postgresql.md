---
tecnologia: PostgreSQL
categoria: Bancos de Dados
ultima_atualizacao: 2026-11-19
tags: [bancos-de-dados, rce]
---

# PostgreSQL

## 2026-11-19 — Pesquisa demonstra RCE no PostgreSQL via conta de baixo privilégio
- **CVE / Severidade:** CVE-2026-116331
- **Status:** Patch disponível / Sem exploração ativa conhecida
- **Resumo:** Pesquisa de Zheng Yu (Depthfirst) demonstrou que privilégios padrão `TEMPORARY` (ou capacidade de criar objetos temporários no próprio schema) permitem que uma conta de baixo privilégio, sem acesso a nenhuma tabela da aplicação, explore um bug de *type confusion* no código C/C++ do motor e execute código no sistema operacional como o usuário do banco.
- **Afetados / Correção:** Atualizar para as versões corrigidas **PostgreSQL 18.7, 17.12, 16.16, 15.20 ou 14.25**.
- **Fontes:** The Hacker News (19/11/2026)

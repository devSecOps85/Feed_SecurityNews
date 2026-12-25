---
tecnologia: MongoDB
categoria: Bancos de Dados
ultima_atualizacao: 2026-12-25
tags: [bancos-de-dados]
---

# MongoDB

## 2026-12-23 — Falha crítica no MongoDB Ops Manager permite redefinir senha do Global Owner sem autenticação (CVE-2026-155101)
- **CVE / Severidade:** CVE-2026-155101 (Crítica / CVSS 3.1: 9.8 | CVSS 4.0: 9.3)
- **Status:** Patch disponível (`8.0.29` / `9.0.3` — atualizado em 25/12/2026)
- **Resumo:** A **MongoDB** divulgou uma falha crítica no console gerenciador **MongoDB Ops Manager** que permite a um atacante remoto **sem login** redefinir a senha de outra conta local — incluindo o perfil máximo **Global Owner** — em instalações com autorregistro habilitado (comportamento padrão). A vulnerabilidade decorre de inconsistência no tratamento de maiúsculas/minúsculas Unicode (*case-fold twin*) na geração de tokens de redefinição de senha, concedendo controle administrativo completo sobre organizações e projetos do console (contas do banco MongoDB em si não são afetadas diretamente).
- **Afetados / Correção:** Atualizar imediatamente para **MongoDB Ops Manager `8.0.29`**, **`9.0.3`** ou superior (que corrigem os ramos `8.0.x` e `9.0.x`). Como endurecimento adicional, manter `mms.user.invitationOnly = true`, restringir acesso de rede ao console e monitorar `PASSWORD_RESET_EMAIL_SENT_AUDIT`, `PASSWORD_RESET_AUDIT` e `PASSWORD_UPDATED_AUDIT`.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/critical-mongodb-ops-manager-flaw-lets.html) (23/12/2026), MongoDB, CISA (verificado em 25/12/2026)

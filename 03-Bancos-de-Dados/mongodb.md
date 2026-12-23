---
tecnologia: MongoDB
categoria: Bancos de Dados
ultima_atualizacao: 2026-12-23
tags: [bancos-de-dados, sem-patch]
---

# MongoDB

## 2026-12-23 — Falha crítica no MongoDB Ops Manager permite redefinir senha do Global Owner sem autenticação (CVE-2026-155101)
- **CVE / Severidade:** CVE-2026-155101 (Crítica / CVSS 3.1: 9.8 | CVSS 4.0: 9.3)
- **Status:** Sem versão pública corrigida nomeada (sem exploração ativa registrada pela CISA)
- **Resumo:** A **MongoDB** divulgou uma falha crítica no console gerenciador **MongoDB Ops Manager** que permite a um atacante remoto **sem login** redefinir a senha de outra conta local — incluindo o perfil máximo **Global Owner** — em instalações com autorregistro habilitado (comportamento padrão). A vulnerabilidade decorre de inconsistência no tratamento de maiúsculas/minúsculas Unicode (*case-fold twin*) na geração de tokens de redefinição de senha, concedendo controle administrativo completo sobre organizações e projetos do console (contas do banco MongoDB em si não são afetadas diretamente).
- **Afetados / Correção:** Afeta inclusive as compilações estáveis **`8.0.29`** e **`9.0.3`**, sem indicação pública de versão corrigida (confirmar eventual *hotfix* junto ao suporte do fornecedor). Enquanto não há patch público, revisar `mms.user.invitationOnly = true` (embora a MongoDB não garanta bloqueio total da falha), restringir acesso de rede ao Ops Manager e monitorar os logs `PASSWORD_RESET_EMAIL_SENT_AUDIT`, `PASSWORD_RESET_AUDIT` e `PASSWORD_UPDATED_AUDIT`.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/critical-mongodb-ops-manager-flaw-lets.html) (23/12/2026), MongoDB, CISA

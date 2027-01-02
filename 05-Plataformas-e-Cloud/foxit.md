---
tecnologia: Foxit Admin Console
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2027-01-02
tags: [plataformas-cloud, exploracao-ativa, vazamento]
---

# Foxit Admin Console

## 2027-01-01 — Invasão no Foxit Admin Console explora falha cross-tenant (CVE-2026-149298) e compromete segredos do Microsoft Entra ID
- **CVE / Severidade:** `CVE-2026-149298` (Alta / CVSS 8.2 — controle de acesso / autorização *cross-tenant* no barramento *Phee*)
- **Status:** Exploração ativa / Hotfix aplicado no serviço (requer revogação manual de segredos pelos clientes)
- **Resumo:** A **Foxit** confirmou um ciberataque coordenado (com atividade rastreada desde **24/11/2026**, detectada em 29/12 e corrigida por hotfix em 30/12) contra o **Foxit Admin Console**, **Foxit eSign**, **Foxit Account** e sistemas internos, após relatos (como da **Huntress**) de logins maliciosos em massa via IP `149.88.98[.]71`. Atacantes exploraram uma vulnerabilidade de autorização *cross-tenant* (`CVE-2026-149298` no barramento *Phee*) para acessar configurações de SSO de cerca de **11.000 organizações** e expor potencialmente credenciais de provedores de identidade (**Microsoft Entra ID**, **Google**, **Okta** e SAML SSO) de **4.500 a 5.000 organizações** (ao menos **114** registraram uso ou tentativas maliciosas). A apuração estendeu-se também a **920 contas do Foxit eSign** (~889 *trial*, 52 downloads de contas internas de teste, além de possível exposição de chaves de API) e a e-mails e **tokens de login do Foxit Account** (que mantêm sessões mesmo após troca de senha).
- **Afetados / Correção:** Os hotfixes **não invalidam segredos ou tokens já roubados**. Administradores com integração Entra ID/Google/Okta devem **revogar/excluir imediatamente todos os client secrets**, pausar sync de diretórios e auditar logs de login/Graph/RBAC desde novembro/2026; usuários de **Foxit Account** e **Foxit eSign** devem **trocar suas senhas imediatamente**, rotacionar chaves de API do eSign, ativar **MFA** e aguardar/forçar invalidação de sessões ativas (ver também [microsoft-cloud.md](./microsoft-cloud.md)).
- **Fontes:** [The Hacker News](https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html) (01/01/2027 e [escopo ampliado](https://thehackernews.com/2027/01/foxit-breach-may-have-exposed-identity.html) em 02/01/2027), Foxit, Huntress

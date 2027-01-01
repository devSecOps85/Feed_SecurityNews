---
tecnologia: Foxit Admin Console
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2027-01-01
tags: [plataformas-cloud, exploracao-ativa, vazamento]
---

# Foxit Admin Console

## 2027-01-01 — Invasão no Foxit Admin Console explora falha cross-tenant (CVE-2026-149298) e compromete segredos do Microsoft Entra ID
- **CVE / Severidade:** `CVE-2026-149298` (Alta / CVSS 8.2 — controle de acesso / autorização *cross-tenant* no barramento *Phee*)
- **Status:** Exploração ativa / Hotfix aplicado no serviço (requer revogação manual de segredos pelos clientes)
- **Resumo:** A **Foxit** confirmou um ciberataque coordenado contra o **Foxit Admin Console** após relatos (incluindo observações da **Huntress**) de autenticações maliciosas em massa contra aplicativos SSO do **Foxit PDF** usando o IP `149.88.98[.]71`. Atacantes exploraram uma vulnerabilidade de autorização *cross-tenant* (ligada à `CVE-2026-149298` no barramento de mensagens em nuvem *Phee*) para acessar configurações de integração e credenciais de clientes — incluindo **client secrets do Microsoft Entra ID** (sincronização de diretórios e SSO SAML) —, permitindo acesso direto a tenants do **Microsoft 365 / Entra**.
- **Afetados / Correção:** A Foxit aplicou *hotfixes* emergenciais e bloqueou IPs maliciosos, mas **as correções não invalidam segredos já roubados**. Administradores com integração Microsoft Entra ID devem: (1) **revogar/excluir imediatamente todos os client secrets** ligados ao app Foxit (inclusive segredos antigos/backup); (2) **pausar a sincronização de diretórios** até confirmação de segurança; e (3) auditar logs de login do Entra, atividades no Microsoft Graph e permissões (`User.Read.All`, `Group.Read.All`, papéis RBAC) desde o fim de dezembro/2026 (ver também [microsoft-cloud.md](./microsoft-cloud.md)).
- **Fontes:** [The Hacker News](https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html) (01/01/2027), Foxit, Huntress

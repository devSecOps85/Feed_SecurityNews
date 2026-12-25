---
tecnologia: Zimbra Collaboration Suite
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-25
tags: [plataformas-cloud, zero-day]
---

# Zimbra Collaboration Suite

## 2026-12-04 — Falha no Zimbra permite manter acesso à caixa de e-mail mesmo após troca de senha (CVE-2026-137843)
- **CVE / Severidade:** CVE-2026-137843 (Alta / CVSS 8.1)
- **Status:** Patch disponível (`ZCS 10.1.23` — atualizado em 25/12/2026)
- **Resumo:** Pesquisadores da **Rapid7** divulgaram que um atacante que comprometa uma sessão webmail no **Zimbra** (ex.: via XSS armazenado) pode abusar da rota legada `GrantPermissionRequest` para conceder a permissão `loginAs` a uma conta local controlada pelo invasor. Como o invasor passa a autenticar com suas próprias credenciais (gravadas em `zimbraACE` no LDAP), **redefinir a senha da vítima e revogar sessões não encerra o acesso**.
- **Afetados / Correção:** Corrigida no **Zimbra Collaboration Suite (ZCS) `10.1.23`**, que removeu os handlers SOAP legados `GrantPermissionRequest` e `RevokePermissionRequest`. Atualizar imediatamente e auditar entradas `zimbraACE` (`loginAs`) no LDAP.
- **Fontes:** The Hacker News (04/12/2026), Rapid7, Zimbra (verificado em 25/12/2026)

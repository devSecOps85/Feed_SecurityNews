---
tecnologia: Zimbra Collaboration Suite
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-04
tags: [plataformas-cloud, zero-day, sem-patch]
---

# Zimbra Collaboration Suite

## 2026-12-04 — Falha sem patch no Zimbra permite manter acesso à caixa de e-mail mesmo após troca de senha
- **CVE / Severidade:** CVE-2026-137843
- **Status:** Detalhes públicos (Rapid7) / Sem patch oficial
- **Resumo:** Pesquisadores da **Rapid7** divulgaram que um atacante que comprometa uma sessão webmail no **Zimbra** (ex.: via XSS armazenado) pode abusar de uma rota legada não corrigida para conceder a permissão `loginAs` a uma conta local controlada pelo invasor. Como o invasor passa a autenticar com suas próprias credenciais (e a delegação fica oculta na interface Classic), **redefinir a senha da vítima e revogar sessões não encerra o acesso**.
- **Afetados / Correção:** Sem patch oficial completo para a rota legada (`10.1.20` bloqueou apenas a rota principal). Auditar permissões `loginAs` diretamente via CLI/servidor e monitorar sessões suspeitas.
- **Fontes:** The Hacker News (04/12/2026), Rapid7

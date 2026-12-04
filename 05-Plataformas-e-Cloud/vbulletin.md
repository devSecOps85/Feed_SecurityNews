---
tecnologia: vBulletin
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-03
tags: [plataformas-cloud, rce]
---

# vBulletin

## 2026-12-03 — Exploit público para falha crítica no vBulletin permite RCE sem autenticação
- **CVE / Severidade:** CVE-2026-137330 (Crítica / CVSS 9.8)
- **Status:** PoC pública / Patch disponível
- **Resumo:** Foi publicado um exploit PoC para uma falha de injeção de objeto PHP (`unserialize()`, `CWE-502`) no endpoint `/ajax/render/contententry_editor` do **vBulletin**. Uma única requisição POST com a tag BBCode `[ATTACH=CONFIG]` manipulada aciona uma *gadget chain* (como classes Guzzle) e executa comandos arbitrários no servidor sem autenticação.
- **Afetados / Correção:** Atualizar imediatamente para **vBulletin 6.2.2 Patch Level 1, 6.2.3 Patch Level 1 ou 6.2.4 Patch Level 1+** (vBulletin Cloud já mitigado). Mitigação temporária: bloquear POSTs para `/ajax/render/contententry_editor` no WAF.
- **Fontes:** The Hacker News (03/12/2026)

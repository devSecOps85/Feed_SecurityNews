---
tecnologia: WordPress (WP Rocket)
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-01
---

# WordPress (WP Rocket)

## 2026-12-01 — Falha crítica no plugin WP Rocket sofre exploração em massa dias após correção
- **CVE / Severidade:** CVE-2026-125812 (Crítica / CVSS 9.8)
- **Status:** Exploração ativa em massa / Patch disponível
- **Resumo:** Atacantes estão explorando em massa uma falha de *path traversal* e RCE sem autenticação no plugin de cache **WP Rocket** (versões anteriores à `3.24.2`). Quando os recursos *"LazyLoad for CSS background images"* ou *"Host Fonts Locally"* estão ativos, um endpoint AJAX público aceita URLs não validadas, permitindo baixar e gravar arquivos PHP arbitrários no servidor.
- **Afetados / Correção:** Atualizar imediatamente o **WP Rocket** para a versão **3.24.2** ou superior (ou desativar temporariamente os dois recursos citados) e auditar arquivos PHP recentes no servidor.
- **Fontes:** SecurityWeek (01/12/2026), The Hacker News, Patchstack

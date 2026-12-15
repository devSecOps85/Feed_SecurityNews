---
tecnologia: Python / Supply Chain (PyPI)
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-12-14
tags: [linguagens-runtimes, supply-chain, rce]
---

# Python / Supply Chain (PyPI)

## 2026-12-14 — Pacote oficial `zotero-mcp-server` no PyPI foi sequestrado para distribuir malware em Windows e macOS
- **Tipo:** Cadeia de Suprimentos / Malware em MCP (PyPI)
- **Resumo:** Pesquisadores da StepSecurity, Endor Labs e Socket revelaram o comprometimento das versões **`0.18.1`** e **`0.18.2`** do pacote Python **`zotero-mcp-server`** no PyPI (que conecta assistentes de IA ao Zotero). Ao comprometer o fluxo oficial de release (mantendo *provenance attestations* válidas do PyPI), os invasores embutiram um *dropper* para **macOS** (com execução remota via AppleScript) e um *loader* ciente de sandbox para **Windows**, acionados automaticamente quando o servidor MCP é iniciado.
- **Afetados / Correção:** Verificar ambientes imediatamente; fixar na versão segura **`0.18.0`** ou atualizar para release limpa verificada, auditar persistência/conexões e rotacionar credenciais expostas.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/official-zotero-mcp-server-release.html) (14/12/2026), StepSecurity, Endor Labs, Socket

## 2026-12-03 — Django4Shell: falha no GeoDjango permite escrita arbitrária de arquivos e RCE
- **CVE / Severidade:** CVE-2026-124827 (Alta / CVSS ~8.8)
- **Status:** Patch disponível
- **Resumo:** O projeto Django corrigiu a falha **Django4Shell** em `django.contrib.gis.db.models.RasterField` (PostGIS). Por aceitar dicionários/strings JSON brutos via formulários ou serializers e repassá-los ao GDAL sem restrição de driver, usuários autenticados com acesso ao campo podiam gravar arquivos arbitrários no servidor e obter RCE.
- **Afetados / Correção:** Atualizar imediatamente para **Django 6.1.4, 6.0.11 ou 5.2.20** (que tornam `RasterField` `editable=False` por padrão e restringem drivers GDAL).
- **Fontes:** SecurityWeek (03/12/2026), The Hacker News (03/12/2026), Django

## 2026-11-18 — Pacote oficial Microsoft `agent-framework` no PyPI infectado com ladrão de credenciais
- **Tipo:** Ataque à Cadeia de Suprimentos (Supply Chain)
- **Status:** Versões removidas do PyPI / Remediação urgente recomendada
- **Resumo:** Atacantes comprometeram lançamentos oficiais do pacote **`agent-framework`** da Microsoft no PyPI. As versões trojanizadas utilizavam ganchos de inicialização do Python (arquivos `.pth`) para executar automaticamente um ladrão de credenciais a cada execução do Python, visando tokens do **Azure, Azure DevOps, GitHub Actions** e chaves de API de IA.
- **Afetados / Correção:** Versões **1.26.1** e **1.26.2**. Equipes afetadas devem isolar *runners* de CI/CD, revogar e rotacionar todos os segredos/tokens potencialmente expostos e atualizar para versões limpas.
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (18/11/2026)

---
tecnologia: Python / Supply Chain (PyPI)
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-12-22
tags: [linguagens-runtimes, supply-chain, rce]
---

# Python / Supply Chain (PyPI)

## 2026-12-22 — Atacantes comprometem pipeline de release do `pymilvus` no PyPI (`3.0.6`) e invadem CI do Open Interpreter
- **Tipo:** Ataque à Cadeia de Suprimentos (*Supply Chain* / PyPI e GitHub Actions)
- **Resumo:** Pesquisadores da **SafeDep, Socket, StepSecurity, JFrog, Aikido, Endor Labs e OX Security** detectaram em 22/12 o comprometimento da versão **`3.0.6`** do SDK oficial **`pymilvus`** (Milvus/Zilliz) via commit da conta de automação `sre-ci-robot` usando *PyPI Trusted Publishing* (e `3.1.0rc122` no TestPyPI). O código injetado em `pymilvus/__init__.py` disparava no `import pymilvus` um ladrão de credenciais cloud, tokens VCS e chaves do **Claude Code, Gemini CLI, OpenCode e OpenClaw** mirando `131.162.125[.]176:8080`, mas um erro de implementação causou falha antes da exfiltração (ficou ~30 min no PyPI). No mesmo dia, a **SafeDep** revelou invasão via conta do contribuidor `KillianLucas` em três repositórios do **Open Interpreter** (`openinterpreter`, `interpreter-workstation`, `oo-editors`) criando *branches* efêmeros (`i<Número>`, assinatura compatível com sub-tarefas do agente **ARTEX** segundo a ReliaQuest) para vazar **22 segredos de CI** (Apple, Azure, AWS) em HEX nos logs de execução, padrão similar aos ataques recentes a **Redis**, **Julia** e **Bex**.
- **Afetados / Correção:** Remover `pymilvus 3.0.6` e fixar na versão segura **`3.0.5`**; limpar caches, reconstruir ambientes e rotacionar credenciais/segredos em runners e projetos potencialmente expostos.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html) (22/12/2026), SafeDep, Socket, StepSecurity, ReliaQuest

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

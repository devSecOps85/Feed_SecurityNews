---
tecnologia: Python / Supply Chain (PyPI)
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-12-03
tags: [linguagens-runtimes, supply-chain, rce]
---

# Python / Supply Chain (PyPI)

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

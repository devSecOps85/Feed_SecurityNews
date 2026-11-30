---
tecnologia: Ghostscript
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-23
tags: [linguagens-runtimes, rce]
---

# Ghostscript

## 2026-11-23 — Upload2Shell: falha no Ghostscript permite escape de sandbox e RCE via upload de arquivos
- **CVE / Severidade:** CVE-2026-125396 (Alta / Crítica)
- **Status:** PoC pública / Patch disponível
- **Resumo:** Pesquisador demonstrou a falha **Upload2Shell**, um *use-after-free* no carregador de fontes Type 1 do **Ghostscript** que burla o sandbox `-dSAFER` e permite RCE no servidor. Arquivos PostScript/PDF manipulados ou disfarçados de imagens (`.png`/`.jpg`) disparam o bug em pipelines que invocam o Ghostscript (incluindo WordPress, Roundcube, ImageMagick e filas CUPS).
- **Afetados / Correção:** Atualizar para **Ghostscript 10.08.0** ou superior (e aplicar atualizações das distribuições Linux e CMSs afetados, como WordPress).
- **Fontes:** The Hacker News (23/11/2026), Artifex

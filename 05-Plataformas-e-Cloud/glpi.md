---
tecnologia: GLPI (Teclib / pluginsGLPI)
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-31
tags: [plataformas-cloud, cisa-kev, exploracao-ativa, rce]
---

# GLPI (Teclib / pluginsGLPI)

## 2026-12-30 — Falhas no Teclib GLPI (CVE-2020-15175) e plugin GenericObject (CVE-2026-52728) entram no CISA KEV sob ataques ativos
- **CVE / Severidade:** `CVE-2020-15175` (Alta / CVSS 7.4 — exposição de arquivos/diretórios) e `CVE-2026-52728` (Crítica — injeção de código PHP no `pluginsGLPI GenericObject`)
- **Status:** Exploração ativa / **CISA KEV** (29/12/2026 — prazo **19/01/2027**) / Patch disponível
- **Resumo:** Em 29/12, a **CISA** incluiu duas falhas no ecossistema **GLPI** no catálogo **KEV** diante de evidências de exploração em campo: a falha legada `CVE-2020-15175` no **Teclib GLPI** (acesso externo indevido a diretórios/arquivos) e a `CVE-2026-52728` no plugin **GenericObject** (`2.12.0` a `2.14.14`), que permite injeção e execução arbitrária de código **PHP** por meio de arquivos de *locale* gerados pela extensão.
- **Afetados / Correção:** Atualizar o núcleo do **GLPI** para versões suportadas corrigidas, remover exposição pública de diretórios internos e atualizar o plugin **GenericObject** para **`2.14.15`** (recomenda-se **`2.14.16+`** por correções subsequentes).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/cisa-flags-4-actively-exploited-flaws.html) (30/12/2026), [SecurityWeek](https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/) (30/12/2026), CISA KEV

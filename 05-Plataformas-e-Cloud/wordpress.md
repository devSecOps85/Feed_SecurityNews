---
tecnologia: WordPress
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-25
tags: [plataformas-cloud, exploracao-ativa, rce]
---

# WordPress

## 2026-12-25 — Atacante abusa de firewall OPNsense de universidade indonésia para varrer 351 mil+ sites WordPress
- **Tipo:** Campanha / Exploração Web e Infraestrutura Comprometida (WordPress / Censys / OPNsense)
- **Resumo:** Pesquisadores da **Censys** (Andrew Northern e Mark Ellzey) revelaram uma campanha em larga escala que utilizou um firewall **OPNsense (FreeBSD)** comprometido em uma universidade na Indonésia (`103.69.197[.]43` e `103.69.197[.]44`) como infraestrutura de ataque e *staging*, expondo desde 22/12 um diretório aberto com mais de **1.100 arquivos** (scripts Python/shell, scanners compilados, listas de alvos e webshells). Uma única varredura mirando o plugin *Drag and Drop Multiple File Upload for Contact Form 7* atingiu **mais de 351 mil sites**, somada a >54 mil alvos do *Forminator* e ~25 mil do *File Manager*, explorando 14 falhas de upload de arquivos sem autenticação de 2026 e outras sem CVE para implantar a webshell **Alfa Team** (com alertas via Telegram; seis sites em cinco organizações foram confirmados comprometidos).
- **Afetados / Correção:** Manter plugins WordPress atualizados (especialmente extensões de upload e formulários), auditar presença da webshell *Alfa Team* e bloquear os IPs `103.69.197[.]43`/`.44`; operadores de firewalls OPNsense devem checar exposição administrativa e integridade do sistema.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/attacker-abuses-universitys-firewall-in.html) (25/12/2026), Censys

## 2026-12-01 — Falha crítica no plugin WP Rocket sofre exploração em massa dias após correção
- **CVE / Severidade:** CVE-2026-125812 (Crítica / CVSS 9.8)
- **Status:** Exploração ativa em massa / Patch disponível
- **Resumo:** Atacantes estão explorando em massa uma falha de *path traversal* e RCE sem autenticação no plugin de cache **WP Rocket** (versões anteriores à `3.24.2`). Quando os recursos *"LazyLoad for CSS background images"* ou *"Host Fonts Locally"* estão ativos, um endpoint AJAX público aceita URLs não validadas, permitindo baixar e gravar arquivos PHP arbitrários no servidor.
- **Afetados / Correção:** Atualizar imediatamente o **WP Rocket** para a versão **3.24.2** ou superior (ou desativar temporariamente os dois recursos citados) e auditar arquivos PHP recentes no servidor.
- **Fontes:** SecurityWeek (01/12/2026), The Hacker News, Patchstack

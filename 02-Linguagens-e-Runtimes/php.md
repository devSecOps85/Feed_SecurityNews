---
tecnologia: PHP
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-12-17
tags: [linguagens-runtimes, rce]
---

# PHP

## 2026-12-17 — PHP corrige 15 falhas, incluindo 5 críticas de RCE/SQLi em mod_php e locales legados
- **CVE / Severidade:** Críticas (CVSS 4.0): CVE-2026-151070 (9.3 — SQLi em `gb18030`), CVE-2026-150630 (9.2 — UAF `mod_php` desde 2003), CVE-2026-151113 (9.2 — UAF `mod_php` desde 2005), CVE-2026-150691 (9.2 — OPcache JIT) e CVE-2026-128988 (9.2 — injeção de comandos em `escapeshellcmd()`/`mail()` desde 2008); Altas: CVE-2024-8928 (8.7), CVE-2026-150185 (8.7) e CVE-2026-150739 (8.2)
- **Status:** Patch disponível (sem exploração ativa relatada)
- **Resumo:** O projeto PHP corrigiu **15 vulnerabilidades** em todas as versões suportadas (3 altas de DoS e 7 médias de XSS/vazamento de memória/caminho), incluindo **5 críticas** (que exigem configurações não padrão ou cenários incomuns). Duas falhas de *use-after-free* / estado inválido no módulo **`mod_php`** (`apache2handler` SAPI: `CVE-2026-150630` via `virtual()`/SSI e `CVE-2026-151113` via sub-requisição de erro em upload) datavam de 2003 e 2005 e permitem derrubar workers ou executar código; `CVE-2026-128988` e `CVE-2026-151070` (`mysqlnd`) exploram *charsets* multibyte legados (`GBK`, `Big5`, `Shift_JIS`, `gb18030`) para burlar funções de escape de shell/SQL (PHP-FPM e `utf8mb4` com *prepared statements* do servidor não são afetados).
- **Afetados / Correção:** Atualizar imediatamente para **PHP `8.2.37`, `8.3.38`, `8.4.29`, `8.5.14` ou `8.6.1`** (nota: o ramo **PHP 8.2** atinge fim de suporte de segurança em **31/12/2026**, devendo migrar para ramo mais recente). Atualizar também a biblioteca externa do cliente MySQL se usada com `PDO_MySQL` e a cópia estática `status.html` do PHP-FPM se exposta.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/php-patches-four-potential-rce-flaws.html) (17/12/2026 e [aviso prévio](https://thehackernews.com/2026/12/to-me-my-php-admins-get-ready-for.html)), [SecurityWeek](https://www.securityweek.com/php-security-updates-resolve-critical-code-execution-vulnerabilities/) (17/12/2026), PHP Foundation

## 2026-11-20 — phpAfterShell: falha crítica em sessões em arquivo do PHP permite RCE
- **CVE / Severidade:** CVE-2026-126714 (Crítica / CVSS 4.0: 9.2)
- **Status:** Patch disponível (detalhes técnicos públicos)
- **Resumo:** Descoberta pela Depthfirst, a falha **phpAfterShell** afeta o manipulador padrão de sessões em arquivo (`session.save_handler = files`). Escritas não atômicas interrompidas no meio (provocadas via *session upload progress*) deixam arquivos de sessão corrompidos que, ao serem lidos por `session_start()`, forçam desserialização arbitrária de objetos e permitem RCE caso exista uma *gadget chain* na aplicação. Aplicações usando Redis, Memcached ou banco de dados para sessões não são afetadas.
- **Afetados / Correção:** Atualizar para **PHP 8.2.36+, 8.3.37+, 8.4.28+ ou 8.5.13+** (os patches anteriores do PHP2Shell de outubro não corrigem esta falha). Mitigação temporária: migrar sessões para Redis/BD ou desativar *session upload progress*.
- **Fontes:** The Hacker News (20/11/2026), Depthfirst, SecurityWeek (23/11/2026)

## 2026-11-19 — PHP corrige 7 vulnerabilidades críticas de RCE em todas as versões suportadas
- **CVE / Severidade:** Inclui CVE-2026-115560 e CVE-2026-129289 (Críticas / Altas)
- **Status:** Patch disponível
- **Resumo:** O projeto PHP lançou atualizações de segurança corrigindo sete falhas críticas de RCE que afetam principalmente **PHP-FPM** (vetores de *request-smuggling* e escalação de privilégios) e **gerenciamento de sessões** (incompatibilidades de serialização, *use-after-free* e correções incompletas relacionadas às falhas anteriores do "PHP2Shell"). A equipe do PHP observou que a exploração exige configurações não padrão ou caminhos de execução incomuns.
- **Afetados / Correção:** Atualizar imediatamente para **PHP 8.5.13, 8.4.28, 8.3.37 ou 8.2.36**.
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (19/11/2026)
- **Relacionado:** [Firewalls (PHP2Shell)](./../01-Redes-e-Infraestrutura/firewalls.md)

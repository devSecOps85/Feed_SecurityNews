---
tecnologia: PHP
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-20
tags: [linguagens-runtimes, rce]
---

# PHP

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

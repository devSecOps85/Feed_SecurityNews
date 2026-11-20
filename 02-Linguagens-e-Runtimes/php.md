---
tecnologia: PHP
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-19
---

# PHP

## 2026-11-19 — PHP corrige 7 vulnerabilidades críticas de RCE em todas as versões suportadas
- **CVE / Severidade:** Inclui CVE-2026-115560 e CVE-2026-129289 (Críticas / Altas)
- **Status:** Patch disponível
- **Resumo:** O projeto PHP lançou atualizações de segurança corrigindo sete falhas críticas de RCE que afetam principalmente **PHP-FPM** (vetores de *request-smuggling* e escalação de privilégios) e **gerenciamento de sessões** (incompatibilidades de serialização, *use-after-free* e correções incompletas relacionadas às falhas anteriores do "PHP2Shell"). A equipe do PHP observou que a exploração exige configurações não padrão ou caminhos de execução incomuns.
- **Afetados / Correção:** Atualizar imediatamente para **PHP 8.5.13, 8.4.28, 8.3.37 ou 8.2.36**.
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (19/11/2026)
- **Relacionado:** [Firewalls (PHP2Shell)](./../01-Redes-e-Infraestrutura/firewalls.md)

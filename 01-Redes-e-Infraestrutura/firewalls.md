---
tecnologia: Firewalls
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-11-19
---

# Firewalls

## 2026-11-19 — Firewalls Palo Alto Networks alvo de exploração do PHP2Shell
- **CVE / Severidade:** CVE-2026-109618 (Crítica / CVSS 9.2) e CVE-2026-109619
- **Status:** Exploração ativa confirmada
- **Resumo:** A Palo Alto Networks confirmou que atacantes exploraram as falhas críticas do PHP conhecidas como **PHP2Shell** diretamente contra painéis administrativos web de firewalls expostos na internet. O bug decorre de tratamento incorreto de falta de memória (`longjmp()`), permitindo execução remota de código (RCE) sem autenticação no nível do sistema do appliance.
- **Afetados / Correção:** Aplicar os hotfixes do fabricante (PAN-OS) e atualizações do runtime PHP. **Boa prática crítica:** Nunca expor interfaces web de gerenciamento de firewalls diretamente à internet pública; restringir via VPN, ZTNA ou IPs internos autorizados.
- **Fontes:** The Hacker News (19/11/2026)
- **Relacionado:** [PHP](./../02-Linguagens-e-Runtimes/php.md)

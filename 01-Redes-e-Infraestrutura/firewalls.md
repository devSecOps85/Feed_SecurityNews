---
tecnologia: Firewalls
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-11-24
---

# Firewalls

## 2026-11-24 — Servidores Check Point Security Management são comprometidos em campanha assistida por IA (GT13)
- **Tipo:** Campanha Ativa / Ameaças com IA (GreyNoise Threat 13)
- **Resumo:** A **GreyNoise** revelou uma campanha ativa (rastreada como **GT13**) entre outubro e início de novembro de 2026 que comprometeu servidores **Check Point Security Management** em 22 a 24 organizações globais (energia, finanças, governo, manufatura e transporte nos EUA, Reino Unido, Austrália, Europa e Ásia). Combinando frameworks agênticos de IA para descoberta/exploração rápida com operadores humanos, os atacantes forjaram cookies administrativos, obtiveram acesso SSH e exfiltraram dados por meio de ~99 IPs (VPNs comerciais e dispositivos comprometidos).
- **Fontes:** SecurityWeek (24/11/2026), GreyNoise

## 2026-11-20 — SonicWall alerta que firewalls Gen 6 não receberão mais patches nem para falhas críticas
- **Tipo:** Aviso de Fim de Suporte (EOS) / Risco Crítico
- **Resumo:** A **SonicWall** emitiu alerta urgente recomendando que clientes aposentem imediatamente firewalls **Generation 6 (Gen 6 e Gen 6.5 / SonicOS 6.x)** e os removam da borda da internet. Por estarem em *End-of-Support*, esses equipamentos (como séries TZ350/500/600, NSa, SuperMassive, SOHO e NSv) não receberão correções nem para zero-days críticos, diante do aumento de ataques automatizados por IA que fazem engenharia reversa de patches de gerações mais novas.
- **Afetados / Correção:** Remover dispositivos SonicWall Gen 6/6.5 expostos à internet e migrar para gerações suportadas (ex.: **Gen 8 / SonicOS 8**).
- **Fontes:** The Hacker News (20/11/2026), SonicWall

## 2026-11-19 — Firewalls Palo Alto Networks alvo de exploração do PHP2Shell
- **CVE / Severidade:** CVE-2026-109618 (Crítica / CVSS 9.2) e CVE-2026-109619
- **Status:** Exploração ativa confirmada
- **Resumo:** A Palo Alto Networks confirmou que atacantes exploraram as falhas críticas do PHP conhecidas como **PHP2Shell** diretamente contra painéis administrativos web de firewalls expostos na internet. O bug decorre de tratamento incorreto de falta de memória (`longjmp()`), permitindo execução remota de código (RCE) sem autenticação no nível do sistema do appliance.
- **Afetados / Correção:** Aplicar os hotfixes do fabricante (PAN-OS) e atualizações do runtime PHP. **Boa prática crítica:** Nunca expor interfaces web de gerenciamento de firewalls diretamente à internet pública; restringir via VPN, ZTNA ou IPs internos autorizados.
- **Fontes:** The Hacker News (19/11/2026)
- **Relacionado:** [PHP](./../02-Linguagens-e-Runtimes/php.md)

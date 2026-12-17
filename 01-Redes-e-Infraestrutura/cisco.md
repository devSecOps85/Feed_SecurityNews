---
tecnologia: Cisco
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-17
tags: [redes-infra, cisa-kev, exploracao-ativa, rce]
---

# Cisco

## 2026-12-17 — Cisco alerta para RCE CVSS 10.0 em firewalls ASA e FTD sob exploração ativa (CVE-2026-131524)
- **CVE / Severidade:** CVE-2026-131524 (Crítica / CVSS 10.0), além de CVE-2026-131525 (7.4), CVE-2026-131527 (6.8), CVE-2026-131526 (5.3) e CVE-2026-131529 (5.3)
- **Status:** Exploração ativa (`CVE-2026-131524`) / CISA KEV (BOD 26-04 — prazo 19/12/2026) / Patch disponível (sem workaround)
- **Resumo:** A **Cisco** revelou em 16/12/2026 que a falha crítica `CVE-2026-131524` (tratamento inadequado de buffer interno no servidor web VPN de firewalls **Secure Firewall ASA** e **FTD** com SSL VPN ou IKEv2 remote-access VPN habilitados) está sob **exploração ativa** desde novembro/2026, permitindo DoS ou **RCE como `root` sem autenticação** via requisições HTTP manipuladas (o `Secure FMC` não é afetado). A falha já havia sido corrigida silenciosamente nos pacotes de *hardening* de setembro/2026, mas ganhou CVE própria e entrou no **CISA KEV**. Em aviso paralelo, a Cisco corrigiu outras quatro falhas no SSL VPN com autenticação interativa (descobertas por Armadin e watchTowr, sem exploração conhecida) que permitem bypass de login (`CVE-2026-131525`) e sequestro de sessões pendentes.
- **Afetados / Correção:** Não há *workaround*. Para cobrir todas as cinco falhas, atualizar para **ASA `9.20.4.54`, `9.22.3.50`, `9.24.10.3`** (ou migrar de `9.18`/anteriores e `9.23`) e aplicar os hotfixes **FTD `7.4.12-HZ-3`, `7.6.10-ES-1`, `10.1.1-F-2` / `10.1.1-E-1`** (ou migrar de `7.2`/anteriores, `7.7` e `10.0`). Appliances já expostos antes de set/2026 devem passar por triagem forense.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html) (16/12/2026), [SecurityWeek](https://www.securityweek.com/code-execution-flaw-in-cisco-firewalls-exploited-in-attacks/) (17/12/2026), Cisco, CISA KEV

## 2026-12-10 — Atacantes exploram falha crítica no Cisco Secure Email Gateway com acesso root (CVE-2026-131530)
- **CVE / Severidade:** CVE-2026-131530 (Crítica SIR / CVSS 6.5)
- **Status:** Exploração ativa / Patch disponível (sem workaround)
- **Resumo:** A Cisco alertou para exploração ativa de uma falha de injeção de código/comando no motor Anti-Spam do **Cisco AsyncOS** no **Cisco Secure Email Gateway** (appliances físicos e virtuais; *Cloud Gateway* não é afetado). Um e-mail com cabeçalhos SMTP manipulados permite execução arbitrária de comandos como **`root`** sem autenticação.
- **Afetados / Correção:** Atualizar imediatamente o motor Anti-Spam para a versão **3.13.3-118** ou superior (não há *workaround*) e auditar logs de perímetro para detectar adulteração ou roubo de chaves SSH.
- **Fontes:** Cisco (09/12/2026), The Hacker News (10/12/2026)

## 2026-11-19 — Falha crítica no Cisco Expressway explorada logo após PoC pública
- **CVE / Severidade:** CVE-2026-76466 (Crítica / CVSS 9.8)
- **Status:** Exploração ativa / CISA KEV (BOD 26-04 — prazo 23/11/2026) / PoC no GitHub
- **Resumo:** A vulnerabilidade reside no serviço de banco de dados de clusters do Cisco Expressway Core (Expressway-C) e Edge (Expressway-E), decorrente de cookies persistentes e validação insuficiente de certificado de cliente. Atacantes remotos não autenticados podem invocar comandos RPC e executar código arbitrário como `root`, permitindo movimentação lateral e roubo de credenciais — já tendo comprometido **quatro dispositivos** de uma organização russa para alcançar a rede interna. Incluída no catálogo **CISA KEV** em 20/11/2026.
- **Afetados / Correção:** Atualizar para o **Expressway X15.5.20** (não há workaround de software para versões antigas como X14). Como mitigação temporária de rede, bloquear as portas TCP 4371 e 4372 de origens não confiáveis no firewall.
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (20 e 21/11/2026), CISA KEV

---
tecnologia: Cisco
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-10
tags: [redes-infra, cisa-kev, exploracao-ativa, rce]
---

# Cisco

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

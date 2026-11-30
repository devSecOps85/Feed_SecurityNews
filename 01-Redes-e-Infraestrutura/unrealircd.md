---
tecnologia: UnrealIRCd
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-11-16
tags: [redes-infra, cisa-kev, exploracao-ativa]
---

# UnrealIRCd

## 2026-11-16 — Falha de injeção de comandos no UnrealIRCd sofre exploração ativa e entra no CISA KEV
- **CVE / Severidade:** CVE-2026-114713 (Alta)
- **Status:** Exploração ativa / CISA KEV / Patch disponível
- **Resumo:** A CISA incluiu no catálogo KEV uma falha de injeção de comandos no módulo `labeled-response` do **UnrealIRCd**, causada por sanitização inadequada de tags de mensagem IRCv3. Em redes com ao menos dois servidores interligados, usuários sem privilégios podem injetar quebras de linha e comandos na comunicação servidor-a-servidor, obtendo execução com autoridade de servidor.
- **Afetados / Correção:** Afeta versões do UnrealIRCd `6.0.0` até anteriores à `6.2.7.1`. Atualizar para a versão **6.2.7.1** ou superior.
- **Fontes:** The Hacker News (16/11/2026), SecurityAffairs, CISA KEV, SecurityWeek (19/11/2026)

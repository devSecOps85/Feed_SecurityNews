---
tecnologia: Ping Identity (PingAM / PingIDM)
categoria: Plataformas e Cloud
ultima_atualizacao: 2026-12-18
tags: [plataformas-cloud, exploracao-ativa, cisa-kev]
---

# Ping Identity (PingAM / PingIDM)

## 2026-12-18 — CISA inclui falha crítica do PingAM no KEV (CVE-2026-133146) e remove CVEs anteriores do PingIDM
- **CVE / Severidade:** CVE-2026-133146 (Crítica / CVSS 9.5)
- **Status:** Exploração ativa / CISA KEV (BOD 26-04 — prazo 20/12/2026) / Patch disponível
- **Resumo:** A **CISA** adicionou ao catálogo **KEV** a vulnerabilidade `CVE-2026-133146` no **Ping Identity PingAM** (lista incompleta de entradas bloqueadas), que permite a um atacante registrar um nome de usuário correspondente a uma identidade reservada e obter acesso temporário com privilégios elevados não intencionais. O problema afeta implantações *self-hosted* padrão (sem *hardening*) quando o auto-registro (*self-service registration*) está exposto no *realm* de nível superior, inclusive em certas arquiteturas com PingIDM ou ForgeOps. Na mesma atualização, a CISA **removeu** `CVE-2026-80325` e `CVE-2026-80326` (PingIDM) do KEV por insuficiência de evidências.
- **Afetados / Correção:** Afeta versões `7.0.0–7.0.2`, `7.1.0–7.1.4`, `7.2.0–7.2.2`, `7.3.0–7.3.3`, `7.4.0–7.4.2`, `7.5.0–7.5.3`, `8.0.0–8.0.2` e `8.1.0–8.1.1` (boletim completo e patches via portal de suporte da Ping Identity). Aplicar as correções até 20/12/2026 (agências federais), desabilitar ou endurecer o auto-registro exposto no *top-level realm* e auditar contas criadas com nomes reservados.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/cisa-flags-21-flaws-under-active-attack.html) (18/12/2026), [SecurityWeek](https://www.securityweek.com/critical-ping-identity-vulnerability-exploited-in-attacks/) (18/12/2026), CISA KEV

## 2026-12-07 — Vulnerabilidades críticas no PingIDM (CVE-2026-80325 e CVE-2026-80326) sob exploração ativa e no CISA KEV
- **CVE / Severidade:** CVE-2026-80325 e CVE-2026-80326 (Críticas / CVSS 9.3)
- **Status:** Removidas do CISA KEV em 17/12/2026 (por evidência insuficiente) / Patch disponível
- **Resumo:** A CISA adicionou ao catálogo KEV duas falhas críticas no **Ping Identity PingIDM** (antigo ForgeRock Identity Management) sob exploração ativa: `CVE-2026-80325` (atribuição incorreta de permissões permitindo execução de scripts arbitrários no servidor) e `CVE-2026-80326` (preservação inadequada de permissões permitindo escalonamento de privilégios via cópia de objetos gerenciados).
- **Afetados / Correção:** Afeta versões `7.3.x` a `8.1.x` (`80325`) e todas desde `7.0.0` (`80326`). Atualizar para versões corrigidas (`8.1.2`, `8.0.3`, `7.5.4+`), aplicar as **atualizações de configuração obrigatórias** (apenas atualizar binários não protege ambientes existentes) e auditar logs por indicadores de comprometimento.
- **Fontes:** CISA (07/12/2026), SecurityWeek (07/12/2026)

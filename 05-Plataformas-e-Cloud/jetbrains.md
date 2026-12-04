---
tecnologia: JetBrains TeamCity
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-04
tags: [plataformas-cloud, supply-chain, exploracao-ativa]
---

# JetBrains TeamCity

## 2026-12-03 — Falha crítica no TeamCity On-Premises permite sequestrar agentes de build sem autenticação
- **CVE / Severidade:** CVE-2026-136858 (Crítica / CVSS 9.1)
- **Status:** Exploração ativa (iniciada 1 dia após divulgação) / Patch disponível
- **Resumo:** A JetBrains corrigiu um bypass de autenticação no protocolo de *agent polling* do **TeamCity On-Premises**. Um atacante remoto sem autenticação pode personificar um agente de build autorizado, interceptar tarefas, roubar segredos/tokens de deploy e injetar código malicioso em artefatos da cadeia de suprimentos (TeamCity Cloud não é afetado).
- **Afetados / Correção:** Atualizar imediatamente para **TeamCity 2026.1.7, 2026.2.3 ou 2026.3+** (ou aplicar o plugin de patch de segurança). Auditar `teamcity-server.log` buscando incompatibilidades de token de autorização em agentes existentes.
- **Fontes:** The Hacker News (03/12/2026), SecurityWeek (04/12/2026), JetBrains

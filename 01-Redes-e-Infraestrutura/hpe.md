---
tecnologia: HPE Networking Central On-Premises
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-03
tags: [redes-infra, rce]
---

# HPE Networking Central On-Premises

## 2026-12-03 — HPE corrige 21 falhas no Central On-Premises, incluindo duas CVSS 10.0
- **CVE / Severidade:** CVE-2026-137285 e CVE-2026-137286 (Críticas / CVSS 10.0 — credenciais *hardcoded*), CVE-2026-137287 e CVE-2026-137288 (CVSS 9.9), CVE-2026-137289 (CVSS 9.8), CVE-2026-137290 (CVSS 9.6) — boletim `HPESBNW05189`
- **Status:** Patch disponível (sem indícios de exploração ativa)
- **Resumo:** A HPE corrigiu 21 vulnerabilidades (12 críticas) no **HPE Networking Central On-Premises (COP)**. As duas falhas máximas (`CVSS 10.0`) decorrem de credenciais *hardcoded* que permitem login SSH sem autenticação e controle administrativo total do appliance; outras permitem escalação de privilégios, injeção de comandos, desserialização e SSRF na API.
- **Afetados / Correção:** Afeta COP `2.5.8.12` e anteriores. Atualizar imediatamente para **COP 2.5.8.13** ou superior (trocar senhas de admin não mitiga credenciais *hardcoded*).
- **Fontes:** SecurityWeek (03/12/2026), HPE

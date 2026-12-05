---
tecnologia: OpenEMR
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-05
tags: [plataformas-cloud, exploracao-ativa, rce]
---

# OpenEMR

## 2026-12-05 — Falhas críticas no OpenEMR sofrem exploração ativa para roubo de credenciais e implantação de backdoors
- **CVE / Severidade:** CVE-2026-24849 (CVSS 9.9 — leitura arbitrária de arquivos), CVE-2026-124469 e CVE-2026-124490 (CVSS 9.4 — SQLi), CVE-2026-124450 (CVSS 9.3 — leitura/escrita arbitrária) e CVE-2026-32238 (CVSS 9.1 — injeção de comandos)
- **Status:** Exploração ativa / Patch disponível
- **Resumo:** Pesquisadores da VulnCheck registraram milhares de ataques automatizados contra o sistema de prontuário eletrônico **OpenEMR** iniciados em menos de 24 horas após a divulgação em novembro de 2026, visando roubar credenciais de banco de dados, implantar *web shells* e instalar backdoors SSH persistentes.
- **Afetados / Correção:** Atualizar imediatamente todas as instâncias do OpenEMR para a versão **8.5.0** ou superior.
- **Fontes:** The Hacker News (05/12/2026), VulnCheck

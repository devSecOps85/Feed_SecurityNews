---
tecnologia: Acronis e Veeam (Backup)
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-04
tags: [plataformas-cloud, exploracao-ativa, cisa-kev, zero-day, rce]
---

# Acronis e Veeam (Backup)

## 2026-12-04 — Outro zero-day no plugin Acronis Backup entra no catálogo CISA KEV sob exploração ativa
- **CVE / Severidade:** CVE-2026-87887 (Alta / Crítica)
- **Status:** Exploração ativa / CISA KEV / Patch disponível
- **Resumo:** A CISA adicionou ao catálogo KEV uma falha de autorização inadequada no plugin **Acronis Backup** para **cPanel & WHM** e **Plesk** (Linux), explorada como zero-day em ataques reais após a `CVE-2026-87886` (setembro).
- **Afetados / Correção:** Atualizar o plugin para **cPanel/WHM** (`>= 1.9.3.1031`, evitando `1.9.4`) e a extensão **Plesk** (`>= 1.8.12.659`).
- **Fontes:** SecurityWeek (04/12/2026), CISA KEV

## 2026-12-04 — Falhas críticas no Veeam Service Provider Console sofrem exploração ativa
- **CVE / Severidade:** CVE-2026-58072 (escrita arbitrária de arquivos / RCE) e CVE-2026-58073 (bypass de autenticação)
- **Status:** Exploração ativa / Patch disponível (agosto/2026)
- **Resumo:** Agências de cibersegurança (como o Centro Canadense de Cibersegurança) alertaram que atacantes estão encadeando `CVE-2026-58073` e `CVE-2026-58072` no **Veeam Service Provider Console (VSPC)** para personificar agentes gerenciados, roubar credenciais e obter RCE em consoles centrais de backup.
- **Afetados / Correção:** Garantir que todas as instâncias do VSPC estejam atualizadas além dos patches de agosto de 2026.
- **Fontes:** SecurityWeek (04/12/2026), BleepingComputer

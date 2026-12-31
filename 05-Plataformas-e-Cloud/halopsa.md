---
tecnologia: HaloPSA
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-31
tags: [plataformas-cloud, rce, ia, exploracao-ativa]
---

# HaloPSA

## 2026-12-30 — Halo2Shell (CVE-2026-160777): ataque assistido por IA (Numa) abusou da API do HaloPSA semanas antes da divulgação
- **CVE / Severidade:** `CVE-2026-160777` / **Halo2Shell** (Crítica / CVSS 9.3–9.8 — RCE e bypass pré-autenticação)
- **Status:** Exploração / Sondagem pré-divulgação observada (`Numa`) / Patch disponível (`2.250.115+`)
- **Resumo:** Em 27/12, veio a público a cadeia crítica pré-autenticação **Halo2Shell** (`CVE-2026-160777`) no endpoint `/api/Tickets` do **HaloPSA / HaloITSM** (abusando parâmetros de importação do Slack `_isimport` / `_importtype` para alcançar execução com privilégios `SYSTEM` em servidores *self-hosted*, expondo credenciais RMM e Microsoft 365 de MSPs). Telemetria divulgada em 30/12 revelou que uma operação assistida por IA usando o agente **Numa** (atribuído a operador de língua russa) já abusava o envio anônimo `POST /api/Tickets` em **03/12/2026** (18:59–19:31 UTC), **24 dias antes** da divulgação pública.
- **Afetados / Correção:** Instâncias em nuvem foram corrigidas pela Halo Service Solutions; instalações *self-hosted* devem atualizar imediatamente para a compilação estável **`2.250.115+`** (ou beta **`2.264.9+`**), restringir criação anônima de tickets via API e auditar logs desde o início de dezembro/2026.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/ai-assisted-hackers-abused-halopsa.html) (30/12/2026), Huntress

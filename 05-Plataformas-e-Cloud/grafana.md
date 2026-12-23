---
tecnologia: Grafana
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-23
tags: [plataformas-cloud, rce, ia]
---

# Grafana

## 2026-12-23 — Grafana corrige falha crítica em SQL Expressions que permite RCE por usuários Viewer (CVE-2026-142621)
- **CVE / Severidade:** CVE-2026-142621 (Crítica / CVSS 9.2), além de `CVE-2026-130389` (XSS, CVSS 7.6) e `CVE-2026-130388` (escalonamento Editor -> Admin, CVSS 7.1)
- **Status:** Patch disponível (reportada pela OpenAI; sem exploração ativa registrada)
- **Resumo:** A **Grafana Labs** corrigiu uma condição de corrida crítica no recurso **SQL Expressions** (`CVE-2026-142621`, ativo por padrão no **Grafana `13.1.0`** e opcional via flag em versões anteriores) descoberta pela **OpenAI**. Uma expressão com CTE recursiva (*common table expression*) dentro de consulta agrupada executada no servidor Grafana permite a qualquer usuário com papel **Viewer** (ou visitantes anônimos em instâncias com acesso anônimo habilitado como Viewer) corromper memória, derrubar o servidor ou potencialmente executar código arbitrário no processo Grafana. A atualização corrige ao todo nove CVEs (oito divulgadas agora e `CVE-2026-111006` de 08/12).
- **Afetados / Correção:** Afeta Grafana OSS e Enterprise em múltiplas linhas (incluindo `12.4.2`, `13.0.0` e `13.1.0`); aplicar as compilações corrigidas nas seis linhas suportadas (ramos `12.1`, `12.2` e `12.3` não recebem mais updates — atualizar de versão; linha `13.0` atinge EOL em 09/01/2027). Workaround temporário: desabilitar `[feature_toggles] sqlExpressions = false` após checar impacto em alertas/painéis.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/grafana-patches-critical-sql.html) (23/12/2026), Grafana Labs, CISA

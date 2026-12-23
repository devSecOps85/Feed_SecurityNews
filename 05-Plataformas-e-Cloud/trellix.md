---
tecnologia: Trellix (HX / Appliances)
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-23
tags: [plataformas-cloud, zero-day, exploracao-ativa, rce]
---

# Trellix (HX / Appliances)

## 2026-12-23 — Autoridades do Canadá, Holanda e ENISA alertam para exploração zero-day em appliances Trellix HX
- **CVE / Severidade:** CVE-2026-13403 (Crítica — SSRF com RCE sem login), CVE-2026-107105 (Crítica — bypass de autenticação e upload arbitrário) e CVE-2026-107101 (Crítica — bypass de autenticação e vazamento de informações)
- **Status:** Exploração ativa confirmada (zero-day pré-patch) / ENISA KEV / Patch disponível
- **Resumo:** Em 22/12, o Centro Canadense de Cibersegurança emitiu alerta para exploração em campo envolvendo três falhas críticas nos appliances **Trellix HX** (monitoramento de endpoints e resposta a incidentes), após a **ENISA** incluir todas as três CVEs em seu catálogo **KEV** europeu e o NCSC da Holanda apontar exploração múltipla. A **Trellix** confirmou ataques zero-day em 05/12 visando appliances HX expostos à internet (possibilitando tomada completa sem autenticação). Separadamente, a empresa corrigiu duas falhas sem detalhes públicos nos appliances NX, EX, FX, AX, VX e CMS.
- **Afetados / Correção:** A Trellix publicou correção inicial em **07/12** e iniciou distribuição automática aos appliances em **12/12**, além de patches adicionais para detectar e remover código malicioso (IoCs sob demanda). Garantir aplicação integral dos updates, restringir interfaces de gerência da internet e buscar sinais de comprometimento.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/critical-trellix-vulnerabilities-linked-to-zero-day-attacks/) (23/12/2026), Trellix, Canadian Centre for Cyber Security, ENISA KEV, NCSC-NL

---
tecnologia: SAP NetWeaver
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-08
tags: [plataformas-cloud, cisa-kev, exploracao-ativa, rce]
---

# SAP NetWeaver

## 2026-12-08 — SAP Patch Day de dezembro/2026 corrige duas falhas CVSS 10.0 e 38 notas de segurança
- **CVE / Severidade:** CVE-2026-120171 (CVSS 10.0 — Commerce Cloud yForms), CVE-2026-120164 (CVSS 10.0 — BTP Kyma API Gateway), CVE-2026-109795 (CVSS 9.9 — S4CRM), CVE-2026-40477 (CVSS 9.8 — SEEBURGER/GTS), CVE-2026-120166 (CVSS 9.6 — Cloud SDK JS) e CVE-2026-120172 (CVSS 9.1 — HANA)
- **Status:** Patch disponível
- **Resumo:** O pacote de dezembro da SAP trouxe 38 notas de segurança, com destaque para duas falhas de severidade máxima (`CVSS 10.0`): ausência de verificação de autorização no `yForms` do **SAP Commerce Cloud** (Nota `3847861`) e bypass de autorização no **API Gateway do BTP Kyma** (Nota `3850693` / `GHSA-5gqh-vj87-4rjh`).
- **Afetados / Correção:** Aplicar imediatamente as Notas de Segurança de dezembro/2026 via SAP Support Portal, priorizando sistemas expostos à internet.
- **Fontes:** SAP (08/12/2026), SecurityWeek (08/12/2026)

## 2026-11-28 — SAP confirma incidente em ambiente GitHub ("Project Granite") com acesso a código-fonte
- **Tipo:** Incidente de Segurança / Infraestrutura de Desenvolvimento
- **Resumo:** A **SAP** confirmou estar investigando um incidente cibernético em seu ambiente **GitHub** (operação interna *Project Granite*), após invasores roubarem tokens de funcionários e acessarem repositórios com capacidade de copiar e alterar código-fonte. A empresa restringiu o GitHub, pausou pipelines CI/CD, rotacionou chaves de assinatura de código e afirmou não haver indícios de acesso a dados de clientes ou código adulterado em builds oficiais.
- **Fontes:** SecurityWeek (28/11/2026), Der Spiegel, The Record

## 2026-11-21 — CISA inclui falha do SAP NetWeaver no catálogo KEV sob exploração ativa
- **CVE / Severidade:** CVE-2025-42884 (Média / CVSS 6.5)
- **Status:** Exploração ativa / CISA KEV (BOD 26-04 — prazo 23/11/2026)
- **Resumo:** Em 20/11/2026, a CISA adicionou ao catálogo KEV uma falha no **SAP NetWeaver Enterprise Portal** envolvendo neutralização inadequada de elementos especiais em lógica de consulta de dados. Atacantes podem injetar propriedades de ambiente ou URLs JNDI durante consultas (*lookups*) para acessar informações do servidor sem autenticação.
- **Afetados / Correção:** Aplicar imediatamente os patches oficiais da SAP conforme diretriz CISA BOD 26-04.
- **Fontes:** The Hacker News (21/11/2026), SecurityWeek (23/11/2026), CISA KEV

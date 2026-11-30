---
tecnologia: SAP NetWeaver
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-28
tags: [plataformas-cloud, cisa-kev, exploracao-ativa]
---

# SAP NetWeaver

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

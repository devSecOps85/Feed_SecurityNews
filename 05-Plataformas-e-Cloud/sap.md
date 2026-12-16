---
tecnologia: SAP NetWeaver
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-16
tags: [plataformas-cloud, cisa-kev, exploracao-ativa, rce]
---

# SAP NetWeaver

## 2026-12-16 — Falha de severidade máxima no SAP NetWeaver AS ABAP (CVE-2026-120017) sofre exploração ativa
- **CVE / Severidade:** CVE-2026-120017 (Crítica / CVSS 10.0)
- **Status:** Exploração ativa / Patch disponível (novembro/2026)
- **Resumo:** A **Onapsis** detectou na segunda semana de dezembro exploração ativa contra a falha crítica `CVE-2026-120017` no **SAP NetWeaver AS ABAP e ABAP Platform** (corrigida em novembro/2026). Por ausência de verificação de assinatura nas asserções SAML recebidas pelo *Service Provider* **SAML 2.0**, um atacante sem autenticação com acesso ao *Assertion Consumer Service* (`POST /sap/saml2/sp/acs/<client>`) ou a um serviço ICF com SAML 2.0 habilitado consegue forjar respostas não assinadas e personificar qualquer usuário ABAP, incluindo contas privilegiadas como `DDIC` e `SAP*`. Os ataques utilizam ferramentas automatizadas próprias para baixar metadados (`/sap/saml2/sp/metadata`), acessar o Fiori (`/sap/bc/ui2/flp`) e disparar rajadas de login SAML forjados, mesmo sem PoC pública conhecida.
- **Afetados / Correção:** Aplicar imediatamente os patches de novembro/2026 do SAP NetWeaver. Caso SAML 2.0 SSO não seja utilizado, garantir que endpoints SAML não estejam expostos à internet e revisar logs em busca de downloads de metadados seguidos por rajadas de `POST` ao ACS sem ida prévia ao IdP, além de logons anômalos de `DDIC`/`SAP*`.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hackers-exploit-cvss-100-sap-netweaver.html) (16/12/2026), [SecurityWeek](https://www.securityweek.com/max-severity-sap-netweaver-vulnerability-exploited-in-attacks/) (16/12/2026), Onapsis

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

---
tecnologia: VMware vCenter
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-16
tags: [plataformas-cloud, cisa-kev, zero-day, exploracao-ativa, rce, virtualizacao, apt]
---

# VMware vCenter

## 2026-11-24 — Broadcom lança VMSA-2026-0011 corrigindo 23 falhas críticas no VMware ESX e vCenter (CVE-2026-123903 no CISA KEV)
- **CVE / Severidade:** CVE-2026-123903 (CVSS 9.8 — bypass de autenticação no vCenter `vmdir`), CVE-2026-123910 e CVE-2026-123911 (CVSS 9.8 — RCE no serviço de filtro de I/O do ESX), CVE-2026-123912 (CVSS 9.3 — XHCI USB no ESX)
- **Status:** Exploração ativa (`CVE-2026-123903`) / CISA KEV (BOD 26-04 — prazo 18/12/2026) / PoC pública / Patch disponível
- **Resumo:** A Broadcom publicou o boletim **VMSA-2026-0011** corrigindo 23 vulnerabilidades em VMware ESX, vCenter, Workstation, Fusion, Tools e Avi Load Balancer, incluindo um bypass crítico de autenticação no `vmdir` do vCenter (`CVE-2026-123903`) via LDAP SASL bind falho que mantém a identidade administrativa na sessão. Em **15/12/2026**, a **CISA** incluiu a `CVE-2026-123903` no catálogo **KEV** após a **Hive Pro** revelar que um ator **assistido por IA** clonou a PoC pública em 29/11/2026 (cinco dias após o patch) e invadiu um vCenter 8.0.0 exposto no Japão: em 69 segundos, o invasor criou o administrador persistente `svcmon` (*Service Monitor*), extraiu mais de 1.500 entradas do diretório SSO e roubou a chave mestra Kerberos e a chave privada de assinatura SAML do STS (permitindo forjar *Golden SAML* mesmo após aplicação do patch).
- **Afetados / Correção:** Aplicar imediatamente as atualizações do boletim **VMSA-2026-0011** (para vCenter: **`9.1.2`**, **`9.0.2.0300`** e **`8.0 U3m`**). Em caso de exposição prévia, auditar contas administradoras anômalas (como `svcmon`), redefinir credenciais/segredos e rotacionar os certificados de assinatura SAML/STS.
- **Fontes:** SecurityWeek (24/11/2026 e [16/12/2026](https://www.securityweek.com/critical-vmware-vcenter-flaw-exploited-in-ai-assisted-attack/)), The Hacker News (25/11/2026 e [16/12/2026](https://thehackernews.com/2026/12/cisa-flags-critical-vmware-vcenter-and.html)), Broadcom, Hive Pro, CISA KEV

## 2026-11-20 — Grupo chinês Armory Castle explora zero-day crítico no VMware vCenter (BONESAW)
- **CVE / Severidade:** CVE-2026-123890 (Crítica / CVSS 9.8 — VMSA-2026-0009)
- **Status:** Exploração ativa (zero-day desde set/2026) / CISA KEV (BOD 26-04 — prazo 23/11/2026) / Patch disponível
- **Resumo:** O grupo de espionagem ligado à China **Armory Castle** (ex-UNC5221) explorou como zero-day, desde o início de setembro de 2026, uma falha de divulgação de chave de sessão SRP-6a via DCE/RPC no serviço `vmdird` do **VMware vCenter Server**. Usando a ferramenta em Go **BONESAW**, os invasores obtiveram sessões de `administrator@vsphere.local`, executaram comandos e exfiltraram bancos `data.mdb`. Incluída no catálogo **CISA KEV** em 20/11/2026.
- **Afetados / Correção:** Atualizar imediatamente para o **VMware vCenter 8.0 U3m** (ou versões corrigidas do Cloud Foundation / vSphere Foundation listadas no VMSA-2026-0009). Não há *workaround*; recomenda-se auditar contas SSO e logs de exportação.
- **Fontes:** The Hacker News (20 e 21/11/2026), SecurityWeek (20/11/2026), Broadcom, Mandiant / GTIG, CISA KEV

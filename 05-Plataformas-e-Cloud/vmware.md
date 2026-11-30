---
tecnologia: VMware vCenter
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-24
tags: [plataformas-cloud, cisa-kev, zero-day, exploracao-ativa, rce, virtualizacao, apt]
---

# VMware vCenter

## 2026-11-24 — Broadcom lança VMSA-2026-0011 corrigindo 23 falhas críticas no VMware ESX e vCenter
- **CVE / Severidade:** CVE-2026-123903 (CVSS 9.8 — bypass de autenticação no vCenter `vmdir`), CVE-2026-123910 e CVE-2026-123911 (CVSS 9.8 — RCE no serviço de filtro de I/O do ESX), CVE-2026-123912 (CVSS 9.3 — XHCI USB no ESX)
- **Status:** Patch disponível
- **Resumo:** A Broadcom publicou o boletim **VMSA-2026-0011** corrigindo 23 vulnerabilidades em VMware ESX, vCenter, Workstation, Fusion, Tools e Avi Load Balancer. Os destaques incluem um novo bypass crítico de autenticação no `vmdir` do vCenter (`CVE-2026-123903`) e falhas de corrupção de memória/RCE no ESX (`CVE-2026-123910`, `CVE-2026-123911` e escape de VM via XHCI USB `CVE-2026-123912`).
- **Afetados / Correção:** Aplicar imediatamente as atualizações listadas no boletim oficial **VMSA-2026-0011** da Broadcom.
- **Fontes:** SecurityWeek (24/11/2026), The Hacker News (25/11/2026), Broadcom

## 2026-11-20 — Grupo chinês Armory Castle explora zero-day crítico no VMware vCenter (BONESAW)
- **CVE / Severidade:** CVE-2026-123890 (Crítica / CVSS 9.8 — VMSA-2026-0009)
- **Status:** Exploração ativa (zero-day desde set/2026) / CISA KEV (BOD 26-04 — prazo 23/11/2026) / Patch disponível
- **Resumo:** O grupo de espionagem ligado à China **Armory Castle** (ex-UNC5221) explorou como zero-day, desde o início de setembro de 2026, uma falha de divulgação de chave de sessão SRP-6a via DCE/RPC no serviço `vmdird` do **VMware vCenter Server**. Usando a ferramenta em Go **BONESAW**, os invasores obtiveram sessões de `administrator@vsphere.local`, executaram comandos e exfiltraram bancos `data.mdb`. Incluída no catálogo **CISA KEV** em 20/11/2026.
- **Afetados / Correção:** Atualizar imediatamente para o **VMware vCenter 8.0 U3m** (ou versões corrigidas do Cloud Foundation / vSphere Foundation listadas no VMSA-2026-0009). Não há *workaround*; recomenda-se auditar contas SSO e logs de exportação.
- **Fontes:** The Hacker News (20 e 21/11/2026), SecurityWeek (20/11/2026), Broadcom, Mandiant / GTIG, CISA KEV

---
tecnologia: VMware vCenter
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-21
---

# VMware vCenter

## 2026-11-20 — Grupo chinês Armory Castle explora zero-day crítico no VMware vCenter (BONESAW)
- **CVE / Severidade:** CVE-2026-123890 (Crítica / CVSS 9.8 — VMSA-2026-0009)
- **Status:** Exploração ativa (zero-day desde set/2026) / CISA KEV (BOD 26-04 — prazo 23/11/2026) / Patch disponível
- **Resumo:** O grupo de espionagem ligado à China **Armory Castle** (ex-UNC5221) explorou como zero-day, desde o início de setembro de 2026, uma falha de divulgação de chave de sessão SRP-6a via DCE/RPC no serviço `vmdird` do **VMware vCenter Server**. Usando a ferramenta em Go **BONESAW**, os invasores obtiveram sessões de `administrator@vsphere.local`, executaram comandos e exfiltraram bancos `data.mdb`. Incluída no catálogo **CISA KEV** em 20/11/2026.
- **Afetados / Correção:** Atualizar imediatamente para o **VMware vCenter 8.0 U3m** (ou versões corrigidas do Cloud Foundation / vSphere Foundation listadas no VMSA-2026-0009). Não há *workaround*; recomenda-se auditar contas SSO e logs de exportação.
- **Fontes:** The Hacker News (20 e 21/11/2026), SecurityWeek (20/11/2026), Broadcom, Mandiant / GTIG, CISA KEV

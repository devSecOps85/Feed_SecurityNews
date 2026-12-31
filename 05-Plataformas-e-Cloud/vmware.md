---
tecnologia: VMware vCenter
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-31
tags: [plataformas-cloud, cisa-kev, zero-day, exploracao-ativa, rce, virtualizacao, apt]
---

# VMware vCenter

## 2026-12-31 — Terceira falha do VMware vCenter em dois meses (CVE-2026-149566) entra no CISA KEV sob exploração ativa
- **CVE / Severidade:** `CVE-2026-149566` (Alta / CVSS 7.2 — injeção de comandos OS no workflow `sendmail`)
- **Status:** Exploração ativa / **CISA KEV** (30/12/2026) / Patch disponível (`VMSA-2026-0012` em 17/12/2026)
- **Resumo:** Em **30/12/2026**, a **CISA** adicionou a `CVE-2026-149566` ao catálogo **KEV** após confirmar exploração ativa — marcando a terceira vulnerabilidade do **VMware vCenter** explorada em campo nos últimos dois meses (após `CVE-2026-123890` e `CVE-2026-123903`). A falha permite a um atacante autenticado com privilégios administrativos e acesso de rede executar comandos arbitrários no sistema operacional subjacente via workflow `sendmail`.
- **Afetados / Correção:** Aplicar imediatamente as correções do boletim **`VMSA-2026-0012`** (publicadas pela Broadcom em 17/12/2026, junto ao pacote de `9.1.2.0100` / `8.0 U3n`), restringir acesso administrativo à interface de rede de gerência do vCenter e auditar contas/execuções anômalas.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/third-vmware-vcenter-flaw-flagged-as-exploited-in-two-months/) (31/12/2026), [The Hacker News](https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html) (31/12/2026), Broadcom (`VMSA-2026-0012`), CISA KEV

## 2026-12-18 — Broadcom alerta para falha no Kubernetes em produtos VMware (CVE-2026-126533)
- **CVE / Severidade:** CVE-2026-126533 (Alta / CVSS 8.8 — Kubernetes)
- **Status:** Patch upstream disponível (Kubernetes `v1.37.4` / `v1.36.8` / `v1.35.12`) / Verificar rollout VMware Broadcom
- **Resumo:** A **Broadcom** alertou que uma vulnerabilidade no **Kubernetes** (`CVE-2026-126533`) afeta **VMware vSphere Supervisor**, **Data Services Manager**, **Telco Cloud Platform** e releases **vSphere Kubernetes**. Um atacante com permissão para criar ou modificar objetos em um cluster afetado pode explorar um SSRF no garbage collector do `kube-controller-manager` para expor o token de alta permissão da service account via subrecursos `proxy`.
- **Afetados / Correção:** O projeto **Kubernetes upstream** já lançou correção em **`v1.37.4`**, **`v1.36.8`** e **`v1.35.12`** (e `k8s.io/client-go` `v0.37.4`/`v0.36.8`/`v0.35.12`). Para produtos **VMware/Broadcom**, acompanhar a liberação dos pacotes atualizados do fornecedor; enquanto pendente, aplicar a `ValidatingAdmissionPolicy` oficial bloqueando `CONNECT` em `pods/proxy`, `services/proxy` e `nodes/proxy` para o garbage collector.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/in-other-news-deloitte-breach-affects-390k-googles-gemini-titanium-record-crypto-theft/) (18/12/2026), Broadcom, Kubernetes Security Advisory (verificado em 25/12/2026)

## 2026-12-18 — Broadcom corrige 13 falhas no VMware ESX, vCenter, Workstation e Fusion, incluindo VM escape crítico
- **CVE / Severidade:** CVE-2026-149556 (CVSS 9.3 — *VM escape* no SVGA 3D em ESX/Workstation/Fusion), CVE-2026-149557 (CVSS 9.3 — 9PFS em Workstation/Fusion), CVE-2026-149558 (CVSS 9.3 — VMXNET3 em Workstation/Fusion), CVE-2026-149568 (CVSS 8.8 — link malicioso), CVE-2026-149565 (CVSS 8.8 — injeção de comandos SMB no backup do vCenter) e CVE-2026-149559 (CVSS 8.1 — HGFS no Workstation Windows)
- **Status:** Patch disponível (sem exploração ativa relatada)
- **Resumo:** A **Broadcom** publicou atualizações corrigindo **13 vulnerabilidades** em VMware ESX, vCenter, Workstation, Fusion e Remote Console. O destaque para ambientes de servidor é a `CVE-2026-149556`, um acesso de memória fora dos limites no adaptador gráfico virtual **SVGA** que permite a um administrador local de uma VM com **aceleração gráfica 3D** habilitada escapar da VM e executar código no host (`ESX` / `Workstation` / `Fusion`), além da `CVE-2026-149565` no workflow SMB de backup baseado em arquivos do **vCenter**.
- **Afetados / Correção:** Atualizar imediatamente para **ESX `9.1.2.0-25946735`**, **`9.0.2.0200-25953133`**, **`5.2.5`** (VCF 5.x) ou **`ESXi80U3m-25926933`**; **vCenter `9.1.2.0100`** ou **`8.0 U3n`** (VCF 9.0.x com patch pendente); e **Workstation / Fusion `26H2`** e **Remote Console `13.1.2`**. Desativar recursos 3D não essenciais nas VMs e restringir escrita ao repositório de backup do vCenter.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/four-critical-vmware-flaws-could-enable.html) (18/12/2026), Broadcom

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

---
tecnologia: Registro Histórico de CVEs
categoria: Base de Conhecimento
ultima_atualizacao: 2027-01-02
tags: [cves, historico, referencia]
---

# Registro Histórico de CVEs

Índice cronológico consolidado de todas as CVEs registradas neste repositório.

| Data | CVE(s) | Tecnologia | Status | Nota |
| :--- | :--- | :--- | :--- | :--- |
| 2027-01-02 | `CVE-2026-132519, CVE-2026-113897` | Apple (iOS / iPadOS 27 — kit `d0wnp0ur`) | Exploração ativa (*drive-by* Safari) / Patch disponível (`27.3+` / `26.7.4`) | [apple-ios-macos.md](./04-Endpoints-Browsers-e-Mobile/apple-ios-macos.md) |
| 2027-01-01 | `CVE-2026-149298` | Foxit Admin Console | Exploração ativa (segredos Entra ID) / Hotfix aplicado (revogar segredos manualmente) | [foxit.md](./05-Plataformas-e-Cloud/foxit.md) |
| 2026-12-31 | `CVE-2026-149566` | VMware (vCenter Server — `sendmail`) | Exploração ativa / **CISA KEV** (30/12/2026) / Patch (`VMSA-2026-0012`) | [vmware.md](./05-Plataformas-e-Cloud/vmware.md) |
| 2026-12-31 | `CVE-2026-94182, CVE-2026-160616, CVE-2026-160618, CVE-2026-160619` | PaperCut NG / MF | Exploração ativa em cadeia / **CISA KEV** (30/12, prazo **02/01/2027**) / **Patch (`26.0.8` / `25.0.15`)** | [papercut.md](./05-Plataformas-e-Cloud/papercut.md) |
| 2026-12-30 | `CVE-2026-19490` | Citrix NetScaler (ADC / Gateway SAML) | Exploração ativa em massa (9.337 alvos varridos) / Patch (`14.1-73.32+` / `13.1-63.21+`) | [citrix.md](./01-Redes-e-Infraestrutura/citrix.md) |
| 2026-12-30 | `CVE-2026-162355` (+9 falhas) | Ubiquiti UniFi OS | Patch disponível (`6.1.13+` / `5.2.18+` / `4.0.38+` / `6.0.27+`) | [ubiquiti-unifi.md](./01-Redes-e-Infraestrutura/ubiquiti-unifi.md) |
| 2026-12-30 | `CVE-2026-160777` | HaloPSA / HaloITSM (`Halo2Shell`) | Exploração ativa / **CISA KEV** (31/12, prazo **03/01/2027**) / Patch (`2.250.115+`) | [halopsa.md](./05-Plataformas-e-Cloud/halopsa.md) |
| 2026-12-30 | `CVE-2026-81735` | Governança e Riscos de IA (ByteDance `UI-TARS` MCP) | Exploração ativa / Corrigida no código, **sem pacote corrigido no npm** | [governanca-e-riscos-ia.md](./06-IA-e-Seguranca/governanca-e-riscos-ia.md) |
| 2026-12-30 | `CVE-2026-161211` (`GHSA-h42g-x9f9-rgvr`) | Nu.Validator / Nu HTML Checker (W3C) | Exploração ativa (W3C) / **CISA KEV** (29/12, prazo **19/01/2027**) / Patch (`26.12.22`) | [violacoes-e-incidentes.md](./07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md) |
| 2026-12-30 | `CVE-2020-15175, CVE-2026-52728` | GLPI (Teclib / `pluginsGLPI` GenericObject) | Exploração ativa / **CISA KEV** (29/12, prazo **19/01/2027**) / Patch (`2.14.15+`) | [glpi.md](./05-Plataformas-e-Cloud/glpi.md) |
| 2026-12-30 | `CVE-2026-149358` | ICS e OT (CAREL boss Supervisors) | Exploração ativa / **CISA KEV** (29/12, prazo **01/01/2027**) / Patch (SP `1.15.0`) | [ics-ot.md](./01-Redes-e-Infraestrutura/ics-ot.md) |
| 2026-12-30 | `CVE-2026-155261` | Rocket Terminal Emulator (Web Edition) | Exploração ativa / **CISA KEV** (28/12, prazo **31/12/2026**) / Patch (`10.3.1.5`) | [rocket-te.md](./05-Plataformas-e-Cloud/rocket-te.md) |
| 2026-12-29 | `CVE-2026-149407` | Violações e Incidentes (Apache / Syncope) | Explorada em incidente (demo pública ASF) / Patch e remoção de conectores | [violacoes-e-incidentes.md](./07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md) |
| 2026-12-29 | `CVE-2026-137688` | Linux KVM (QEMU `vhost-net`) | Patch downstream disponível (`pve-qemu-kvm 11.1.3-7+`; exige *power cycle* da VM) | [linux-kvm.md](./05-Plataformas-e-Cloud/linux-kvm.md) |
| 2026-12-25 | `CVE-2026-159651` | Debian / Ubuntu (`anacron` `2.3-46` a `2.3-53`) | Backdoor divulgado (`oss-security`) / Patch disponível (`2.3-53.1`; Debian 13 estável não afetado) | [debian-ubuntu.md](./01-Redes-e-Infraestrutura/debian-ubuntu.md) |
| 2026-12-24 | `CVE-2026-126983` | Windows (11 `23H2`–`26H2` / Server `2022`/`2025` — SMB AES-GMAC) | Divulgada / PoC discutida / **Sem patch da Microsoft** (Samba corrigido em dez/2026) | [windows.md](./04-Endpoints-Browsers-e-Mobile/windows.md) |
| 2026-12-24 | `CVE-2026-125615, CVE-2026-144980, CVE-2026-139968, CVE-2026-154040, CVE-2026-150519` | Movable Type (Six Apart) | Exploração ativa (3 CVEs) / **CISA KEV** (`CVE-2026-125615`/`144980` prazo 26/12; `CVE-2026-139968` em **28/12**) / Patch (`9.3.3` / `9.0.13` / `8.8.9`) | [movable-type.md](./05-Plataformas-e-Cloud/movable-type.md) |
| 2026-12-24 | `CVE-2026-156441, CVE-2026-156442` | Violações e Incidentes (Quantum CatDV Server) | Exploração zero-day / **CISA KEV** (BOD 26-04 — prazo **26/12**) / Patch (`10.8.1`) | [violacoes-e-incidentes.md](./07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md) |
| 2026-12-23 | `CVE-2026-155101` | MongoDB Ops Manager | **Patch disponível (`8.0.29` / `9.0.3`)** | [mongodb.md](./03-Bancos-de-Dados/mongodb.md) |
| 2026-12-23 | `CVE-2026-142621, CVE-2026-130389, CVE-2026-130388, CVE-2026-111006, CVE-2026-107509` | Grafana (SQL Expressions / Core) | Patch disponível (sem exploração conhecida; workaround `sqlExpressions = false`) | [grafana.md](./05-Plataformas-e-Cloud/grafana.md) |
| 2026-12-23 | `CVE-2026-11721, CVE-2026-44690, CVE-2026-52688` | Resolvedores DNS (BIND 9 / Unbound / PowerDNS) | Patch disponível (jul/2026; sem exploração conhecida) | [dns-resolvers.md](./01-Redes-e-Infraestrutura/dns-resolvers.md) |
| 2026-12-23 | `CVE-2026-146388, CVE-2026-146391, CVE-2026-157425, CVE-2026-157519` (+544 CVEs Linux) | Linux Kernel (TUN / TAP / iSCSI / perf) | Patch upstream disponível (`6.1.196`–`7.4`; Debian 12/13 pendentes em TUN/iSCSI) | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-23 | `CVE-2026-13403, CVE-2026-107105, CVE-2026-107101` | Trellix HX (Appliances) | Exploração zero-day / **CISA KEV** (30/12) & **ENISA KEV** / Patch disponível (`HX-DMZ HF1`) | [trellix.md](./05-Plataformas-e-Cloud/trellix.md) |
| 2026-12-23 | `CVE-2022-0434` (+ `CVE-2026-125812` WP Rocket) | Malware e Botnets (MemuPlay / PentestCode) | Explorada por agente PentestCode (patch disponível) | [malware-e-botnets.md](./07-Ameacas-APTs-e-Incidentes/malware-e-botnets.md) |
| 2026-12-22 | `CVE-2026-145459, CVE-2026-114015, CVE-2026-145443` | Apple (iOS / iPadOS / macOS `27.3.1` / BoringSSL) | Exploração zero-day suspeita (`CVE-2026-145459`) + PoC **zero-click AirDrop** (`CVE-2026-114015`, 25/12) / **CISA KEV** (prazo 25/12) / Patch disponível | [apple-ios-macos.md](./04-Endpoints-Browsers-e-Mobile/apple-ios-macos.md) |
| 2026-12-21 | `CVE-2026-43499, CVE-2026-43284, CVE-2025-43520` | Malware e Botnets (GhostBroker / DarkSwordBroker — Android e iOS) | Exploração ativa em malware e exploit kits móveis | [malware-e-botnets.md](./07-Ameacas-APTs-e-Incidentes/malware-e-botnets.md) |
| 2026-12-21 | `CVE-2017-10271, CVE-2020-2555` | Violações e Incidentes (HMRC / Oracle WebLogic e Coherence) | Explorada em incidente de 2023 (patch disponível desde 2017 / 2020) | [violacoes-e-incidentes.md](./07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md) |
| 2026-12-19 | `CVE-2026-98432` | Linux Kernel (IPv4 TCP options) | Teste em laboratório (sem MPTCP) / Patch disponível (out/2026) | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-19 | `CVE-2026-155513, CVE-2026-152080, CVE-2026-155514` | Acronis e Veeam (Acronis Backup cPanel & WHM HF6) | Patch disponível (`1.9.3.1040 HF6`) | [acronis-veeam.md](./05-Plataformas-e-Cloud/acronis-veeam.md) |
| 2026-12-18 | `CVE-2026-146868, CVE-2026-146888, CVE-2026-155112, CVE-2026-155111, CVE-2026-155117, CVE-2026-146859, CVE-2026-146857, CVE-2026-146879` (+7 CVEs até 10.0) | Mitel MiCollab / MiVB SVI | Exploração ativa (8 CVEs) / CISA KEV (BOD 26-04 — prazo 21/12) / Patch disponível (`10.3.0.105+` / `R2.1.0.9-6+`) | [mitel.md](./05-Plataformas-e-Cloud/mitel.md) |
| 2026-12-18 | `CVE-2026-126533` | VMware (vSphere Supervisor / Kubernetes) | **Patch upstream disponível (`v1.37.4`/`v1.36.8`/`v1.35.12`)** / Verificar VMware | [vmware.md](./05-Plataformas-e-Cloud/vmware.md) |
| 2026-12-18 | `CVE-2026-152654` | Firewalls (SonicWall SMA 1000) | Exploração ativa / **CISA KEV** (28/12, triagem forense) / Patch emergencial (`12.4.3-04052+`) | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-12-18 | `CVE-2026-138442, CVE-2026-129922, CVE-2026-133518` | ServiceNow AI Platform | Exploração limitada pré-patch / **CISA KEV** (`CVE-2026-138442`, BOD 26-04 — prazo 25/12) / Patch disponível | [servicenow.md](./05-Plataformas-e-Cloud/servicenow.md) |
| 2026-12-18 | `CVE-2026-133146` | Ping Identity (PingAM) | Exploração ativa / CISA KEV (BOD 26-04 — prazo 20/12) / Patch disponível | [ping-identity.md](./05-Plataformas-e-Cloud/ping-identity.md) |
| 2026-12-18 | `CVE-2026-152070, CVE-2026-152079` | Acronis e Veeam (Acronis Backup cPanel & WHM) | Exploração ativa limitada / CISA KEV (BOD 26-04 — prazo 01/01/2027) / Patch disponível (`1.9.3.1040 HF6`) | [acronis-veeam.md](./05-Plataformas-e-Cloud/acronis-veeam.md) |
| 2026-12-18 | `CVE-2026-149556, CVE-2026-149557, CVE-2026-149558, CVE-2026-149568, CVE-2026-149565, CVE-2026-149559` | VMware (ESX / vCenter / Workstation / Fusion) | Patch disponível (sem exploração ativa relatada) | [vmware.md](./05-Plataformas-e-Cloud/vmware.md) |
| 2026-12-18 | `CVE-2026-150577, CVE-2026-150543, CVE-2026-150536, CVE-2026-150582, CVE-2026-150534, CVE-2026-150542, CVE-2026-150548` | Apache e Atlassian (Traffic Server) | Patch disponível (`9.2.17` / `10.2.2`) | [apache-atlassian.md](./05-Plataformas-e-Cloud/apache-atlassian.md) |
| 2026-12-18 | `CVE-2022-32793, CVE-2022-26771, CVE-2024-3157, CVE-2024-4671, CVE-2024-5436` | APTs e Espionagem (Kryptos Logic / Intellexa / APT29) | Exploração ativa / CISA KEV (`CVE-2022-32793`, `CVE-2022-26771`, `CVE-2024-3157`) | [apts-espionagem.md](./07-Ameacas-APTs-e-Incidentes/apts-espionagem.md) |
| 2026-12-17 | `CVE-2026-143945` | JavaScript / Node.js (Node.js 26 `JSON.parse`) | Patch disponível (`26.15.1+`) / Exploit privado reproduzido | [javascript-nodejs.md](./02-Linguagens-e-Runtimes/javascript-nodejs.md) |
| 2026-12-17 | `CVE-2026-138268` | Plesk | Patch disponível (`18.0.83.1` / `18.0.82.7`) | [plesk.md](./05-Plataformas-e-Cloud/plesk.md) |
| 2026-12-17 | `CVE-2026-41940, CVE-2024-51567, CVE-2024-4577` | Cibercrime e Extorsão (`UAT-10147` — cPanel/CyberPanel/PHP-CGI) | Exploração / Varredura ativa | [cibercrime-e-extorsao.md](./07-Ameacas-APTs-e-Incidentes/cibercrime-e-extorsao.md) |
| 2026-12-17 | `CVE-2026-151070, CVE-2026-150630, CVE-2026-151113, CVE-2026-150691, CVE-2026-128988, CVE-2024-8928, CVE-2026-150185, CVE-2026-150739` | PHP | Patch disponível (sem exploração ativa relatada) | [php.md](./02-Linguagens-e-Runtimes/php.md) |
| 2026-12-17 | `CVE-2026-131524, CVE-2026-131525, CVE-2026-131527, CVE-2026-131526, CVE-2026-131529` | Cisco (Secure Firewall ASA / FTD) | Exploração ativa (`CVE-2026-131524`) / CISA KEV (BOD 26-04 — prazo 19/12) / Patch disponível | [cisco.md](./01-Redes-e-Infraestrutura/cisco.md) |
| 2026-12-17 | `CVE-2026-142383` | Firewalls (Fortinet FortiWeb) | Exploração ativa / CISA KEV (BOD 26-04 — prazo 19/12) / PoC pública / Patch disponível | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-12-17 | `CVE-2026-151754` | Barracuda Email Security Gateway | Exploração ativa (zero-day) / CISA KEV (BOD 26-04 — prazo 20/12) / Patch disponível (`BNSF-40690` / `9.4.0.033+`) | [barracuda.md](./01-Redes-e-Infraestrutura/barracuda.md) |
| 2026-12-17 | `CVE-2026-154269, CVE-2026-154272, CVE-2026-154271` | Drupal (JSON:API / GraphQL) | Exploração ativa (zero-day) / CISA KEV (BOD 26-04 — prazo 20/12) / Patch disponível | [drupal.md](./05-Plataformas-e-Cloud/drupal.md) |
| 2026-12-17 | `CVE-2026-51936` | Apps Android (WeChat / SQLCipher — Candiru) | Exploração ativa pré-patch / Patch disponível (`8.0.80+`) | [android-apps.md](./04-Endpoints-Browsers-e-Mobile/android-apps.md) |
| 2026-12-16 | `CVE-2026-145930` | Linux Kernel (Dirty Wrap / kTLS) | PoC pública / Patch disponível | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-16 | `CVE-2026-105133, CVE-2026-105134` | Malware e Botnets (Pendlock / AhsayCBS) | Exploração ativa suspeita / Patch disponível | [malware-e-botnets.md](./07-Ameacas-APTs-e-Incidentes/malware-e-botnets.md) |
| 2026-12-16 | `CVE-2026-127507, CVE-2026-127506, CVE-2026-98432` | Oracle (Database / CSPU dez/2026) | Demo pública (sem exploração ativa confirmada) / Patch disponível | [oracle.md](./03-Bancos-de-Dados/oracle.md) |
| 2026-12-16 | `CVE-2026-151084` | GitLab (Image::ExifTool) | Patch disponível | [gitlab.md](./05-Plataformas-e-Cloud/gitlab.md) |
| 2026-12-16 | `CVE-2026-120017` | SAP NetWeaver (AS ABAP) | Exploração ativa / Patch disponível (nov/2026) | [sap.md](./05-Plataformas-e-Cloud/sap.md) |
| 2026-12-16 | `CVE-2026-142119` | ONLYOFFICE Workspace | Exploração ativa (zero-day) / CISA KEV (BOD 26-04 — prazo 18/12) / Patch disponível | [onlyoffice.md](./05-Plataformas-e-Cloud/onlyoffice.md) |
| 2026-12-15 | `CVE-2026-65352` | Apple (iOS 27.3 / WebKit) | Regressão sem novo patch no iOS 27.3 / Mitigação (*Lockdown Mode*) | [apple-ios-macos.md](./04-Endpoints-Browsers-e-Mobile/apple-ios-macos.md) |
| 2026-12-14 | `CVE-2026-140097` | JavaScript / Node.js (Vite) | Exploração ativa / CISA KEV / Patch disponível | [javascript-nodejs.md](./02-Linguagens-e-Runtimes/javascript-nodejs.md) |
| 2026-12-12 | `CVE-2026-0342` | Firewalls (Palo Alto PAN-OS SAML) | Exploração ativa / Patch disponível | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-12-12 | `CVE-2026-35273` | Violações e Incidentes (FBIJobs.gov / Oracle PeopleSoft) | Explorada em incidente (patch disponível) | [violacoes-e-incidentes.md](./07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md) |
| 2026-12-11 | `CVE-2026-105519` | .NET / ASP.NET (Microsoft IIS) | Exploração ativa / Patch emergencial disponível | [dotnet-aspnet.md](./02-Linguagens-e-Runtimes/dotnet-aspnet.md) |
| 2026-12-11 | `CVE-2026-141110, CVE-2026-141122, CVE-2026-141123, CVE-2026-141111, CVE-2026-141112, CVE-2026-141113` | Citrix NetScaler | Exploração ativa (`CVE-2026-141110`) / PoC pública / Patch disponível | [citrix.md](./01-Redes-e-Infraestrutura/citrix.md) |
| 2026-12-11 | `CVE-2026-56164` | APTs e Espionagem (Plume Castle / SharePoint) | Zero-day explorado pré-patch (julho/2026) | [apts-espionagem.md](./07-Ameacas-APTs-e-Incidentes/apts-espionagem.md) |
| 2026-12-10 | `CVE-2026-147577` | Firewalls (FortiManager / FortiAnalyzer) | Exploração ativa / CISA KEV / Patch disponível | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-12-10 | `CVE-2026-52910` | Linux Kernel (BPF reuseport) | Exploração ativa / CISA KEV (BOD 26-04) / Patch disponível | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-10 | `CVE-2026-131530` | Cisco (Secure Email Gateway) | Exploração ativa / Patch disponível (sem workaround) | [cisco.md](./01-Redes-e-Infraestrutura/cisco.md) |
| 2026-12-10 | `CVE-2026-145717, CVE-2026-144435` | NGINX e F5 (BIG-IP APM / AI Guardrails) | Exploração ativa / CISA KEV / Patch disponível | [nginx-f5.md](./01-Redes-e-Infraestrutura/nginx-f5.md) |
| 2026-12-10 | `CVE-2026-137827` | Apache e Atlassian (HTTP Server 2.4.72) | Patch disponível | [apache-atlassian.md](./05-Plataformas-e-Cloud/apache-atlassian.md) |
| 2026-12-10 | `CVE-2026-136270` | Linux Kernel (glibc) | Patch disponível | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-09 | `CVE-2026-142748` | .NET / ASP.NET (NemesIIS) | Exploração ativa em massa (DOJ, worm Autohunt) / CISA KEV / PoC pública / Patch disponível | [dotnet-aspnet.md](./02-Linguagens-e-Runtimes/dotnet-aspnet.md) |
| 2026-12-09 | `CVE-2026-145705` | Windows (IIS2Bleed / HTTP.sys) | Exploração ativa / CISA KEV (BOD 26-04 — prazo 19/12) / PoC pública / Patch disponível | [windows.md](./04-Endpoints-Browsers-e-Mobile/windows.md) |
| 2026-12-09 | `CVE-2026-126124, CVE-2026-141275, CVE-2026-126125, CVE-2026-126126, CVE-2026-126127` | Ivanti (ITSM / vTM) | Exploração ativa / Patch disponível | [ivanti.md](./05-Plataformas-e-Cloud/ivanti.md) |
| 2026-12-09 | `CVE-2026-137823, CVE-2026-103632` | Firewalls (WatchGuard) | Patch disponível | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-12-08 | `CVE-2026-125690` | TeamViewer | Patch disponível (sem indícios de exploração ativa) | [teamviewer.md](./05-Plataformas-e-Cloud/teamviewer.md) |
| 2026-12-08 | `CVE-2026-143532` | Linux Kernel | Patch disponível | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-08 | `CVE-2026-135312, CVE-2026-20961` | Windows | Patch disponível (exceto Exchange `CVE-2026-145693`) | [windows.md](./04-Endpoints-Browsers-e-Mobile/windows.md) |
| 2026-12-08 | `CVE-2026-120171, CVE-2026-120164, CVE-2026-109795, CVE-2026-40477, CVE-2026-120166, CVE-2026-120172` | SAP NetWeaver | Patch disponível | [sap.md](./05-Plataformas-e-Cloud/sap.md) |
| 2026-12-07 | `CVE-2026-145693` | Microsoft Cloud e Exchange | Zero-day sem patch permanente / Exploração ativa | [microsoft-cloud.md](./05-Plataformas-e-Cloud/microsoft-cloud.md) |
| 2026-12-07 | `CVE-2026-139934` | Microsoft Cloud e Exchange | Exploração ativa / CISA KEV | [microsoft-cloud.md](./05-Plataformas-e-Cloud/microsoft-cloud.md) |
| 2026-12-07 | `CVE-2026-129817` | Apache e Atlassian | Sem patch planejado (projeto aposentado no Apache Attic) | [apache-atlassian.md](./05-Plataformas-e-Cloud/apache-atlassian.md) |
| 2026-12-07 | `CVE-2026-80325, CVE-2026-80326` | Ping Identity (PingIDM) | Removidas do CISA KEV em 17/12/2026 / Patch disponível | [ping-identity.md](./05-Plataformas-e-Cloud/ping-identity.md) |
| 2026-12-05 | `CVE-2026-24849, CVE-2026-124469, CVE-2026-124490, CVE-2026-124450, CVE-2026-32238` | OpenEMR | ** Exploração ativa / Patch disponível | [openemr.md](./05-Plataformas-e-Cloud/openemr.md) |
| 2026-12-04 | `CVE-2026-127148` | ICS e OT | ** Pesquisa pública (Limes Security) / Atualizações por fabricante | [ics-ot.md](./01-Redes-e-Infraestrutura/ics-ot.md) |
| 2026-12-04 | `CVE-2026-139281` | Linux Kernel | ** Patch disponível | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-04 | `CVE-2026-87887` | Acronis e Veeam (Backup) | ** Exploração ativa / CISA KEV / Patch disponível | [acronis-veeam.md](./05-Plataformas-e-Cloud/acronis-veeam.md) |
| 2026-12-04 | `CVE-2026-58072, CVE-2026-58073` | Acronis e Veeam (Backup) | ** Exploração ativa / CISA KEV (campanhas com IA) / Patch disponível (agosto/2026) | [acronis-veeam.md](./05-Plataformas-e-Cloud/acronis-veeam.md) |
| 2026-12-04 | `CVE-2026-137843` | Zimbra Collaboration Suite | ** Patch disponível (`ZCS 10.1.23`) | [zimbra.md](./05-Plataformas-e-Cloud/zimbra.md) |
| 2026-12-03 | `CVE-2026-137285, CVE-2026-137286, CVE-2026-137287, CVE-2026-137288, CVE-2026-137289, CVE-2026-137290` | HPE Networking Central On-Premises | ** Patch disponível (sem indícios de exploração ativa) | [hpe.md](./01-Redes-e-Infraestrutura/hpe.md) |
| 2026-12-03 | `CVE-2026-124827` | Python / Supply Chain (PyPI) | ** Patch disponível | [python-supply-chain.md](./02-Linguagens-e-Runtimes/python-supply-chain.md) |
| 2026-12-03 | `CVE-2026-59024, CVE-2026-59039, CVE-2026-49928, CVE-2026-45530` | Apps Android | ** Patch disponível (sem indícios de exploração ativa) | [android-apps.md](./04-Endpoints-Browsers-e-Mobile/android-apps.md) |
| 2026-12-03 | `CVE-2026-141751, CVE-2026-141729, CVE-2026-141857` | Google Chrome | ** Patch disponível (sem indícios de exploração ativa) | [chrome.md](./04-Endpoints-Browsers-e-Mobile/chrome.md) |
| 2026-12-03 | `CVE-2026-136858` | JetBrains TeamCity | ** Exploração ativa (iniciada 1 dia após divulgação) / Patch disponível | [jetbrains.md](./05-Plataformas-e-Cloud/jetbrains.md) |
| 2026-12-03 | `CVE-2026-137330` | vBulletin | ** PoC pública / Patch disponível | [vbulletin.md](./05-Plataformas-e-Cloud/vbulletin.md) |
| 2026-12-02 | `CVE-2026-97631` | Hardware e TPM | ** Patch no código-fonte TianoCore (aguardando distribuição pelos fabricantes) | [hardware-tpm.md](./01-Redes-e-Infraestrutura/hardware-tpm.md) |
| 2026-12-02 | `CVE-2026-136998` | Docker Sandboxes | ** Patch disponível | [docker.md](./05-Plataformas-e-Cloud/docker.md) |
| 2026-12-01 | `CVE-2026-98232` | Linux Kernel | ** PoC pública / Patch disponível | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-01 | `CVE-2026-125160` | TYPO3 CMS | ** Exploração ativa / CISA KEV / Patch disponível | [typo3.md](./05-Plataformas-e-Cloud/typo3.md) |
| 2026-12-01 | `CVE-2026-125812` | WordPress (WP Rocket) | ** Exploração ativa em massa / Patch disponível | [wordpress.md](./05-Plataformas-e-Cloud/wordpress.md) |
| 2026-12-01 | `CVE-2025-55182` | Cibercrime e Extorsão | - | [cibercrime-e-extorsao.md](./07-Ameacas-APTs-e-Incidentes/cibercrime-e-extorsao.md) |
| 2026-11-30 | `CVE-2026-124286` | Erlang / Elixir (BEAM e Hex.pm) | ** Patch disponível | [erlang-elixir.md](./02-Linguagens-e-Runtimes/erlang-elixir.md) |
| 2026-11-26 | `CVE-2023-25914, CVE-2023-25915, CVE-2025-41450` | ICS e OT | ** Exploração ativa / CISA KEV (BOD 26-04) | [ics-ot.md](./01-Redes-e-Infraestrutura/ics-ot.md) |
| 2026-11-26 | `CVE-2026-103406` | Juniper Networks | ** Exploração ativa / CISA KEV (BOD 26-04) / Patch disponível | [juniper.md](./01-Redes-e-Infraestrutura/juniper.md) |
| 2026-11-26 | `CVE-2026-136716` | Drupal | ** Exploração ativa / Patch disponível | [drupal.md](./05-Plataformas-e-Cloud/drupal.md) |
| 2026-11-26 | `CVE-2026-129243, CVE-2026-120705` | GeoServer | ** Exploração / Sondagem ativa / Patch disponível | [geoserver.md](./05-Plataformas-e-Cloud/geoserver.md) |
| 2026-11-26 | `CVE-2026-133323, CVE-2026-133303, CVE-2026-133311, CVE-2026-133275, CVE-2026-133324` | Mitel MiCollab | ** Exploração ativa (incluindo ransomware) / CISA KEV (BOD 26-04) / Patch disponível | [mitel.md](./05-Plataformas-e-Cloud/mitel.md) |
| 2026-11-26 | `CVE-2026-133469` | Vates Xen Orchestra | ** Exploração ativa / CISA KEV (BOD 26-04) / Patch disponível | [vates-xen-orchestra.md](./05-Plataformas-e-Cloud/vates-xen-orchestra.md) |
| 2026-11-25 | `CVE-2026-46300` | Firewalls | ** Exploração ativa / Patch disponível | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-11-25 | `CVE-2026-129514` | Erlang / Elixir (BEAM e Hex.pm) | ** Exploração ativa / Patch aplicado no serviço | [erlang-elixir.md](./02-Linguagens-e-Runtimes/erlang-elixir.md) |
| 2026-11-25 | `CVE-2026-132165` | Drupal | ** Exploração ativa / CISA KEV (prazo 27/11/2026) / Patch disponível | [drupal.md](./05-Plataformas-e-Cloud/drupal.md) |
| 2026-11-24 | `CVE-2026-134814` | JavaScript / Node.js | ** Patch disponível | [javascript-nodejs.md](./02-Linguagens-e-Runtimes/javascript-nodejs.md) |
| 2026-11-24 | `CVE-2026-108398, CVE-2026-87268` | Windows | ** Patch disponível (outubro e setembro de 2026) | [windows.md](./04-Endpoints-Browsers-e-Mobile/windows.md) |
| 2026-11-24 | `CVE-2026-123903, CVE-2026-123910, CVE-2026-123911, CVE-2026-123912` | VMware vCenter | ** Exploração ativa (`CVE-2026-123903`) / CISA KEV (BOD 26-04 — prazo 18/12) / PoC pública / Patch disponível | [vmware.md](./05-Plataformas-e-Cloud/vmware.md) |
| 2026-11-24 | `CVE-2026-82981, CVE-2026-82979, CVE-2026-93700` | WHMCS | ** Patch disponível | [whmcs.md](./05-Plataformas-e-Cloud/whmcs.md) |
| 2026-11-23 | `CVE-2026-131914` | .NET / ASP.NET | ** Exploração ativa / CISA KEV / Sem patch (biblioteca descontinuada) | [dotnet-aspnet.md](./02-Linguagens-e-Runtimes/dotnet-aspnet.md) |
| 2026-11-23 | `CVE-2026-125396` | Ghostscript | ** PoC pública / Patch disponível | [ghostscript.md](./02-Linguagens-e-Runtimes/ghostscript.md) |
| 2026-11-23 | `CVE-2026-134624` | N-able | ** Exploração ativa / CISA KEV / Patch disponível | [n-able.md](./05-Plataformas-e-Cloud/n-able.md) |
| 2026-11-21 | `CVE-2026-129975` | GnuPG / GPGME | ** Patch disponível (sem indícios de exploração ativa) | [gnupg-gpgme.md](./02-Linguagens-e-Runtimes/gnupg-gpgme.md) |
| 2026-11-21 | `CVE-2025-42884` | SAP NetWeaver | ** Exploração ativa / CISA KEV (BOD 26-04 — prazo 23/11/2026) | [sap.md](./05-Plataformas-e-Cloud/sap.md) |
| 2026-11-21 | `CVE-2026-133968` | APTs e Espionagem | ** Exploração ativa (zero-day) / Correção mesclada no repositório (sem pacote formal lançado) | [apts-espionagem.md](./07-Ameacas-APTs-e-Incidentes/apts-espionagem.md) |
| 2026-11-20 | `CVE-2026-126714` | PHP | ** Patch disponível (detalhes técnicos públicos) | [php.md](./02-Linguagens-e-Runtimes/php.md) |
| 2026-11-20 | `CVE-2026-23871` | Apps Android | ** Exploração em campanha de golpes / Patch disponível | [android-apps.md](./04-Endpoints-Browsers-e-Mobile/android-apps.md) |
| 2026-11-20 | `CVE-2026-99312` | Linux KVM | ** PoC / Demonstração pública / Patch disponível | [linux-kvm.md](./05-Plataformas-e-Cloud/linux-kvm.md) |
| 2026-11-20 | `CVE-2026-123890` | VMware vCenter | ** Exploração ativa (zero-day desde set/2026) / CISA KEV (BOD 26-04 — prazo 23/11/2026) / Patch disponível | [vmware.md](./05-Plataformas-e-Cloud/vmware.md) |
| 2026-11-19 | `CVE-2026-76466` | Cisco | ** Exploração ativa / CISA KEV (BOD 26-04 — prazo 23/11/2026) / PoC no GitHub | [cisco.md](./01-Redes-e-Infraestrutura/cisco.md) |
| 2026-11-19 | `CVE-2026-109618, CVE-2026-109619` | Firewalls | ** Exploração ativa confirmada | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-11-19 | `CVE-2026-124010, CVE-2026-124014` | ICS e OT | ** Sondagem/Exploração ativa / Sem patch (End-of-Support) | [ics-ot.md](./01-Redes-e-Infraestrutura/ics-ot.md) |
| 2026-11-19 | `CVE-2026-123007, CVE-2026-123633, CVE-2026-123634, CVE-2026-121810, CVE-2026-113425` | NGINX e F5 | ** Patch disponível / Provas de conceito (PoCs) públicas | [nginx-f5.md](./01-Redes-e-Infraestrutura/nginx-f5.md) |
| 2026-11-19 | `CVE-2026-115731, CVE-2026-115732` | Perforce Puppet | ** Exploração ativa / Adicionada ao catálogo KEV da CISA | [puppet.md](./01-Redes-e-Infraestrutura/puppet.md) |
| 2026-11-19 | `CVE-2026-114938` | Java / OpenJDK | ** Exploração ativa / Varreduras em andamento / Alerta de patch imediato da CISA | [java-openjdk.md](./02-Linguagens-e-Runtimes/java-openjdk.md) |
| 2026-11-19 | `CVE-2026-115560, CVE-2026-129289` | PHP | ** Patch disponível | [php.md](./02-Linguagens-e-Runtimes/php.md) |
| 2026-11-19 | `CVE-2026-132825` | Ruby | ** Patch disponível / 5 falhas com PoC de RCE | [ruby.md](./02-Linguagens-e-Runtimes/ruby.md) |
| 2026-11-19 | `CVE-2026-101786` | MySQL | ** Patch disponível / Sem exploração ativa conhecida | [mysql.md](./03-Bancos-de-Dados/mysql.md) |
| 2026-11-19 | `CVE-2026-114938` | Oracle | ** Patch disponível | [oracle.md](./03-Bancos-de-Dados/oracle.md) |
| 2026-11-19 | `CVE-2026-116331` | PostgreSQL | ** Patch disponível / Sem exploração ativa conhecida | [postgresql.md](./03-Bancos-de-Dados/postgresql.md) |
| 2026-11-19 | `CVE-2026-129448, CVE-2026-82384, CVE-2026-90436` | Apache e Atlassian | ** Exploração ativa confirmada / CISA KEV (`CVE-2026-129448`, BOD 26-04 — prazo 23/11/2026) | [apache-atlassian.md](./05-Plataformas-e-Cloud/apache-atlassian.md) |
| 2026-11-19 | `CVE-2026-84869, CVE-2026-127603` | ConnectWise ScreenConnect | ** Exploração ativa / Patch disponível | [screenconnect.md](./05-Plataformas-e-Cloud/screenconnect.md) |
| 2026-11-19 | `CVE-2026-76536, CVE-2026-76535, CVE-2026-131202, CVE-2026-131253, CVE-2026-131287` | Splunk | ** Patch disponível | [splunk.md](./05-Plataformas-e-Cloud/splunk.md) |
| 2026-11-17 | `CVE-2026-65339` | Apple (iOS / iPadOS / macOS) | ** Patch disponível (sem indícios de exploração ativa) | [apple-ios-macos.md](./04-Endpoints-Browsers-e-Mobile/apple-ios-macos.md) |
| 2026-11-16 | `CVE-2026-114713` | UnrealIRCd | ** Exploração ativa / CISA KEV / Patch disponível | [unrealircd.md](./01-Redes-e-Infraestrutura/unrealircd.md) |
| 2026-11-16 | `CVE-2021-44228` | APTs e Espionagem | - | [apts-espionagem.md](./07-Ameacas-APTs-e-Incidentes/apts-espionagem.md) |

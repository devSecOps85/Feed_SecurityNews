# Base de Conhecimento — Notícias de Cibersegurança

Repositório organizado por **tema e tecnologia**, com as notícias mais recentes sempre no topo de cada arquivo.

> **Última atualização:** 2027-01-02 16:05 | Consulte o [Glossário de Siglas e Termos Técnicos](./glossario.md) para definições rápidas e o [Registro Histórico de CVEs](./cves.md) para o índice cronológico consolidado de vulnerabilidades.

---

## Atenção Imediata

> Mantemos nesta seção apenas alertas **sem patch oficial** e **explorações ativas / CISA KEV dos últimos 7 dias**, ordenados do mais recente para o mais antigo. Alertas anteriores permanecem preservados nas notas individuais de cada tecnologia.

### Sem Patch / Zero-Day Ativo

| Data | Tecnologia / CVE | Resumo | Nota |
| :--- | :--- | :--- | :--- |
| 2027-01-02 | **MantisBT (`bugs.almalinux.org`)** (sem CVE) | Suspeita de zero-day explorado na invasão ao *bug tracker* do AlmaLinux, ainda sem CVE ou patch oficial publicado; restringir acesso e monitorar logs. | [violacoes-e-incidentes.md](./07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md) |
| 2026-12-30 | **ByteDance `UI-TARS` (MCP / npm)** (`CVE-2026-81735`, CVSS 10.0) | Ausência de autenticação em servidores MCP HTTP explorada em campo; patch no código (jul/2026) **nunca foi publicado no npm** — isolar bind de rede/descontinuar. | [governanca-e-riscos-ia.md](./06-IA-e-Seguranca/governanca-e-riscos-ia.md) |
| 2026-12-24 | **Windows 11 / Server (SMB AES-GMAC)** (`CVE-2026-126983`, CVSS 7.4/8.1) | Reuso de *nonce* com SMB Multichannel permite forjar tráfego SMB assinado sem conta e sem patch da Microsoft; exigir criptografia SMB. | [windows.md](./04-Endpoints-Browsers-e-Mobile/windows.md) |
| 2026-12-07 | **Microsoft Exchange Server** (`CVE-2026-145693`, CVSS 9.3) | Zero-day de XSS/spoofing no OWA sob ataque ativo sem patch permanente; aplicar mitigação EM/EOMT. | [microsoft-cloud.md](./05-Plataformas-e-Cloud/microsoft-cloud.md) |
| 2026-12-07 | **Apache Submarine** (`CVE-2026-129817`, CVSS 9.8) | Bypass de autenticação na API sem patch planejado (projeto aposentado); isolar rede e migrar. | [apache-atlassian.md](./05-Plataformas-e-Cloud/apache-atlassian.md) |
| 2026-11-23 | **ASP.NET `Idunno.AntiCsrf`** (`CVE-2026-131914`, CVSS 9.3) | RCE sem autenticação sob exploração ativa e no CISA KEV; biblioteca descontinuada — remover dependência. | [dotnet-aspnet.md](./02-Linguagens-e-Runtimes/dotnet-aspnet.md) |
| 2026-11-19 | **Copeland XWEB EVO** (`CVE-2026-124010` / `CVE-2026-124014`) | RCE crítica como `root` em controladores de refrigeração (*End-of-Support*, sem patch) com sondagens ativas. | [ics-ot.md](./01-Redes-e-Infraestrutura/ics-ot.md) |

### Exploração Ativa / CISA KEV (Últimos 7 dias)

| Data | Tecnologia / CVE | Resumo | Nota |
| :--- | :--- | :--- | :--- |
| 2027-01-02 | **Apple iOS / iPadOS (`d0wnp0ur`)** (`CVE-2026-132519`, `CVE-2026-113897`) | Exploit kit *drive-by* no Safari visando **iOS 27.0–27.2.1** rouba cookies e arquivos sem interação; atualizar **`27.3+` / `26.7.4`**. | [apple-ios-macos.md](./04-Endpoints-Browsers-e-Mobile/apple-ios-macos.md) |
| 2027-01-01 | **Foxit Admin Console** (`CVE-2026-149298`, CVSS 8.2) | Falha *cross-tenant* expôs configs de **11 mil** clientes e credenciais Entra/Google/Okta de **4.500–5.000 orgs** (+ **eSign/Account**); **revogar client secrets e trocar senhas**. | [foxit.md](./05-Plataformas-e-Cloud/foxit.md) |
| 2027-01-01 | **HaloPSA / HaloITSM (`Halo2Shell`)** (`CVE-2026-160777`, CVSS 9.3–9.8) | RCE pré-autenticação em `/api/Tickets` entra no **CISA KEV** em 31/12 (prazo **03/01/2027**); atualizar *self-hosted* (**`2.250.115+`**). | [halopsa.md](./05-Plataformas-e-Cloud/halopsa.md) |
| 2026-12-31 | **VMware vCenter Server** (`CVE-2026-149566`, CVSS 7.2) | Injeção de comandos OS no workflow `sendmail` entra no **CISA KEV** (30/12; 3ª falha explorada em 2 meses); aplicar **`VMSA-2026-0012`**. | [vmware.md](./05-Plataformas-e-Cloud/vmware.md) |
| 2026-12-31 | **PaperCut NG / MF** (`CVE-2026-94182`, `CVE-2026-160616`, `CVE-2026-160618`, `CVE-2026-160619`) | Quatro falhas encadeáveis até RCE (desserialização/XML-RPC) corrigidas em **`26.0.8`/`25.0.15`** (29/12) e incluídas no **CISA KEV** (prazo **02/01**). | [papercut.md](./05-Plataformas-e-Cloud/papercut.md) |
| 2026-12-31 | **Trellix HX Console** (`CVE-2026-13403` CVSS 10.0, `CVE-2026-107105`, `CVE-2026-107101`) | Três falhas críticas (SSRF RCE e bypass) entram também no **CISA KEV** em 30/12 após ENISA KEV; aplicar `HX-DMZ HF1` e limitar porta `3000`. | [trellix.md](./05-Plataformas-e-Cloud/trellix.md) |
| 2026-12-30 | **Citrix NetScaler ADC / Gateway** (`CVE-2026-19490`, CVSS 9.3) | Bypass SAML HTTP-Redirect varrido em **9.337 alvos** em 24/12 (94 sessões em 8s); atualizar **`14.1-73.32+` / `13.1-63.21+`**. | [citrix.md](./01-Redes-e-Infraestrutura/citrix.md) |
| 2026-12-30 | **SonicWall SMA 1000** (`CVE-2026-152654`, CVSS 9.8) | Bypass na REST API de gerência entra no **CISA KEV** em 28/12 (triagem forense obrigatória); atualizar **`12.4.3-04052+`**. | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-12-30 | **Six Apart Movable Type** (`CVE-2026-139968` + `125615` / `144980`) | Terceira CVE (`139968`, Perl RCE CVSS 9.3) entra no **CISA KEV** em 28/12; atualizar para `9.3.3` / `9.0.13` / `8.8.9`. | [movable-type.md](./05-Plataformas-e-Cloud/movable-type.md) |
| 2026-12-30 | **Nu.Validator / Nu HTML Checker** (`CVE-2026-161211`, CVSS 9.8) | RCE explorada na invasão ao **W3C** entra no **CISA KEV** em 29/12 (prazo **19/01/2027**); atualizar **`26.12.22`**. | [violacoes-e-incidentes.md](./07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md) |
| 2026-12-30 | **GLPI / CAREL boss / Rocket TE** (`CVE-2020-15175`, `CVE-2026-52728`, `CVE-2026-149358`, `CVE-2026-155261`) | Quatro falhas sob ataque ativo entram no **CISA KEV** (28–29/12; prazos **31/12**, **01/01** e **19/01**); aplicar patches GLPI, CAREL SP `1.15.0` e RTE `10.3.1.5`. | [glpi.md](./05-Plataformas-e-Cloud/glpi.md) |

---

## Índice por Categoria

### 01. Redes e Infraestrutura
- [Barracuda ESG (`barracuda.md`)](./01-Redes-e-Infraestrutura/barracuda.md)
- [Cisco (`cisco.md`)](./01-Redes-e-Infraestrutura/cisco.md)
- [Citrix NetScaler (`citrix.md`)](./01-Redes-e-Infraestrutura/citrix.md)
- [Debian / Ubuntu (`debian-ubuntu.md`)](./01-Redes-e-Infraestrutura/debian-ubuntu.md)
- [Firewalls (`firewalls.md`)](./01-Redes-e-Infraestrutura/firewalls.md)
- [GL.iNet (`gl-inet.md`)](./01-Redes-e-Infraestrutura/gl-inet.md)
- [Hardware e TPM (`hardware-tpm.md`)](./01-Redes-e-Infraestrutura/hardware-tpm.md)
- [HPE Networking Central (`hpe.md`)](./01-Redes-e-Infraestrutura/hpe.md)
- [ICS e OT (`ics-ot.md`)](./01-Redes-e-Infraestrutura/ics-ot.md)
- [Juniper Networks (`juniper.md`)](./01-Redes-e-Infraestrutura/juniper.md)
- [Linux Kernel (`linux-kernel.md`)](./01-Redes-e-Infraestrutura/linux-kernel.md)
- [NGINX e F5 (`nginx-f5.md`)](./01-Redes-e-Infraestrutura/nginx-f5.md)
- [OpenSSH (`openssh.md`)](./01-Redes-e-Infraestrutura/openssh.md)
- [OpenWrt (`openwrt.md`)](./01-Redes-e-Infraestrutura/openwrt.md)
- [Perforce Puppet (`puppet.md`)](./01-Redes-e-Infraestrutura/puppet.md)
- [Resolvedores DNS / DNSSEC (`dns-resolvers.md`)](./01-Redes-e-Infraestrutura/dns-resolvers.md)
- [Tor (`tor.md`)](./01-Redes-e-Infraestrutura/tor.md)
- [Ubiquiti UniFi OS (`ubiquiti-unifi.md`)](./01-Redes-e-Infraestrutura/ubiquiti-unifi.md)
- [UnrealIRCd (`unrealircd.md`)](./01-Redes-e-Infraestrutura/unrealircd.md)

### 02. Linguagens e Runtimes
- [.NET / ASP.NET (`dotnet-aspnet.md`)](./02-Linguagens-e-Runtimes/dotnet-aspnet.md)
- [Erlang / Elixir (`erlang-elixir.md`)](./02-Linguagens-e-Runtimes/erlang-elixir.md)
- [Ghostscript (`ghostscript.md`)](./02-Linguagens-e-Runtimes/ghostscript.md)
- [GnuPG / GPGME (`gnupg-gpgme.md`)](./02-Linguagens-e-Runtimes/gnupg-gpgme.md)
- [Java / OpenJDK (`java-openjdk.md`)](./02-Linguagens-e-Runtimes/java-openjdk.md)
- [JavaScript / Node.js (`javascript-nodejs.md`)](./02-Linguagens-e-Runtimes/javascript-nodejs.md)
- [Julia (`julia.md`)](./02-Linguagens-e-Runtimes/julia.md)
- [PHP (`php.md`)](./02-Linguagens-e-Runtimes/php.md)
- [Python / Supply Chain (`python-supply-chain.md`)](./02-Linguagens-e-Runtimes/python-supply-chain.md)
- [Ruby (`ruby.md`)](./02-Linguagens-e-Runtimes/ruby.md)
- [wolfSSL (`wolfssl.md`)](./02-Linguagens-e-Runtimes/wolfssl.md)

### 03. Bancos de Dados
- [Adminer (`adminer.md`)](./03-Bancos-de-Dados/adminer.md)
- [MongoDB (`mongodb.md`)](./03-Bancos-de-Dados/mongodb.md)
- [MySQL (`mysql.md`)](./03-Bancos-de-Dados/mysql.md)
- [Oracle (`oracle.md`)](./03-Bancos-de-Dados/oracle.md)
- [PostgreSQL (`postgresql.md`)](./03-Bancos-de-Dados/postgresql.md)
- [Redis (`redis.md`)](./03-Bancos-de-Dados/redis.md)

### 04. Endpoints, Browsers e Mobile
- [Apple iOS / macOS (`apple-ios-macos.md`)](./04-Endpoints-Browsers-e-Mobile/apple-ios-macos.md)
- [Apps Android (`android-apps.md`)](./04-Endpoints-Browsers-e-Mobile/android-apps.md)
- [Google Chrome (`chrome.md`)](./04-Endpoints-Browsers-e-Mobile/chrome.md)
- [Windows (`windows.md`)](./04-Endpoints-Browsers-e-Mobile/windows.md)

### 05. Plataformas Corporativas e Cloud
- [Acronis e Veeam (`acronis-veeam.md`)](./05-Plataformas-e-Cloud/acronis-veeam.md)
- [Apache e Atlassian (`apache-atlassian.md`)](./05-Plataformas-e-Cloud/apache-atlassian.md)
- [Cacti (`cacti.md`)](./05-Plataformas-e-Cloud/cacti.md)
- [ConnectWise ScreenConnect (`screenconnect.md`)](./05-Plataformas-e-Cloud/screenconnect.md)
- [Drupal (`drupal.md`)](./05-Plataformas-e-Cloud/drupal.md)
- [Docker Sandboxes (`docker.md`)](./05-Plataformas-e-Cloud/docker.md)
- [Foxit Admin Console (`foxit.md`)](./05-Plataformas-e-Cloud/foxit.md)
- [GeoServer (`geoserver.md`)](./05-Plataformas-e-Cloud/geoserver.md)
- [GitHub (`github.md`)](./05-Plataformas-e-Cloud/github.md)
- [GitLab (`gitlab.md`)](./05-Plataformas-e-Cloud/gitlab.md)
- [GLPI (`glpi.md`)](./05-Plataformas-e-Cloud/glpi.md)
- [Grafana (`grafana.md`)](./05-Plataformas-e-Cloud/grafana.md)
- [HaloPSA (`halopsa.md`)](./05-Plataformas-e-Cloud/halopsa.md)
- [JetBrains TeamCity (`jetbrains.md`)](./05-Plataformas-e-Cloud/jetbrains.md)
- [Linux KVM (`linux-kvm.md`)](./05-Plataformas-e-Cloud/linux-kvm.md)
- [Microsoft Cloud e Segurança (`microsoft-cloud.md`)](./05-Plataformas-e-Cloud/microsoft-cloud.md)
- [Mitel MiCollab (`mitel.md`)](./05-Plataformas-e-Cloud/mitel.md)
- [Movable Type (`movable-type.md`)](./05-Plataformas-e-Cloud/movable-type.md)
- [N-able (`n-able.md`)](./05-Plataformas-e-Cloud/n-able.md)
- [ONLYOFFICE Workspace (`onlyoffice.md`)](./05-Plataformas-e-Cloud/onlyoffice.md)
- [OpenEMR (`openemr.md`)](./05-Plataformas-e-Cloud/openemr.md)
- [PaperCut NG / MF (`papercut.md`)](./05-Plataformas-e-Cloud/papercut.md)
- [Plesk (`plesk.md`)](./05-Plataformas-e-Cloud/plesk.md)
- [RabbitMQ (`rabbitmq.md`)](./05-Plataformas-e-Cloud/rabbitmq.md)
- [Rocket Terminal Emulator (`rocket-te.md`)](./05-Plataformas-e-Cloud/rocket-te.md)
- [SAP NetWeaver (`sap.md`)](./05-Plataformas-e-Cloud/sap.md)
- [ServiceNow (`servicenow.md`)](./05-Plataformas-e-Cloud/servicenow.md)
- [Splunk (`splunk.md`)](./05-Plataformas-e-Cloud/splunk.md)
- [Trellix (`trellix.md`)](./05-Plataformas-e-Cloud/trellix.md)
- [Vates Xen Orchestra (`vates-xen-orchestra.md`)](./05-Plataformas-e-Cloud/vates-xen-orchestra.md)
- [WordPress (`wordpress.md`)](./05-Plataformas-e-Cloud/wordpress.md)
- [Zimbra Collaboration Suite (`zimbra.md`)](./05-Plataformas-e-Cloud/zimbra.md)
- [TYPO3 CMS (`typo3.md`)](./05-Plataformas-e-Cloud/typo3.md)
- [vBulletin (`vbulletin.md`)](./05-Plataformas-e-Cloud/vbulletin.md)
- [VMware (vCenter / ESX) (`vmware.md`)](./05-Plataformas-e-Cloud/vmware.md)
- [WHMCS (`whmcs.md`)](./05-Plataformas-e-Cloud/whmcs.md)

### 06. IA e Segurança
- [Governança e Riscos de IA (`governanca-e-riscos-ia.md`)](./06-IA-e-Seguranca/governanca-e-riscos-ia.md)
- [LiteLLM (`litellm.md`)](./06-IA-e-Seguranca/litellm.md)
- [Mercado e Ferramentas (`mercado-e-ferramentas.md`)](./06-IA-e-Seguranca/mercado-e-ferramentas.md)

### 07. Ameaças, APTs e Incidentes
- [APTs e Espionagem (`apts-espionagem.md`)](./07-Ameacas-APTs-e-Incidentes/apts-espionagem.md)
- [Cibercrime e Extorsão (`cibercrime-e-extorsao.md`)](./07-Ameacas-APTs-e-Incidentes/cibercrime-e-extorsao.md)
- [Malware e Botnets (`malware-e-botnets.md`)](./07-Ameacas-APTs-e-Incidentes/malware-e-botnets.md)
- [Ransomware (`ransomware.md`)](./07-Ameacas-APTs-e-Incidentes/ransomware.md)
- [Violações e Incidentes (`violacoes-e-incidentes.md`)](./07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md)

### 08. Gestão e Governança
- [CISO e Estratégia (`ciso-estrategia.md`)](./08-Gestao-e-Governanca/ciso-estrategia.md)

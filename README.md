# Base de Conhecimento — Notícias de Cibersegurança

Repositório organizado por **tema e tecnologia**, com as notícias mais recentes sempre no topo de cada arquivo.

> **Última atualização:** 2026-12-24 16:30 | Consulte o [Glossário de Siglas e Termos Técnicos](./glossario.md) para definições rápidas e o [Registro Histórico de CVEs](./cves.md) para o índice cronológico consolidado de vulnerabilidades.

---

## Atenção Imediata

> Mantemos nesta seção apenas alertas **sem patch oficial** e **explorações ativas / CISA KEV dos últimos 7 dias**, ordenados do mais recente para o mais antigo. Alertas anteriores permanecem preservados nas notas individuais de cada tecnologia.

### Sem Patch / Zero-Day Ativo

| Data | Tecnologia / CVE | Resumo | Nota |
| :--- | :--- | :--- | :--- |
| 2026-12-24 | **PaperCut NG / MF** (Zero-Day / Ataques com IA) | Cadeias multiestágio geradas por IA sob ataque direcionado sem patch até **28/12 23:00 UTC** (`26.0.8`/`25.0.15`); isolar servidores da internet e checar IoCs. | [papercut.md](./05-Plataformas-e-Cloud/papercut.md) |
| 2026-12-24 | **Windows 11 / Server (SMB AES-GMAC)** (`CVE-2026-126983`, CVSS 7.4/8.1) | Reuso de *nonce* com SMB Multichannel permite forjar tráfego SMB assinado sem conta e sem patch da Microsoft; exigir criptografia SMB. | [windows.md](./04-Endpoints-Browsers-e-Mobile/windows.md) |
| 2026-12-23 | **MongoDB Ops Manager** (`CVE-2026-155101`, CVSS 9.8 / 9.3) | Falha no reset de senha permite redefinir **Global Owner** sem login com autorregistro padrão ativo; sem build público corrigido nomeado. | [mongodb.md](./03-Bancos-de-Dados/mongodb.md) |
| 2026-12-07 | **Microsoft Exchange Server** (`CVE-2026-145693`, CVSS 9.3) | Zero-day de XSS/spoofing no OWA sob ataque ativo sem patch permanente; aplicar mitigação EM/EOMT. | [microsoft-cloud.md](./05-Plataformas-e-Cloud/microsoft-cloud.md) |
| 2026-12-07 | **Apache Submarine** (`CVE-2026-129817`, CVSS 9.8) | Bypass de autenticação na API sem patch planejado (projeto aposentado); isolar rede e migrar. | [apache-atlassian.md](./05-Plataformas-e-Cloud/apache-atlassian.md) |
| 2026-12-04 | **Zimbra Collaboration Suite** (`CVE-2026-137843`) | Rota legada de delegação `loginAs` sem patch permite manter acesso ao e-mail mesmo após troca de senha. | [zimbra.md](./05-Plataformas-e-Cloud/zimbra.md) |
| 2026-11-27 | **Cacti Core `1.2.31`** (`4HTTP2ROOT`) | Zero-day sem patch com PoC pública permite RCE em 4 requisições HTTP se *Guest Access* estiver ativo. | [cacti.md](./05-Plataformas-e-Cloud/cacti.md) |
| 2026-11-23 | **ASP.NET `Idunno.AntiCsrf`** (`CVE-2026-131914`, CVSS 9.3) | RCE sem autenticação sob exploração ativa e no CISA KEV; biblioteca descontinuada — remover dependência. | [dotnet-aspnet.md](./02-Linguagens-e-Runtimes/dotnet-aspnet.md) |
| 2026-11-20 | **Windows 11** (`FastUnlock`) | Zero-day físico sem patch na tela de bloqueio permite executar programas via Narrador. | [windows.md](./04-Endpoints-Browsers-e-Mobile/windows.md) |
| 2026-11-19 | **Copeland XWEB EVO** (`CVE-2026-124010` / `CVE-2026-124014`) | RCE crítica como `root` em controladores de refrigeração (*End-of-Support*, sem patch) com sondagens ativas. | [ics-ot.md](./01-Redes-e-Infraestrutura/ics-ot.md) |

### Exploração Ativa / CISA KEV (Últimos 7 dias)

| Data | Tecnologia / CVE | Resumo | Nota |
| :--- | :--- | :--- | :--- |
| 2026-12-24 | **Quantum CatDV Server** (`CVE-2026-156441`, `CVE-2026-156442`) | Zero-days criando contas admin e escrevendo arquivos entram no **CISA KEV** (prazo **26/12**); atualizar para **`10.8.1`** (desligar até corrigir). | [violacoes-e-incidentes.md](./07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md) |
| 2026-12-24 | **Six Apart Movable Type** (`CVE-2026-125615`, `CVE-2026-144980`, `CVE-2026-139968`) | Injeção de comandos/Perl e vazamento na Data API sob ataque ativo e no **CISA KEV** (prazo **26/12**); atualizar para `9.3.3` / `9.0.13` / `8.8.9`. | [movable-type.md](./05-Plataformas-e-Cloud/movable-type.md) |
| 2026-12-23 | **Trellix HX** (`CVE-2026-13403` CVSS 10.0, `CVE-2026-107105`, `CVE-2026-107101`) | Três falhas críticas ligadas a ataques *zero-day* entram no **ENISA KEV**; aplicar `HX-DMZ HF1`, restringir porta `3000` e checar IoCs. | [trellix.md](./05-Plataformas-e-Cloud/trellix.md) |
| 2026-12-23 | **ServiceNow AI Platform** (`CVE-2026-138442`, CVSS 9.3) | *Sandbox escape* com RCE sem login entra no **CISA KEV** (prazo **25/12**); atualizar instâncias *self-hosted*. | [servicenow.md](./05-Plataformas-e-Cloud/servicenow.md) |
| 2026-12-22 | **Nu HTML Checker (W3C)** (`GHSA-h42g-x9f9-rgvr`, CVSS 9.8) | RCE via Schematron/Saxon explorada por 32h contra o **W3C** (hashes copiados); atualizar para **`26.12.22`** e remover Saxon. | [violacoes-e-incidentes.md](./07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md) |
| 2026-12-22 | **Apple iOS / iPadOS (MobileBackup / BoringSSL)** (`CVE-2026-145459` KEV, `CVE-2026-114015`) | Zero-day suspeito de uso direcionado entra no **CISA KEV** (prazo **25/12**) + falha AitM TLS; atualizar para `27.3.1` / `18.7.13`. | [apple-ios-macos.md](./04-Endpoints-Browsers-e-Mobile/apple-ios-macos.md) |
| 2026-12-21 | **Android / iOS Exploit Kits** (`CVE-2026-43499`, `CVE-2026-43284`, `CVE-2025-43520`) | Malwares **GhostBroker** e **DarkSwordBroker** e campanhas *drive-by* (**Coruna**, **DarkSword**, **GhostWave**) exploram falhas de kernel/WebKit ativamente; atualizar Android e iOS. | [malware-e-botnets.md](./07-Ameacas-APTs-e-Incidentes/malware-e-botnets.md) |
| 2026-12-20 | **Mitel MiCollab / MiVB SVI** (`CVE-2026-146868`, `CVE-2026-146888` +6 CVEs sob ataque) | Oito falhas confirmadas sob exploração ativa e incluídas no **CISA KEV** (prazo 21/12; 15 corrigidas); atualizar para `10.3.0.105+` / `R2.1.0.9-6+`. | [mitel.md](./05-Plataformas-e-Cloud/mitel.md) |
| 2026-12-19 | **Acronis Backup (cPanel & WHM)** (`CVE-2026-152070`, `CVE-2026-152079`, CVSS 8.8) | Escalonamento local de privilégios sob ataques direcionados entra no **CISA KEV** (prazo 01/01/2027); atualizar para `1.9.3.1040 (HF6)`. | [acronis-veeam.md](./05-Plataformas-e-Cloud/acronis-veeam.md) |
| 2026-12-18 | **SonicWall SMA 1000** (`CVE-2026-152654`, CVSS 9.8) | Bypass na REST API de gerência sob suspeita de tentativas de exploração em campo; atualizar para `12.4.3-04052+`. | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-12-18 | **Ping Identity PingAM** (`CVE-2026-133146`, CVSS 9.5) | Registro de usuário reservado dá privilégio elevado temporário; incluída no **CISA KEV** (prazo 20/12). | [ping-identity.md](./05-Plataformas-e-Cloud/ping-identity.md) |
| 2026-12-18 | **Barracuda ESG** (`CVE-2026-151754`, CVSS 9.2) | Injeção de comandos no portal de logs dá `root` sob ataque zero-day e no **CISA KEV** (prazo 20/12); aplicar `BNSF-40690` / `9.4.0.033+`. | [barracuda.md](./01-Redes-e-Infraestrutura/barracuda.md) |
| 2026-12-18 | **Drupal Core (JSON:API)** (`CVE-2026-154269`) | Falha zero-day no JSON:API expõe dados restritos e entra no **CISA KEV** (prazo 20/12); atualizar (`12.0.1` / `11.5.1` / `11.4.15` / `10.6.24`). | [drupal.md](./05-Plataformas-e-Cloud/drupal.md) |
| 2026-12-17 | **Cisco Secure Firewall ASA / FTD** (`CVE-2026-131524`, CVSS 10.0) | RCE como `root` no servidor web VPN sob exploração ativa e no **CISA KEV** (prazo 19/12, sem workaround); atualizar. | [cisco.md](./01-Redes-e-Infraestrutura/cisco.md) |
| 2026-12-17 | **Fortinet FortiWeb** (`CVE-2026-142383`, CVSS 9.8) | *Path traversal* na GUI cria contas admin backdoor persistentes sob ataque ativo e no **CISA KEV** (prazo 19/12); atualizar e auditar contas. | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-12-17 | **Windows HTTP.sys (IIS2Bleed)** (`CVE-2026-145705`, CVSS 7.5) | Vazamento de memória (`machineKey`) em IIS confirmado sob exploração ativa pela Microsoft e no **CISA KEV** (prazo 19/12); aplicar patch dez/2026. | [windows.md](./04-Endpoints-Browsers-e-Mobile/windows.md) |
| 2026-12-17 | **ASP.NET NemesIIS** (`CVE-2026-142748`, CVSS 9.8) | RCE em IIS atinge **DOJ (EUA)**, Luxemburgo e ~80 agências via **ARTEX** e worm **Autohunt** (**CISA KEV**); aplicar patch dez/2026 e reiniciar. | [dotnet-aspnet.md](./02-Linguagens-e-Runtimes/dotnet-aspnet.md) |

---

## Índice por Categoria

### 01. Redes e Infraestrutura
- [Barracuda ESG (`barracuda.md`)](./01-Redes-e-Infraestrutura/barracuda.md)
- [Cisco (`cisco.md`)](./01-Redes-e-Infraestrutura/cisco.md)
- [Citrix NetScaler (`citrix.md`)](./01-Redes-e-Infraestrutura/citrix.md)
- [Firewalls (`firewalls.md`)](./01-Redes-e-Infraestrutura/firewalls.md)
- [GL.iNet (`gl-inet.md`)](./01-Redes-e-Infraestrutura/gl-inet.md)
- [Hardware e TPM (`hardware-tpm.md`)](./01-Redes-e-Infraestrutura/hardware-tpm.md)
- [HPE Networking Central (`hpe.md`)](./01-Redes-e-Infraestrutura/hpe.md)
- [ICS e OT (`ics-ot.md`)](./01-Redes-e-Infraestrutura/ics-ot.md)
- [Juniper Networks (`juniper.md`)](./01-Redes-e-Infraestrutura/juniper.md)
- [Linux Kernel (`linux-kernel.md`)](./01-Redes-e-Infraestrutura/linux-kernel.md)
- [NGINX e F5 (`nginx-f5.md`)](./01-Redes-e-Infraestrutura/nginx-f5.md)
- [OpenWrt (`openwrt.md`)](./01-Redes-e-Infraestrutura/openwrt.md)
- [Perforce Puppet (`puppet.md`)](./01-Redes-e-Infraestrutura/puppet.md)
- [Resolvedores DNS / DNSSEC (`dns-resolvers.md`)](./01-Redes-e-Infraestrutura/dns-resolvers.md)
- [Tor (`tor.md`)](./01-Redes-e-Infraestrutura/tor.md)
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

### 03. Bancos de Dados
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
- [GeoServer (`geoserver.md`)](./05-Plataformas-e-Cloud/geoserver.md)
- [GitLab (`gitlab.md`)](./05-Plataformas-e-Cloud/gitlab.md)
- [Grafana (`grafana.md`)](./05-Plataformas-e-Cloud/grafana.md)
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
- [SAP NetWeaver (`sap.md`)](./05-Plataformas-e-Cloud/sap.md)
- [ServiceNow (`servicenow.md`)](./05-Plataformas-e-Cloud/servicenow.md)
- [Splunk (`splunk.md`)](./05-Plataformas-e-Cloud/splunk.md)
- [Trellix (`trellix.md`)](./05-Plataformas-e-Cloud/trellix.md)
- [Vates Xen Orchestra (`vates-xen-orchestra.md`)](./05-Plataformas-e-Cloud/vates-xen-orchestra.md)
- [WordPress — WP Rocket (`wordpress.md`)](./05-Plataformas-e-Cloud/wordpress.md)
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

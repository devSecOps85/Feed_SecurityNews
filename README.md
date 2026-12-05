# Base de Conhecimento — Notícias de Cibersegurança

Repositório organizado por **tema e tecnologia**, com as notícias mais recentes sempre no topo de cada arquivo.

---

## Atenção Imediata

> Mantemos nesta seção apenas alertas **sem patch oficial** e **explorações ativas / CISA KEV dos últimos 7 dias**, ordenados do mais recente para o mais antigo. Alertas anteriores permanecem preservados nas notas individuais de cada tecnologia.

### Sem Patch / Zero-Day Ativo

| Data | Tecnologia / CVE | Resumo | Nota |
| :--- | :--- | :--- | :--- |
| 2026-12-05 | **OpenEMR** (`CVE-2026-24849`, CVSS 9.9 + 4 CVEs) | Exploração ativa automatizada para roubo de credenciais e backdoors; atualizar para `8.5.0+`. | [openemr.md](./05-Plataformas-e-Cloud/openemr.md) |
| 2026-12-03 | **vBulletin** (`CVE-2026-137330`, CVSS 9.8) | PoC pública de RCE sem autenticação via desserialização PHP; atualizar para `6.2.2/6.2.3/6.2.4 PL1+`. | [vbulletin.md](./05-Plataformas-e-Cloud/vbulletin.md) |
| 2026-12-03 | **HPE Central On-Premises** (`CVE-2026-137285`/`86`, CVSS 10.0) | Credenciais *hardcoded* permitem SSH/controle total sem autenticação; atualizar para `2.5.8.13+`. | [hpe.md](./01-Redes-e-Infraestrutura/hpe.md) |
| 2026-12-04 | **Acronis Backup Plugin** (`CVE-2026-87887`) | Zero-day no plugin cPanel/WHM e Plesk sob exploração ativa e no **CISA KEV**. | [acronis-veeam.md](./05-Plataformas-e-Cloud/acronis-veeam.md) |
| 2026-12-04 | **Veeam VSPC** (`CVE-2026-58072`/`73`) | Encadeamento de bypass de autenticação e RCE sob exploração ativa em consoles de backup. | [acronis-veeam.md](./05-Plataformas-e-Cloud/acronis-veeam.md) |
| 2026-12-04 | **Linux Kernel Netfilter** (`CVE-2026-139281`, CVSS 9.1) | Falha de 21 anos permite burlar firewalls *stateful* com fragmentos IPv6. | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-03 | **JetBrains TeamCity** (`CVE-2026-136858`, CVSS 9.1) | Bypass de autenticação sob exploração ativa permite sequestrar agentes de build; atualizar para `2026.1.7` / `2026.2.3` / `2026.3+`. | [jetbrains.md](./05-Plataformas-e-Cloud/jetbrains.md) |
| 2026-12-03 | **Django4Shell** (`CVE-2026-124827`, CVSS ~8.8) | Escrita arbitrária de arquivos e RCE no GeoDjango `RasterField`; atualizar para `6.1.4` / `6.0.11` / `5.2.20`. | [python-supply-chain.md](./02-Linguagens-e-Runtimes/python-supply-chain.md) |
| 2026-12-01 | **WordPress WP Rocket** (`CVE-2026-125812`, CVSS 9.8) | Exploração ativa em massa de RCE sem autenticação; atualizar para `3.24.2+`. | [wordpress.md](./05-Plataformas-e-Cloud/wordpress.md) |
| 2026-12-01 | **TYPO3 CMS** (`CVE-2026-125160`) | Falha no `ext:form` sob exploração ativa e incluída no **CISA KEV**. | [typo3.md](./05-Plataformas-e-Cloud/typo3.md) |
| 2026-12-01 | **Linux Kernel** (`CVE-2026-98232` *USB2Shell*, CVSS 8.4) | Dispositivos USB maliciosos executam comandos como `root` sem login em kernels `>= 6.5`; atualizar kernel ou bloquear `usb-storage`/`uas`. | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-01 | **React2Keys** (`CVE-2025-55182` *React2Shell*) | Campanha automatizada com IA roubou >50 mil credenciais em 400+ organizações; exige rotação de segredos além do patch. | [cibercrime-e-extorsao.md](./07-Ameacas-APTs-e-Incidentes/cibercrime-e-extorsao.md) |
| 2026-12-04 | **Zimbra Collaboration Suite** (`CVE-2026-137843`) | Rota legada de delegação `loginAs` sem patch permite manter acesso ao e-mail mesmo após troca de senha. | [zimbra.md](./05-Plataformas-e-Cloud/zimbra.md) |
| 2026-11-27 | **Cacti Core `1.2.31`** (`4HTTP2ROOT`) | Zero-day sem patch com PoC pública permite RCE em 4 requisições HTTP se *Guest Access* estiver ativo. | [cacti.md](./05-Plataformas-e-Cloud/cacti.md) |
| 2026-11-23 | **ASP.NET `Idunno.AntiCsrf`** (`CVE-2026-131914`, CVSS 9.3) | RCE sem autenticação sob exploração ativa e no CISA KEV; biblioteca descontinuada — remover dependência. | [dotnet-aspnet.md](./02-Linguagens-e-Runtimes/dotnet-aspnet.md) |
| 2026-11-20 | **Windows 11** (`FastUnlock`) | Zero-day físico sem patch na tela de bloqueio permite executar programas via Narrador. | [windows.md](./04-Endpoints-Browsers-e-Mobile/windows.md) |
| 2026-11-19 | **Copeland XWEB EVO** (`CVE-2026-124010` / `CVE-2026-124014`) | RCE crítica como `root` em controladores de refrigeração (*End-of-Support*, sem patch) com sondagens ativas. | [ics-ot.md](./01-Redes-e-Infraestrutura/ics-ot.md) |

### Exploração Ativa / CISA KEV (Últimos 7 dias)

| Data | Tecnologia / CVE | Resumo | Nota |
| :--- | :--- | :--- | :--- |
| 2026-12-05 | **OpenEMR** (`CVE-2026-24849`, CVSS 9.9 + 4 CVEs) | Exploração ativa automatizada para roubo de credenciais e backdoors; atualizar para `8.5.0+`. | [openemr.md](./05-Plataformas-e-Cloud/openemr.md) |
| 2026-12-03 | **vBulletin** (`CVE-2026-137330`, CVSS 9.8) | PoC pública de RCE sem autenticação via desserialização PHP; atualizar para `6.2.2/6.2.3/6.2.4 PL1+`. | [vbulletin.md](./05-Plataformas-e-Cloud/vbulletin.md) |
| 2026-12-03 | **HPE Central On-Premises** (`CVE-2026-137285`/`86`, CVSS 10.0) | Credenciais *hardcoded* permitem SSH/controle total sem autenticação; atualizar para `2.5.8.13+`. | [hpe.md](./01-Redes-e-Infraestrutura/hpe.md) |
| 2026-12-04 | **Acronis Backup Plugin** (`CVE-2026-87887`) | Zero-day no plugin cPanel/WHM e Plesk sob exploração ativa e no **CISA KEV**. | [acronis-veeam.md](./05-Plataformas-e-Cloud/acronis-veeam.md) |
| 2026-12-04 | **Veeam VSPC** (`CVE-2026-58072`/`73`) | Encadeamento de bypass de autenticação e RCE sob exploração ativa em consoles de backup. | [acronis-veeam.md](./05-Plataformas-e-Cloud/acronis-veeam.md) |
| 2026-12-04 | **Linux Kernel Netfilter** (`CVE-2026-139281`, CVSS 9.1) | Falha de 21 anos permite burlar firewalls *stateful* com fragmentos IPv6. | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-03 | **JetBrains TeamCity** (`CVE-2026-136858`, CVSS 9.1) | Bypass de autenticação sob exploração ativa permite sequestrar agentes de build; atualizar para `2026.1.7` / `2026.2.3` / `2026.3+`. | [jetbrains.md](./05-Plataformas-e-Cloud/jetbrains.md) |
| 2026-12-03 | **Django4Shell** (`CVE-2026-124827`, CVSS ~8.8) | Escrita arbitrária de arquivos e RCE no GeoDjango `RasterField`; atualizar para `6.1.4` / `6.0.11` / `5.2.20`. | [python-supply-chain.md](./02-Linguagens-e-Runtimes/python-supply-chain.md) |
| 2026-12-01 | **WordPress WP Rocket** (`CVE-2026-125812`, CVSS 9.8) | Exploração ativa em massa de RCE sem autenticação; atualizar para `3.24.2+`. | [wordpress.md](./05-Plataformas-e-Cloud/wordpress.md) |
| 2026-12-01 | **TYPO3 CMS** (`CVE-2026-125160`) | Falha no `ext:form` sob exploração ativa e incluída no **CISA KEV**. | [typo3.md](./05-Plataformas-e-Cloud/typo3.md) |
| 2026-12-01 | **Linux Kernel** (`CVE-2026-98232` *USB2Shell*, CVSS 8.4) | Dispositivos USB maliciosos executam comandos como `root` sem login em kernels `>= 6.5`; atualizar kernel ou bloquear `usb-storage`/`uas`. | [linux-kernel.md](./01-Redes-e-Infraestrutura/linux-kernel.md) |
| 2026-12-01 | **React2Keys** (`CVE-2025-55182` *React2Shell*) | Campanha automatizada com IA roubou >50 mil credenciais em 400+ organizações; exige rotação de segredos além do patch. | [cibercrime-e-extorsao.md](./07-Ameacas-APTs-e-Incidentes/cibercrime-e-extorsao.md) |
| 2026-11-26 | **CISA KEV (10 falhas ativas)** | **Mitel MiCollab** (`CVE-2026-133323`, CVSS 10.0 + 4 CVEs), **Juniper Session Smart** (`CVE-2026-103406`, CVSS 9.8), **Vates Xen Orchestra** (`CVE-2026-133469`) e **Danfoss AK-SM 800A** (3 CVEs). | [mitel.md](./05-Plataformas-e-Cloud/mitel.md) · [juniper.md](./01-Redes-e-Infraestrutura/juniper.md) · [vates-xen-orchestra.md](./05-Plataformas-e-Cloud/vates-xen-orchestra.md) · [ics-ot.md](./01-Redes-e-Infraestrutura/ics-ot.md) |
| 2026-11-26 | **Drupal** (`CVE-2026-136716`, `CVE-2026-132165`) | Exploração ativa / CISA KEV (*Fail2Install*) para tomada total de sites; atualizar para `11.4.14` / `11.3.23` / `10.6.23` e rodar `update.php`. | [drupal.md](./05-Plataformas-e-Cloud/drupal.md) |
| 2026-11-26 | **GeoServer** (`CVE-2026-129243`, `CVE-2026-120705`) | Sondagem/exploração ativa em cadeia de RCE sem autenticação; atualizar para `3.0.2` / `2.28.6` / `2.27.7`. | [geoserver.md](./05-Plataformas-e-Cloud/geoserver.md) |
| 2026-11-25 | **Elixir / Hex.pm** (`CVE-2026-129514`, CVSS 10.0) | RCE sem autenticação explorada em 6 servidores de produção; desenvolvedores devem rotacionar senhas, 2FA e chaves API. | [erlang-elixir.md](./02-Linguagens-e-Runtimes/erlang-elixir.md) |
| 2026-11-25 | **Palo Alto PAN-OS** (`CVE-2026-46300` *Fragnesia*) | Falha de kernel encadeada com PHP2Shell para acesso `root` em firewalls (`PAN-SA-2026-0015`). | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-11-24 | **Check Point Security Management** (*GT13*) | Campanha ativa assistida por IA comprometendo servidores de gerenciamento em 22+ organizações. | [firewalls.md](./01-Redes-e-Infraestrutura/firewalls.md) |
| 2026-11-24 | **Azure API Management (Classic)** | Bypass de autenticação explorado contra empresas de energia na Noruega; exige rotação manual de segredos e tokens. | [microsoft-cloud.md](./05-Plataformas-e-Cloud/microsoft-cloud.md) |
| 2026-11-23 | **N-able Mail Assure** (`CVE-2026-134624`, CVSS 9.3) | SSRF crítico descoberto em invasão, incluído no CISA KEV; corrigido na build `20261121.1943+`. | [n-able.md](./05-Plataformas-e-Cloud/n-able.md) |
| 2026-11-23 | **GL.iNet GoodCloud** | Falha explorada para instalar malware/backdoors em roteadores e KVMs; atualizar firmware mesmo após correção na nuvem. | [gl-inet.md](./01-Redes-e-Infraestrutura/gl-inet.md) |

---

## Índice por Categoria

### 01. Redes e Infraestrutura
- [Cisco (`cisco.md`)](./01-Redes-e-Infraestrutura/cisco.md)
- [Firewalls (`firewalls.md`)](./01-Redes-e-Infraestrutura/firewalls.md)
- [GL.iNet (`gl-inet.md`)](./01-Redes-e-Infraestrutura/gl-inet.md)
- [Hardware e TPM (`hardware-tpm.md`)](./01-Redes-e-Infraestrutura/hardware-tpm.md)
- [HPE Networking Central (`hpe.md`)](./01-Redes-e-Infraestrutura/hpe.md)
- [ICS e OT (`ics-ot.md`)](./01-Redes-e-Infraestrutura/ics-ot.md)
- [Juniper Networks (`juniper.md`)](./01-Redes-e-Infraestrutura/juniper.md)
- [Linux Kernel (`linux-kernel.md`)](./01-Redes-e-Infraestrutura/linux-kernel.md)
- [NGINX e F5 (`nginx-f5.md`)](./01-Redes-e-Infraestrutura/nginx-f5.md)
- [Perforce Puppet (`puppet.md`)](./01-Redes-e-Infraestrutura/puppet.md)
- [Tor (`tor.md`)](./01-Redes-e-Infraestrutura/tor.md)
- [UnrealIRCd (`unrealircd.md`)](./01-Redes-e-Infraestrutura/unrealircd.md)

### 02. Linguagens e Runtimes
- [.NET / ASP.NET (`dotnet-aspnet.md`)](./02-Linguagens-e-Runtimes/dotnet-aspnet.md)
- [Erlang / Elixir (`erlang-elixir.md`)](./02-Linguagens-e-Runtimes/erlang-elixir.md)
- [Ghostscript (`ghostscript.md`)](./02-Linguagens-e-Runtimes/ghostscript.md)
- [GnuPG / GPGME (`gnupg-gpgme.md`)](./02-Linguagens-e-Runtimes/gnupg-gpgme.md)
- [Java / OpenJDK (`java-openjdk.md`)](./02-Linguagens-e-Runtimes/java-openjdk.md)
- [JavaScript / Node.js (`javascript-nodejs.md`)](./02-Linguagens-e-Runtimes/javascript-nodejs.md)
- [PHP (`php.md`)](./02-Linguagens-e-Runtimes/php.md)
- [Python / Supply Chain (`python-supply-chain.md`)](./02-Linguagens-e-Runtimes/python-supply-chain.md)
- [Ruby (`ruby.md`)](./02-Linguagens-e-Runtimes/ruby.md)

### 03. Bancos de Dados
- [MySQL (`mysql.md`)](./03-Bancos-de-Dados/mysql.md)
- [Oracle (`oracle.md`)](./03-Bancos-de-Dados/oracle.md)
- [PostgreSQL (`postgresql.md`)](./03-Bancos-de-Dados/postgresql.md)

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
- [JetBrains TeamCity (`jetbrains.md`)](./05-Plataformas-e-Cloud/jetbrains.md)
- [Linux KVM (`linux-kvm.md`)](./05-Plataformas-e-Cloud/linux-kvm.md)
- [Microsoft Cloud e Segurança (`microsoft-cloud.md`)](./05-Plataformas-e-Cloud/microsoft-cloud.md)
- [Mitel MiCollab (`mitel.md`)](./05-Plataformas-e-Cloud/mitel.md)
- [N-able (`n-able.md`)](./05-Plataformas-e-Cloud/n-able.md)
- [OpenEMR (`openemr.md`)](./05-Plataformas-e-Cloud/openemr.md)
- [RabbitMQ (`rabbitmq.md`)](./05-Plataformas-e-Cloud/rabbitmq.md)
- [SAP NetWeaver (`sap.md`)](./05-Plataformas-e-Cloud/sap.md)
- [Splunk (`splunk.md`)](./05-Plataformas-e-Cloud/splunk.md)
- [Vates Xen Orchestra (`vates-xen-orchestra.md`)](./05-Plataformas-e-Cloud/vates-xen-orchestra.md)
- [WordPress — WP Rocket (`wordpress.md`)](./05-Plataformas-e-Cloud/wordpress.md)
- [Zimbra Collaboration Suite (`zimbra.md`)](./05-Plataformas-e-Cloud/zimbra.md)
- [TYPO3 CMS (`typo3.md`)](./05-Plataformas-e-Cloud/typo3.md)
- [vBulletin (`vbulletin.md`)](./05-Plataformas-e-Cloud/vbulletin.md)
- [VMware (vCenter / ESX) (`vmware.md`)](./05-Plataformas-e-Cloud/vmware.md)
- [WHMCS (`whmcs.md`)](./05-Plataformas-e-Cloud/whmcs.md)

### 06. IA e Segurança
- [Governança e Riscos de IA (`governanca-e-riscos-ia.md`)](./06-IA-e-Seguranca/governanca-e-riscos-ia.md)
- [Mercado e Ferramentas (`mercado-e-ferramentas.md`)](./06-IA-e-Seguranca/mercado-e-ferramentas.md)

### 07. Ameaças, APTs e Incidentes
- [APTs e Espionagem (`apts-espionagem.md`)](./07-Ameacas-APTs-e-Incidentes/apts-espionagem.md)
- [Cibercrime e Extorsão (`cibercrime-e-extorsao.md`)](./07-Ameacas-APTs-e-Incidentes/cibercrime-e-extorsao.md)
- [Malware e Botnets (`malware-e-botnets.md`)](./07-Ameacas-APTs-e-Incidentes/malware-e-botnets.md)
- [Ransomware (`ransomware.md`)](./07-Ameacas-APTs-e-Incidentes/ransomware.md)
- [Violações e Incidentes (`violacoes-e-incidentes.md`)](./07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md)

### 08. Gestão e Governança
- [CISO e Estratégia (`ciso-estrategia.md`)](./08-Gestao-e-Governanca/ciso-estrategia.md)

# Base de Conhecimento — Notícias de Cibersegurança

Repositório organizado por **tema e tecnologia**, com as notícias mais recentes sempre no topo de cada arquivo. Consulte [AGENTS.md](./AGENTS.md) para as regras de curadoria.

---

## Atenção Imediata (Exploração Ativa / PoC Pública Crítica)

- **Java / OpenJDK — Java4Shell (`CVE-2026-114938`):** Tentativas de exploração ativa em andamento e alerta imediato da CISA. Afeta Jira, Jenkins, Confluence, Keycloak e PingFederate. [Ver detalhes](./02-Linguagens-e-Runtimes/java-openjdk.md)
- **NGINX / F5 — NGINX2Root (`CVE-2026-123007`):** Falha crítica de 10 anos no HTTP/2 com PoCs públicas e potencial escalação para `root`. [Ver detalhes](./01-Redes-e-Infraestrutura/nginx-f5.md)
- **Perforce Puppet (`CVE-2026-115731`):** RCE crítica sob exploração ativa e incluída no catálogo KEV da CISA. [Ver detalhes](./01-Redes-e-Infraestrutura/puppet.md)
- **Cisco Expressway (`CVE-2026-76466`, CVSS 9.8):** RCE crítica explorada logo após publicação de PoC no GitHub. [Ver detalhes](./01-Redes-e-Infraestrutura/cisco.md)
- **Apache Roller (`CVE-2026-129448`) e Axis (`CVE-2026-90436`):** Vulnerabilidades críticas exploradas ativamente em ataques. [Ver detalhes](./05-Plataformas-e-Cloud/apache-atlassian.md)
- **PHP — PHP2Shell (`CVE-2026-109618` / `CVE-2026-109619`) e 7 novas RCEs:** Exploração ativa contra interfaces de gerenciamento de firewalls e novo pacote de correções em 19/11/2026. [Ver detalhes](./02-Linguagens-e-Runtimes/php.md) | [Firewalls](./01-Redes-e-Infraestrutura/firewalls.md)
- **Python / PyPI — `agent-framework` (Microsoft):** Versões `1.26.1` e `1.26.2` comprometidas com ladrão de credenciais Azure/GitHub. [Ver detalhes](./02-Linguagens-e-Runtimes/python-supply-chain.md)
- **UnrealIRCd (`CVE-2026-114713`):** Injeção de comandos no módulo `labeled-response` sob exploração ativa e incluída no catálogo KEV da CISA. [Ver detalhes](./01-Redes-e-Infraestrutura/unrealircd.md)
- **N-able N-central (17 zero-days *Able2Shell*):** Exploração ativa com mineradores e PoCs públicas; APIs legadas bloqueadas no Hotfix 3. [Ver detalhes](./05-Plataformas-e-Cloud/n-able.md)
- **ConnectWise ScreenConnect (`CVE-2026-84869` / `CVE-2026-127603`):** Campanha ativa contra MSPs implantando o toolkit **SCKit**. [Ver detalhes](./05-Plataformas-e-Cloud/screenconnect.md)
- **Copeland XWEB EVO (`CVE-2026-124010` / `CVE-2026-124014`):** RCE crítica como `root` em controladores de refrigeração (*End-of-Support*, sem patch) com sondagens ativas. [Ver detalhes](./01-Redes-e-Infraestrutura/ics-ot.md)
- **VMware vCenter (`CVE-2026-123890`, CVSS 9.8):** Zero-day explorado pelo grupo chinês Armory Castle (BONESAW) para acesso admin e exfiltração; corrigido no vCenter `8.0 U3m`. [Ver detalhes](./05-Plataformas-e-Cloud/vmware.md)
- **Linux KVM em hosts AMD (`CVE-2026-99312`):** Falha permite que VMs convidadas leiam memória física do host quando virtualização aninhada está ativa. [Ver detalhes](./01-Redes-e-Infraestrutura/linux-kvm.md)
- **Windows (`FastUnlock`):** Zero-day físico sem patch na tela de bloqueio do Windows 11 permite executar programas via Narrador. [Ver detalhes](./04-Endpoints-Browsers-e-Mobile/windows.md)
- **PHP — phpAfterShell (`CVE-2026-126714`, CVSS 9.2):** Desserialização e RCE em sessões em arquivo; exige PHP `8.2.36+` / `8.3.37+` / `8.4.28+` / `8.5.13+`. [Ver detalhes](./02-Linguagens-e-Runtimes/php.md)
- **GnuPG / GPGME (`CVE-2026-129975`):** Falha crítica de *double-free* via chaves OpenPGP maliciosas expõe dados ou permite RCE; atualizar para `GPGME 2.3.1` / `Gpg4win 5.1.2`. [Ver detalhes](./02-Linguagens-e-Runtimes/gnupg-gpgme.md)
- **SAP NetWeaver (`CVE-2025-42884`):** Falha no Enterprise Portal incluída no catálogo CISA KEV sob exploração ativa (prazo BOD 26-04: 23/11/2026). [Ver detalhes](./05-Plataformas-e-Cloud/sap.md)
- **MONAI Label (`CVE-2026-133968`):** Zero-day descoberto e explorado por agentes de IA ligados à China para acesso `root` em servidor universitário. [Ver detalhes](./07-Ameacas-APTs-e-Incidentes/apts-espionagem.md)
- **N-able Mail Assure (`CVE-2026-134624`, CVSS 9.3):** SSRF crítico descoberto em invasão, incluído no catálogo CISA KEV; corrigido na build `20261121.1943+`. [Ver detalhes](./05-Plataformas-e-Cloud/n-able.md)
- **ASP.NET `Idunno.AntiCsrf` (`CVE-2026-131914`, CVSS 9.3):** RCE sem autenticação sob exploração ativa e no catálogo CISA KEV (sem patch — remover biblioteca). [Ver detalhes](./02-Linguagens-e-Runtimes/dotnet-aspnet.md)
- **GL.iNet GoodCloud:** Falha explorada para instalar malware/backdoors em roteadores e KVMs; atualizar firmware mesmo após correção na nuvem. [Ver detalhes](./01-Redes-e-Infraestrutura/gl-inet.md)
- **Azure API Management (Classic):** Bypass de autenticação explorado contra empresas de energia na Noruega; exige rotação manual de segredos e tokens. [Ver detalhes](./05-Plataformas-e-Cloud/microsoft-cloud.md)
- **Check Point Security Management:** Campanha ativa assistida por IA (**GT13**) comprometendo servidores de gerenciamento em 22+ organizações. [Ver detalhes](./01-Redes-e-Infraestrutura/firewalls.md)
- **VMware ESX / vCenter (`VMSA-2026-0011`):** Novas falhas críticas CVSS 9.8 (`CVE-2026-123903`, `CVE-2026-123910`, `CVE-2026-123911`). [Ver detalhes](./05-Plataformas-e-Cloud/vmware.md)
- **Drupal (`CVE-2026-132165` Fail2Install e `CVE-2026-136716`):** Exploração ativa / CISA KEV para tomada total de sites; atualizar para `11.4.14` / `11.3.23` / `10.6.23` e rodar `update.php`. [Ver detalhes](./05-Plataformas-e-Cloud/drupal.md)
- **Elixir / Hex.pm (`CVE-2026-129514`, CVSS 10.0):** RCE sem autenticação explorada em 6 servidores de produção; desenvolvedores devem rotacionar senhas, 2FA e chaves API. [Ver detalhes](./02-Linguagens-e-Runtimes/elixir-hex.md)
- **GeoServer (`CVE-2026-129243` / `CVE-2026-120705`):** Sondagem/exploração ativa em cadeia de RCE sem autenticação; atualizar para `3.0.2` / `2.28.6` / `2.27.7`. [Ver detalhes](./05-Plataformas-e-Cloud/geoserver.md)
- **Palo Alto Networks PAN-OS (`CVE-2026-46300` Fragnesia):** Falha de kernel encadeada com PHP2Shell para acesso `root` em firewalls (`PAN-SA-2026-0015`). [Ver detalhes](./01-Redes-e-Infraestrutura/firewalls.md)
- **CISA KEV (26/11/2026 — 10 falhas ativas):** **Mitel MiCollab** (`CVE-2026-133323`, CVSS 10.0 + 4 CVEs), **Juniper Session Smart** (`CVE-2026-103406`, CVSS 9.8), **Vates Xen Orchestra** (`CVE-2026-133469`) e **Danfoss AK-SM 800A** (3 CVEs). [Mitel](./05-Plataformas-e-Cloud/mitel.md) | [Juniper](./01-Redes-e-Infraestrutura/juniper.md) | [Vates](./05-Plataformas-e-Cloud/vates-xen-orchestra.md) | [ICS/OT](./01-Redes-e-Infraestrutura/ics-ot.md)
- **Cacti Core `1.2.31` (`4HTTP2ROOT`):** Zero-day sem patch com PoC pública permite RCE em 4 requisições HTTP se *Guest Access* estiver ativo. [Ver detalhes](./01-Redes-e-Infraestrutura/cacti.md)

---

## Índice por Categoria

### 01. Redes e Infraestrutura
- [Cisco (`cisco.md`)](./01-Redes-e-Infraestrutura/cisco.md)
- [NGINX e F5 (`nginx-f5.md`)](./01-Redes-e-Infraestrutura/nginx-f5.md)
- [Firewalls (`firewalls.md`)](./01-Redes-e-Infraestrutura/firewalls.md)
- [Perforce Puppet (`puppet.md`)](./01-Redes-e-Infraestrutura/puppet.md)
- [Hardware e TPM (`hardware-tpm.md`)](./01-Redes-e-Infraestrutura/hardware-tpm.md)
- [UnrealIRCd (`unrealircd.md`)](./01-Redes-e-Infraestrutura/unrealircd.md)
- [Tor (`tor.md`)](./01-Redes-e-Infraestrutura/tor.md)
- [ICS e OT — Copeland (`ics-ot.md`)](./01-Redes-e-Infraestrutura/ics-ot.md)
- [Linux KVM (`linux-kvm.md`)](./01-Redes-e-Infraestrutura/linux-kvm.md)
- [GL.iNet (`gl-inet.md`)](./01-Redes-e-Infraestrutura/gl-inet.md)
- [Juniper Networks (`juniper.md`)](./01-Redes-e-Infraestrutura/juniper.md)
- [Cacti (`cacti.md`)](./01-Redes-e-Infraestrutura/cacti.md)

### 02. Linguagens e Runtimes
- [Java / OpenJDK (`java-openjdk.md`)](./02-Linguagens-e-Runtimes/java-openjdk.md)
- [PHP (`php.md`)](./02-Linguagens-e-Runtimes/php.md)
- [Ruby (`ruby.md`)](./02-Linguagens-e-Runtimes/ruby.md)
- [Python / Supply Chain (`python-supply-chain.md`)](./02-Linguagens-e-Runtimes/python-supply-chain.md)
- [GnuPG / GPGME (`gnupg-gpgme.md`)](./02-Linguagens-e-Runtimes/gnupg-gpgme.md)
- [.NET / ASP.NET (`dotnet-aspnet.md`)](./02-Linguagens-e-Runtimes/dotnet-aspnet.md)
- [Ghostscript (`ghostscript.md`)](./02-Linguagens-e-Runtimes/ghostscript.md)
- [JavaScript / Node.js (`javascript-nodejs.md`)](./02-Linguagens-e-Runtimes/javascript-nodejs.md)
- [Elixir / Erlang — Hex.pm (`elixir-hex.md`)](./02-Linguagens-e-Runtimes/elixir-hex.md)
- [Erlang/OTP (`erlang-otp.md`)](./02-Linguagens-e-Runtimes/erlang-otp.md)

### 03. Bancos de Dados
- [Oracle (`oracle.md`)](./03-Bancos-de-Dados/oracle.md)
- [PostgreSQL (`postgresql.md`)](./03-Bancos-de-Dados/postgresql.md)
- [MySQL (`mysql.md`)](./03-Bancos-de-Dados/mysql.md)

### 04. Endpoints, Browsers e Mobile
- [Google Chrome (`chrome.md`)](./04-Endpoints-Browsers-e-Mobile/chrome.md)
- [Apps Android (`android-apps.md`)](./04-Endpoints-Browsers-e-Mobile/android-apps.md)
- [Apple iOS / macOS (`apple-ios-macos.md`)](./04-Endpoints-Browsers-e-Mobile/apple-ios-macos.md)
- [Windows (`windows.md`)](./04-Endpoints-Browsers-e-Mobile/windows.md)

### 05. Plataformas Corporativas e Cloud
- [Splunk (`splunk.md`)](./05-Plataformas-e-Cloud/splunk.md)
- [Apache e Atlassian (`apache-atlassian.md`)](./05-Plataformas-e-Cloud/apache-atlassian.md)
- [Microsoft Cloud e Segurança (`microsoft-cloud.md`)](./05-Plataformas-e-Cloud/microsoft-cloud.md)
- [N-able (`n-able.md`)](./05-Plataformas-e-Cloud/n-able.md)
- [ConnectWise ScreenConnect (`screenconnect.md`)](./05-Plataformas-e-Cloud/screenconnect.md)
- [VMware vCenter (`vmware.md`)](./05-Plataformas-e-Cloud/vmware.md)
- [SAP NetWeaver (`sap.md`)](./05-Plataformas-e-Cloud/sap.md)
- [WHMCS (`whmcs.md`)](./05-Plataformas-e-Cloud/whmcs.md)
- [Drupal (`drupal.md`)](./05-Plataformas-e-Cloud/drupal.md)
- [GeoServer (`geoserver.md`)](./05-Plataformas-e-Cloud/geoserver.md)
- [Mitel MiCollab (`mitel.md`)](./05-Plataformas-e-Cloud/mitel.md)
- [Vates Xen Orchestra (`vates-xen-orchestra.md`)](./05-Plataformas-e-Cloud/vates-xen-orchestra.md)
- [RabbitMQ (`rabbitmq.md`)](./05-Plataformas-e-Cloud/rabbitmq.md)

### 06. IA e Segurança
- [Governança e Riscos de IA (`governanca-e-riscos-ia.md`)](./06-IA-e-Seguranca/governanca-e-riscos-ia.md)
- [Mercado e Ferramentas (`mercado-e-ferramentas.md`)](./06-IA-e-Seguranca/mercado-e-ferramentas.md)

### 07. Ameaças, APTs e Incidentes
- [Ransomware (`ransomware.md`)](./07-Ameacas-APTs-e-Incidentes/ransomware.md)
- [APTs e Espionagem (`apts-espionagem.md`)](./07-Ameacas-APTs-e-Incidentes/apts-espionagem.md)
- [Cibercrime e Operações (`cibercrime-operacoes.md`)](./07-Ameacas-APTs-e-Incidentes/cibercrime-operacoes.md)

### 08. Gestão e Governança
- [CISO e Estratégia (`ciso-estrategia.md`)](./08-Gestao-e-Governanca/ciso-estrategia.md)

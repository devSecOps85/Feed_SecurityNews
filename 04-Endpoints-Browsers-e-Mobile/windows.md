---
tecnologia: Windows
categoria: Endpoints, Browsers e Mobile
ultima_atualizacao: 2026-12-25
tags: [endpoints-mobile, zero-day, sem-patch, rce, exploracao-ativa, cisa-kev]
---

# Windows

## 2026-12-24 — Microsoft alerta para falha sem patch na assinatura SMB (AES-GMAC) no Windows 11 e Server (CVE-2026-126983)
- **CVE / Severidade:** CVE-2026-126983 (Alta — Microsoft CVSS 7.4 Spoofing / Samba CVSS 8.1)
- **Status:** Divulgada publicamente (PoC discutida em lista do kernel Linux) / Sem patch da Microsoft
- **Resumo:** A **Microsoft** alertou (aviso `ADV260003`) para uma falha sem correção na assinatura **SMB 3.1.1** com algoritmo **AES-GMAC** afetando **Windows 11 (`23H2` a `26H2`)** e **Windows Server `2022` e `2025`** (inclusive Server Core). Ao vincular uma sessão adicional via **SMB Multichannel**, o `MessageId` — base do *nonce* AES-GMAC — é reiniciado mantendo a mesma chave de assinatura, causando reuso de *nonce* e permitindo que um interceptador recupere material criptográfico para **forjar tráfego autenticado** (ler, alterar ou apagar arquivos acessíveis à sessão sem ter conta no servidor). O **Samba** já corrigiu a falha protocolar em 10/12 (`4.25.3`, `4.24.10`, `4.23.14`) removendo o AES-GMAC; descoberta relatada com participação de Ian Bridges, Stefan Metzmacher e OpenAI Security Research (Dave Aitel).
- **Afetados / Correção:** Sem patch oficial da Microsoft até o momento. Mitigações temporárias (escolher conforme uso de **SMB sobre RDMA**): (1) **Exigir criptografia SMB** (única opção segura em sistemas **RDMA**, pois outros algoritmos de assinatura causam *Bug Check `0x27`* no Windows RDMA; requer clientes SMB 3.0+); (2) remover `AES-GMAC` da ordem de assinatura (recaindo em `AES-CMAC`, **proibido em RDMA**); ou (3) desabilitar **SMB Multichannel** (desliga SMB Direct). Restringir porta TCP `445` a segmentos confiáveis.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/microsoft-warns-of-unpatched-smb-flaw.html) (24/12/2026), [SecurityWeek](https://www.securityweek.com/in-other-news-rsa-quantum-research-polish-energy-firms-hacked-unpatched-windows-smb-flaw/) (25/12/2026), Microsoft (`ADV260003`), Samba

## 2026-12-09 — IIS2Bleed (CVE-2026-145705): falha no HTTP.sys entra no CISA KEV sob exploração ativa
- **CVE / Severidade:** CVE-2026-145705 (Alta / CVSS 7.5 — Crítica em cadeia)
- **Status:** Exploração ativa / CISA KEV (BOD 26-04 — prazo 19/12/2026) / PoC pública / Patch disponível (dezembro/2026)
- **Resumo:** Pesquisadores da HWG Sababa e Equixly demonstraram que a falha de leitura fora dos limites (**IIS2Bleed**) no driver de kernel `HTTP.sys` (ao processar requisições *range* HTTP/2 e HTTP/3) permite vazar memória do heap do IIS, expondo `web.config`, *connection strings* e a chave criptográfica **`machineKey`** do ASP.NET — possibilitando forjar tokens ViewState e obter **RCE sem autenticação**. Após sondagens iniciais (ConnectWise) e relatos do Health-ISAC desde 11/12, a **Microsoft** confirmou oficialmente em 16/12 evidências confiáveis de exploração ativa, e a **CISA** adicionou a falha ao catálogo **KEV** (com prazo até 19/12/2026). A **Lupovis** também observou operadores acoplando o exploit do `IIS2Bleed` a ataques em massa de `NemesIIS` contra **60.488 servidores web** e contra servidores internos de uma instituição financeira para extrair `web.config` e `machineKey`.
- **Afetados / Correção:** Aplicar imediatamente os patches de dezembro/2026 do Windows (`HTTP.sys`) e do .NET Framework (para `NemesIIS`), restringir acesso a servidores IIS e rotacionar `machineKey` e segredos caso haja suspeita de exposição (mitigação temporária: desabilitar HTTP/2 e HTTP/3 no `HTTP.sys`, avaliando impacto em apps dependentes).
- **Fontes:** The Hacker News (09/12/2026, 12/12/2026 e [17/12/2026](https://thehackernews.com/2026/12/threatsday-18-second-account-hijack-ai.html)), [SecurityWeek](https://www.securityweek.com/microsoft-flags-in-the-wild-exploitation-of-iis2bleed-vulnerability/) (17/12/2026), Microsoft, CISA KEV, CERT-EU, Lupovis

## 2026-12-08 — Patch Tuesday de dezembro/2026 corrige ~1.300 falhas (sem patch para o zero-day do Exchange)
- **CVE / Severidade:** ~1.300 CVEs (100+ Críticas, incluindo `CVE-2026-135312` no Narrador e `CVE-2026-20961` no Entra Connect)
- **Status:** Patch disponível (exceto Exchange `CVE-2026-145693`, que segue com mitigação temporária)
- **Resumo:** A Microsoft liberou o último Patch Tuesday de 2026 corrigindo cerca de 1.300 vulnerabilidades (800+ no Windows, além de Office, SQL Server e ferramentas de desenvolvimento), incluindo a falha pública de bypass na tela de bloqueio via Narrador (`CVE-2026-135312`) e escalonamento de privilégios no Entra Connect (`CVE-2026-20961`). O zero-day do Exchange Server (`CVE-2026-145693`) ainda não recebeu patch permanente.
- **Afetados / Correção:** Aplicar as atualizações cumulativas de dezembro/2026 via Windows Update / WSUS.
- **Fontes:** SecurityWeek (08/12/2026), BleepingComputer

## 2026-11-24 — Alteração de 1 bit em arquivos .NET burlou o Windows Code Integrity (Project Zero)
- **CVE / Severidade:** CVE-2026-108398 (Windows Code Integrity / UMCI) e CVE-2026-87268 (Oracle VirtualBox)
- **Status:** Patch disponível (outubro e setembro de 2026)
- **Resumo:** James Forshaw (Google Project Zero) detalhou como limpar um único bit no cabeçalho COFF (`IMAGE_FILE_EXECUTABLE_IMAGE`) de um binário **.NET Framework 4** fazia o mapeamento padrão de imagem falhar e acionar um *fallback* em memória que ignorava as verificações do **Windows Code Integrity (UMCI)**. Uma lógica semelhante permitia executar código em processos protegidos do Oracle VirtualBox no Windows.
- **Afetados / Correção:** Corrigido pela Microsoft em outubro de 2026 (`CVE-2026-108398`) e pela Oracle em setembro de 2026 (`CVE-2026-87268`).
- **Fontes:** The Hacker News (24/11/2026), Google Project Zero

## 2026-11-20 — Zero-day FastUnlock permite executar programas a partir da tela de bloqueio (CVE-2026-135312 — corrigida)
- **CVE / Severidade:** `CVE-2026-135312`
- **Status:** PoC pública / **Patch disponível** (Patch Tuesday de dezembro/2026 — `KB5135566+`, auditado em 25/12/2026)
- **Resumo:** O pesquisador Abdelhamid Naceri divulgou a técnica **FastUnlock**, que afeta o Windows 11 (incluindo 26H2 com atualizações de novembro de 2026). Com acesso físico a um PC bloqueado com conta Microsoft vinculada, o atacante aciona o **Narrador** pela tela de login ("Esqueci meu PIN") e navega até as Configurações para executar programas (ex.: via USB) no contexto limitado `WsiAccount`, podendo encadear falhas de LPE (como *SignDrop*) enquanto o BitLocker já está descriptografado.
- **Afetados / Correção:** **Corrigida pela Microsoft no Patch Tuesday de 08/12/2026** (`CVE-2026-135312`, `KB5135566` e cumulativas posteriores). Garantir atualização do Windows 11 além da linha de base de dezembro/2026 e manter restrições de portas USB / acessibilidade na tela de bloqueio em notebooks corporativos.
- **Fontes:** The Hacker News (20/11/2026)

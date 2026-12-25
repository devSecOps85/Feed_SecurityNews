---
tecnologia: APTs e Espionagem
categoria: Ameaças, APTs e Incidentes
ultima_atualizacao: 2026-12-25
tags: [ameacas-incidentes, zero-day, exploracao-ativa, supply-chain, apt, ia, vazamento, cisa-kev]
---

# APTs e Espionagem

## 2026-12-25 — Suspeita de espionagem estatal chinesa sequestra linha confidencial no Signal do The Intercept
- **Tipo:** APT / Espionagem Cibernética e Imprensa (China / The Intercept / Signal — Hewa Network)
- **Resumo:** Investigações destacadas pela **Hewa Network** apontam que atores estatais supostamente ligados à **China** sequestraram o nome de usuário do **Signal** utilizado pelo veículo jornalístico norte-americano **The Intercept** para receber denúncias confidenciais (*tip line*). Os invasores passaram a interagir com contatos fingindo ser jornalistas em busca de documentos de inteligência; a troca de mensagens durante o período de controle permitiu aos pesquisadores observar horários regulares de expediente e inferir o fuso horário dos operadores.
- **Fontes:** [SecurityWeek — In Other News](https://www.securityweek.com/in-other-news-rsa-quantum-research-polish-energy-firms-hacked-unpatched-windows-smb-flaw/) (25/12/2026), Hewa Network

## 2026-12-25 — Grupo Lazarus reescreve backdoor BLINDINGCAN com X25519/ChaCha20 e módulos para roubar senhas do Chrome e Edge
- **Tipo:** APT / Espionagem Cibernética e Malware (Coreia do Norte — Lazarus / Gen Threat Labs)
- **Resumo:** Pesquisadores da **Gen Threat Labs (Gen Digital)** identificaram uma nova geração do backdoor **BLINDINGCAN** implantada pelo grupo norte-coreano **Lazarus** (*Hidden Cobra*, ligado historicamente à campanha *Operation Dream Job*) contra um alvo no **Japão** em novembro de 2026. Embora preserve comandos e formatos de resposta anteriores, o núcleo foi reescrito do zero para evadir detecções: passa a usar acordo de chaves **X25519**, criptografia **ChaCha20**, compressão **LZMA**, transporte HTTPS POST via **`libcurl`**, chamadas de sistema indiretas (*indirect syscalls*) e arquitetura modular baseada em plugins. A cadeia quase completa capturada inclui *stager* em serviço executado dentro de processos legítimos como `svchost.exe`, múltiplos carregadores via *DLL sideloading* e plugins dedicados a extrair e decriptar senhas e segredos salvos no **Google Chrome** e **Microsoft Edge**.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/lazarus-deploys-rewritten-blindingcan.html) (25/12/2026), Gen Threat Labs

## 2026-12-23 — Campanha assistida por IA (ARTEX e Hermes) mira mais de 130 organizações aeroespaciais e de defesa nos EUA e Europa
- **Tipo:** APT / Espionagem e Ameaças com IA (Hunt.io / ARTEX / Hermes)
- **Resumo:** A **Hunt.io** revelou uma campanha operada entre outubro e novembro por atores de língua chinesa (evidenciada por scripts, documentação e arquivos operacionais em quatro servidores expostos contendo ~30 mil arquivos) que empregou pipelines dos frameworks agênticos **ARTEX** (sobre **DeepSeek**) e **Hermes** (sobre **DeepSeek** e **Grok**) contra **mais de 130 organizações** aeroespaciais e de defesa dos EUA e Europa — incluindo fornecedores de armas, *think tanks* e menções em script a Collins Aerospace, RTX, Raytheon e UTC. Os agentes varreram ~320 servidores **JFrog Artifactory** obtendo acesso administrativo em **138 instâncias** (com RCE em dezenas delas, inclusive fabricante aeroespacial europeu), enumeraram 457 ativos de empresa de medição de rede e sondaram plataformas de IA em **três laboratórios nacionais dos EUA** (achando duas instâncias expostas de Open WebUI) além do assistente de IA interno de uma grande contratante de defesa norte-americana.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/ai-assisted-campaign-targets-aerospace-and-defense-firms-in-us-europe/) (23/12/2026), Hunt.io

## 2026-12-21 — Grupo chinês Silver Fox expande ataques à Belarus com ValleyRAT via phishing no Telegram e ISOs
- **Tipo:** APT / Espionagem Cibernética e Phishing (Silver Fox / ValleyRAT — Kaspersky / Palo Alto Unit 42)
- **Resumo:** A **Kaspersky** observou em out/2026 o grupo de língua chinesa **Silver Fox** (antes concentrado na Ásia e Rússia) expandir operações para **Belarus** usando mensagens falsas de ordem de compra no **Telegram** com arquivos ZIP/LNK que executam PowerShell ofuscado (`Yonhu-55.zip` em `82.23.246[.]75`). A cadeia abusa de *DLL sideloading* em binários legítimos da Tonghuashun (`chgport.exe` -> `LoggerCollector.dll` -> shellcode `BBC.bin`/`PW.bin` -> `myABC.dll` em `137.220.155[.]23` -> módulo central `myDCB.dll` do **ValleyRAT / Winos 4.0**) e VMware Tools (`vmtoolsd.exe` -> `gmodule-2.0.dll` para persistência no Registro). Paralelamente, a **Unit 42** detectou entre 08 e 09/12/2026 imagens **ISO** entregues via web messaging com `VSPMsg.dll` trojanizada que adicionam *staging* em **contratos inteligentes Polygon**, cifragem Salsa20 e rotação via **DoH**.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/suspected-silver-fox-hackers-target.html) (21/12/2026), Kaspersky, Palo Alto Networks Unit 42

## 2026-12-21 — FBI expõe empresa falsa norte-coreana CITA Lab ligada ao roubo de US$ 6,3 bi na Binance; OtterCandy e UAT-12643 avançam
- **Tipo:** APT / Engenharia Social e Espionagem Financeira (Coreia do Norte — FBI / Security Alliance / Cisco Talos)
- **Resumo:** O **FBI** alertou que o grupo norte-coreano **TraderTraitor** (*Jade Sleet* / *Slow Pisces* / *UNC4899*) operou entre jul–out/2026 a empresa fictícia **CITA Lab** (`citalab[.]com`, `git.citalab[.]com`, `.net`, além de presença no evento TOKEN2049, e domínios correlatos `bitfit[.]io` e `oddium[.]io`) para atrair engenheiros DevOps/Terraform em falsas entrevistas e testes de código, vetor apontado pela Bloomberg como origem do roubo recorde de **US$ 6,3 bilhões da Binance** em out/2026. Em paralelo, o grupo **Contagious Interview** (*WaterPlum*) abusa de *clean filters* em `.git/config` — disparando malware mesmo com comandos somente leitura como `git status` — e de iscas **ClickFix** (via `ErrTraffic`) para entregar o stealer/RAT Node.js **OtterCandy** (via contrato Polygon / *EtherHiding* no macOS) e DLL lateral em Notepad++ (`ygehmwo.dll` via `licensecheckmax[.]com` e fallback no GitHub no Windows). A **Cisco Talos** também detalhou o grupo **UAT-12643** (ligado ao *UNK_DeadDrop*) visando usuários de cripto, jogos e VoIP na Europa (incluindo iscas em português) com **Overlord RAT** (C2 via memos da Solana), o stealer **Good Game** e um sequestrador de área de transferência.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/fbi-exposes-north-korea-linked-fake.html) (21/12/2026), FBI, Security Alliance, Cisco Talos

## 2026-12-19 — Russo é condenado a 8 anos e 4 meses nos EUA por ataques do grupo Sector16 a sistemas ICS/SCADA
- **Tipo:** APT / Decisão Judicial e Infraestrutura Crítica (DOJ / Sector16)
- **Resumo:** O cidadão russo **Artem Vladimirovich Revenskii** (31 anos, preso na República Dominicana em nov/2025 e conhecido como *Digit*/*Digits*) foi condenado nos EUA a **8 anos e 4 meses de prisão** após se declarar culpado por conspirar em 2025 com o grupo patrocinado pelo governo russo **Sector16** (ligado ao *Z-Pentest* / *CARR*) para invadir sistemas **ICS e SCADA** de petróleo, gás e energia nos EUA (4 a 7 sistemas, incluindo Dakota do Norte e acesso temporário à maior plataforma petrolífera do país), Ucrânia (usina de gás em Poltava, postos em Kiev e rede elétrica), França, Alemanha e Letônia. Ele também financiou ataques contra a Ucrânia e operou esquema paralelo de fraude em reservas de hotéis com malware (visando US$ 150 mil+).
- **Fontes:** [SecurityWeek](https://www.securityweek.com/russian-jailed-in-us-for-role-in-ics-hacking-spree/) (19/12/2026), DOJ

## 2026-12-18 — Campanha atribuída ao Irã usa páginas falsas do Atlantic Council e CBS News para entregar backdoors macOS/Windows
- **Tipo:** APT / Espionagem Cibernética (Irã / Iru)
- **Resumo:** Pesquisadores da **Iru** revelaram uma campanha de espionagem atribuída ao **Irã** (ativa desde julho/2026, com infraestrutura registrada antes dos ataques EUA-Israel ao Irã e semelhança de uso de **.NET Native AOT** com o cluster *Cavern Manticore*) mirando pesquisadores de *think tanks*, ex-autoridades e analistas de política externa. Os portais falsos `meet.atlanticcouncil[.]co` (usando verificação falsa do Cloudflare no estilo **ClickFix**) e `cbsnews[.]date` entregam o pacote `RandApp` e o backdoor **DotNetAgent** (`com.updatechecker.myrandapp`) no **macOS**, além de um backdoor C++ distinto (`umpdc.dll`) no **Windows** persistido via sequestro COM com `DataExchangeHost.exe`.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/suspected-iranian-hackers-use-fake.html) (18/12/2026), [SecurityWeek](https://www.securityweek.com/in-other-news-deloitte-breach-affects-390k-googles-gemini-titanium-record-crypto-theft/) (18/12/2026), Iru

## 2026-12-17 — Grupo hack-for-hire TA393 mira setores estratégicos do Golfo com phishing multiplataforma e EvilGinx
- **Tipo:** APT / Espionagem e Hack-for-Hire (TA393 / Proofpoint)
- **Resumo:** A **Proofpoint** expôs a operação **TA393** (cluster suspeito de *hack-for-hire* com sobreposição ao **Bahamut**, distinto do Bitter/TA397), que entre novembro/2025 e setembro/2026 mirou governos, fundos soberanos, setor de energia e consultorias nos **Emirados Árabes Unidos** e **Arábia Saudita**. Combinando contatos prévios no WhatsApp/SMS e e-mails com *geofencing* e *open redirects*, o grupo usa **EvilGinx** para roubar credenciais Microsoft em tempo real, páginas falsas para contas Apple e QR codes maliciosos de pareamento de dispositivos no **Signal**.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/suspected-hack-for-hire-group-targets.html) (17/12/2026), Proofpoint

## 2026-12-16 — Novo wiper UEFI em Rust chamado RandReaper mira empresa israelense ligada ao setor de defesa
- **Tipo:** APT / Malware Destrutivo (Rusty Boots / Irã — ESET)
- **Resumo:** A **ESET** revelou que um grupo alinhado ao Irã rastreado como **Rusty Boots** utilizou um *wiper* UEFI escrito em Rust chamado **RandReaper** contra uma empresa israelense de manufatura e construção com vínculos militares (ataque ocorrido no fim de março de 2026). Em sistemas BIOS legado, o instalador sobrescreve o disco físico (`\\.\PhysicalDrive0`) e o MBR com mensagem de destruição; em máquinas **UEFI**, implanta o binário RandReaper para sobrescrever todos os dispositivos de bloco usando números aleatórios via instrução `RDRAND` da CPU e altera o papel de parede com aviso em hebraico. Embora não assinado — sendo bloqueado se o **UEFI Secure Boot** estiver ativo —, o caso evidencia ataques destrutivos de pré-boot mesmo por operadores menos sofisticados.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/new-randreaper-uefi-wiper-targets.html) (16/12/2026), ESET

## 2026-12-14 — Investigação expõe Kryptos Logic como fornecedora de zero-days para o spyware Predator
- **CVE / Severidade:** `CVE-2022-32793`, `CVE-2022-26771` (Apple GPU / IOSurfaceAccelerator) e `CVE-2024-3157` (Chromium Compositing), além de `CVE-2023-4762`, `CVE-2024-4671` (APT29) e `CVE-2024-5436` (*ToughBrass*)
- **Tipo:** Spyware Mercenário / Cadeia de Exploits (Amnesty International / Lighthouse Reports / CISA KEV)
- **Resumo:** O relatório investigativo *"Hidden Exploits"* (**Amnesty International** e **Lighthouse Reports**) identificou a empresa norte-americana **Kryptos Logic** como fornecedora de exploits *zero-day* utilizados pelo spyware **Predator** (Intellexa) em ataques contra jornalistas, opositores e sociedade civil entre 2021 e 2024 (incluindo Grécia, Egito e Angola), e apontou a britânica Claritas Insight Services (*ToughBrass*, ligada a `CVE-2024-5436`). Em **17–18/12/2026**, a **CISA** incluiu no catálogo **KEV** as falhas `CVE-2022-32793`, `CVE-2022-26771` e `CVE-2024-3157` após as revelações ligarem a Kryptos Logic aos frameworks `Exploitium`/`chopin` (também visto em ataques do grupo russo **APT29** via `CVE-2024-4671`) e ao kit `Primus`/`Coruna` (L3Harris Trenchant) e `DarkSword` (inclusive versão para iOS 26).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/researchers-identify-kryptos-logic-as.html) (14/12/2026 e [18/12/2026](https://thehackernews.com/2026/12/cisa-flags-21-flaws-under-active-attack.html)), Amnesty International, CISA KEV

## 2026-12-14 — Grupo chinês StormBamboo usa iscas das enchentes Nepal-Tibete em phishing com Sliver contra mais de 200 alvos
- **Tipo:** APT / Espionagem Cibernética (StormBamboo / Evasive Panda / Volexity)
- **Resumo:** A **Volexity** revelou que o grupo chinês **StormBamboo** (também rastreado como Evasive Panda / Bronze Highland) realizou campanha de *spear-phishing* contra **mais de 200 alvos** (organizações tibetanas, nepalesas e internacionais) usando como isca as enchentes de agosto/2026 na fronteira Nepal-Tibete. Abusando de contas governamentais comprometidas e sites indianos invadidos, os arquivos maliciosos (`.tar.gz` / `.zip`) executavam o *loader* **HEADACHE** para implantar o framework C2 **Sliver**.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/china-linked-hackers-use-nepal-tibet.html) (13/12/2026), Volexity

## 2026-12-14 — Reino Unido responsabiliza Rússia (FSB Centro 16) por ciberataque ao setor de energia britânico em junho
- **Tipo:** APT / Atribuição Estatal e Sanções (Reino Unido / Rússia)
- **Resumo:** O primeiro-ministro britânico **Andy Burnham** atribuiu oficialmente à unidade **Centro 16 do FSB** russo o ciberataque ocorrido em junho de 2026 contra o setor de energia do Reino Unido — operação que teve impacto limitado e não interrompeu o fornecimento elétrico, mas marcou a primeira acusação formal de ataque cibernético ofensivo russo contra infraestrutura britânica. O governo do Reino Unido impôs sanções e congelamento de ativos contra o FSB Centro 16, também ligado ao ataque à rede elétrica da Polônia em dezembro de 2025.
- **Fontes:** SecurityWeek (14/12/2026), GOV.UK, The Guardian

## 2026-12-12 — Microsoft detalha backdoor ShadowWraith do grupo Turla que compila e executa C# diretamente em memória
- **Tipo:** APT / Espionagem Cibernética (Turla / Secret Blizzard / Storm-2453)
- **Resumo:** A **Microsoft** detalhou o **ShadowWraith**, um backdoor Windows .NET de 64 bits atribuído com confiança moderada ao subcluster **Storm-2453** (vinculado ao grupo russo **Turla / Secret Blizzard** / FSB Centro 16). Sem lógica fixa no binário, o implante recebe código-fonte C# sob demanda ou como módulos persistentes residentes em memória, compilando-os e executando-os dinamicamente; sua comunicação C2 usa chaves AES de 32 bytes por mensagem encapsuladas em RSA. O relatório também associou ao grupo os utilitários **FrostyStash** e **FrostyMorph** contra alvos governamentais, diplomáticos e de defesa.
- **Fontes:** The Hacker News (12/12/2026), Microsoft

## 2026-12-11 — Grupo chinês Plume Castle explorou zero-day no SharePoint (CVE-2026-56164) e implantou bootkit FLASHHILL em NetScaler
- **CVE / Severidade:** CVE-2026-56164 (Bypass de autenticação no Microsoft SharePoint Server)
- **Tipo:** APT / Espionagem Cibernética (Plume Castle / UNC6851 / Storm-2562)
- **Resumo:** A **GTIG / Mandiant** revelou que o grupo chinês **Plume Castle** explorou a falha `CVE-2026-56164` no **Microsoft SharePoint Server** dois meses antes do patch de julho/2026 para executar código em memória (`w3wp.exe`), mirando setores aeroespacial e de telecomunicações na América do Norte e Europa. Em appliances **Citrix NetScaler**, o grupo implantou o bootkit **FLASHHILL** no bootloader FreeBSD (que sobrevive a reinicializações e upgrades de firmware) e usou o framework *fileless* **COLDSTART** para roubar chaves criptográficas do ASP.NET/SharePoint.
- **Fontes:** Google Threat Intelligence Group / Mandiant (10/12/2026), The Hacker News (11/12/2026)

## 2026-12-07 — Primeiro-ministro da Polônia revela que NSO Group tinha acesso total aos dados coletados via Pegasus
- **Tipo:** Espionagem Estatal / Spyware (NSO Group / Pegasus)
- **Resumo:** O primeiro-ministro polonês **Donald Tusk** revelou que análises forenses da agência de segurança interna (ABW) comprovaram que a **NSO Group** tinha acesso completo aos dados privados coletados pelo governo anterior da Polônia (~600 alvos entre 2017 e 2022) por meio do spyware **Pegasus**, com tráfego roteado por servidores estrangeiros controlados pela fabricante — contradizendo alegações da empresa de que não possuía visibilidade sobre os dados dos clientes.
- **Fontes:** The Hacker News (07/12/2026), The Record

## 2026-12-07 — Grupo APT Patchwork ataca 123 organizações em campanhas de espionagem com backdoor BADNEWS
- **Tipo:** APT / Espionagem Cibernética (Patchwork / Dropping Elephant)
- **Resumo:** A **Group-IB** descobriu workspaces operacionais expostos do grupo APT **Patchwork** (nexo indiano), revelando ataques contra **123 organizações** no Paquistão (governo e telecom/ISPs), China (academia, aeroespacial e energia) e Sri Lanka (militar). As invasões usavam *spear-phishing* a partir de contas comprometidas com arquivos RAR protegidos por senha e `.LNK` maliciosos, implantando o backdoor **BADNEWS** via *DLL side-loading*.
- **Fontes:** The Hacker News (07/12/2026), Group-IB

## 2026-12-05 — Atacantes miram Rússia e Belarus com backdoor EAGERBEE e plugin espião HiveMind de 52 comandos
- **Tipo:** APT / Espionagem Cibernética (EAGERBEE / HiveMind)
- **Resumo:** A **Kaspersky** detalhou o uso do backdoor **EAGERBEE** (operado por atores de língua chinesa como *CoughingDown*) contra órgãos governamentais, instituições científicas e empresas na **Rússia e Belarus** desde 2022. Desde julho de 2024, os invasores implantam o plugin modular **HiveMind** totalmente em memória dentro do `svchost.exe`, oferecendo **52 comandos** para exfiltração lenta, proxy SOCKS, captura de certificados Windows e execução de shell.
- **Fontes:** The Hacker News (05/12/2026), Kaspersky / Securelist, The Record

## 2026-12-03 — Histórico público do GitHub expõe dois anos de ordens de espionagem chinesa (Bronze Sandcastle)
- **Tipo:** APT / Espionagem Cibernética (Bronze Sandcastle / Operation ShadowCloud)
- **Resumo:** A **Apiiro** analisou o histórico de commits de dois repositórios públicos do GitHub usados pelo backdoor **GitDoor** (campanha *Operation ShadowCloud* / *Bronze Sandcastle*), decodificando **mais de 80 mil comandos** emitidos ao longo de dois anos contra organizações em 23 países na Ásia e África. Embora os atacantes apagassem os comandos horas depois, o histórico do Git preservou todas as ordens.
- **Fontes:** SecurityWeek (03/12/2026), Apiiro

## 2026-12-01 — Governo do Canadá sofre invasão em sistema de licenças militares (NEXCOL) com suspeita de IA
- **Tipo:** Incidente / Espionagem Cibernética (Governo do Canadá)
- **Resumo:** O governo canadense revelou uma invasão descoberta em 25/11 no portal **NEXCOL** (licenças de exportação militar e estratégica), após semanas de atividade não autorizada em redes federais com suspeita de uso de **ferramentas de IA**. Cerca de **125 mil arquivos** comerciais e militares foram comprometidos; o portal foi restaurado em 28/11 após aplicação de patches.
- **Fontes:** The Hacker News (01/12/2026), SecurityWeek (01/12/2026), Governo do Canadá

## 2026-12-01 — Hackers invadem plataforma Cloud One da Força Aérea dos EUA
- **Tipo:** Incidente de Segurança (Defesa — EUA)
- **Resumo:** Invasores exploraram uma vulnerabilidade de software para acessar o plano de controle do **Cloud One**, plataforma centralizada em nuvem da **Força Aérea dos EUA** (Microsoft, AWS, Oracle e Google), descoberta durante uma atualização. O Pentágono acionou o *Cyber Defense Command* e afirmou que sistemas classificados e críticos de missão não foram afetados, embora migrações e updates tenham sido pausados.
- **Fontes:** SecurityWeek (01/12/2026), The Guardian

## 2026-12-01 — Spyware Windows Protopterus mira familiares de presos políticos no Azerbaijão
- **Tipo:** Spyware / Repressão Transnacional (Protopterus)
- **Resumo:** Investigação conjunta da **Access Now**, **Citizen Lab** e **Qurium** expôs o spyware Windows **Protopterus**, atribuído a atores ligados ao Azerbaijão. Por meio de *spear-phishing* se passando por ONGs (como CPJ) e sites comprometidos, o malware registra teclas (*keylogger*), captura telas e grava áudio de cônjuges de presos políticos e ativistas.
- **Fontes:** The Hacker News (01/12/2026), Access Now, The Record

## 2026-11-28 — Grupo ligado ao Vietnã (WeaveLotus / RedOps) espiona governos do Sudeste Asiático
- **Tipo:** APT / Espionagem Cibernética (WeaveLotus)
- **Resumo:** Pesquisadores detalharam o conjunto de intrusão **WeaveLotus** (campanha **RedOps**), ligado ao Vietnã, mirando organizações militares, governamentais e legislativas na **Tailândia**, **Filipinas** e **Indonésia** em busca de inteligência sobre o **Mar da China Meridional**. Os invasores exploram falhas em apps open-source (GeoServer, JasperReports, osTicket, Laravel debug) e credenciais padrão, usando túneis SSH reversos para exfiltrar gigabytes de documentos.
- **Fontes:** The Hacker News (28/11/2026), SOCRadar

## 2026-11-27 — Campanha norte-coreana PolinRider envenena mais de 7.600 repositórios no GitHub com loader Python
- **Tipo:** APT / Cadeia de Suprimentos (Coreia do Norte / PolinRider)
- **Resumo:** A campanha **PolinRider** (ligada à Coreia do Norte / Lazarus) comprometeu mais de **7.600 repositórios no GitHub**, plantando um *loader* em **Python** (além de gatilhos em `.vscode/tasks.json` e componentes Node.js) que lê transações na blockchain Ethereum para obter instruções de C2 e entregar payloads de roubo de credenciais, usando *force-push* no Git para ocultar rastros.
- **Fontes:** The Hacker News (27/11/2026)

## 2026-11-21 — Agentes de IA ligados à China descobrem zero-day no MONAI Label e obtêm acesso root em universidade
- **CVE / Severidade:** CVE-2026-133968 (Crítica — MONAI Label `<= 0.8.5`)
- **Status:** Exploração ativa (zero-day) / Correção mesclada no repositório (sem pacote formal lançado)
- **Resumo:** Segundo a Amazon Threat Intelligence, supostos atacantes ligados à China usaram agentes de IA autônomos (orquestrados em servidor **Cairn** exposto) para descobrir e explorar, em cerca de 11 minutos, um zero-day de *directory traversal* via upload no servidor de imagens médicas **MONAI Label**, obtendo acesso `root` em um servidor universitário no Leste Asiático entre 8 e 10 de setembro de 2026.
- **Fontes:** The Hacker News (21/11/2026), Amazon Threat Intelligence, VentureBeat

## 2026-11-20 — Comissão Europeia confirma ciberataque assistido por IA (ARTEX) e vazamento na plataforma EU Academy
- **Tipo:** Incidente / Ameaças com IA / Violação de Dados
- **Resumo:** A **Comissão Europeia** confirmou que um ciberataque detectado em 22 de outubro envolveu o framework de IA **ARTEX** (segundo o CERT-EU) e manteve sistemas internos críticos fora do ar por mais de 10 dias (**Sysper**, **MyPMO** e sistemas de tradução). Em atualização de 24/11, a investigação confirmou um **vazamento de dados** na plataforma de ensino **EU Academy**, expondo nomes e e-mails de usuários externos (acesso público suspenso e autoridade EDPS notificada).
- **Fontes:** SecurityWeek (20 e 24/11/2026)

## 2026-11-19 — APT russo Star Blizzard se passa por funcionário de empresa invadida para atacar organização nos EUA
- **Tipo:** APT / Espionagem Cibernética (Star Blizzard / FSB)
- **Resumo:** O grupo russo **Star Blizzard** (também conhecido como Cold River / Callisto / UNC4057), ligado ao FSB, reutilizou organogramas, diretórios de contatos e dados roubados de uma vítima anterior (invadida no fim de 2025) para se passar por funcionários legítimos em aplicativos de mensagens criptografadas e enviar links maliciosos voltados ao roubo de credenciais Microsoft e tokens de autenticação de outra organização americana.
- **Fontes:** SecurityWeek (19/11/2026)

## 2026-11-17 — Campanha Operation ShadowCloud usa backdoors GitDoor e GraphDoor via GitHub e SharePoint
- **Tipo:** APT / Espionagem Cibernética (Operation ShadowCloud)
- **Resumo:** Pesquisadores da Kaspersky revelaram a campanha **Operation ShadowCloud**, mirando setores governamentais na Ásia e na África. Os atacantes abusam do **MeshCentral Agent** para carregar DLLs via *sideloading* e implantam os backdoors modulares **GitDoor** (C2 via issues/repositórios do GitHub) e **GraphDoor** (C2 via Microsoft Graph API/SharePoint e Ably), camuflando o tráfego em serviços legítimos.
- **Fontes:** The Hacker News (17/11/2026), Kaspersky

## 2026-11-16 — Grupo BO Team explora Log4Shell no VMware vCenter e compromete servidor de assinatura de código russo
- **Tipo:** APT / Cadeia de Suprimentos (BO Team)
- **Resumo:** O grupo ucraniano **BO Team** (também rastreado como Black Owl / Hoody Hyena) explorou a vulnerabilidade **Log4Shell** (`CVE-2021-44228`) em um servidor **VMware vCenter** desatualizado de uma desenvolvedora de software russa. Os atacantes mantiveram acesso por meses, movimentaram-se lateralmente por ambientes Windows/Linux, comprometeram pipelines de CI/CD e alcançaram o servidor de assinatura de código da empresa, gerando risco de ataque à cadeia de suprimentos (sem confirmação pública de distribuição de binários adulterados).
- **Fontes:** The Hacker News (16/11/2026), Kaspersky ICS CERT

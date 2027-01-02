---
tecnologia: Cibercrime e Extorsão
categoria: Ameaças, APTs e Incidentes
ultima_atualizacao: 2027-01-02
tags: [ameacas-incidentes, exploracao-ativa, rce, ia, vazamento]
---

# Cibercrime e Extorsão

## 2027-01-02 — Invasão à Alby drena bitcoins de carteiras Cloud e leva empresa a pedir desligamento de Alby Hubs self-hosted vinculados
- **Tipo:** Cibercrime / Criptoativos e Lightning Network (Alby / Alby Cloud / Alby Hub)
- **Resumo:** A provedora de carteiras Bitcoin Lightning **Alby** confirmou que invasores comprometeram sua infraestrutura e drenaram fundos de clientes do serviço hospedado **Alby Cloud** — análises *on-chain* apontam centenas de varreduras e fechamentos de canais Lightning desde o fim de 01/01 somando cerca de **3,2 a 4,3+ BTC** (mais de **US$ 150–204 mil**). A empresa tirou do ar seu painel, APIs, relay e instâncias hospedadas do **Alby Hub**.
- **Afetados / Correção:** Como precaução imediata, quem opera um **Alby Hub *self-hosted*** vinculado a uma conta web da Alby (ex.: via *Nostr Wallet Connect*) deve **desligar temporariamente a carteira** até o esclarecimento completo do vetor de ataque e atentar para golpes de falsa recuperação.
- **Fontes:** [The Hacker News](https://thehackernews.com/2027/01/alby-confirms-bitcoin-theft-from-cloud.html) (02/01/2027), Alby

## 2027-01-02 — Campanha automatizada com IA coleta mais de 23.900 tokens do WhatsApp Business para golpes em conversas reais
- **Tipo:** Cibercrime / Engenharia Social e Abuso de APIs (WhatsApp Business / CloudSEK)
- **Resumo:** A **CloudSEK** revelou uma campanha em andamento operada de forma coordenada por **agentes de IA** que coletou **23.926+ tokens de acesso do WhatsApp Business** em mais de **55 provedores de solução (*BSPs*)**, expondo acima de **16.000 organizações** (bancos, varejistas e órgãos governamentais). Embora a infraestrutura central do WhatsApp **não** tenha sido violada, tokens obtidos via parceiros comprometidos ou exposições externas permitem que atacantes enviem mensagens fraudulentas dentro da **conversa já existente** da vítima sob o nome e selo verificado da instituição real.
- **Afetados / Correção:** Organizações que utilizam APIs do WhatsApp Business via BSPs devem auditar e rotacionar tokens de acesso, restringir permissões e monitorar disparos anômalos nas contas comerciais.
- **Fontes:** [The Hacker News](https://thehackernews.com/2027/01/hackers-harvest-23900-whatsapp-business.html) (02/01/2027), CloudSEK

## 2027-01-01 — Rede descentralizada de IA Bittensor sofre desvio de ~US$ 36–39 milhões via falha em biblioteca RISC Zero
- **Tipo:** Cibercrime / Criptoativos e Migração Pós-Quântica (Bittensor / RISC Zero)
- **Resumo:** Em 30/12/2026, a rede descentralizada de IA **Bittensor** sofreu um ataque que drenou cerca de **229 mil tokens TAO** (avaliados entre **US$ 36 milhões e US$ 39 milhões**). Os atacantes exploraram uma vulnerabilidade em uma biblioteca de terceiros da **RISC Zero** utilizada durante processo de migração pós-quântica para verificação de propriedade de carteiras, permitindo falsificar autorizações e esvaziar fundos.
- **Fontes:** [The Hacker News — ThreatsDay](https://thehackernews.com/2027/01/threatsday-fbi-data-breach-record.html) (31/12/2026), Cointelegraph, PYMNTS

## 2026-12-25 — Operação HAECHI-VII (INTERPOL) identifica 5.760 suspeitos e apreende ~US$ 142 milhões contra fraudes financeiras digitais
- **Tipo:** Cibercrime / Operação Policial Internacional (INTERPOL / KNPA — HAECHI-VII)
- **Resumo:** Coordenada pela **INTERPOL** entre julho e novembro de 2026 em **48 jurisdições** com apoio da Agência Nacional de Polícia da Coreia (**KNPA**), a **Operação HAECHI-VII** identificou **5.760 suspeitos** e apreendeu cerca de **US$ 142 milhões** (sendo ~US$ 132 milhões em moeda fiduciária, ~US$ 8 milhões em criptoativos e ~US$ 2 milhões em bens físicos). A ação bloqueou aproximadamente **163 mil contas bancárias** e congelou **50 carteiras virtuais** associadas a *voice phishing*, golpes românticos, sextorsão, fraudes de investimento, BEC, fraudes em e-commerce e lavagem ligada a apostas ilegais, com apoio dos mecanismos *Silver Notices* e **I-GRIP**.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/interpol-led-cyber-fraud-operation.html) (25/12/2026), INTERPOL, Infosecurity Magazine

## 2026-12-22 — Novo kit AitM Demon Cookies burla MFA no Microsoft 365; NovaTokens (IA) e JuggedSMS expandem PhaaS e vishing bancário
- **Tipo:** Cibercrime / Phishing AitM e Vishing (ZeroBEC / urlscan)
- **Resumo:** A **ZeroBEC** detalhou o kit *adversary-in-the-middle* (**AitM**) **Demon Cookies** (`v3.5.9` em `94.154.32[.]198:8443` e outros 6 países, com pistas de desenvolvimento assistido por IA), usado desde 11/12 com falsos documentos **Adobe Sign** e convites de calendário (`noacss[.]pk`) que geram código de 9 dígitos no navegador antes de redirecionar à página falsa do **Microsoft 365** (`98oiukjq.f1maimigp[.]com`) para roubar sessões protegidas por MFA. Na mesma análise, a ZeroBEC identificou a plataforma **NovaTokens** (70 painéis) usando iscas de tokens gratuitos do Claude para aplicar *device code phishing* no M365 ou AitM no Google Workspace, enquanto a **urlscan** expôs kit com *proof-of-work* e aprovação manual mirando ~40 bancos do Reino Unido e EUA integrado a softphone no Telegram (`sip.refund[.]ac`) e à ferramenta **JuggedSMS / JuggedP1bot** para vishing automatizado.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/new-demon-cookies-phishing-kit-enables.html) (22/12/2026), ZeroBEC, urlscan

## 2026-12-22 — EUA revelam denúncia contra membros franceses do ShinyHunters por ataques a mais de 60 empresas e operação do BreachForums
- **Tipo:** Cibercrime / Decisão Judicial e Aplicação da Lei (DOJ / ShinyHunters / TeamPCP)
- **Resumo:** O Departamento de Justiça dos EUA (**DOJ**) tornou pública denúncia contra os franceses **Adel Zohair El Mainy** (`Yuro`/`YuroSH`, 23 anos — o mesmo **Adel E.** citado no julgamento holandês de Pepijn van der Stap) e **Rafael Lenoir** (`Hollow`/`Clown Piece`/`Trihash`, 27 anos), presos na França em jun e set/2025. A dupla é acusada de invadir mais de **60 empresas** (2020–2021), extorquir ao menos **30 vítimas** entre 2023 e 2025 (exigindo >US$ 30 milhões e recebendo >US$ 6,9 milhões, além de vender base de 70M de clientes de telecom) e operar o fórum **BreachForums**. A investigação destacou ainda conflitos internos com o grupo **TeamPCP**, que usou ferramenta de IA para desenvolver zero-day em ferramenta de administração open-source antes de romper parceria após o ShinyHunters reter pagamentos de extorsão.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/us-unseals-shinyhunters-indictment-over.html) (22/12/2026), DOJ

## 2026-12-21 — Suspeito ligado ao ShinyHunters (Pepijn van der Stap) é acusado na Holanda de planejar assassinatos de pesquisador ex-Google e ex-membro
- **Tipo:** Cibercrime / Extorsão e Aplicação da Lei (Holanda / ShinyHunters / The Com)
- **Resumo:** Em audiência pública em Roterdã, promotores holandeses acusaram o hacker condenado **Pepijn van der Stap** (24 anos, preso desde 15/09 com **€ 2 milhões** em criptomoedas apreendidos) de atuar no **ShinyHunters** desde março/2025 e de prometer pagamento a um contratado ("Alex") para assassinar dois alvos: o pesquisador **Austin Larsen** (ex-Mandiant/Google, que investigou ataques à Snowflake e TeamPCP e assumiu em dezembro a chefia de *threat intel* da iVerify) e **Adel E.**, ex-integrante do grupo preso na França. Promotores vincularam contas de ChatGPT e buscas prévias de vítimas ao suspeito (além de dados do vazamento de >6 milhões de clientes da **Odido**); van der Stap nega intenção séria de homicídio e se diz apenas administrador de servidores. Segundo Allison Nixon (Unit 221b), o caso marca escalada após anos de ameaças de morte oriundas de *The Com*.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/shinyhunters-suspect-accused-of.html) (21/12/2026), WIRED, RTL Nieuws, NOS

## 2026-12-18 — Roubo de criptomoedas bate recorde de quase US$ 9 bilhões em 2026 (83% ligado à Coreia do Norte)
- **Tipo:** Cibercrime / Criptomoedas e APT Estatal (TRM Labs)
- **Resumo:** Segundo relatório da **TRM Labs**, invasores roubaram quase **US$ 9 bilhões** em criptomoedas em 2026 — mais que o triplo do total de 2025, com número de ataques quase triplicado. O roubo de **US$ 6,36 bilhões da Binance** em outubro respondeu por cerca de 70% das perdas e elevou para **83%** a fatia atribuída à **Coreia do Norte** no ano.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/in-other-news-deloitte-breach-affects-390k-googles-gemini-titanium-record-crypto-theft/) (18/12/2026), TRM Labs

## 2026-12-17 — Kit de phishing Hostile Harbor sequestra contas Microsoft em 18 segundos e registra MFA próprio
- **Tipo:** Cibercrime / Phishing AitM e BEC (Huntress)
- **Resumo:** A **Huntress** identificou o kit de *phishing adversary-in-the-middle* (**AitM**) **Hostile Harbor** (com infraestrutura compartilhada com o *RedLogin*), responsável por mais de 2.890 logins em 286 identidades de 265 organizações. Partindo de contatos comprometidos e redirecionamentos por SendGrid, Google ou OneDrive, o kit automatiza o acesso ao portal *My Sign-Ins* da Microsoft e **registra um autenticador controlado pelo atacante em cerca de 18 segundos**, mantendo o acesso para BEC mesmo após redefinição de senha.
- **Fontes:** [The Hacker News — ThreatsDay](https://thehackernews.com/2026/12/threatsday-18-second-account-hijack-ai.html) (17/12/2026), Huntress

## 2026-12-17 — Storm-3358 usa agente Hermes (LOLA) e ARTEX em invasões bancárias; Inception e grupo chinês também adotam ARTEX
- **Tipo:** Cibercrime / Ameaças com IA (Flare / Unit 42 / NorForge)
- **Resumo:** A **Flare** revelou que o grupo financeiro **Storm-3358** (Camboja) utiliza o agente autônomo **Hermes** (apelidado de *LOLA*), apoiado por modelos como **DeepSeek** e **Grok** junto ao framework **ARTEX**, para invadir instituições de crédito na Índia, Nigéria, Indonésia e Filipinas (71 sessões recuperadas nas quais o agente explorou upload anônimo/SSRF, manteve notas próprias e executou transferências ilícitas). Na mesma linha, a Unit 42 ligou o grupo **Inception** (`CL-CRI-1331`, associado a *The Com*) ao possível uso de ARTEX, e a NorForge identificou um grupo chinês ocultando um painel ARTEX atrás de uma loja virtual falsa para roubar gift cards e chaves de APIs de LLMs.
- **Fontes:** [The Hacker News — ThreatsDay](https://thehackernews.com/2026/12/threatsday-18-second-account-hijack-ai.html) (17/12/2026), Flare, Unit 42, NorForge

## 2026-12-17 — Grupo chinês UAT-10147 mapeia 650 mil sistemas explorando CyberPanel, PHP-CGI e cPanel/WHM
- **CVE / Severidade:** `CVE-2024-51567` (CyberPanel), `CVE-2024-4577` (PHP-CGI) e `CVE-2026-41940` (cPanel & WHM)
- **Tipo:** Cibercrime / Varredura em Massa (Cisco Talos)
- **Resumo:** A **Cisco Talos** analisou um servidor exposto do grupo de língua chinesa **UAT-10147**, revelando listas de alvos e varreduras sobre **mais de 650 mil sistemas** expostos (concentrados na região Ásia-Pacífico) visando WordPress, ThinkPHP, Redis, Webmin, CyberPanel (`CVE-2024-51567`), PHP-CGI (`CVE-2024-4577`) e cPanel/WHM (`CVE-2026-41940`). O grupo também tentou um ataque estruturado com apoio de IA contra um servidor ArcGIS governamental no Vietnã (sem sucesso).
- **Fontes:** [The Hacker News — ThreatsDay](https://thehackernews.com/2026/12/threatsday-18-second-account-hijack-ai.html) (17/12/2026), Cisco Talos

## 2026-12-17 — Campanha metódica explora sistemas clínicos expostos (DICOM/FHIR) para extrair dados de pacientes
- **Tipo:** Cibercrime / Saúde e Vazamento de Dados (Lupovis)
- **Resumo:** A **Lupovis** detectou uma campanha metódica que cataloga centenas de servidores médicos expostos na internet (motores de integração clínica, servidores de imagem **DICOM** e APIs **FHIR**), explorando três vulnerabilidades ainda sem patch em um motor de integração clínica amplamente usado por hospitais para extrair milhares de prontuários de uma API sem senha.
- **Fontes:** [The Hacker News — ThreatsDay](https://thehackernews.com/2026/12/threatsday-18-second-account-hijack-ai.html) (17/12/2026), Lupovis

## 2026-12-17 — Criminosos abusam das CDNs jsDelivr, Lowe's e widget UserWay para implantar skimmers via WebRTC
- **Tipo:** Cibercrime / Magecart e E-commerce (Reflectiz / Guardio / Report URI)
- **Resumo:** Pesquisadores da **Reflectiz**, **Guardio** e **Report URI** revelaram a expansão de ataques de *skimming* de cartões de pagamento usando canais de dados **WebRTC** (UDP porta `40000` + `eval`) para ocultar o roubo de dados fora de requisições HTTP comuns. Operadores ligados à campanha **PaperCut** abusaram da CDN legítima **jsDelivr** (240.383 requisições em 30 dias via scripts falsos de Vue/jQuery/Bootstrap), adulteraram o `react@18.3.1.js` na CDN própria da **Lowe's** por ~9,5 horas em 15/12 e injetaram código malicioso no widget de acessibilidade **UserWay** (`cdn.userway.org/widget.js`, presente em ~300 mil sites), mirando nove domínios específicos apenas na etapa de pagamento.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hackers-abuse-jsdelivr-and-lowes-cdns.html) (17/12/2026), Reflectiz, Guardio, Report URI

## 2026-12-09 — Fortra revoga todas as licenças do Cobalt Strike após incidente de segurança assistido por IA
- **Tipo:** Incidente / Cadeia de Suprimentos (Fortra / Cobalt Strike)
- **Resumo:** Após detectar um ataque com componente assistido por IA em 30/11/2026 e retirar servidores de download do ar, a **Fortra** revogou **todas as chaves de licença existentes do Cobalt Strike** e lançou emergencialmente a versão **4.13.1**, que rejeita chaves antigas. A empresa afirmou não haver evidência de comprometimento dos pacotes ou dados de clientes, e iniciou a reemissão de novas licenças.
- **Fontes:** SecurityWeek (09/12/2026), Help Net Security

## 2026-12-01 — Campanha React2Keys rouba mais de 50 mil credenciais explorando React2Shell (CVE-2025-55182)
- **Tipo:** Campanha Ativa / Roubo de Credenciais (CloudSEK)
- **Resumo:** A campanha automatizada e assistida por IA **React2Keys** varreu mais de 19 mil hosts em 400+ organizações em 10 dias explorando o **React2Shell** (`CVE-2025-55182`, CVSS 10.0 em React Server Components / Next.js). Os invasores roubaram **mais de 50 mil credenciais** (AWS, Azure, GCP, OpenAI, Anthropic, bancos de dados e chaves cripto) e testaram automaticamente sua validade; apenas aplicar o patch não basta, sendo obrigatória a rotação de segredos.
- **Fontes:** SecurityWeek (01/12/2026), CloudSEK

## 2026-11-25 — ShinyHunters anuncia retorno enquanto novo grupo de extorsão Inception nega vínculos
- **Tipo:** Cibercrime / Extorsão e Vishing
- **Resumo:** Após prisões internacionais ligadas ao **ShinyHunters**, um site Tor anunciou o retorno do grupo usando chaves PGP anteriormente revogadas (gerando dúvidas sobre impostores). Paralelamente, o cluster de *vishing* **O-UNC-053** (antes associado ao fornecimento de vítimas ao ShinyHunters) lançou o novo site de extorsão **Inception**, rejeitando publicamente qualquer vínculo com o grupo anterior.
- **Fontes:** SecurityWeek (25/11/2026)

## 2026-11-19 — Último dos cinco réus do caso Scattered Spider é condenado a 6 anos de prisão nos EUA
- **Tipo:** Cibercrime / Decisão Judicial
- **Resumo:** O britânico Tyler Robert Buchanan (24 anos) foi sentenciado a 6 anos (72 meses) de prisão federal nos EUA por sua atuação no coletivo **Scattered Spider**. Entre 2021 e 2023, o grupo usou *smishing* e *SIM swapping* para invadir empresas de tecnologia, telecom e cripto, desviando ao menos **US$ 11,6 milhões**.
- **Fontes:** SecurityWeek (19/11/2026)

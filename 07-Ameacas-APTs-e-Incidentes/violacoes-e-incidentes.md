---
tecnologia: Violações e Incidentes
categoria: Ameaças, APTs e Incidentes
ultima_atualizacao: 2027-01-02
tags: [ameacas-incidentes, zero-day, sem-patch, supply-chain, ia, vazamento, ransomware]
---

# Violações e Incidentes

## 2027-01-02 — AlmaLinux sofre invasão no bug tracker via provável zero-day no MantisBT e reseta todas as senhas
- **Status / Tipo:** Incidente / Suspeita de Zero-Day sem CVE ou patch oficial (`MantisBT` / `bugs.almalinux.org`)
- **Resumo:** O projeto **AlmaLinux** revelou invasão ao servidor público de rastreamento de bugs (`bugs.almalinux.org`) por meio de uma provável vulnerabilidade **zero-day no MantisBT**, reportada em sigilo aos mantenedores do software (sem CVE atribuída nem patch público até o momento). O caso veio à tona após a equipe de segurança da **Anthropic** compartilhar evidências de tentativas sistemáticas envolvendo o servidor comprometido. Segundo o projeto, o acesso ficou contido ao *bug tracker*, sem evidências de movimento lateral à infraestrutura principal nem adulteração de pacotes da distribuição Linux.
- **Afetados / Correção:** Por precaução, o AlmaLinux **redefiniu as senhas de todas as contas** que já acessaram o *bug tracker* (já que se conectam à conta central da infraestrutura), exigindo criação de nova senha antes do próximo login. Administradores de instâncias **MantisBT** expostas devem restringir acesso/monitorar logs enquanto aguardam correção oficial.
- **Fontes:** [The Hacker News](https://thehackernews.com/2027/01/hackers-breach-almalinux-bug-tracker.html) (02/01/2027), AlmaLinux, Anthropic

## 2027-01-01 — Zapier confirma acesso indevido ao Looker por ~4 meses e possível exposição de chaves de API em Zaps
- **Tipo:** Incidente / Automação SaaS e Credenciais (Zapier / Looker)
- **Resumo:** A plataforma de automação **Zapier** divulgou que um terceiro não autorizado comprometeu a conta de um colaborador e usou suas permissões existentes no **Looker** (ferramenta interna de análise) entre **30/03 e 27/07/2026** para consultar registros de clientes e dados de configuração de **Zaps** (incluindo fluxos pausados e excluídos). Embora as conexões criptografadas padrão (*App Connections*) não tenham sido comprometidas, o acesso expôs potenciais segredos **inseridos diretamente (hardcoded)** em etapas de automação — como chaves de API, *bearer tokens*, cabeçalhos `Authorization` e senhas em Webhooks, *Code by Zapier* ou URLs. A Zapier reforçou SSO/MFA internos e lançou uma ferramenta de auditoria/limpeza para ajudar usuários a identificar e rotacionar segredos expostos.
- **Fontes:** [The Hacker News](https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html) (01/01/2027), Zapier

## 2026-12-31 — Zoho confirma exfiltração de dados de clientes após engenharia social contra dois funcionários
- **Tipo:** Incidente / Engenharia Social e CRM (Zoho)
- **Resumo:** A fornecedora corporativa **Zoho** divulgou que atacantes comprometeram por engenharia social as contas de trabalho de dois funcionários baseados nos EUA e usaram uma delas para copiar registros de clientes (nomes, cargos, e-mails, telefones, endereços, assinaturas, renovações, faturas, contratos e históricos comerciais/suporte). A empresa garantiu que dados armazenados pelos clientes nos aplicativos, senhas, tokens e cartões/contas bancárias **não** foram comprometidos, alertando contra golpes direcionados de *phishing* usando informações de faturas e renovações.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/zoho-confirms-hackers-stole-customer.html) (30/12/2026), [SecurityWeek](https://www.securityweek.com/zoho-customer-data-exfiltrated-in-social-engineering-attack/) (31/12/2026), Zoho

## 2026-12-31 — ZeroTier investiga invasão à plataforma Legacy Central por provável zero-day (18–22/12) e orienta recriar redes
- **Tipo:** Incidente / Rede Virtual e Exploração de Zero-Day (ZeroTier)
- **Resumo:** A provedora de redes virtuais **ZeroTier** confirmou atividade não autorizada detectada em 21/12 (ocorrida entre **18 e 22/12/2026**) explorando um provável **zero-day** já corrigido na plataforma **Legacy Central**. A intrusão atingiu rede interna, bancos de dados, dados limitados de faturamento e **potencialmente repositórios de código**, expondo nomes/e-mails de administradores, IDs/configurações de rede, dados de dispositivos e hashes de senha; embora não haja prova de uso indevido, não é possível descartar acesso a chaves de controladores hospedados (controladores *self-hosted*, *root servers*, ZeroTier One, ZeroTier Quantum e o tráfego E2EE dos usuários não foram afetados).
- **Afetados / Correção:** Por precaução, **recriar todas as redes ZeroTier** (usando a ferramenta *Duplicate this Network* e migrando os dispositivos para novas chaves), **redefinir e recadastrar o MFA** e auditar administradores, dispositivos e ajustes nos painéis.
- **Fontes:** [SecurityWeek — In Other News](https://www.securityweek.com/in-other-news-anthropic-foils-cyberattacks-100k-starlink-hack-linux-backdoor/) (31/12/2026), [The Hacker News](https://thehackernews.com/2026/12/zerotier-discloses-breach-linked-to.html) (31/12/2026), ZeroTier

## 2026-12-30 — Oscar Health (8,1M), ezTaxReturn (2,6M) e estado de emergência cibernética no Wyoming marcam fim de ano nos EUA
- **Tipo:** Incidentes / Saúde, Impostos e Setor Público (EUA — Oscar Health / ezTaxReturn / Wyoming)
- **Resumo:** Três ocorrências de alto impacto afetaram usuários e órgãos nos EUA: (1) a seguradora **Oscar Health** notificou que **8,1 milhões de pessoas** foram afetadas em três incidentes ocorridos entre novembro e dezembro (conta interna não autorizada, registros fraudulentos de prestadores e credenciais comprometidas, expondo contatos, **SSNs** e dados de seguro saúde); (2) a plataforma fiscal **ezTaxReturn** revelou vazamento ocorrido em **10/12/2026** expondo **SSNs** e formulários **W-2** de cerca de **2,6 milhões de clientes**; e (3) o governador Mark Gordon declarou **estado de emergência cibernética no Wyoming** — quarto estado norte-americano apenas em dezembro — acionando a Guarda Nacional após quatro ciberataques estatais no mês (dois com suspeita de apoio por IA).
- **Fontes:** [SecurityWeek](https://www.securityweek.com/oscar-health-data-breach-impacts-8-1-million-people/) (30/12/2026, [ezTaxReturn](https://www.securityweek.com/eztaxreturn-data-breach-impacts-2-6-million-people/) e [Wyoming](https://www.securityweek.com/wyoming-becomes-fourth-state-to-declare-cyber-emergency-in-december/))

## 2026-12-29 — Invasor rouba código de Gemini 4 Hydrogen e Carbon em ambiente de testes do Google; Anthropic barra ataque semelhante
- **Tipo:** Incidente / Propriedade Intelectual de IA e Nuvem (Google DeepMind / Anthropic)
- **Resumo:** Em 29/12, o **Google** revelou (Form 8-K da Alphabet) que um atacante explorou em **24 e 25/12/2026** uma falha envolvendo credencial de funcionário para invadir um ambiente isolado de testes em nuvem e copiar código dos modelos **Gemini 4 Hydrogen** e **Gemini 4 Carbon**, com investigação em curso para identificar o autor. Na sequência (31/12), a **Anthropic** confirmou ter detectado e bloqueado com sucesso uma tentativa de intrusão semelhante contra seus sistemas, sem vazamento de código-fonte, pesos ou dados de clientes.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/google-confirms-hackers-stole-gemini-4.html) (29/12/2026 e [Anthropic](https://thehackernews.com/2026/12/anthropic-also-faced-cyberattack.html) em 31/12/2026), [SecurityWeek](https://www.securityweek.com/google-working-to-identify-hacker-who-stole-gemini-ai-code/) (29/12/2026 e [In Other News](https://www.securityweek.com/in-other-news-anthropic-foils-cyberattacks-100k-starlink-hack-linux-backdoor/)), Reuters

## 2026-12-29 — Apache Software Foundation sofre invasão via demo pública do Apache Syncope (CVE-2026-149407)
- **CVE / Severidade:** `CVE-2026-149407` (Apache Syncope — falha em conector padrão embutido)
- **Tipo:** Incidente / Sistemas Internos e Backups (Apache Software Foundation)
- **Resumo:** A **Apache Software Foundation (ASF)** revelou invasão identificada em **08/12/2026** com acesso a sistemas internos, backups e credenciais armazenadas. O vetor inicial partiu de uma instância de **demonstração pública do Apache Syncope** (que fornecia credenciais administrativas de teste aos visitantes), combinada à exploração da `CVE-2026-149407` em um pacote conector padrão para executar comandos no servidor subjacente. A ASF tirou a demo do ar, revogou e rotacionou credenciais e recomendou atualizar o Syncope removendo pacotes de conectores não utilizados.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/apache-software-foundation-breached-via.html) (29/12/2026), ASF

## 2026-12-26 — Grupo italiano de pagamentos Nexi revela vazamento de dados de cartões em ~42 mil transações (incluindo CVVs)
- **Tipo:** Incidente / Serviços Financeiros e Pagamentos (Nexi — Itália)
- **Resumo:** A gigante italiana de pagamentos digitais **Nexi** divulgou um acesso não autorizado detectado em **10/12/2026**, no qual invasores obtiveram dados de transações e cartões referentes a cerca de **42 mil operações** (~0,0001% dos 42 bilhões de transações anuais processadas pelo grupo), incluindo códigos **CVV** em um número limitado de casos e contatos de clientes em um subconjunto ainda menor. Segundo a empresa, protocolos de Autenticação Forte do Cliente (**SCA**, com biometria e confirmação via aplicativo) mitigam o abuso fraudulento apenas com os dados expostos; a Nexi conteve o acesso, reforçou monitoramento antifraude e notificou bandeiras, clientes e a autoridade italiana de proteção de dados.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/nexi-breach-exposes-card-data-from.html) (26/12/2026), Nexi, SecurityAffairs

## 2026-12-26 — Skimmer via WebRTC em script da SkyGlue expõe cartões de mais de 32 mil clientes da varejista Supré
- **Tipo:** Incidente / Supply Chain Web e E-skimming (Supré / SkyGlue / QuickFetch)
- **Resumo:** A varejista australiana de moda **Supré** alertou que **mais de 32 mil clientes** (~32.462 potenciais afetados) podem ter tido cartões de crédito e cartões-presente capturados na página de checkout entre **10/11 e 24/12/2026**. Segundo pesquisadores (incluindo a Sansec), a invasão partiu de um script adulterado do provedor terceirizado de análise **SkyGlue**, atribuído ao grupo **QuickFetch** (*KghRtc*): para contornar regras de CSP e logs HTTP tradicionais, o skimmer abria uma sessão **WebRTC** cifrada (AES-256-GCM sobre servidores TURN) para baixar o payload e exfiltrar silenciosamente os campos de pagamento. O script foi removido em 24/12 e os clientes começaram a ser notificados.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/webrtc-skimmer-may-have-stolen-32000.html) (26/12/2026), Sansec, ABC News

## 2026-12-25 — Atacantes exploram falha no processamento de depósitos da Coinbase e desviam fundos corporativos
- **Tipo:** Incidente / Criptomoedas e Falha Lógica (Coinbase)
- **Resumo:** Em 25/12, a **Coinbase** confirmou (CSO Jeff Lunglhofer) que invasores exploraram uma falha no serviço de **processamento de depósitos** para subtrair uma quantia descrita pela empresa como *"pequena"* de seu próprio caixa corporativo. Embora analistas *on-chain* (*MLM Onchain* e *Lookonchain*) tenham rastreado saques atípicos somando cerca de **US$ 80 milhões a US$ 86 milhões** (sobretudo `USDC` e `cbBTC`, rapidamente convertidos em `ETH` e `DAI`) horas antes do comunicado, a corretora não confirmou a cifra e garantiu que **fundos de clientes, contas e sistemas centrais não foram afetados**.
- **Afetados / Correção:** A Coinbase informou ter corrigido a falha ainda na manhã de sexta-feira (25/12) e acionado medidas de rastreamento e recuperação dos valores.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html) (25/12/2026), Coinbase, MLM Onchain, Lookonchain

## 2026-12-25 — Ciberataques atingem setor energético polonês (Orlen em modo isolado e Tauron); USPS contém ataque reivindicado por The Cabal
- **Tipo:** Incidente / Infraestrutura Crítica e Extorsão (Polônia — Orlen / Tauron / PSE | EUA — USPS / The Cabal)
- **Resumo:** Na **Polônia**, empresas estratégicas de energia enfrentaram onda de ciberataques atribuída por autoridades a atores estatais do Leste: ransomware interrompeu o comércio de gás, terminais de pagamento de postos e portais da **Orlen** na Polônia, Lituânia e República Tcheca — levando a gigante a colocar a refinaria de Płock em *"island mode"* (refinarias e usinas seguiram operando) — enquanto a **Tauron** apura possível vazamento de clientes e o operador de rede **PSE** também esteve entre os alvos. Em incidente distinto nos **EUA**, o **USPS** confirmou ter contido invasão na semana de pico natalino sem interromper entregas postais, após o grupo de extorsão **The Cabal** reivindicar furto de registros de clientes, funcionários, transações e ~5.700 senhas em texto claro.
- **Fontes:** [SecurityWeek — In Other News](https://www.securityweek.com/in-other-news-rsa-quantum-research-polish-energy-firms-hacked-unpatched-windows-smb-flaw/) (25/12/2026), TVP World, BleepingComputer

## 2026-12-23 — Vazamento na terceirizada Scala Communications expõe até 27,57 milhões de registros da seguradora Sompo
- **Tipo:** Incidente / Seguros e Cadeia de Suprimentos (Sompo / Scala Communications)
- **Resumo:** A seguradora japonesa **Sompo** informou que um ataque em **04/12/2026** contra o sistema de pesquisas `i-entry` operado pela terceirizada **Scala Communications** (acesso por ~15h, sem comprometer sistemas internos da Sompo nem ligação ao incidente de out/2026 no `i-ask`) expôs aproximadamente **27,57 milhões de registros**. Até **16,3 milhões** incluem nomes, contatos e números de apólices (11,62M com datas de nascimento), ~960 mil contêm respostas em texto livre com possíveis dados de saúde e há ainda registros de empregados atuais/antigos (sem dados bancários, cartões ou documentos nacionais).
- **Fontes:** [SecurityWeek](https://www.securityweek.com/vendor-breach-puts-up-to-27-57-million-sompo-records-at-risk/) (23/12/2026), Sompo

## 2026-12-23 — Voya Financial confirma invasão em dois portais com exposição de SSNs de milhares de consultores
- **Tipo:** Incidente / Setor Financeiro e Vazamento de Dados (Voya Financial)
- **Resumo:** Em comunicado à SEC em 21/12, a gigante norte-americana **Voya Financial** (~US$ 1,2 trilhão sob gestão/administração) revelou acesso não autorizado detectado em **29/10/2026** em dois portais — incluindo o **Voya for Professionals (VPro)** — com furto de dados pessoais e **SSNs** de consultores financeiros. Notificações estaduais no Texas (6.356) e Carolina do Sul (1.340) já somam ao menos **7.696 afetados** (fundos e acessos de clientes não foram impactados).
- **Fontes:** [SecurityWeek](https://www.securityweek.com/voya-financial-discloses-data-breach-impacting-thousands/) (23/12/2026)

## 2026-12-22 — W3C sofre invasão de 32h via falha crítica no Nu HTML Checker (CVE-2026-161211 / GHSA-h42g-x9f9-rgvr) e reseta todas as senhas
- **CVE / Severidade:** `CVE-2026-161211` / `GHSA-h42g-x9f9-rgvr` (Nu.Validator / Nu HTML Checker — Crítica / CVSS 9.8)
- **Tipo:** Incidente / Exploração de Vulnerabilidade e Vazamento (W3C — **CISA KEV** em 29/12/2026, prazo **19/01/2027**)
- **Resumo:** O **World Wide Web Consortium (W3C)** redefiniu as senhas de todas as contas após um invasor explorar seu validador HTML público (**Nu HTML Checker**, permitindo que esquemas Schematron invocassem execução de código Java via componente **Saxon 9.1** embutido) e circular por sistemas internos por **32 horas**. Usando chaves SSH e senhas de sistema/backup descobertas, o atacante copiou o diretório com todos os **hashes de senhas** de usuários e leu caixas de e-mail de staff/conselho em busca de pagamentos/cripto, mantendo acesso potencial a repositórios de código e documentos de membros (especificações publicadas não foram alteradas). Em **29/12/2026**, a falha recebeu oficialmente a `CVE-2026-161211` e foi adicionada pela **CISA** ao catálogo **KEV** (prazo **19/01/2027**).
- **Afetados / Correção:** Operadores *self-hosted* do Nu HTML Checker (`vnu.jar`, `vnu.war`, `vnu-jar`, Docker e Maven Saxon-HE) devem atualizar imediatamente para a versão **`26.12.22`** (que remove Schematron e desvincula Saxon) e rotacionar todas as credenciais acessíveis ao serviço; usuários W3C devem trocar senhas reutilizadas.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hacker-breaches-w3c-via-critical-html.html) (22/12/2026 e [30/12/2026 — CISA KEV](https://thehackernews.com/2026/12/cisa-flags-4-actively-exploited-flaws.html)), [SecurityWeek](https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/) (30/12/2026), W3C, CISA KEV

## 2026-12-22 — Aplicativo Yazio confirma exposição de 26,5 milhões de usuários após invasão a ambiente analítico
- **Tipo:** Incidente / Aplicativos de Saúde e Extorsão (Yazio)
- **Resumo:** A alemã **Yazio** notificou reguladores nos EUA (CA) e Alemanha sobre invasão ocorrida em **15–16/11/2026** (descoberta em 18/11) usando credenciais técnicas comprometidas para acessar ambiente interno de análise de dados. Segundo a autoridade de proteção de dados da Turíngia (TLfDI), cerca de **26,5 milhões de usuários** (~23% da base global, além de dados de funcionários, mídias e suporte) tiveram nomes, e-mails, datas de nascimento, perfis nutricionais/fitness e integrações como **Polar** potencialmente expostos (sem senhas ou cartões completos); segundo o Business Insider, invasores pediram resgate de € 25 mil, recusado pela empresa.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/hackers-accessed-data-of-26-5-million-yazio-users/) (22/12/2026), Business Insider

## 2026-12-22 — Austrália atribui onda de ciberataques (incluindo Woolworths com 14M de clientes) a sindicatos criminosos
- **Tipo:** Incidente / Varejo e Infraestrutura Comercial (Austrália — ACSC / Woolworths)
- **Resumo:** A diretora do **ACSC** (Abigail Bradshaw) e o premiê Anthony Albanese confirmaram em 22/12 que sindicatos cibercriminosos estrangeiros visando ganho financeiro — e não atores estatais — conduziram a recente onda de ataques contra empresas australianas, incluindo **Woolworths** (invasões em 04 e 08/12 expondo ~**14 milhões de clientes** australianos e milhões na Nova Zelândia, mantendo compras/entregas online suspensas possivelmente até a Páscoa e causando desabastecimento temporário), **Australia Post**, **Monash IVF**, **Bunnings** e o serviço jurídico de NSW.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/australia-says-criminal-groups-not-state-actors-are-behind-a-wave-of-cyberattacks/) (22/12/2026)

## 2026-12-22 — Click (ex-ClickDimensions) tira plataforma do ar após abuso de segredos de aplicativos em 18 tenants
- **Tipo:** Incidente / Cloud, Marketing e Credenciais (Click / Huntress)
- **Resumo:** A plataforma de automação de marketing **Click** (ex-ClickDimensions) suspendeu temporariamente o serviço após a **Huntress** detectar abuso não autorizado de *client secrets* de clientes em **18 tenants** do **Microsoft 365** e **Google Workspace** (obtendo tokens para Dataverse, Azure Resource Manager e Microsoft Graph, e adicionando 6 novos segredos em 3 apps de um tenant via tomada de conta do proprietário), a partir dos blocos `38.179.74[.]0/24`, `149.126.93[.]0/24`, `154.64.155[.]0/24` com UAs `Python-urllib/3.12` / `python-requests/2.34.2`. Clientes online devem remover imediatamente o *client secret* associado ao app Click no **Microsoft Entra ID** e auditar contas proprietárias.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html) (21/12/2026), Click, Huntress

## 2026-12-21 — Incidentes em sequência atingem ScyllaDB (11 clientes), Thread, Akamai Guardicore e Quantum CatDV Server
- **CVE / Severidade:** `CVE-2026-156441` (Quantum CatDV — CVSS 9.1) e `CVE-2026-156442` (Quantum CatDV — CVSS 7.7)
- **Tipo:** Incidentes Corporativos / Nuvem, IA e Exploração de Zero-Day (ScyllaDB / Thread / Akamai / Quantum — CISA KEV)
- **Resumo:** Quatro novos incidentes corporativos ganharam destaque nesta semana: (1) **ScyllaDB** confirmou invasão em 16–19/12 no **Scylla Cloud** — detalhada pela **NebuSec** e pela empresa em 22–24/12 — via zero-day de **SSRF** em visualizador de builds Jenkins exposto à internet, permitindo extrair o token admin do Jenkins, **clonar repositórios privados de código-fonte**, acessar estados Terraform, segredos de CI e chaves de produção, criar usuário IAM *backdoor* (neutralizado em 21/12 com políticas *deny-all*), abrir firewall em **11 clusters de clientes** e **retornar em 19/12** usando credenciais apagadas do Jenkins mas ainda ativas na nuvem (IOCs `43.250.54[.]169`, `43.250.54[.]165`, `84.201.5[.]230`, usuário `scylla_user`; host corrigido fora da internet em 20/12 e todas as chaves/VMs rotacionadas); (2) o service desk de IA **Thread** tirou a plataforma do ar em 20/12 após atividade do IP `47.74.8[.]171`; (3) a **Akamai** investiga acesso não autorizado ao ambiente **Akamai Guardicore**; e (4) a **Quantum** detalhou que os dois zero-days no **CatDV Server `< 10.8.1`** (`CVE-2026-156441` e `CVE-2026-156442`) foram explorados para criar contas admin e gravar arquivos via módulo de relatórios — entrando no **CISA KEV** em 23/12 (prazo **26/12**; corrigidos na **`10.8.1`**).
- **Fontes:** [The Hacker News — Recap](https://thehackernews.com/2026/12/recap-wechat-0-click-microsoft-365.html) (21/12/2026, [23/12](https://thehackernews.com/2026/12/scylla-attacker-got-back-in-using.html) e [24/12](https://thehackernews.com/2026/12/hackers-exploit-two-quantum-catdv-zero.html)), [SecurityWeek](https://www.securityweek.com/scylladb-cloud-breach-exposes-customer-data-and-source-code/) (24/12/2026 e [CatDV](https://www.securityweek.com/cisa-orders-urgent-fixes-for-two-quantum-catdv-zero-days/)), NebuSec, ScyllaDB, CISA KEV

## 2026-12-21 — Quest Diagnostics confirma vazamento de dados médicos e SSNs atingindo 2,45 milhões de pessoas
- **Tipo:** Incidente / Saúde e Vazamento de Dados (Quest Diagnostics)
- **Resumo:** A rede norte-americana de laboratórios clínicos **Quest Diagnostics** informou à SEC que invasores acessaram dados de **2,45 milhões de pessoas** no sistema **Quanum Lab Services Manager (LSM)** entre **12 e 21/10/2026** (descoberto em 21/10 e restaurado em 23/10, sem interrupção operacional nem reivindicação conhecida de ransomware). Os dados expostos variam por paciente e incluem nomes, contatos, datas de nascimento, gênero, **SSNs**, códigos de diagnóstico, resultados laboratoriais e informações de plano de saúde (sem dados financeiros ou CNH).
- **Fontes:** [SecurityWeek](https://www.securityweek.com/quest-diagnostics-data-breach-impacts-2-45-million-people/) (21/12/2026), Quest Diagnostics

## 2026-12-21 — Atacantes executam código malicioso no Gemini CLI, Genesis e builds open-source via PRs não mesclados
- **Tipo:** Incidente / Supply Chain e CI-CD (GitHub Actions / Vercel / Netlify)
- **Resumo:** Pesquisadores da **SafeDep**, **StepSecurity** e **OX Security** revelaram duas ondas consecutivas (`massimotest2028`, com 20 PRs em 11 projetos, e `nespresso2020`, com 14 PRs em 11 projetos, fechados em minutos sem merge) que executaram scripts maliciosos em pipelines de CI e builds de preview sem depender do gatilho bloqueado `pull_request_target`. O código rodou via jobs encadeados (`workflow_run`) e builds de preview no **Gemini CLI** (capturando a `GEMINI_API_KEY` de 39 caracteres cifrada em artefato público de 812 bytes), **Genesis** (exfiltrando `GENESIS_REPO_CONTENTS_READ_ONLY_ACCESS_TOKEN`, metadados de repositório privado e variáveis via backend Python no `pip install` para artefato de 11,7 MB), **Supabase, Excalidraw, tRPC, Material UI, Chakra UI e Strapi docs** (enquanto a equipe do `nodejs.org` confirmou que seu preview continha apenas valores públicos). Artefatos e payloads (`capture-secret.cjs`, `_env_check.cjs`, `_build_backend.py`) enviaram saídas cifradas a tópicos `ntfy[.]sh` e `webhook[.]site`.
- **Afetados / Correção:** Rotacionar segredos acessíveis aos builds/previews de forks, excluir artefatos/caches de execuções suspeitas, ativar *Git Fork Protection* na Vercel e revisar políticas de deploy não confiável no Netlify.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/attackers-run-malicious-code-in-gemini.html) (21/12/2026), SafeDep, StepSecurity, OX Security

## 2026-12-21 — Fisco britânico (HMRC) sofre repreensão da ICO por vazamento de 8,5 milhões de registros via falha antiga no WebLogic
- **CVE / Severidade:** `CVE-2017-10271` (Oracle WebLogic WLS Security) e `CVE-2020-2555` (Oracle Coherence, CVSS 9.8 — tentativa sem sucesso)
- **Tipo:** Incidente / Governo e Gestão de Vulnerabilidades (HMRC / ICO)
- **Resumo:** O órgão tributário do Reino Unido (**HMRC**) confirmou o roubo de dados de contato (nomes, endereços e histórico de contato; em ao menos um caso, número de Seguro Nacional) de **8,5 milhões de pessoas** em incidente ocorrido em 2023 e tornado público após repreensão da **ICO**. Embora ciente desde março/2023 da falha `CVE-2017-10271` (corrigida pela Oracle em out/2017), o HMRC adiou o patch à espera de migração de datacenter sem realizar varreduras ou *pentests*; invasores comprometeram o servidor entre **01/09/2023 e 25/10/2023**, exfiltrando os dados sem detecção até alerta do NCSC em jan/2024. A ICO concordou em dispensar notificação individual sob o UK GDPR por considerar os dados de baixo risco.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/british-tax-agency-data-breach-impacts-8-5-million/) (21/12/2026), ICO

## 2026-12-21 — Guitar Center notifica vazamento de cartões de pagamento que atinge quase 4,4 milhões de pessoas
- **Tipo:** Incidente / Varejo e Dados Financeiros (Guitar Center)
- **Resumo:** A rede norte-americana de instrumentos musicais **Guitar Center** informou ao Departamento de Justiça do Oregon um vazamento detectado em **27/11/2026** (notificado em 16/12) que pode afetar quase **4,4 milhões de pessoas**. Notificações em Massachusetts (~120 mil afetados) e Vermont (8,6 mil+) confirmam exposição de números de cartões de crédito/débito e códigos de conta financeira, sem indícios de roubo de SSN ou CNH; causa raiz, duração e eventual reivindicação por grupos criminosos não foram divulgadas.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/guitar-center-data-breach-hits-nearly-4-4-million-people/) (21/12/2026)

## 2026-12-21 — Konami sofre invasão na loja Konami Style com possível exposição de 2,24 milhões de contas
- **Tipo:** Incidente / Entretenimento e E-commerce (Konami)
- **Resumo:** A **Konami** divulgou uma invasão em **16/12/2026** na loja online **Konami Style** que pode ter comprometido **2,24 milhões de registros de contas** (2003–2026 — nomes, endereços, telefones, e-mails, datas de nascimento, IDs de login, histórico de compras e códigos digitais de jogos, sem senhas) e até **6 milhões de registros de transações**. Em comunicado paralelo, a **Konami Sports** revelou a exposição de cerca de **390 mil clientes** e **2.800 cartões expirados** (com número, validade e código de segurança) de uma loja encerrada em 2023; a loja foi suspensa e a autoridade de proteção de dados japonesa (PPC) foi notificada.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/konami-data-breach-may-affect-2-2-million-records/) (21/12/2026), Konami

## 2026-12-18 — Barnes & Noble tira plataforma de autopublicação Press do ar após ciberataque em sistemas de parceiro
- **Tipo:** Incidente / Cadeia de Suprimentos (Barnes & Noble)
- **Resumo:** A **Barnes & Noble** tirou preventivamente do ar o portal de autopublicação **Barnes & Noble Press** após um ataque cibernético atingir sistemas de parceiros dos quais a plataforma depende. Segundo a empresa, dados de contas e pagamentos de autores não foram comprometidos e a venda de livros continua normal, mas autores permanecem impedidos de acessar contas ou enviar/editar projetos.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/in-other-news-deloitte-breach-affects-390k-googles-gemini-titanium-record-crypto-theft/) (18/12/2026)

## 2026-12-17 — Departamento de Justiça dos EUA (DOJ), Luxemburgo e Áustria são atingidos em onda NemesIIS com IA
- **CVE / Severidade:** `CVE-2026-142748` (NemesIIS)
- **Tipo:** Incidente / Governo e Ataques Agênticos (DOJ / ARTEX)
- **Resumo:** O **DOJ** confirmou a invasão de uma plataforma legada de alertas de crise na **AWS GovCloud** após varredura em >3.200 endpoints; segundo a **Gambit Security**, atacantes usando o framework agêntico **ARTEX** exploraram a **NemesIIS** em 10/12 e copiaram backups de oito bancos de dados (com telefones e mensagens de agentes federais) além de 34 relatórios semanais de vulnerabilidades em nuvem. Registros do operador (Infrawatch) apontam *webshells* em **81 servidores governamentais dos EUA** em menos de 13 horas (~80 agências impactadas segundo a Reuters, incluindo NASA, Energia e USPTO). Na mesma onda, **Luxemburgo** confirmou invasão via NemesIIS na inspeção de seguridade social, o Ministério do Interior da **Áustria** relatou ataque com IA em rede não classificada de inteligência e a **San Diego Superior Court** teve serviços públicos interrompidos.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hackers-breach-us-justice-department.html) (17/12/2026), [SecurityWeek](https://www.securityweek.com/us-justice-department-reportedly-hacked-via-nemesiis-vulnerability/) (17/12/2026), Gambit Security, Infrawatch, Reuters

## 2026-12-17 — Vazamento na Abbott (ex-Exact Sciences) atinge cerca de 14,5 milhões de pessoas
- **Tipo:** Incidente / Saúde e Vishing (Abbott / ShinyHunters)
- **Resumo:** A **Abbott** concluiu a análise da invasão ocorrida entre junho e julho de 2026 em sua unidade de diagnósticos oncológicos (antiga **Exact Sciences**), iniciada por *voice phishing* e reivindicada pelo **ShinyHunters** (sem ransomware). Enquanto a notificação ao Procurador-Geral do Texas lista ~1,3 milhão de residentes no estado, rastreadores de notificações regulatórias (BreachTally, AcidPeak e Breach Census) apontam **14.458.982 pessoas afetadas** — expondo nomes, SSNs, datas de nascimento, dados financeiros e prontuários médicos (o HIBP já havia catalogado ~11 milhões de e-mails únicos).
- **Fontes:** [SecurityWeek](https://www.securityweek.com/abbott-data-breach-reportedly-impacts-14-5-million-people/) (17/12/2026), Have I Been Pwned

## 2026-12-16 — Trend Micro sofre vazamento no portal de parceiros após exploração da falha NemesIIS (CVE-2026-142748)
- **CVE / Severidade:** `CVE-2026-142748` (NemesIIS)
- **Tipo:** Incidente / Exploração de Vulnerabilidade (Trend Micro)
- **Resumo:** A **Trend Micro** divulgou que atacantes exploraram a vulnerabilidade crítica **NemesIIS** (ver [dotnet-aspnet.md](../02-Linguagens-e-Runtimes/dotnet-aspnet.md)) em um de seus servidores IIS antes da contenção completa, roubando nomes de usuário, senhas, nomes, e-mails e empresas associados ao seu **portal de parceiros** no Japão. A empresa afirmou ter identificado e protegido mais de 50 mil ativos potencialmente vulneráveis, redefinido todas as senhas expostas, notificado autoridades/clientes e descartado impacto em produtos, contratos ou infraestrutura SaaS de proteção.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/trend-micro-hacked-via-nemesiis-vulnerability/) (16/12/2026), Trend Micro, ITmedia

## 2026-12-16 — Onda de ciberataques atinge seguradoras dos EUA (MetLife, Athene e Allstate)
- **Tipo:** Incidente / Setor Financeiro e Seguros (EUA)
- **Resumo:** Três grandes seguradoras norte-americanas revelaram intrusões recentes em meio a uma onda no setor (que já havia atingido Principal Financial Group e um fornecedor da Liberty Mutual): a **MetLife** confirmou exposição de dados em portais de benefícios em grupo (detectada em 18/11); a **Athene** relatou invasão detectada em 09/12 com provável acesso a dados pessoais de grande volume de clientes; e a **Allstate** atribuiu a atividade suspeita detectada em 18/11 a ataques impulsionados por **IA**, sofrendo interrupções operacionais nacionais desde 23/11 (com estimativa de US$ 10 milhões em reembolsos a agências corretoras).
- **Fontes:** [SecurityWeek](https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/) (16/12/2026), Insurance Journal

## 2026-12-16 — Missouri declara emergência e Virgínia mobiliza Guarda Nacional após onda de ataques a governos estaduais
- **Tipo:** Incidente / Setor Público e Resposta Estatal (EUA)
- **Resumo:** Dando sequência à crise nos portais estaduais de seguro-desemprego (ver [[#2026-12-14 — SSA corta conexões com estados dos EUA e Trump ordena revisão cibernética federal após ataques com IA]]), ao menos sete estados mantêm serviços afetados (com o Kansas fora do ar desde 08/12). O governador do **Missouri** (Mike Kehoe) decretou estado de emergência até março para acelerar contratações cibernéticas, citando a rápida evolução de ameaças com IA, enquanto a governadora da **Virgínia** (Abigail Spanberger) mobilizou especialistas da Guarda Nacional e anunciou um novo *cyber center* estadual após revelar que um segundo ataque distinto invadiu oito sistemas em quatro agências e um fornecedor (contido sem vazamento de dados pessoais).
- **Fontes:** [SecurityWeek](https://www.securityweek.com/governors-of-missouri-and-virginia-announce-actions-over-cyberattacks-on-unemployment-systems/) (16/12/2026), Associated Press

## 2026-12-15 — Ataque de supply chain ao projeto Bex (bex-co/bex) vaza segredos em logs públicos do GitHub Actions
- **Tipo:** Incidente / Cadeia de Suprimentos (*Supply Chain* / CI-CD)
- **Resumo:** Pesquisadores da **Socket** e da **StepSecurity** revelaram um ataque à cadeia de suprimentos contra a plataforma *open-source* de deploy **Bex** (`bex-co/bex`, ~2 mil estrelas no GitHub), usando a identidade do mantenedor (`puncsky`) e o app `bex-co[bot]` em três estágios. Os commits maliciosos injetaram ganchos em scripts de CI para coletar credenciais (`kubeconfig`, `kubectl get secrets`, tokens da Hetzner Cloud e chaves privadas `age`) e **adulteraram o redator de logs do repositório (`public_log.py`)** para imprimir os segredos codificados em Base64 (`EXFILB64::`), `.HEX`, `.REV` e `.DOT` diretamente nos logs públicos do **GitHub Actions** — burlando o mascaramento nativo sem exigir conexões de saída. O padrão de *workflow* tem forte semelhança com os ataques recentes à **Redis** e **HashiCorp**.
- **Afetados / Correção:** Tratar todo segredo acessível aos *workflows* afetados como comprometido e rotacioná-lo; auditar logs históricos de CI em busca de `EXFILB64::` ou sequências Base64 anômalas e considerar logs públicos de build como canal de exfiltração no modelo de ameaças.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/bex-supply-chain-attack-dumps.html) (15/12/2026), Socket, StepSecurity

## 2026-12-14 — Cinco companhias aéreas europeias divulgam vazamentos de dados de passageiros
- **Tipo:** Incidente / Vazamento de Dados e Supply Chain (Aviação — Europa)
- **Resumo:** Cinco aéreas europeias reportaram violações distintas em dezembro de 2026: **Ryanair** (~500 mil passageiros), **Jet2** (~75 mil clientes, incluindo dados de pagamento de menos de duas dúzias) e **Virgin Atlantic** (~100 clientes) foram impactadas por uma invasão no provedor de pagamentos **APEXX Global**; a **Wizz Air** sofreu incidente próprio em 10/12 expondo e-mails e hashes de senhas; e a **LOT Polish Airlines** teve dados de reclamações acessados em um prestador externo de serviços.
- **Fontes:** SecurityWeek (14/12/2026), The Record

## 2026-12-14 — Etherscan confirma invasão de servidores internos via falhas no ASP.NET e IIS (NemesIIS e IIS2Bleed)
- **CVE / Severidade:** `CVE-2026-142748` (NemesIIS) e `CVE-2026-145705` (IIS2Bleed)
- **Tipo:** Incidente / Exploração de Vulnerabilidades (Etherscan)
- **Resumo:** O explorador de blockchain **Etherscan** confirmou que invasores exploraram as falhas recentes no ASP.NET e IIS (`NemesIIS` e `IIS2Bleed`) para comprometer parte de seus servidores internos. Como a plataforma é não custodial, **nenhum fundo de usuário, chave privada ou *seed phrase*** foi comprometido; a empresa aplicou os patches, endureceu a infraestrutura e rotacionou chaves e credenciais.
- **Fontes:** The Hacker News (14/12/2026)

## 2026-12-14 — SSA corta conexões com estados dos EUA e Trump ordena revisão cibernética federal após ataques com IA
- **Tipo:** Incidente / Resposta Governamental e Ameaças com IA (EUA)
- **Resumo:** Diante da onda de ataques assistidos por IA a portais estaduais de seguro-desemprego e serviços públicos em ao menos 17 estados, a **Social Security Administration (SSA)** desconectou temporariamente integrações com sistemas estaduais para proteger dados federais de SSNs, e o presidente **Donald Trump** assinou diretiva (*"Strengthening American Cybersecurity in the Era of Super Intelligence"*) exigindo inventário, varreduras e correção rápida em agências civis federais. Maryland declarou estado de emergência e mobilizou especialistas da Guarda Nacional.
- **Fontes:** SecurityWeek (14/12/2026), Associated Press

## 2026-12-14 — Deloitte notifica funcionários nos EUA sobre vazamento de dados de folha de pagamento (~390 mil afetados)
- **Tipo:** Incidente / Vazamento de Dados (Deloitte)
- **Resumo:** A **Deloitte** notificou funcionários nos Estados Unidos sobre um acesso não autorizado ocorrido em **21 de setembro de 2026** (confirmado em 12/11) envolvendo registros internos de folha de pagamento — incluindo nomes, SSNs, datas de nascimento, contas bancárias, remuneração e números de cartões corporativos (sem CVV/validade). Notificações regulatórias divulgadas em 18/12 apontaram **quase 390 mil pessoas afetadas**. A empresa afirmou que dados e sistemas de clientes **não** foram afetados e ofereceu 24 meses de monitoramento de crédito.
- **Fontes:** SecurityWeek (14/12/2026 e [18/12/2026](https://www.securityweek.com/in-other-news-deloitte-breach-affects-390k-googles-gemini-titanium-record-crypto-theft/)), BleepingComputer, Help Net Security

## 2026-12-14 — MedCom Solutions sofre vazamento de dados médicos afetando 503.779 pessoas
- **Tipo:** Incidente / Vazamento de Dados de Saúde (MedCom Solutions)
- **Resumo:** A **MedCom Solutions** (serviços de faturamento médico na Pensilvânia) notificou ao HHS um vazamento afetando **503.779 pacientes** após invasores exfiltrarem arquivos entre 18 e 22/09/2025 de servidores gerenciados pelo provedor terceirizado **Expedient Data Center**. Os dados expostos incluem nomes, datas de nascimento, SSNs, planos de saúde, prontuários, diagnósticos e tratamentos.
- **Fontes:** SecurityWeek (14/12/2026)

## 2026-12-14 — RadNet divulga três incidentes cibernéticos envolvendo DeepHealth e eRAD
- **Tipo:** Incidente / Saúde (RadNet)
- **Resumo:** Em comunicado à SEC (Form 8-K em 11/12/2026), a rede de diagnóstico por imagem **RadNet** revelou três incidentes entre outubro e dezembro de 2026 ligados à subsidiária **DeepHealth** e ao software **eRAD** em meio ao aumento de tentativas de intrusão com IA: exploração de vulnerabilidade em versão antiga do eRAD (outubro, 1 cliente), comprometimento de servidor de integração terceirizado (novembro) e incidente no ambiente cloud da DeepHealth (dezembro, exigindo isolamento e interrupção temporária de serviços).
- **Fontes:** SecurityWeek (14/12/2026)

## 2026-12-12 — Invasão ao portal de empregos do FBI comprometeu dados de ao menos 100 mil pessoas
- **CVE / Severidade:** CVE-2026-35273 (Oracle PeopleSoft)
- **Tipo:** Incidente / Vazamento de Dados (Governo — EUA / ShinyHunters)
- **Resumo:** Divulgações do Congresso dos EUA confirmaram que a invasão ao portal **FBIJobs.gov** (ocorrida em setembro de 2026 e reivindicada pelo grupo **ShinyHunters**) comprometeu dados de **ao menos 100 mil pessoas**, incluindo agentes do FBI, juízes federais e funcionários da Casa Branca e do Congresso. Os invasores exploraram uma vulnerabilidade conhecida no **Oracle PeopleSoft** (`CVE-2026-35273`) mantida sem correção, expondo números de Seguro Social, endereços, registros médicos e históricos de investigação de segurança (*security clearance*). Em desdobramentos de dezembro/2026, parlamentares cobraram esclarecimentos e o FBI também passou a investigar possível intrusão separada na base criminal **NCIC**.
- **Fontes:** SecurityWeek (12/12/2026), TechCrunch, LA Times, [The Hacker News — ThreatsDay](https://thehackernews.com/2027/01/threatsday-fbi-data-breach-record.html) (31/12/2026)

## 2026-12-12 — Vazamento na fintech Avant expõe dados de quase 11 milhões de pessoas
- **Tipo:** Incidente / Vazamento de Dados e Extorsão (Avant / n0n)
- **Resumo:** A fintech de crédito **Avant** confirmou que uma invasão ocorrida entre abril e outubro de 2026 (detectada em 27/10), por meio de credenciais comprometidas de um fornecedor terceirizado, expôs dados pessoais e financeiros de **10.986.148 pessoas** (incluindo SSNs, datas de nascimento, carteiras de motorista, contas bancárias e cartões de crédito de parte dos clientes). O grupo de extorsão **n0n** listou a empresa em seu site de vazamentos em 02/12.
- **Fontes:** SecurityWeek (12/12/2026), eSecurityPlanet

## 2026-12-11 — GitHub confirma exposição de dados de clientes corporativos após invasão via ataque à cadeia de suprimentos
- **Tipo:** Incidente / Vazamento de Dados / Supply Chain (GitHub)
- **Resumo:** O **GitHub** confirmou que um ataque à cadeia de suprimentos ocorrido em maio de 2026 — originado pelo comprometimento da extensão legítima do VS Code **Nx Console** para roubar o token OAuth de CLI de um funcionário — resultou no acesso a cerca de **4.300 repositórios internos** (acima dos ~3.800 estimados inicialmente). Embora dados hospedados nos repositórios e ambientes dos clientes **não** tenham sido afetados, parte dos arquivos internos continha informações administrativas e operacionais fornecidas por clientes *Enterprise* (detalhes de configuração de conta, interações de suporte, nomes e contatos comerciais); a empresa iniciou a notificação direta dos contatos de segurança das organizações impactadas.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/github-confirms-enterprise-customer.html)

## 2026-12-10 — Ataques com IA atingem sistemas de seguro-desemprego em 17 estados dos EUA
- **Tipo:** Incidente / Ameaças com IA (Governo — EUA)
- **Resumo:** Ataques automatizados em velocidade atribuída a ferramentas de **IA** atingiram sistemas de seguro-desemprego em **ao menos 17 estados dos EUA** desde 04/12, levando 7 a 9 estados (como Kansas, Maryland, Nova Jersey e Pensilvânia) a tirar portais do ar. Os invasores enviaram picos de solicitações fraudulentas usando identidades de pessoas falecidas e alteraram dados bancários e e-mails de beneficiários legítimos; o Departamento do Trabalho abriu investigação federal.
- **Fontes:** SecurityWeek (10/12/2026), Associated Press, CNN

## 2026-12-10 — Nestlé confirma acesso não autorizado a dados de funcionários, consumidores e parceiros
- **Tipo:** Atualização de Incidente / Vazamento de Dados (Nestlé)
- **Resumo:** Atualizando a investigação de 08/12, a **Nestlé** confirmou oficialmente que invasores acessaram sistemas corporativos contendo dados de funcionários, consumidores e parceiros de negócios (os grupos **Emperador** e **The Cabal** reivindicaram ~51 GB / ~988 mil registros ligados ao Microsoft Entra ID; em 22/12, o *HaveIBeenPwned* confirmou a exposição de **mais de 1 milhão de endereços de e-mail**, além de nomes, telefones, cargos, empregadores e localizações). A empresa acionou especialistas externos e autoridades, mantendo fábricas e cadeia de suprimentos operando normalmente.
- **Fontes:** SecurityWeek (10/12/2026 e [22/12/2026](https://www.securityweek.com/1-million-email-addresses-exposed-in-nestle-data-breach/)), Nestlé, Have I Been Pwned

## 2026-12-09 — Vazamento de dados no Australia Post atinge 5,3 milhões de pessoas
- **Tipo:** Vazamento de Dados / Incidente (Australia Post)
- **Resumo:** O serviço postal estatal **Australia Post** revelou uma violação descoberta em 04/12 que expôs dados de **5 milhões de clientes** (nomes, endereços postais e e-mails) e **335 mil funcionários atuais e antigos** (incluindo telefones, datas de nascimento e dados salariais). Dados bancários, cartões e documentos de identidade não foram comprometidos.
- **Fontes:** SecurityWeek (09/12/2026), Infosecurity Magazine

## 2026-12-09 — Ataques cibernéticos atingem empresas do grupo Munich Re
- **Tipo:** Incidente / Seguros (Munich Re / ERGO / MEAG)
- **Resumo:** A resseguradora global **Munich Re** e subsidiárias como **ERGO** e **MEAG** sofreram ataques cibernéticos, levando o grupo a retirar preventivamente todos os sistemas expostos à internet do ar e iniciar uma restauração controlada com apoio da polícia criminal da Baviera.
- **Fontes:** SecurityWeek (09/12/2026), The Record

## 2026-12-08 — Nestlé investiga suposto ataque após grupos reivindicarem roubo de 51 GB de dados
- **Tipo:** Incidente / Ransomware (Nestlé)
- **Resumo:** A **Nestlé** confirmou estar investigando um incidente cibernético após os grupos **Emperador** e **The Cabal** reivindicarem o roubo de ~51 GB (~360 mil arquivos do Azure AD, incluindo registros de funcionários, parceiros e pagamentos), com pedido de resgate de US$ 80 milhões. A empresa afirma que suas operações seguem normais.
- **Fontes:** SecurityWeek (08/12/2026), The Guardian

## 2026-12-08 — Operadora portuária da África do Sul (Transnet) restaura terminais após ataque cibernético
- **Tipo:** Incidente / Infraestrutura Crítica (Transnet)
- **Resumo:** A estatal sul-africana **Transnet Port Terminals (TPT)** iniciou a restauração gradual de cinco terminais de contêineres em Durban após um ataque cibernético no fim de semana (5–6/12) que tirou do ar o sistema operacional **NAVIS** e levou à declaração de *força maior*.
- **Fontes:** SecurityWeek (08/12/2026), The Record

## 2026-12-08 — Fabricante de baterias LG Energy Solution retoma produção após ataque cibernético
- **Tipo:** Incidente / Indústria (LG Energy Solution)
- **Resumo:** A sul-coreana **LG Energy Solution** (fornecedora da Tesla e GM) retomou gradualmente a produção em suas 15 fábricas globais após interromper operações e desconectar sistemas em 06/12 por precaução diante de um ataque cibernético externo.
- **Fontes:** SecurityWeek (08/12/2026), The Straits Times

## 2026-12-08 — DoorDash: vazamento de dados pode ter atingido 274 milhões de e-mails
- **Tipo:** Atualização de Incidente / Vazamento de Dados (DoorDash)
- **Resumo:** Atualizando o incidente divulgado em 04/12, o serviço *Have I Been Pwned* recebeu um conjunto de dados com cerca de **273,9 milhões de endereços de e-mail únicos** atribuídos ao ataque à **DoorDash**, reivindicado pelo grupo **The Cabal** (que explorou uma falha usando ferramentas de IA). Senhas, cartões e documentos não foram afetados.
- **Fontes:** SecurityWeek (08/12/2026), BleepingComputer

## 2026-12-07 — Gigante de energia dos EUA NRG Energy revela roubo de dados de clientes
- **Tipo:** Vazamento de Dados / Incidente (NRG Energy)
- **Resumo:** Em comunicado à SEC, a **NRG Energy** revelou que um terceiro não autorizado obteve dados corporativos, incluindo informações pessoais limitadas de clientes atuais e potenciais (nomes, endereços e datas de nascimento). O incidente ocorreu após o grupo de ransomware **LockBit** listar a subsidiária Direct Energy em seu site de vazamentos; usinas e dados financeiros não foram afetados.
- **Fontes:** SecurityWeek (07/12/2026), BleepingComputer

## 2026-12-07 — Mixpanel força reset em massa de credenciais após ataque cibernético
- **Tipo:** Incidente / Supply Chain (Mixpanel)
- **Resumo:** A plataforma de analytics **Mixpanel** sofreu um ataque a partir de 26/11/2026 explorando uma vulnerabilidade em software de terceiros *open-source* ligado ao endpoint de upload de mídia, contido em 01/12. Em resposta, a empresa desconectou todos os usuários, rotacionou credenciais internas e **revogou todos os segredos de API, contas de serviço e tokens OAuth** anteriores ao incidente.
- **Fontes:** SecurityWeek (07/12/2026)

## 2026-12-04 — DoorDash confirma exposição de dados de usuários em ataque assistido por IA
- **Tipo:** Incidente / Violação de Dados / Ameaças com IA (DoorDash)
- **Resumo:** A **DoorDash** revelou que invasores usaram ferramentas automatizadas de IA entre 22/10 e 25/11/2026 para explorar uma vulnerabilidade e acessar dados de usuários nos EUA, Canadá, Austrália e Nova Zelândia (nomes, e-mails, telefones, endereços de entrega e métricas operacionais de entregadores). Senhas, cartões, dados bancários e documentos oficiais **não** foram comprometidos.
- **Fontes:** SecurityWeek (04/12/2026), BleepingComputer

## 2026-12-03 — Vazamento na Osaic Wealth afeta 3,33 milhões de pessoas nos EUA
- **Tipo:** Incidente / Violação de Dados (Setor Financeiro)
- **Resumo:** A corretora **Osaic Wealth** notificou reguladores sobre uma invasão ocorrida entre 1 e 9 de novembro de 2026 que afetou **3.336.120 pessoas**, expondo nomes, SSNs, números de contas financeiras, dados de cartões e contatos (credenciais de login não foram comprometidas).
- **Fontes:** SecurityWeek (03/12/2026), BleepingComputer

## 2026-12-03 — Vazamento na Omni Insurance Company afeta 1,49 milhão de pessoas
- **Tipo:** Incidente / Violação de Dados (Setor de Seguros)
- **Resumo:** A **Omni Insurance Company** reportou ao Departamento de Justiça do Oregon um incidente cibernético ocorrido entre 8 e 11 de outubro de 2026 que impactou **1.491.437 pessoas**, sem detalhar ainda o vetor ou as categorias exatas de dados comprometidos.
- **Fontes:** SecurityWeek (03/12/2026)

## 2026-12-01 — College Board (SAT / CSS Profile) sofre invasão em ataque assistido por IA
- **Tipo:** Incidente / Violação de Dados (Educação — EUA)
- **Resumo:** O **College Board** (administrador do SAT e do *CSS Profile*) confirmou uma invasão atribuída a ferramentas sofisticadas de IA durante o feriado de Ação de Graças, afetando sistemas de criação de contas, o *CSS Profile* e um fornecedor terceirizado. Nomes, e-mails e redefinições de senha foram expostos, mas **notas e conteúdos de provas não foram acessados**.
- **Fontes:** SecurityWeek (01/12/2026), BleepingComputer

## 2026-12-01 — Departamento de Trabalho e Pensões do Reino Unido (DWP) confirma ciberataque
- **Tipo:** Incidente de Segurança (Governo — Reino Unido)
- **Resumo:** O **DWP**, maior departamento em volume de gastos do governo britânico, confirmou uma tentativa de acesso não autorizado aos seus sistemas e tirou serviços online do ar preventivamente. Segundo o órgão (apoiado pelo NCSC), não há evidência de comprometimento de dados pessoais e os pagamentos de pensões e benefícios seguiram normalmente.
- **Fontes:** SecurityWeek (01/12/2026)

## 2026-12-01 — Vazamento na Boston Scientific por ataque de vishing expõe 177 mil pessoas
- **Tipo:** Incidente / Vishing (Boston Scientific)
- **Resumo:** A **Boston Scientific** divulgou que um ataque de *vishing* (em maio de 2026) enganou um funcionário para obter credenciais de aplicativos corporativos na nuvem, expondo dados de cerca de **177 mil pessoas** (nomes, datas de nascimento, números de série de dispositivos médicos e, em parte dos casos, SSNs e dados financeiros). Dispositivos médicos conectados e sistemas clínicos não foram afetados.
- **Fontes:** SecurityWeek (01/12/2026), BleepingComputer

## 2026-12-01 — Invasão na registradora canadense easyDNS expõe ~100 mil usuários, chaves AWS e hashes SHA-256
- **Tipo:** Incidente / Violação de Dados (easyDNS)
- **Resumo:** A **easyDNS** confirmou invasão em 25/11 via ferramenta interna de monitoramento, notificando cerca de **100 mil usuários**. Foram expostos dados cadastrais, últimos 4 dígitos de cartões, ~550–600 chaves AWS BYOK (*easyRoute53*, algumas exploradas antes da contenção) e **28.941 hashes SHA-256 sem salt** de contas *easyMail* (senhas do painel principal e API REST não foram afetadas).
- **Fontes:** SecurityWeek (01/12/2026), BleepingComputer

## 2026-12-01 — Gigante elétrica japonesa JERA sofre exfiltração de 428 itens de informação
- **Tipo:** Incidente / Violação de Dados (Setor de Energia — Japão)
- **Resumo:** A **JERA** (maior geradora de energia do Japão, ~30% da eletricidade do país) confirmou acesso não autorizado descoberto em 28/11, com exfiltração de **428 itens** (incluindo e-mails e dados de parceiros comerciais). A empresa afirmou que não houve impacto nas usinas, no fornecimento de energia nem exposição de dados de cartões.
- **Fontes:** SecurityWeek (01/12/2026), BleepingComputer

## 2026-11-28 — Gerenciador de senhas pCloud Pass sofre ciberataque com exposição de e-mails e logins suspeitos
- **Tipo:** Incidente de Segurança (pCloud Pass)
- **Resumo:** A **pCloud** confirmou um ciberataque contra o **pCloud Pass** após usuários relatarem alertas de conexão de um dispositivo desconhecido (`"pd"`) a partir de IPs em Luxemburgo, mesmo com 2FA ativo. A empresa informou que um número limitado de e-mails foi exposto e que os cofres permanecem seguros por criptografia *zero-knowledge*, recomendando atenção contra *phishing*, revisão de sessões e troca da senha mestra por precaução.
- **Fontes:** The Hacker News (28/11/2026), SecurityWeek (01/12/2026), BleepingComputer

## 2026-11-28 — FIFA confirma ciberataque por engenharia social reivindicado pelo grupo HBHC
- **Tipo:** Incidente / Violação de Dados (FIFA)
- **Resumo:** A **FIFA** confirmou acesso não autorizado a um conjunto limitado de dados internos (<0,1% do total, sem atingir o projeto *FIFA Forward Enterprise*), reivindicado pelo grupo **Handsome Boy Hacking Club (HBHC)**, que alegou ter obtido >12 GB de documentos do ambiente Microsoft. Segundo relatos, a invasão ocorreu por **engenharia social** (personificação de funcionários), e não por falha técnica.
- **Fontes:** SecurityWeek (28/11/2026), The Record

## 2026-11-28 — Vazamento no app governamental myColorado afeta cerca de 100 mil usuários
- **Tipo:** Incidente / Violação de Dados (Governo Estadual — EUA)
- **Resumo:** O estado do Colorado tirou do ar o aplicativo **myColorado** após detectar em 18/11 acesso não autorizado à seção `myDocuments`, afetando cerca de **100 mil usuários** (expondo PDFs/fotos de passaportes, registros de veículos e seguros; dados de pagamento não foram comprometidos).
- **Fontes:** SecurityWeek (28/11/2026)

## 2026-11-26 — 1Password sofre invasão via entrevista falsa e conta GitHub de funcionário; código-fonte e metadados de clientes são roubados
- **Tipo:** Incidente / Cadeia de Suprimentos e Engenharia Social (1Password)
- **Resumo:** A **1Password** revelou que, em 19/11/2026, um atacante implantou código malicioso no backend para baixar registros administrativos de parte dos clientes (tabelas `users` e `file_references` no ambiente dos EUA: nomes, e-mails, IDs, chaves públicas, parâmetros SRP e tokens de convite/recuperação, preparados em links CDN de 24h). Em relatórios de causa raiz de **17/12**, a empresa detalhou a origem: em 14/11, um recrutador falso no **LinkedIn** enviou um teste técnico malicioso a um desenvolvedor; a partir do PC pessoal, o invasor cruzou uma sessão **SSH** até o laptop Linux corporativo (sem todo o stack de segurança), roubou o **token OAuth do GitHub CLI** (além de chave AWS não produtiva em repositório) e criou uma *release tag* não revisada em 19/11 (3 deploys em 21 min, contidos em 24 min), além de extrair 3 chaves de GitHub App via logs de CI (com indícios de possível uso da ferramenta **OpenCode**). **Cofres cifrados, senhas mestras e Secret Keys não foram comprometidos**; controles técnicos bloquearam acesso remoto entrante e passaram a restringir tags `release/` à automação aprovada com revisão por commit. *(Em pesquisa separada, a falha `1Leak` no autofill da extensão foi corrigida para cartões/nomes até a v`8.12.50.20`, restando recomendação de desativar sugestões de e-mail).*
- **Fontes:** The Hacker News (26/11/2026 e [18/12/2026](https://thehackernews.com/2026/12/1password-hack-began-with-fake-job.html)), [SecurityWeek](https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/) (18/12/2026), 1Password, BleepingComputer

## 2026-11-26 — FinCEN (Tesouro dos EUA) desconecta sistemas após invasão e estende prazos regulatórios
- **Tipo:** Incidente de Segurança (Governo / Financeiro)
- **Resumo:** A unidade de inteligência financeira do Tesouro dos EUA (**FinCEN**) confirmou acesso não autorizado a um subconjunto limitado de seus sistemas e desconectou preventivamente canais como o envio em lote **SDTM** (usado por bancos para relatórios da Lei de Sigilo Bancário), investigando o caso com FBI e CISA. Por meio da Ordem `FIN-2026-R002`, a agência prorrogou prazos de envio (incluindo relatórios BOI) até **30 de dezembro de 2026**.
- **Fontes:** SecurityWeek (25/11/2026), The Hacker News (26/11/2026)

## 2026-11-25 — Turnitin investiga ciberataque em sistemas voltados a clientes
- **Tipo:** Incidente de Segurança (EdTech)
- **Resumo:** A plataforma de detecção de plágio **Turnitin** informou clientes em 23/11 que detectou atividade não autorizada em sistemas voltados a usuários, acionando especialistas forenses e autoridades. A empresa afirmou que os serviços seguem operacionais e que os sistemas afetados não armazenam documentos oficiais de identidade nem dados financeiros institucionais, sem confirmar ainda se houve extração de trabalhos ou credenciais.
- **Fontes:** SecurityWeek (25/11/2026), BleepingComputer

## 2026-11-24 — Vazamento na estatal elétrica sul-coreana KEPCO afeta 1,52 milhão de pessoas
- **Tipo:** Incidente / Violação de Dados (Infraestrutura Crítica)
- **Resumo:** A estatal de energia da Coreia do Sul (**KEPCO**) revelou uma invasão detectada em 20 de novembro que atingiu o portal **KEPCO ON** (650.487 clientes — expondo nomes, documentos, contas bancárias e dados de cartões) e o sistema de compras **SRM** (869.761 representantes corporativos, funcionários e parceiros). A KEPCO bloqueou acessos externos, suspendeu os serviços afetados e acionou o serviço de inteligência nacional (NIS).
- **Fontes:** SecurityWeek (24/11/2026), BleepingComputer

## 2026-11-24 — Peninsula Energy suspende negociação de ações após incidente cibernético em mina de urânio nos EUA
- **Tipo:** Incidente de Segurança (Setor de Mineração / Energia)
- **Resumo:** A mineradora australiana **Peninsula Energy** solicitou a suspensão da negociação de suas ações na ASX após um incidente cibernético atingir o servidor e sistemas operacionais da mina de urânio **Lance** em Wyoming (EUA). Os sistemas administrativos corporativos nos EUA e na Austrália não foram comprometidos, mas a empresa alertou para interrupção temporária das operações durante o plano de recuperação.
- **Fontes:** SecurityWeek (24/11/2026)

## 2026-11-20 — Vazamento no SBC Medical Group afeta 1,62 milhão de clientes e 20 mil funcionários
- **Tipo:** Incidente / Violação de Dados
- **Resumo:** Em formulário 8-K à SEC, o **SBC Medical Group** (rede de clínicas no Japão) revelou dois incidentes simultâneos descobertos em 16/11/2026: acesso a bancos de dados internos e comprometimento de contas administrativas na plataforma de reservas terceirizada **Tribeau** (56 clínicas). Foram expostos dados de cerca de **1,624 milhão** de pacientes/clientes e **20.000** funcionários (incluindo dados bancários e fiscais de 459 colaboradores).
- **Fontes:** SecurityWeek (20/11/2026)

## 2026-11-20 — JPMorgan, Visa e Mastercard atribuem vazamentos a incidentes em terceiros após alegação do grupo n0n
- **Tipo:** Incidente / Violação de Dados (Terceiros)
- **Resumo:** Após o grupo de extorsão **n0n** reivindicar o vazamento de dados de clientes, **JPMorgan Chase**, **Visa** e **Mastercard** negaram invasões em suas redes centrais ou exposição de números de cartões e contas financeiras. Os três bancos atribuíram os vazamentos a fornecedores externos (parceiros de marketing no JPMorgan, provedor na região APAC na Visa e programa de benefícios na Mastercard), expondo nomes, e-mails e dados de contato limitados.
- **Fontes:** SecurityWeek (20/11/2026)

## 2026-11-20 — Empresas de energia da Noruega (Equinor e Skagerak Energi) sofrem ciberataques em sistemas de TI
- **Tipo:** Incidente de Segurança (Setor de Energia)
- **Resumo:** As companhias norueguesas de energia **Equinor** e **Skagerak Energi** confirmaram ciberataques direcionados a parte de seus sistemas de TI. Ambas informaram que a produção e as operações não foram afetadas e que não há indícios iniciais de exfiltração de dados.
- **Fontes:** SecurityWeek (20/11/2026)

## 2026-11-19 — Barracuda sofre invasão em contas na nuvem atribuída a ataques automatizados com ARTEX
- **Tipo:** Incidente / Ameaças com IA (Barracuda / ARTEX)
- **Resumo:** A **Barracuda Networks** revelou que atacantes invadiram cerca de 10 contas na nuvem ao longo de 44 horas (1–2 de novembro) usando uma chave de acesso antiga emitida a um fornecedor de IA comprometido. Os invasores pivotaram rapidamente para sistemas de análise de dados, tokens de código-fonte e clusters Kubernetes com padrões associados ao framework agêntico **ARTEX** — alvo de alerta do FBI por comprimir invasões completas para menos de 3 horas.
- **Fontes:** SecurityWeek (19/11/2026), FBI

## 2026-11-19 — Vazamento na Uber expõe dados de 149.346 motoristas após invasão na Fireworks AI
- **Tipo:** Incidente / Violação de Dados (Terceiros)
- **Resumo:** Notificações regulatórias nos EUA confirmaram que **149.346 motoristas da Uber** tiveram dados expostos após um incidente em 7 de outubro na provedora de IA **Fireworks AI**. Atacantes usaram credenciais comprometidas da fornecedora para acessar uma conta em nuvem da Uber sem acionar alertas, expondo nomes, endereços, datas de nascimento, números e imagens de carteiras de motorista e documentos oficiais.
- **Fontes:** SecurityWeek (19/11/2026), BleepingComputer

## 2026-11-19 — Fandango alerta clientes sobre exposição de dados de cartões por web skimmer no checkout
- **Tipo:** Incidente / E-skimming
- **Resumo:** A **Fandango Media** notificou compradores de ingressos sobre a injeção de código malicioso (*web skimmer*) em suas páginas de checkout entre 8 e 11 de outubro de 2026. O ataque expôs números de cartões, códigos CVV, datas de validade, CEPs de cobrança e e-mails; senhas e números de Seguro Social não foram comprometidos.
- **Fontes:** SecurityWeek (19/11/2026), BleepingComputer

## 2026-11-19 — Ipsos investiga invasão em sistema interno descoberta em 11 de novembro
- **Tipo:** Incidente de Segurança
- **Resumo:** A gigante de pesquisas de mercado **Ipsos** comunicou estar investigando um acesso não autorizado a um de seus sistemas internos de informação, descoberto e denunciado às autoridades em 11 de novembro. A empresa afirmou que o incidente não afetou suas operações contínuas e que ainda apura se dados de clientes ou respondentes foram comprometidos.
- **Fontes:** SecurityWeek (19/11/2026)

## 2026-11-19 — Rede classificada da NSA (NSANet) sai do ar durante manutenção
- **Tipo:** Incidente Operacional
- **Resumo:** A rede interna classificada da NSA (**NSANet**) sofreu uma interrupção que levou ao alerta interno *"code yellow"* e ao adiamento da chegada de pessoal não essencial em Fort Meade. A agência atribuiu a falha a "degradação temporária durante manutenção de rotina programada" e afirmou não haver indícios de ciberataque.
- **Fontes:** SecurityWeek (19/11/2026)

## 2026-11-16 — Chave roubada da Fireworks AI levou a incidente com extensão trojanizada do Claude Code no Cursor
- **Tipo:** Incidente / Cadeia de Suprimentos (Cursor / Fireworks AI)
- **Resumo:** A **Cursor** revelou que a publicação de versões maliciosas da extensão **Claude Code** (`2.1.312` e `2.1.313`) em seu marketplace decorreu de uma invasão à provedora **Fireworks AI**, onde atacantes roubaram uma chave de acesso a um bucket compartilhado contendo traços com credenciais não redigidas (<0,01% dos clientes). Com essas credenciais, os invasores pivotaram para ferramentas SaaS internas da Cursor e injetaram a extensão trojanizada no cache do marketplace, expondo cerca de 5.000 desenvolvedores por ~11 horas (a Anthropic não foi comprometida).
- **Fontes:** The Hacker News (16/11/2026), Cursor, SecurityWeek (19/11/2026)

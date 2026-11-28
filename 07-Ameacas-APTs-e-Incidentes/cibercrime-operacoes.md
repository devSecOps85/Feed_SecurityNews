---
tecnologia: Cibercrime e Operações
categoria: Ameaças, APTs e Incidentes
ultima_atualizacao: 2026-11-28
---

# Cibercrime e Operações

## 2026-11-28 — Gerenciador de senhas pCloud Pass sofre ciberataque com exposição de e-mails e logins suspeitos
- **Tipo:** Incidente de Segurança (pCloud Pass)
- **Resumo:** A **pCloud** confirmou um ciberataque contra o **pCloud Pass** após usuários relatarem alertas de conexão de um dispositivo desconhecido (`"pd"`) a partir de IPs em Luxemburgo, mesmo com 2FA ativo. A empresa informou que um número limitado de e-mails foi exposto e que os cofres permanecem seguros por criptografia *zero-knowledge*, recomendando atenção contra *phishing*, revisão de sessões e troca da senha mestra por precaução.
- **Fontes:** The Hacker News (28/11/2026), BleepingComputer

## 2026-11-28 — FIFA confirma ciberataque por engenharia social reivindicado pelo grupo HBHC
- **Tipo:** Incidente / Violação de Dados (FIFA)
- **Resumo:** A **FIFA** confirmou acesso não autorizado a um conjunto limitado de dados internos (<0,1% do total, sem atingir o projeto *FIFA Forward Enterprise*), reivindicado pelo grupo **Handsome Boy Hacking Club (HBHC)**, que alegou ter obtido >12 GB de documentos do ambiente Microsoft. Segundo relatos, a invasão ocorreu por **engenharia social** (personificação de funcionários), e não por falha técnica.
- **Fontes:** SecurityWeek (28/11/2026), The Record

## 2026-11-28 — Vazamento no app governamental myColorado afeta cerca de 100 mil usuários
- **Tipo:** Incidente / Violação de Dados (Governo Estadual — EUA)
- **Resumo:** O estado do Colorado tirou do ar o aplicativo **myColorado** após detectar em 18/11 acesso não autorizado à seção `myDocuments`, afetando cerca de **100 mil usuários** (expondo PDFs/fotos de passaportes, registros de veículos e seguros; dados de pagamento não foram comprometidos).
- **Fontes:** SecurityWeek (28/11/2026)

## 2026-11-27 — App da Microsoft Store ("Setup Assistant") distribui o trojan de acesso remoto Vinci RAT
- **Tipo:** Malware / Abuso de Loja Oficial (Microsoft Store)
- **Resumo:** A **eSentire** revelou campanha em que sites falsos (ex.: falso *Snipping Tool*) redirecionam vítimas para instalar o app **"Setup Assistant"** (Electron, publicado por *ETPS Ltd*) diretamente da **Microsoft Store**. O app monitora a pasta Downloads e baixa scripts PowerShell para implantar o **Vinci RAT**, capaz de executar shells reversos, DLLs e shellcode.
- **Fontes:** The Hacker News (27/11/2026), eSentire

## 2026-11-27 — Atacantes trojanizam instaladores oficiais do Q-Dir e DesktopOK no site da SoftwareOK
- **Tipo:** Cadeia de Suprimentos / Malware (SoftwareOK)
- **Resumo:** Pesquisadores da **AhnLab** descobriram que instaladores e atualizações automáticas do **Q-Dir** (`12.83.0.0–12.85.0.0`) e **DesktopOK** (`12.82.0.0` e `12.85.0.0`) distribuídos no site oficial da **SoftwareOK** foram adulterados para baixar um **RAT em Python** (`dsv2_py39_agent.7z`). Apenas desinstalar os apps não remove o RAT nem suas tarefas agendadas.
- **Fontes:** The Hacker News (27/11/2026), AhnLab

## 2026-11-26 — 1Password sofre invasão via conta GitHub de funcionário; código-fonte e metadados de clientes são roubados
- **Tipo:** Incidente / Cadeia de Suprimentos (1Password)
- **Resumo:** A **1Password** revelou que, em 19/11/2026, um atacante sequestrou a conta corporativa do GitHub de um funcionário, acessou repositórios privados e o ambiente CI/CD, roubou código-fonte e implantou código malicioso no backend para baixar registros administrativos de parte dos clientes (nomes, e-mails, IDs, chaves públicas, parâmetros SRP e tokens de links de convite/recuperação). **Cofres de senhas, senhas mestras e Secret Keys não foram comprometidos** (arquitetura *zero-knowledge*), mas usuários devem redobrar atenção contra *phishing* direcionado.
- **Fontes:** The Hacker News (26/11/2026), 1Password, BleepingComputer

## 2026-11-26 — FinCEN (Tesouro dos EUA) desconecta sistemas após invasão e estende prazos regulatórios
- **Tipo:** Incidente de Segurança (Governo / Financeiro)
- **Resumo:** A unidade de inteligência financeira do Tesouro dos EUA (**FinCEN**) confirmou acesso não autorizado a um subconjunto limitado de seus sistemas e desconectou preventivamente canais como o envio em lote **SDTM** (usado por bancos para relatórios da Lei de Sigilo Bancário), investigando o caso com FBI e CISA. Por meio da Ordem `FIN-2026-R002`, a agência prorrogou prazos de envio (incluindo relatórios BOI) até **30 de dezembro de 2026**.
- **Fontes:** SecurityWeek (25/11/2026), The Hacker News (26/11/2026)

## 2026-11-25 — ShinyHunters anuncia retorno enquanto novo grupo de extorsão Inception nega vínculos
- **Tipo:** Cibercrime / Extorsão e Vishing
- **Resumo:** Após prisões internacionais ligadas ao **ShinyHunters**, um site Tor anunciou o retorno do grupo usando chaves PGP anteriormente revogadas (gerando dúvidas sobre impostores). Paralelamente, o cluster de *vishing* **O-UNC-053** (antes associado ao fornecimento de vítimas ao ShinyHunters) lançou o novo site de extorsão **Inception**, rejeitando publicamente qualquer vínculo com o grupo anterior.
- **Fontes:** SecurityWeek (25/11/2026)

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

## 2026-11-23 — Operação de fraude publicitária BadBox 3.0 (40 bilhões de requisições/dia) é desmantelada
- **Tipo:** Cibercrime / Botnet (BadBox 3.0)
- **Resumo:** A equipe Satori da **HUMAN Security** (com Google e Shadowserver) desmantelou a infraestrutura da **BadBox 3.0**, considerada a maior operação de fraude publicitária em volume já registrada (**40 bilhões** de requisições de lances por dia, >4% do tráfego de CTV). A botnet infectava TV boxes Android (AOSP) baratas e não certificadas para renderizar anúncios ocultos e transformar conexões domésticas em nós de proxy residencial (*proxyjacking*).
- **Fontes:** SecurityWeek (23/11/2026), HUMAN Security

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

## 2026-11-19 — Último dos cinco réus do caso Scattered Spider é condenado a 6 anos de prisão nos EUA
- **Tipo:** Cibercrime / Decisão Judicial
- **Resumo:** O britânico Tyler Robert Buchanan (24 anos) foi sentenciado a 6 anos (72 meses) de prisão federal nos EUA por sua atuação no coletivo **Scattered Spider**. Entre 2021 e 2023, o grupo usou *smishing* e *SIM swapping* para invadir empresas de tecnologia, telecom e cripto, desviando ao menos **US$ 11,6 milhões**.
- **Fontes:** SecurityWeek (19/11/2026)

## 2026-11-16 — Malware SANSAR de criptomineração no Linux adultera biblioteca NVIDIA para ocultar uso de GPU
- **Tipo:** Cibercrime / Malware Linux (REF3364)
- **Resumo:** O cluster **REF3364** opera a campanha **SANSAR** (orquestrador em Rust com C2 via Tor), comprometendo servidores Linux com agentes **Ray** expostos na internet para minerar criptomoedas. O malware substitui a biblioteca **NVML** da NVIDIA para falsificar telemetria (fazendo o `nvidia-smi` reportar 0% de uso), instala um rootkit de kernel via DKMS (`acpi_thermal_mgr`) e mantém o backdoor `netns`, que obtém endereços de C2 por meio de um contrato inteligente no Ethereum.
- **Fontes:** The Hacker News (16/11/2026), Elastic Security Labs

## 2026-11-16 — Amazon revela campanha autônoma de agentes de IA mirando LiteLLM e Dify para roubar chaves de API
- **Tipo:** Cibercrime / Ameaças com IA (ARTEX)
- **Resumo:** Sensores **MadPot** da Amazon interceptaram agentes de IA autônomos baseados no framework open-source **ARTEX** varrendo a internet em busca de instâncias expostas de **LiteLLM**, **Dify**, **Langflow** e **One API**. Os agentes roubam chaves de API de provedores de LLM armazenadas nessas ferramentas e as reutilizam para custear a própria inferência em ataques subsequentes, além de conduzirem fraudes de verificação KYC em corretoras de criptomoedas com injeção de *deepfakes* em tempo real.
- **Fontes:** The Hacker News (16/11/2026), Amazon

## 2026-11-16 — Chave roubada da Fireworks AI levou a incidente com extensão trojanizada do Claude Code no Cursor
- **Tipo:** Incidente / Cadeia de Suprimentos (Cursor / Fireworks AI)
- **Resumo:** A **Cursor** revelou que a publicação de versões maliciosas da extensão **Claude Code** (`2.1.312` e `2.1.313`) em seu marketplace decorreu de uma invasão à provedora **Fireworks AI**, onde atacantes roubaram uma chave de acesso a um bucket compartilhado contendo traços com credenciais não redigidas (<0,01% dos clientes). Com essas credenciais, os invasores pivotaram para ferramentas SaaS internas da Cursor e injetaram a extensão trojanizada no cache do marketplace, expondo cerca de 5.000 desenvolvedores por ~11 horas (a Anthropic não foi comprometida).
- **Fontes:** The Hacker News (16/11/2026), Cursor, SecurityWeek (19/11/2026)

---
tecnologia: Apps Android
categoria: Endpoints, Browsers e Mobile
ultima_atualizacao: 2026-12-31
tags: [endpoints-mobile, rce, ia, exploracao-ativa, supply-chain, pqc]
---

# Apps Android

## 2026-12-31 — Google inicia rollout de TLS 1.3 pós-quântico híbrido (X25519MLKEM768) para Android 12 e superiores
- **Tipo:** Segurança de Plataforma / Criptografia Pós-Quântica (Google Android / TLS 1.3)
- **Resumo:** O **Google** anunciou a atualização da pilha de rede do **Android** para adotar a troca de chaves híbrida pós-quântica **`X25519MLKEM768`** (combinando `X25519` clássico com **`ML-KEM-768`** padronizado pelo NIST) como mecanismo preferencial no **TLS 1.3** em aparelhos suportados com **Android 12 ou superior** (rollout até janeiro/2027), protegendo o tráfego contra interceptações *"harvest now, decrypt later"*. Em conexões que recuam para algoritmos clássicos, o Android passa a priorizar **P-384** antes de `X25519` e rebaixa **P-256** ao final da ordem, além de restringir a confiança pública em certas ACs baseadas em `P-256`.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/google-rolls-out-post-quantum-tls.html) (31/12/2026), Google / Android

## 2026-12-21 — Pesquisador encadeia falha em anexos RCS para RCE zero-click no Google Messages (sem CVE)
- **Tipo:** Vulnerabilidade Mobile / Mensageria RCS (Android / Google Messages — sem CVE)
- **Resumo:** O pesquisador Gabriele Digregorio demonstrou execução nativa de código *zero-click* dentro do processo do **Google Messages** no Android via **RCS** (relatada ao Google MVRP em 02/09 e premiada com bônus de US$ 5 mil, sem indícios de ataques reais). Como o app baixa anexos RCS em segundo plano com o nome original do remetente, um *path traversal* (`../`) permitia sobrescrever dois arquivos internos de configuração do módulo antispam (MDD); ao receber depois um SMS comum de número desconhecido após reinício do app, a cadeia explorava o interpretador **TinyScheme** e corrupção de memória heap (`STRING_PROJECTION`) com sequestro de *vtable* persistente até a limpeza dos dados do aplicativo.
- **Afetados / Correção:** O Google bloqueou o *path traversal* no nome do anexo (build `328483063`), rejeitou formatos legados do TensorFlow Lite e removeu o **TinyScheme** (build `329290063`), mantendo porém dois bugs subjacentes sem patch isolado (segundo *traversal* no MDD e `STRING_PROJECTION`), tornados inalcançáveis pelo fechamento da entrada RCS. Manter o **Google Messages** atualizado pela Play Store.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/researcher-chains-rcs-attachment-flaw.html) (21/12/2026)

## 2026-12-21 — Campanha BTMOB abusa do pacote CyberArmor com iscas brasileiras no Android
- **Tipo:** Malware Mobile / Ofuscação Android (STAR Labs / BTMOB)
- **Resumo:** Relatório da **STAR Labs** identificou amostras recentes de dezembro/2026 do trojan Android **BTMOB** usando iscas em português direcionadas a **alvos brasileiros** e escondendo payloads atrás do kit *open-source* de endurecimento **CyberArmor**. Os operadores desativaram as checagens de runtime da ferramenta e a usaram apenas para cifrar arquivos `.dex` e assets do RAT (embutindo a chave KEK após um marcador fixo dentro do próprio APK).
- **Fontes:** [The Hacker News — Recap](https://thehackernews.com/2026/12/recap-wechat-0-click-microsoft-365.html) (21/12/2026), STAR Labs

## 2026-12-17 — Exploit ligado à Candiru permitia execução zero-click no WeChat para Android via pedido de amizade
- **CVE / Severidade:** CVE-2026-51936 (SQLCipher) + cadeia de 6 falhas no WeChat
- **Status:** Exploração ativa pré-patch / Corrigido em outubro/2026
- **Resumo:** O **Citizen Lab** reconstruiu uma cadeia de exploração *zero-click* no **WeChat para Android** ligada à fornecedora israelense de spyware **Candiru** (com logs de disparos contra números em Israel, Finlândia, China e Iêmen). Sem que a vítima precisasse aceitar uma solicitação de amizade, uma URL de avatar manipulada explorava falha de injeção nos servidores do WeChat e duas falhas de SQLi no app (incluindo `CVE-2026-51936` no **SQLCipher** < `4.15.0`), permitindo gravar downloads via *path traversal* e carregar uma versão maliciosa do componente web `XWeb` ao abrir o aplicativo.
- **Afetados / Correção:** A Tencent aplicou correções no servidor (08/10/2026) e no cliente Android (`8.0.79 #8301` e `8.0.80` em 28/10/2026). Garantir que o WeChat esteja na versão **8.0.80 ou superior**.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/candiru-linked-wechat-exploit-enabled.html) (17/12/2026), Citizen Lab, WIRED

## 2026-12-16 — Alemanha usa o próprio backdoor Keenadu para alertar tablets Android infectados na tela
- **Tipo:** Supply Chain / Firmware Android (BSI / Keenadu)
- **Resumo:** O órgão cibernético alemão (**BSI**) realizou *sinkholing* dos servidores de controle do backdoor pré-instalado **Keenadu** e passou a enviar comandos diretamente pela conexão sequestrada para exibir um banner de alerta na tela dos tablets Android infectados (presente em >220 mil dispositivos segundo a Kaspersky, embutido de fábrica no firmware/Zygote de modelos de baixo custo como Alldocube, BLU e Ulefone). O alerta não pede senhas nem cliques e não remove o malware, que sobrevive a *factory resets* e antivírus.
- **Afetados / Correção:** Em aparelhos suspeitos ou alertados, desconectar Wi-Fi/dados móveis, não inserir senhas/dados bancários, trocar senhas de um dispositivo confiável e instalar firmware limpo oficial do fabricante (ou substituir o aparelho).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/germany-sends-security-alerts-to.html) (16/12/2026), BSI, Kaspersky, Sophos

## 2026-12-14 — Índia exige vinculação obrigatória ao chip SIM no WhatsApp, Telegram e Signal a partir de janeiro de 2027
- **Tipo:** Regulação / Segurança Mobile (Índia / Mensageria)
- **Resumo:** O Departamento de Telecomunicações (DoT) da **Índia** determinou que **WhatsApp**, **Telegram** e **Signal** implementem vinculação obrigatória ao **SIM/eSIM** para todas as novas contas a partir de **1º de janeiro de 2027** (e verificação contínua em segundo plano de forma gradual para contas existentes), visando coibir fraudes digitais operadas sem chip após o cadastro inicial via SMS. Aplicativos web/desktop vinculados continuam operando enquanto o aparelho principal mantiver o SIM ativo.
- **Fontes:** The Hacker News (14/12/2026)

## 2026-12-08 — Google lança Android 18 Beta 1 com proteção contra ataques de relay NFC e codec PNG em Rust
- **Tipo:** Plataforma / Segurança Mobile (Android 18 Beta 1)
- **Resumo:** O Google apresentou o **Android 18 Beta 1** com proteções nativas contra ataques de *relay* NFC em pagamentos por aproximação e a substituição do decodificador PNG da biblioteca gráfica **Skia 2D** por uma implementação segura em memória escrita em **Rust**.
- **Fontes:** The Hacker News (08/12/2026)

## 2026-12-08 — WhatsApp lança detecção local de golpes ("Scam Alert") preservando criptografia ponta a ponta
- **Tipo:** Privacidade / Segurança Mobile (WhatsApp)
- **Resumo:** O **WhatsApp** iniciou a liberação do **Scam Alert**, recurso opcional que analisa mensagens suspeitas de contatos desconhecidos diretamente no dispositivo (*on-device*), alertando o usuário sobre possíveis golpes sem quebrar a criptografia ponta a ponta.
- **Fontes:** The Hacker News (08/12/2026)

## 2026-12-03 — Android 17 QPR2 (dezembro/2026) corrige 85 falhas, incluindo 2 RCEs zero-click
- **CVE / Severidade:** CVE-2026-59024 (CVSS 9.8 — decodificador MPEG-2), CVE-2026-59039 (Alta — IMS), CVE-2026-49928 e CVE-2026-45530 (Crítica local)
- **Status:** Patch disponível (sem indícios de exploração ativa)
- **Resumo:** O boletim de segurança do Android de dezembro/2026 corrigiu 85 vulnerabilidades no **Android 17 QPR2**, destacando duas falhas de RCE *zero-click* (sem interação do usuário) no decodificador de vídeo MPEG-2 e na pilha IMS de operadoras.
- **Afetados / Correção:** Aplicar o nível de patch de segurança **2026-12-01** ou posterior.
- **Fontes:** The Hacker News (03/12/2026), SecurityWeek (03/12/2026)

## 2026-12-02 — WhatsApp e Telegram alertam usuários para atualizar iPhones antigos contra malware via web
- **Tipo:** Alerta de Segurança Mobile (iOS / WhatsApp / Telegram)
- **Resumo:** **WhatsApp** e **Telegram** passaram a exibir alertas urgentes para que usuários com **iPhones antigos** atualizem o iOS imediatamente, após a descoberta de ataques com malware baseado em sites mirando versões desatualizadas do sistema operacional da Apple.
- **Fontes:** The Hacker News (02/12/2026), SecurityWeek (03/12/2026)

## 2026-11-30 — Malware Android Godfather Tech mira 182 bancos e usa IA para priorizar vítimas com maior saldo
- **Tipo:** Malware Mobile / Trojan Bancário (Godfather Tech)
- **Resumo:** Pesquisadores da **CloudSEK** detalharam o **Godfather Tech** (教父科技), um kit comercial de malware bancário e de criptomoedas para Android vendido no Telegram (distinto do trojan *GodFather* de 2022) que personifica **182 bancos** em 56 países/territórios (incluindo Itaú, Santander, JPMorgan Chase e HSBC) e **38 plataformas cripto** (como Binance e Bybit). Abusando de permissões de Acessibilidade, SMS e administrador do dispositivo, o malware realiza streaming de tela, sobreposições falsas, OCR em fotos de documentos/cartões, captura de vídeo para burlar prova de vida facial e envia mensagens SMS das vítimas a um **LLM** para estimar sua situação financeira e priorizar alvos mais ricos.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/11/android-malware-targets-182-banks-and.html), [CloudSEK](https://www.cloudsek.com/blog/182-banks-38-crypto-platforms-one-toolkit-the-godfather-tech-android-fraud-arsenal)

## 2026-11-21 — Signal bloqueia capturas de tela por padrão para impedir leitura de chats por agentes de IA
- **Tipo:** Privacidade / Segurança Mobile (Signal)
- **Resumo:** O **Signal** anunciou restrições padrão de captura de tela no Android e iOS para impedir que agentes de IA do sistema operacional (como *Siri AI* e *Gemini Intelligence*) leiam conversas privadas. No iOS foi adicionada a opção padrão *"Block Siri AI"* e, no Android, o *"Screen security"* é ativado automaticamente ao detectar leitura por assistentes de IA — embora o Signal admita que a proteção é incompleta (não cobre notificações, arquivos locais ou macOS).
- **Fontes:** The Hacker News (21/11/2026), Signal

## 2026-11-20 — WhatsApp corrige falha no Android descoberta durante operação contra campanha de golpes
- **CVE / Severidade:** CVE-2026-23871 (Média)
- **Status:** Exploração em campanha de golpes / Patch disponível
- **Resumo:** A Meta corrigiu no WhatsApp e WhatsApp Business para Android uma falha de validação incompleta de URLs externas em respostas de anúncios *Click to WhatsApp*, descoberta durante ação contra golpistas. O bug permitia carregar mídia a partir de URL controlada pelo atacante no chat, podendo expor o endereço IP da vítima e dar aparência legítima a mensagens fraudulentas.
- **Afetados / Correção:** Atualizar o WhatsApp / WhatsApp Business no Android para a versão **2.26.17.4** ou superior.
- **Fontes:** SecurityWeek (20/11/2026), The Hacker News

## 2026-11-18 — Pesquisadores demonstram dois exploits de RCE que burlam defesas do Telegram no Android
- **Tipo:** Pesquisa / Vulnerabilidade Mobile (Telegram)
- **Resumo:** Pesquisadores da **NebuSec** demonstraram duas formas de contornar os novos filtros de segurança (`seccomp` e isolamento do motor QuickJS em processo separado) adicionados pelo Telegram para proteger **widgets interativos** de bots no Android. Um método evade o filtro `seccomp` diretamente e outro encadeia uma falha no widget com uma vulnerabilidade de kernel, permitindo que um widget malicioso execute código fora do sandbox com privilégios do app.
- **Fontes:** The Hacker News (18/11/2026), SecurityWeek (19/11/2026)

## 2026-11-16 — Itália multa Meta em € 805 milhões por acesso do Facebook no Android à galeria sem consentimento explícito
- **Tipo:** Privacidade / Regulação (Meta / Garante)
- **Resumo:** A autoridade italiana de proteção de dados (*Garante*) multou a **Meta** em **€ 805 milhões** por um recurso do Facebook para Android que sugere fotos e vídeos da galeria local do aparelho, ativado por padrão sob uma permissão ampla e genérica desde 2023. A decisão abrange cerca de 20 milhões de usuários na Itália e determina que a empresa desative o recurso por padrão em 60 dias e implemente pedido de consentimento específico (a Meta anunciou que recorrerá).
- **Fontes:** The Hacker News (16/11/2026), Garante

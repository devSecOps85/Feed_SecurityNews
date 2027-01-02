---
tecnologia: Apple (iOS / iPadOS / macOS)
categoria: Endpoints, Browsers e Mobile
ultima_atualizacao: 2027-01-02
tags: [endpoints-mobile, ia, zero-day, exploracao-ativa, cisa-kev]
---

# Apple (iOS / iPadOS / macOS)

## 2027-01-02 — Exploit kit d0wnp0ur ataca iOS 27 sem interação via Safari (CVE-2026-132519 e CVE-2026-113897)
- **CVE / Severidade:** `CVE-2026-132519` (WebKit *out-of-bounds write* — CVSS 8.8) e `CVE-2026-113897` (WebKit *process model* / escape de sandbox)
- **Status:** Exploração ativa em sites comprometidos / PoC pública weaponizada em ~14h / Patch disponível (`iOS/iPadOS 27.3+` e `26.7.4`)
- **Resumo:** Pesquisadores da **Report URI** e da **iVerify** revelaram o **`d0wnp0ur`**, primeiro exploit kit conhecido mirando o **iOS 27** (`27.0` a `27.2.1`) via Safari sem necessidade de cliques ou downloads. Baseado no template público `sl0pra1n`, o kit foi armado apenas **14 horas** após a divulgação de uma PoC funcional para `CVE-2026-132519` em 27/12/2026 e passou por **449 modificações** em uma janela de 55 horas enquanto testava visitantes reais. Encadeando falhas no WebKit (incluindo `CVE-2026-113897`), o código busca escapar do sandbox do navegador para ler arquivos locais e coletar cookies e sessões de login do Safari.
- **Afetados / Correção:** Afeta iPhones e iPads em **iOS/iPadOS `27.0` a `27.2.1`**. Atualizar imediatamente para **iOS/iPadOS `27.3`** ou superior (atualmente **`27.3.1`**) ou **`26.7.4`** em dispositivos legados elegíveis.
- **Fontes:** [The Hacker News](https://thehackernews.com/2027/01/new-d0wnp0ur-exploit-kit-targets-ios-27.html) (01/01/2027), Report URI, iVerify

## 2026-12-30 — Stealer RPG no macOS (falso Chrome assinado) mira ferramentas de IA; malware P7 infecta milhares de iPhones via logotipos
- **Tipo:** Malware Mobile e Desktop / Infostealer (macOS — RPG Stealer / Jamf | iOS — P7)
- **Resumo:** Duas novas campanhas miram o ecossistema Apple neste fim de ano: (1) no **macOS**, a **Jamf Threat Labs** detalhou o **RPG Stealer**, assinado com *Developer ID* da Apple e disfarçado de atualizador do **Google Chrome** para sequestrar sessões de navegador e roubar senhas, carteiras cripto e credenciais de ferramentas de codificação com IA (incluindo **Claude Code**, **Codex** etc.); e (2) no **iOS**, uma campanha ativa infectou **milhares de iPhones em mais de 90 países e territórios** no fim de dezembro com o stealer **P7**, que oculta endereços C2 dentro de imagens roubadas de logotipos de marcas conhecidas por **esteganografia** para coletar senhas, carteiras de criptomoedas e mensagens do **WeChat**.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/new-macos-rpg-stealer-poses-as-chrome.html) (30/12/2026 e [P7 iPhone](https://thehackernews.com/2026/12/thousands-of-iphones-infected-with.html)), Jamf Threat Labs

## 2026-12-22 — Apple corrige zero-day no iOS (CVE-2026-145459, CISA KEV), falha estilo Goto Fail no BoringSSL e regressão do Private Relay
- **CVE / Severidade:** `CVE-2026-145459` (MobileBackup — CVSS 7.0), `CVE-2026-114015` (BoringSSL TLS — CVSS 8.1) e `CVE-2026-145443` (WebKit Private Relay — CVSS 6.5)
- **Status:** Exploração ativa suspeita (`CVE-2026-145459`) / **CISA KEV** (BOD 26-04 — prazo 25/12/2026) / Patch disponível
- **Resumo:** A **Apple** lançou atualizações emergenciais incluindo a correção de `CVE-2026-145459` (descoberta por **Maddie Stone / OpenAI** usando o `GPT-6.2 Cyber` e **Bill Marczak / Citizen Lab**), uma execução arbitrária de código no **MobileBackup** via banco SQLite malicioso que pode ter sido explorada em ataques sofisticados e direcionados anteriores ao iOS `27.3` — incluída no catálogo **CISA KEV** em 22/12. O pacote corrige também `CVE-2026-145443` (regressão do iOS `27.3` no iCloud Private Relay, embora Tommy Mysk alerte que *DNS prefetch* ainda vaza configurações DNS) e `CVE-2026-114015` (reportada por OpenAI Codex, Anthropic Research, Substrate e Katherine Leaver), bug desde 2018 no **BoringSSL** (`_boringssl_helper_copy_certificates_from_CRYPTO_BUFFERs`) comparado ao *Goto Fail* por aceitar certificados inválidos e viabilizar ataques AitM. **Atualização (25/12/2026 — Calif / *"AirDrop Me If You Can"*):** Pesquisadores da **Calif** demonstraram que a `CVE-2026-114015` permite a um atacante em proximidade falsificar o proprietário do iPhone no handshake TLS do **AirDrop** (um certificado folha malformado fazia a verificação falhar silenciosamente e aceitar credenciais válidas do proprietário em seguida), contornando até o modo *"Apenas Contatos"* para enviar e abrir automaticamente (**zero-click**) um PDF malicioso sem nenhum toque na tela; o patch torna erros de parsing de certificado fatais.
- **Afetados / Correção:** Atualizar imediatamente para **iOS/iPadOS `27.3.1`**, **`26.7.5`** (iPadOS), **`18.7.13`**, **`17.7.12`** (iPadOS), **macOS `27.3.1` / `26.7.5` / `15.8.5` / `14.8.10`**, **Safari `27.3.1`**, `watchOS`/`tvOS`/`visionOS`/`HomePod 27.3.1`.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html) (21/12/2026 e [25/12/2026](https://thehackernews.com/2026/12/researchers-exploit-ios-certificate.html)), Apple, CISA KEV, Calif

## 2026-12-19 — Cinco apps falsos do "Meta Muse" na App Store roubam contas do Facebook mesmo com 2FA
- **Tipo:** Malware Mobile / Phishing e Abuso de Loja Oficial (iOS / App Store)
- **Resumo:** O pesquisador Hussein Saleh descobriu cinco aplicativos falsos na **App Store** personificando o agente de IA **Meta Muse** (`com.elinorfairmont.museagentchatads`, `com.dragon.agenprofit`, `com.businesspopup.pilot`, `com.muse.companion` e `com.nine.mice.assistant`) para sequestrar contas do Facebook. Após passarem pela revisão da Apple como ferramentas de IA inofensivas, os apps contatam remotamente um painel (`support-url.fly.dev`, com interface administrativa em vietnamita) e exibem uma janela interna com o login real do Facebook, capturando o cookie de sessão logo após o usuário concluir a **autenticação 2FA** — concedendo controle total sobre páginas, contas de anúncios, Instagram e WhatsApp vinculados. Todos os cinco apps já foram removidos da App Store.
- **Afetados / Correção:** Usuários que instalaram algum dos apps listados devem desinstalá-lo imediatamente, encerrar todas as outras sessões ativas do Facebook em um dispositivo confiável e alterar a senha.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/five-fake-meta-muse-apps-on-apples-app.html) (19/12/2026)

## 2026-12-15 — Apple iOS 27.3 reintroduz por regressão falha do iCloud Private Relay que vaza o IP real
- **CVE / Severidade:** CVE-2026-65352 (Média / CVSS 4.3)
- **Status:** Regressão sem novo patch no iOS 27.3 / Mitigação disponível (*Lockdown Mode*)
- **Resumo:** Ao lançar o **iOS 27.3** com correções de segurança, melhorias na Siri AI e *Global Privacy Control* no Safari, a Apple acabou reintroduzindo por regressão a falha `CVE-2026-65352` no **WebKit** (originalmente corrigida no iOS 26.6.1 / macOS 26.6.2). Segundo os pesquisadores Talal Haj Bakry e Tommy Mysk, alterações no suporte a proxy do **WebTransport** restauraram o comportamento em que sites conseguem descobrir o endereço IP real do dispositivo mesmo com o **iCloud Private Relay** ativado.
- **Afetados / Correção:** Afeta **iOS 27.3** (versões `26.6.1` até `27.2.1` permaneciam corrigidas). Enquanto a Apple não publica nova atualização de correção, recomenda-se habilitar o **Modo de Bloqueio (*Lockdown Mode*)**, que desativa o WebTransport.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/apple-ios-273-brings-back-icloud.html) (15/12/2026)

## 2026-12-11 — Spyware da Paragon infecta iPhone de líder da oposição tailandês e sobrevive a reinicializações e updates do iOS
- **Tipo:** Spyware Mercenário / Mobile (Paragon / Citizen Lab)
- **Resumo:** O **Citizen Lab** revelou que o iPhone de **Natthaphong Ruengpanyawut** (líder da oposição na Tailândia) foi infectado ao menos 5 vezes entre fevereiro e junho de 2026 com spyware da fornecedora **Paragon**. Módulos de extração de mensagens modificavam arquivos centrais do sistema para **sobreviver a reinicializações e atualizações do iOS**.
- **Fontes:** Citizen Lab (10/12/2026), The Hacker News (11/12/2026), The Record

## 2026-12-05 — Spyware comercial UltraMob (Robco) ficou 6 meses sem detecção na App Store do iPhone
- **Tipo:** Spyware Mobile / Abuso de Loja Oficial (iOS / UltraMob)
- **Resumo:** O grupo italiano de direitos digitais *Osservatorio Nessuno* revelou que a fornecedora de spyware **Robco SpA** conseguiu manter o aplicativo **"MySupport"** na **App Store** por cerca de seis meses (desde abril de 2026, <5.000 downloads) disfarçado de ferramenta de diagnóstico de rede. Ativado por códigos e *Apple Shortcuts*, o **UltraMob** gravava áudio, rastreava localização, coletava fotos/contatos e acessava bancos locais do WhatsApp via falha `bad_query`; a Apple removeu o app em outubro após notificação.
- **Fontes:** The Hacker News (05/12/2026), Osservatorio Nessuno

## 2026-11-17 — Apple restringe permissões de apps no macOS diante de riscos de agentes de IA
- **Tipo:** Segurança de Plataforma / Privacidade (macOS 27.3 beta)
- **Resumo:** A Apple introduziu controles mais granulares no **macOS 27.3 beta** para limitar o acesso amplo a dados exigido por aplicativos e agentes de IA autônomos. A configuração unificada anterior foi dividida em *System & App Protection Override* e *Accessibility*, permitindo restringir agentes a pastas e apps específicos, exigir aprovação a cada ação (*Ask First*) e exibir um indicador visual na barra de menus quando um app controla outro.
- **Fontes:** The Hacker News (17/11/2026), TechCrunch

## 2026-11-17 — Falha no iOS/iPadOS permitia gravação de áudio mesmo com permissão de microfone negada
- **CVE / Severidade:** CVE-2026-65339
- **Status:** Patch disponível (sem indícios de exploração ativa)
- **Resumo:** Pesquisadores detalharam uma falha no daemon de áudio `audiomxd` do iOS e iPadOS que validava incorretamente *audit tokens* enviados pelo chamador, permitindo que apps em sandbox falsificassem identidade de serviço do sistema e burlassem o framework TCC. Em testes, apps conseguiam gravar áudio em segundo plano mesmo após o usuário negar o microfone e sem acionar o indicador laranja na Dynamic Island.
- **Afetados / Correção:** Corrigido nas atualizações de segurança da Apple lançadas a partir de 17 de agosto de 2026; manter iPhones e iPads atualizados.
- **Fontes:** The Hacker News (17/11/2026)

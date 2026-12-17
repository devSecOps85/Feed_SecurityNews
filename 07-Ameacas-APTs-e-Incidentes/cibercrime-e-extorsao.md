---
tecnologia: Cibercrime e Extorsão
categoria: Ameaças, APTs e Incidentes
ultima_atualizacao: 2026-12-17
tags: [ameacas-incidentes, exploracao-ativa, rce, ia, vazamento]
---

# Cibercrime e Extorsão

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

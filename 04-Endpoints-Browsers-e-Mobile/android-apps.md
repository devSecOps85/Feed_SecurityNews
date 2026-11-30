---
tecnologia: Apps Android
categoria: Endpoints, Browsers e Mobile
ultima_atualizacao: 2026-11-30
tags: [endpoints-mobile, rce, ia]
---

# Apps Android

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

---
tecnologia: PaperCut NG / MF
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-24
tags: [plataformas-cloud, zero-day, exploracao-ativa, sem-patch, ia]
---

# PaperCut NG / MF

## 2026-12-24 — PaperCut emite alerta prévio para zero-days com ataques multiestágio gerados por IA contra servidores NG/MF expostos
- **Status:** Exploração ativa direcionada (zero-day) / **Sem patch público** (correções `26.0.8` e `25.0.15` agendadas para **28/12/2026 às 23:00 UTC**)
- **Resumo:** A **PaperCut** divulgou um aviso antecipado de segurança alertando que atores de ameaça estão usando ferramentas de **IA** para desenvolver e executar cadeias complexas de exploração em múltiplas etapas contra servidores **PaperCut NG e MF** expostos à internet — inclusive versões recentes como `26.0.7` e `25.0.14` —, em campanha direcionada aproveitando equipes reduzidas no recesso de fim de ano (com inteligência compartilhada por grupos de segurança e pelo laboratório de pesquisa da **Anthropic**). A fabricante optou por liberar as correções **`26.0.8`** e **`25.0.15`** apenas em **28/12/2026 às 23:00 UTC** (via atualização integrada *"check for upgrades"*), sem divulgar CVEs nem detalhes técnicos prévios, diante do risco de engenharia reversa automatizada de patches por bots de IA em 24–48 horas. Produtos **PaperCut Hive, Pocket, Mobility Print e Print Deploy** não são afetados.
- **Afetados / Correção:** **Desconectar imediatamente da internet** qualquer servidor PaperCut NG/MF acessível externamente (bloqueando proxies reversos, balanceadores ou encaminhamentos de porta até a instalação das versões **`26.0.8`** ou **`25.0.15`**; versões `24.x` e anteriores exigem atualização para a linha `26.x`). Auditar sinais de comprometimento (IoCs): contas de usuário/admin desconhecidas, alteração inesperada de permissões, reinícios incomuns do serviço, plugins não reconhecidos em `[install dir]/server/lib-ext/`, arquivos `server.log` ausentes/truncados/editados, ações de digitalização/Site Servers estranhos e conexões de saída anômalas do Application Server (reconstruir do zero e restaurar de backup limpo em caso de invasão).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html) (24/12/2026), PaperCut, BleepingComputer, Anthropic

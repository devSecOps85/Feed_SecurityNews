---
tecnologia: PaperCut NG / MF
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-31
tags: [plataformas-cloud, zero-day, exploracao-ativa, cisa-kev, rce, ia]
---

# PaperCut NG / MF

## 2026-12-24 — PaperCut corrige 4 falhas encadeadas por IA em servidores NG/MF (26.0.8 / 25.0.15); CISA inclui no KEV (prazo 02/01)
- **CVE / Severidade:** `CVE-2026-94182` (autenticação fraca no XML-RPC), `CVE-2026-160616` (controle de acesso na API externa), `CVE-2026-160618` (validação de pasta de destino em scan / gravação arbitrária) e `CVE-2026-160619` (Crítica — desserialização insegura com RCE no PaperCut MF)
- **Status:** Exploração ativa em cadeia (`up to 4 flaws`) / **CISA KEV** (30/12/2026 — prazo **02/01/2027**) / **Patch disponível** (`26.0.8` e `25.0.15` em 29/12/2026)
- **Resumo:** Após aviso prévio em 24/12 alertando para cadeias multiestágio geradas por IA (com inteligência compartilhada pela **Anthropic**) contra servidores **PaperCut NG e MF** expostos à internet, a fabricante liberou em **29/12/2026** as versões **`26.0.8`** e **`25.0.15`** corrigindo quatro vulnerabilidades encadeáveis até **RCE** (do bypass XML-RPC `CVE-2026-94182` à desserialização `CVE-2026-160619`). Em **30/12/2026**, a **CISA** incluiu todas as quatro CVEs no catálogo **KEV** sob a diretiva BOD 26-04 com prazo urgente até **02/01/2027**. Produtos **PaperCut Hive, Pocket, Mobility Print e Print Deploy** não são afetados.
- **Afetados / Correção:** **Atualizar imediatamente para PaperCut NG/MF `26.0.8` ou `25.0.15`** (versões **`24.x` e anteriores** não recebem *backport* e devem migrar diretamente para `26.0.8`). Manter servidores desconectados da internet até aplicar a correção e auditar sinais de comprometimento prévio: contas de usuário/admin desconhecidas, alteração inesperada de permissões, reinícios incomuns do serviço, plugins não reconhecidos em `[install dir]/server/lib-ext/`, `server.log` ausentes/truncados/editados e conexões de saída anômalas.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html) (24/12/2026 e [31/12/2026 — CISA KEV](https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html)), PaperCut, CISA KEV, BleepingComputer, Anthropic

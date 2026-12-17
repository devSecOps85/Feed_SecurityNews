---
tecnologia: JavaScript / Node.js
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-12-17
tags: [linguagens-runtimes, supply-chain, exploracao-ativa, cisa-kev, rce, ia]
---

# JavaScript / Node.js

## 2026-12-17 — Falha crítica no JSON.parse() do Node.js 26 (CVE-2026-143945) pode causar DoS e RCE sem autenticação
- **CVE / Severidade:** CVE-2026-143945 (Crítica / CVSS 9.8 — OpenJS Foundation)
- **Status:** Patch disponível (exploit privado reproduzido; sem exploração ativa pública)
- **Resumo:** Uma falha *use-after-free* no motor **V8** do **Node.js 26** (descoberta por Tyler Nighswander com apoio do **Claude / Anthropic Research**) faz com que documentos JSON malformados e profundamente aninhados disparem `SyntaxError` no `JSON.parse()` sem limpar o estado interno de memória. Mesmo capturando a exceção (`try/catch`), a memória permanece corrompida, permitindo derrubar o processo sem login ou, em condições específicas (binário oficial `26.15.0` exposto diretamente sem proxy reverso como NGINX e com endpoint que ecoa dados), executar código remoto. Ramos **Node.js 22 e 24 LTS não são afetados**.
- **Afetados / Correção:** Afeta todas as versões **Node.js 26.x `< 26.15.1`** (incluindo `26.15.0`) e builds `27.0.0-alpha.0.3.0`. Atualizar imediatamente para **Node.js `26.15.1+`** (ou `27.0.0-alpha.0.4.0`) e reiniciar todos os processos e imagens de contêiner baseadas em `26.x` (não há contorno oficial aprovado).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/critical-nodejs-26-jsonparse-flaw-could.html) (17/12/2026), OpenJS Foundation / Node.js

## 2026-12-14 — Falha crítica no Vite (CVE-2026-140097) é explorada antes da publicação do CVE para roubar tokens do Claude Code e Codex
- **CVE / Severidade:** CVE-2026-140097 (Crítica / CVSS 9.1)
- **Status:** Exploração ativa / CISA KEV / Patch disponível
- **Resumo:** Uma falha de escape/codificação nos módulos virtuais do **Vite** (`__vite-browser-external` e `__vite-optional-peer-dep`) permite **RCE sem autenticação** em servidores de desenvolvimento expostos à rede. Explorada antes mesmo da publicação do CVE e incluída no **CISA KEV**, a falha entrega um implante em memória (sem tráfego *outbound* e oculto dos logs do Vite) que busca credenciais e tokens do **Claude Code**, **OpenAI Codex**, **Gemini CLI**, arquivos `.env`, configs Kubernetes/Docker, chaves SSH e tenta escalar privilégios via `sudo` ou Docker.
- **Afetados / Correção:** Atualizar imediatamente para Vite `6.4.6`, `7.3.8`, `8.1.7`, `8.2.5`, `8.3.7` ou `vite-plus` `1.5.1`; garantir que servidores dev escutem apenas em `127.0.0.1` e rotacionar tokens de IA, chaves SSH e segredos caso tenha havido exposição.
- **Fontes:** The Hacker News (14/12/2026), SecurityWeek (14/12/2026), Infosecurity Magazine, CISA KEV

## 2026-11-24 — Falha crítica no pacote npm binary-parser permite injeção de código JavaScript
- **CVE / Severidade:** CVE-2026-134814 (Crítica / CVSS ~9.2)
- **Status:** Patch disponível
- **Resumo:** Foi divulgada uma vulnerabilidade de injeção de código no popular pacote Node.js **`binary-parser`** (versões anteriores à `2.3.1`). A biblioteca compila funções de parsing dinamicamente em tempo de execução e interpolava sem sanitização entradas controladas em definições de parser (nomes de campos, aliases, tags), permitindo execução arbitrária de código no processo Node.js caso o atacante controle a definição do esquema.
- **Afetados / Correção:** Atualizar `binary-parser` para a versão **2.3.1** ou superior (aplicações que apenas processam bytes binários com definições estáticas confiáveis não são afetadas).
- **Fontes:** The Hacker News (24/11/2026)

---
tecnologia: JavaScript / Node.js
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-24
tags: [linguagens-runtimes, supply-chain]
---

# JavaScript / Node.js

## 2026-11-24 — Falha crítica no pacote npm binary-parser permite injeção de código JavaScript
- **CVE / Severidade:** CVE-2026-134814 (Crítica / CVSS ~9.2)
- **Status:** Patch disponível
- **Resumo:** Foi divulgada uma vulnerabilidade de injeção de código no popular pacote Node.js **`binary-parser`** (versões anteriores à `2.3.1`). A biblioteca compila funções de parsing dinamicamente em tempo de execução e interpolava sem sanitização entradas controladas em definições de parser (nomes de campos, aliases, tags), permitindo execução arbitrária de código no processo Node.js caso o atacante controle a definição do esquema.
- **Afetados / Correção:** Atualizar `binary-parser` para a versão **2.3.1** ou superior (aplicações que apenas processam bytes binários com definições estáticas confiáveis não são afetadas).
- **Fontes:** The Hacker News (24/11/2026)

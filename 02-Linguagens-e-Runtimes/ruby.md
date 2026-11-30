---
tecnologia: Ruby
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-30
tags: [linguagens-runtimes, rce, supply-chain]
---

# Ruby

## 2026-11-30 — RubyGems.org corrige falha crítica que permitia RCE no registro via YAML de gems
- **CVE / Severidade:** GHSA-7h7w-m82c-x2xg (sem CVE / Crítica / CVSS 9.0)
- **Status:** Patch disponível (corrigido no serviço hospedado; sem evidência direta de exploração)
- **Resumo:** O registro oficial **RubyGems.org** corrigiu uma falha na validação de metadados YAML de gems enviados por qualquer conta com chave API de publicação (*push*), antes mesmo da verificação de propriedade do pacote. O validador ignorava a tag `!ruby/regexp`, permitindo que a biblioteca Psych compilasse expressões regulares controladas pelo atacante; em testes locais no Ruby 4.0.9, mantenedores encadearam o bug com falhas de corrupção de memória do motor regex do Ruby para obter RCE no worker de upload (ou DoS por exaustão de memória).
- **Afetados / Correção:** Usuários de gems não precisam agir, pois o **RubyGems.org** hospedado já foi corrigido em 04/11/2026 (rejeitando tags regexp com HTTP 422 e usando carregador YAML restrito). Operadores que hospedam instâncias próprias do software RubyGems.org devem atualizar para o commit com a correção; aplicações Ruby devem atualizar o runtime para **4.0.10, 3.4.13 ou 3.3.14**.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/11/critical-rubygems-flaw-could-have-let.html), [GitHub Advisory (GHSA-7h7w-m82c-x2xg)](https://github.com/rubygems/rubygems.org/security/advisories/GHSA-7h7w-m82c-x2xg)

## 2026-11-19 — Ruby corrige 7 falhas em Regex e Strings (5 com PoC de RCE)
- **CVE / Severidade:** CVE-2026-132825 / GHSA-34m4-m9fh-gqp5 ("Ruby2shell", Crítica), GHSA-7x2q-68qv-6p8x (Crítica), GHSA-3p8q-wmhx-vm2w (Crítica), entre outras
- **Status:** Patch disponível / 5 falhas com PoC de RCE
- **Resumo:** O time do Ruby corrigiu sete falhas de segurança de memória no motor de expressões regulares e nas rotinas de conversão de caixa de strings (ex.: `upcase`/`swapcase` em codificações ISO-8859-1 ou Windows-1252, onde caracteres como `ß` expandem para `SS`, causando estouro de buffer de 1 byte). Cinco das falhas possuem PoCs demonstrando RCE quando a aplicação processa texto externo ou compila regex a partir de entrada não confiável.
- **Afetados / Correção:** Afeta 4.0.0–4.0.9, 3.4.0–3.4.12 e 3.3.13 ou anteriores. Atualizar o runtime Ruby para **4.0.10, 3.4.13 ou 3.3.14** e reconstruir imagens de contêiner. **Ruby 3.2 e anteriores estão em EOL** e não receberão patches.
- **Fontes:** The Hacker News (19/11/2026), SecurityWeek (20/11/2026)

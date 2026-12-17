---
tecnologia: Julia
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-12-16
tags: [linguagens-runtimes, supply-chain, vazamento, ia]
---

# Julia

## 2026-12-16 — Invasores comprometem sistemas de CI da linguagem Julia e roubam chaves AWS e tokens PyPI
- **Tipo:** Incidente / Cadeia de Suprimentos (*Supply Chain* / CI-CD)
- **Resumo:** Os mantenedores da linguagem **Julia** revelaram o segundo comprometimento de segredos de CI em 2026, após a **turbopuffer** detectar chamadas indevidas de um usuário IAM de testes da Julia. Uma chave de selagem de segredos exposta em maio havia sido reutilizada entre sistemas e vazada publicamente desde agosto/2023 na página de resultados do `SciMLBenchmarksOutput` (após falha do Conda imprimir o ambiente completo, fora do mascaramento de logs do GitHub, segundo a SafeDep). O invasor — usando scripts similares a uma campanha anterior com IA, investigada agora com apoio do **Claude Mythos 5.2** — obteve **4 chaves AWS IAM** (usadas em tentativas contra o AWS Bedrock), **2 tokens PyPI** (`enzyme-ad` e `enzyme-jax`), **1 chave deploy SSH**, token Codecov, **1 chave Cloudflare R2** e a chave HLL dos logs do servidor de pacotes (não sendo possível descartar exfiltração de 30 dias de logs de IPs).
- **Afetados / Correção:** Não há indício de artefatos binários ou pacotes PyPI adulterados. O projeto revogou os segredos vazados, uma chave **GPG** antiga e pediu à Apple a revogação do certificado de assinatura anterior — o que pode fazer versões antigas da Julia falharem na verificação de assinatura. Recomenda-se migrar para as versões suportadas **`1.13.5`** ou **`1.10.14`** e adotar federação OIDC em pipelines em vez de tokens de longa duração.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hackers-breach-julia-programming.html) (16/12/2026), Projeto Julia, SafeDep

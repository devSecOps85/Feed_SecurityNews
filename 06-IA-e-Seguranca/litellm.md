---
tecnologia: LiteLLM
categoria: IA e Segurança
ultima_atualizacao: 2026-12-18
tags: [ia-seguranca, rce, ssrf, ia]
---

# LiteLLM

## 2026-12-18 — Cinco falhas críticas e altas no proxy LiteLLM permitem tomada administrativa e roubo de chaves de APIs de IA
- **CVE / Severidade:** Sem CVEs atribuídas até o momento (5 boletins: CVSS `9.9`, `9.8`, `8.8`, `8.2` e `7.5`)
- **Status:** Patch disponível (sem informação sobre exploração ativa)
- **Resumo:** Os mantenedores do gateway *open-source* **LiteLLM** divulgaram cinco boletins corrigindo falhas graves que permitem assumir controle administrativo do proxy e ler credenciais de provedores de IA, `master key`, URL do banco e variáveis de ambiente. A falha `9.9` decorre da leitura dupla do corpo da requisição: ao usar cabeçalho `Content-Type` em formato misto (*mixed-case*), a autenticação vê um corpo vazio enquanto o *handler* interpreta o JSON, permitindo que qualquer chave virtual redirecione requisições para endereços arbitrários e leia chaves de provedores e variáveis internas. Outras rotas incluem injeção via *spend logs* (`8.8`) com criação de usuário `proxy_admin` e escape de sandbox do *guardrail* `custom_code` (também alcançável sem chave em builds anteriores), forja de gastos para causar DoS por estouro de orçamento (`8.2`) e SSRF via descoberta OAuth de servidores **MCP** (`7.5`), alcançando metadados em nuvem.
- **Afetados / Correção:** Afeta versões anteriores a **`1.108.33`**, **`1.112.9`**, **`1.113.7`** e **`1.114.1`** (atenção: a versão `1.114.0` publicada nesta semana também é vulnerável; `1.108.21` e `1.111.1` corrigiram apenas a rota sem chave). Atualizar imediatamente para uma das quatro releases corrigidas (ou imagens enterprise `v1.108.23-lts-enterprise.1+` / `v1.112.1-enterprise.1+`). Contornos temporários incluem rejeitar `Content-Type` fora de minúsculas no proxy reverso, definir `disable_spend_logs`/`disable_error_logs` e fixar endpoints MCP OAuth manualmente.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/critical-litellm-proxy-flaws-enable.html) (18/12/2026), LiteLLM

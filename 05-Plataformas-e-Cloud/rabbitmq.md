---
tecnologia: RabbitMQ
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-30
tags: [plataformas-cloud]
---

# RabbitMQ

## 2026-11-30 — Falha crítica no proxy OAuth2 do RabbitMQ permite gerar tokens de admin sem credenciais
- **CVE / Severidade:** GHSA-cfvg-5q96-8mhm (CVE pendente / Crítica / CVSS 9.1)
- **Status:** Patch disponível (sem relatos de exploração ativa)
- **Resumo:** Uma vulnerabilidade crítica no proxy de tokens do plugin de gerenciamento do **RabbitMQ** permite que qualquer usuário não autenticado com acesso à porta de gerenciamento emita tokens de acesso privilegiados. Nas versões afetadas, o proxy aceita requisições anônimas, anexa o `client_secret` armazenado do broker e repassa os escopos solicitados ao provedor de identidade sem restrições, podendo conceder acesso administrativo completo (inclusive via AMQP em todos os *virtual hosts*) e permitir a criação de contas persistentes.
- **Afetados / Correção:** Afeta implantações com os plugins de gerenciamento e OAuth2 habilitados e `management.oauth_client_secret` configurado. Atualizar para **RabbitMQ 4.4.1** ou **4.3.8** (lançadas em 16/11/2026; a correção `4.2.13` é exclusiva para suporte comercial da Broadcom). Como mitigação temporária, remover `management.oauth_client_secret` ou colocar autenticação na frente da porta de gerenciamento; a atualização também corrige outras seis falhas divulgadas no mesmo dia.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/11/critical-rabbitmq-oauth2-flaw-could.html), [GitHub Advisory (GHSA-cfvg-5q96-8mhm)](https://github.com/rabbitmq/rabbitmq-server/security/advisories/GHSA-cfvg-5q96-8mhm)

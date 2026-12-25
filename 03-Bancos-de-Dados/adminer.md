---
tecnologia: Adminer
categoria: Bancos de Dados
ultima_atualizacao: 2026-12-25
tags: [bancos-de-dados, rce, docker]
---

# Adminer

## 2026-12-25 — Adminer 6.3.4 corrige RCE crítica pré-autenticação via PostgreSQL (GHSA-ppcf-545x-q33p); imagem Docker oficial segue desatualizada
- **CVE / Severidade:** `GHSA-ppcf-545x-q33p` (Crítica / CVSS 9.8 — sem CVE listada)
- **Status:** Divulgada publicamente / Patch disponível (`6.3.4`; imagem Docker oficial ainda entrega tag anterior vulnerável)
- **Resumo:** O projeto **Adminer** corrigiu na versão **`6.3.4`** uma vulnerabilidade crítica de **RCE sem autenticação** que afeta compilações **`6.3.3` e anteriores** usando o driver PDO **PostgreSQL**. Como o Adminer tenta abrir a conexão ao banco informado na tela de login antes de validar credenciais, um atacante não autenticado pode enviar um byte NUL (`%00`) no nome do banco de dados para truncar a string DSN no PHP e injetar opções do `libpq` pelo campo de usuário — forçando o **OpenSSL** a carregar como biblioteca compartilhada um arquivo enviado na mesma requisição HTTP e executar código arbitrário no servidor web. Após a divulgação, a imagem oficial no Docker Hub ainda apontava para builds anteriores (como `6.3.2`).
- **Afetados / Correção:** Atualizar imediatamente para o **Adminer `6.3.4`** (verificando a versão efetiva em uso no contêiner antes de confiar na tag `latest` do Docker Hub). Como mitigação temporária, proteger a página de login com autenticação HTTP Basic ou bloquear requisições contendo bytes NUL (`%00`) no servidor web.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html) (25/12/2026), GitHub Advisory (`GHSA-ppcf-545x-q33p`)

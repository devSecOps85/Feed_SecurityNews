---
tecnologia: Java / OpenJDK
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-12-25
tags: [linguagens-runtimes, exploracao-ativa, rce, vazamento, supply-chain]
---

# Java / OpenJDK

## 2026-12-25 — Vazamento da chave de assinatura do Eclipse Adoptium altera link de download do Temurin 17 por 4 minutos
- **Tipo:** Incidente / Supply Chain e Infraestrutura de CI-CD (Eclipse Adoptium / Temurin)
- **Resumo:** Em 24/12, duas contas de bot do projeto **Eclipse Adoptium** (`adoptium-bot` e `eclipse-temurin-bot`) publicaram por engano segredos de CI/CD em logs públicos do GitHub Actions — expondo a chave RSA privada de assinatura de listagens do marketplace (`TEMURIN_RSA_PRIVATE`), credenciais do Docker Hub, Artifactory e Jenkins, e tokens ativos do Azure. Às 15:26 UTC, um commit usando `adoptium-bot` e a chave vazada alterou no repositório `marketplace-data` o link de download Linux x64 do **Eclipse Temurin `17.0.21.1+2`** para o host externo `93ymtz.dnslog[.]cn` com assinatura válida da listagem, mantendo o nome do arquivo e o hash SHA-256 originais; a mudança foi revertida cerca de 4 minutos depois (15:31 UTC). Segundo **SafeDep** e **StepSecurity**, **não há evidência** de adulteração nos binários oficiais do JDK, pacotes ou imagens Docker (protegidos por chaves GPG separadas), e a preservação do SHA-256 impediria clientes verificadores de aceitar arquivo alterado.
- **Afetados / Correção:** O projeto tirou a API de downloads (`api.adoptium.net`) do ar preventivamente, rotacionou todos os segredos expostos e iniciou auditoria dos sistemas de build. Organizações que automatizaram downloads do Temurin 17 Linux x64 em 24/12 devem validar o SHA-256 e assinaturas GPG contra o repositório oficial.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html) (25/12/2026), Eclipse Adoptium, SafeDep, StepSecurity

## 2026-11-19 — Java4Shell: Tentativas de exploração ativa e alerta imediato da CISA
- **CVE / Severidade:** CVE-2026-114938 (Crítica)
- **Status:** Exploração ativa / Varreduras em andamento / Alerta de patch imediato da CISA
- **Resumo:** Falha crítica de corrupção de memória (heap overflow) na rotina de decodificação Base64 do OpenJDK em processadores x86-64 com instruções **AVX-512 VBMI** (Intel Ice Lake+ e AMD Zen 4+; sistemas ARM não são afetados). Permite RCE pré-autenticação (e vazamento de dados da heap como tokens/PII, apelidado de "JavaBleed") contra configurações padrão de aplicações corporativas como **Jenkins, Atlassian Jira, Confluence, Keycloak e PingFederate**.
- **Afetados / Correção:** Afeta OpenJDK 17.0.6+, 21 e 25. Aplicar imediatamente as atualizações de emergência da Oracle/OpenJDK. Mitigação temporária: iniciar a JVM com `-XX:-UseBASE64Intrinsics` ou restringir AVX com `-XX:UseAVX=2`.
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (18/11/2026)

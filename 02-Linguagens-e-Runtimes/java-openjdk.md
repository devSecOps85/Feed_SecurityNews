---
tecnologia: Java / OpenJDK
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-19
tags: [linguagens-runtimes, exploracao-ativa, rce, vazamento]
---

# Java / OpenJDK

## 2026-11-19 — Java4Shell: Tentativas de exploração ativa e alerta imediato da CISA
- **CVE / Severidade:** CVE-2026-114938 (Crítica)
- **Status:** Exploração ativa / Varreduras em andamento / Alerta de patch imediato da CISA
- **Resumo:** Falha crítica de corrupção de memória (heap overflow) na rotina de decodificação Base64 do OpenJDK em processadores x86-64 com instruções **AVX-512 VBMI** (Intel Ice Lake+ e AMD Zen 4+; sistemas ARM não são afetados). Permite RCE pré-autenticação (e vazamento de dados da heap como tokens/PII, apelidado de "JavaBleed") contra configurações padrão de aplicações corporativas como **Jenkins, Atlassian Jira, Confluence, Keycloak e PingFederate**.
- **Afetados / Correção:** Afeta OpenJDK 17.0.6+, 21 e 25. Aplicar imediatamente as atualizações de emergência da Oracle/OpenJDK. Mitigação temporária: iniciar a JVM com `-XX:-UseBASE64Intrinsics` ou restringir AVX com `-XX:UseAVX=2`.
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (18/11/2026)

---
tecnologia: Apache e Atlassian
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-21
tags: [plataformas-cloud, cisa-kev, exploracao-ativa, rce, zero-day, ia]
---

# Apache e Atlassian

## 2026-12-18 — Apache Traffic Server corrige 39 falhas, incluindo duas CVSS 3.1 10.0 de smuggling e bypass de ACL
- **CVE / Severidade:** CVE-2026-150577 (CVSS 3.1: 10.0 / 4.0: 7.8 — *smuggling* via `Transfer-Encoding: chunked` duplicado), CVE-2026-150543 (CVSS 3.1: 10.0 / 4.0: 7.8 — bypass de ACL por IP em `PLUGIN`), CVE-2026-150536 (CVSS 3.1: 9.3 / 4.0: 9.2 — colisão de hash de cabeçalho), CVE-2026-150534 (Importante — *buffer overflow* no plugin experimental `stek_share`) e CVE-2026-150582 (bypass de `ip_allow`), além de `CVE-2026-150542` e `CVE-2026-150548`
- **Status:** Patch disponível (sem exploração ativa relatada pela ASF)
- **Resumo:** A Apache Software Foundation lançou correções para **39 vulnerabilidades** no proxy/cache **Apache Traffic Server** (5 Importantes, 33 Moderadas e 1 Baixa), com destaque para duas falhas de *HTTP request smuggling* (`CVE-2026-150577`, regressão de abril/julho em `9.2.15–10.2.1`; e `CVE-2026-150536` afetando todas as versões `9.x` e `10.x <= 10.2.1`) e um erro *fail-open* em regras ACL de *remap* por IP (`CVE-2026-150543` em `10.2.0–10.2.1`).
- **Afetados / Correção:** Afeta `9.0.0–9.2.16`, `10.0.0–10.1.5` e `10.2.0–10.2.1`. Atualizar imediatamente para **Apache Traffic Server `9.2.17`** (ramo `9.x`) ou **`10.2.2`** (ramos `10.1.x` e `10.2.x`). Como mitigação parcial até o patch, bloquear múltiplas linhas `Transfer-Encoding` ou valores `chunked` repetidos no proxy frontal/WAF (embora não mitigue a `CVE-2026-150536`).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/apache-traffic-server-patches-39.html) (18/12/2026), [SecurityWeek](https://www.securityweek.com/max-severity-vulnerabilities-patched-in-apache-traffic-server/) (21/12/2026), Apache, Corgea

## 2026-12-10 — Apache HTTP Server 2.4.72 corrige falha crítica no mod_http2 com lookup DNS reverso (CVE-2026-137827)
- **CVE / Severidade:** CVE-2026-137827 (Crítica)
- **Status:** Patch disponível
- **Resumo:** A Apache Software Foundation lançou o **Apache HTTP Server 2.4.72** corrigindo uma condição de corrida crítica no módulo `mod_http2` (versões `2.4.17` a `2.4.71`). Em servidores com HTTP/2 e *reverse DNS lookups* habilitados (`HostnameLookups On` ou `Require host`), requisições paralelas podem corromper memória heap, derrubar processos filhos e potencialmente levar a **RCE**.
- **Afetados / Correção:** Atualizar para **Apache HTTP Server 2.4.72** (configurações padrão sem HTTP/2 ou DNS reverso não são afetadas).
- **Fontes:** The Hacker News (10/12/2026), Apache

## 2026-12-07 — Apache alerta para falha crítica no Apache Submarine (CVE-2026-129817) sem patch planejado
- **CVE / Severidade:** CVE-2026-129817 (Crítica / CVSS 9.8)
- **Status:** Sem patch planejado (projeto aposentado no Apache Attic)
- **Resumo:** A Apache Software Foundation divulgou uma falha crítica de autenticação inadequada (CWE-287) na plataforma de machine learning **Apache Submarine** (todas as versões), permitindo que atacantes remotos sem autenticação burlem restrições de acesso à API e executem operações não autorizadas. Como o projeto foi aposentado em meados de 2024, não haverá correção oficial.
- **Afetados / Correção:** Isolar imediatamente instâncias expostas na rede (restringir via VPN/segmentação), monitorar logs de API e migrar para alternativas mantidas (Kubeflow, MLflow, Ray ou KServe).
- **Fontes:** The Hacker News (07/12/2026), Apache Software Foundation

## 2026-11-19 — Falhas críticas no Apache Roller e Apache Axis exploradas em ataques
- **CVE / Severidade:** CVE-2026-129448 (Crítica / CVSS 9.8 — Apache Roller), CVE-2026-82384 (Roller 6.1.5) e CVE-2026-90436 (Apache Axis)
- **Status:** Exploração ativa confirmada / CISA KEV (`CVE-2026-129448`, BOD 26-04 — prazo 23/11/2026)
- **Resumo:** Atacantes estão explorando ativamente vulnerabilidades de RCE sem autenticação em componentes Apache:
  - **Apache Roller:** Falha de desserialização no endpoint XML-RPC (versões 4.0.0 a 6.1.4 e 6.1.5). Desabilitar o XML-RPC pelo painel administrativo **não mitiga** o risco, pois a desserialização ocorre antes da verificação da configuração. Incluída no catálogo **CISA KEV** em 20/11/2026.
  - **Apache Axis 1.x:** Biblioteca SOAP já em fim de vida (EOL) explorada em softwares corporativos (como Atlassian Confluence Data Center) para carregamento não intencional de classes Java e comprometimento do sistema.
- **Afetados / Correção:** Aplicar patches oficiais da Apache / Atlassian e bloquear acesso externo ao endpoint XML-RPC do Roller.
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (21/11/2026), CISA KEV

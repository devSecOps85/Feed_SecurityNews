---
tecnologia: Apache e Atlassian
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-10
tags: [plataformas-cloud, cisa-kev, exploracao-ativa, rce, zero-day, ia]
---

# Apache e Atlassian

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

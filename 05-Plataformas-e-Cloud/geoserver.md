---
tecnologia: GeoServer
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-26
tags: [plataformas-cloud, exploracao-ativa, rce]
---

# GeoServer

## 2026-11-26 — Duas falhas recém-divulgadas no GeoServer são exploradas em cadeias de RCE sem autenticação
- **CVE / Severidade:** CVE-2026-129243 (Alta / CVSS 8.8 — bypass de autorização OWS) e CVE-2026-120705 (Alta / CVSS 8.6 — leitura arbitrária de arquivos/SSRF via WFS)
- **Status:** Exploração / Sondagem ativa / Patch disponível
- **Resumo:** A **watchTowr** detectou varreduras e sondagens ativas contra honeypots explorando duas falhas do **GeoServer** que integram uma cadeia de 5 bugs (incluindo `CVE-2026-129245`) capaz de levar a **RCE sem autenticação**. Os atacantes burlam regras de serviço (ex.: prefixo `x/WFS`), criam/excluem consultas armazenadas para validar alvos e podem ler arquivos locais e forjar sessões administrativas.
- **Afetados / Correção:** Afeta GeoServer `3.0.0–3.0.1`, `2.8.x–2.28.5` e `<= 2.27.6`. Atualizar imediatamente para **GeoServer 3.0.2, 2.28.6 ou 2.27.7**.
- **Fontes:** SecurityWeek (25/11/2026), The Hacker News (26/11/2026), watchTowr

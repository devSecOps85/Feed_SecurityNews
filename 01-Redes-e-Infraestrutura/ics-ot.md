---
tecnologia: ICS e OT (Copeland)
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-11-26
tags: [redes-infra, cisa-kev, exploracao-ativa, sem-patch, ics-ot]
---

# ICS e OT (Copeland)

## 2026-11-26 — Três falhas em controladores industriais Danfoss AK-SM 800A entram no catálogo CISA KEV
- **CVE / Severidade:** CVE-2023-25914 (Path Traversal), CVE-2023-25915 (Validação de Entrada) e CVE-2025-41450 (Autenticação Inadequada)
- **Status:** Exploração ativa / CISA KEV (BOD 26-04)
- **Resumo:** A CISA incluiu três vulnerabilidades nos controladores de refrigeração industrial **Danfoss AK-SM 800A Series** no catálogo KEV diante de relatos de ataques contra ambientes OT.
- **Afetados / Correção:** Aplicar atualizações de firmware da Danfoss e isolar controladores OT da internet pública atrás de VPNs e redes segmentadas.
- **Fontes:** The Hacker News (26/11/2026), CISA KEV

## 2026-11-24 — Falhas Bluetooth em controladores Elecbrakes expõem reboques a frenagem forçada remota
- **Status:** Patch disponível para modelos EB2 e VM1 (ELBC 2000 sem patch)
- **Resumo:** Pesquisadores (com apoio do *Claude Code* na engenharia reversa do app) descobriram que controladores eletrônicos de freio **Elecbrakes** expõem comandos GATT via Bluetooth Low Energy (BLE) sem autenticação ou criptografia. Um atacante no alcance Bluetooth (ex.: em veículo próximo na rodovia) pode enviar comandos de 4 bytes sem pareamento e acionar a frenagem total do reboque, causando risco de acidente.
- **Afetados / Correção:** Aplicar atualização de firmware nos modelos **EB2** e **VM1**; o modelo legado **ELBC 2000** permanece sem correção (não há relatos de exploração maliciosa real).
- **Fontes:** SecurityWeek (24/11/2026), CISA

## 2026-11-19 — Atacantes sondam falhas recém-divulgadas em controladores de refrigeração Copeland XWEB EVO
- **CVE / Severidade:** CVE-2026-124010, CVE-2026-124014 (+ 12 outras falhas, total de 14)
- **Status:** Sondagem/Exploração ativa / Sem patch (End-of-Support)
- **Resumo:** A VulnCheck divulgou 14 vulnerabilidades nos sistemas supervisórios de refrigeração **Copeland XWEB EVO** (originalmente marca Dixell), incluindo falhas críticas que permitem execução remota de comandos como `root` e manipulação de configurações sem autenticação. Sensores detectaram varreduras automatizadas buscando explorar as falhas menos de duas horas após a publicação no NVD.
- **Afetados / Correção:** Família **Copeland XWEB EVO** está em *End-of-Software-Support* e **não receberá correções**. Desconectar imediatamente da internet pública, isolar a rede OT/VPN e migrar para plataformas suportadas (como XWEB Pro).
- **Fontes:** SecurityWeek (19/11/2026), Industrial Cyber

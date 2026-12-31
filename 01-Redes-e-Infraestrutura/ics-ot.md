---
tecnologia: ICS e OT
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-31
tags: [redes-infra, cisa-kev, exploracao-ativa, sem-patch, ics-ot, rce, ia]
---

# ICS e OT

## 2026-12-30 — Credenciais fracas em supervisores CAREL boss (CVE-2026-149358) entram no CISA KEV sob exploração ativa
- **CVE / Severidade:** `CVE-2026-149358` (Uso de credenciais fracas/previsíveis em contas privilegiadas nativas)
- **Status:** Exploração ativa / **CISA KEV** (29/12/2026 — prazo **01/01/2027**) / Patch disponível
- **Resumo:** Em 29/12, a **CISA** incluiu a `CVE-2026-149358` nos controladores supervisores prediais/industriais **CAREL** (*boss, boss one, boss micro e boss mini*) no catálogo **KEV**, com prazo curto até **01/01/2027**. A vulnerabilidade envolve credenciais padrão previsíveis/fracas em contas privilegiadas embutidas, permitindo acesso administrativo não autorizado a equipamentos expostos.
- **Afetados / Correção:** Aplicar imediatamente o **Service Pack `1.15.0`** (modelos **CAREL boss mini** exigem adicionalmente o hotfix **`20260501`**), alterar todas as senhas padrão e isolar os supervisores da internet pública.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/cisa-flags-4-actively-exploited-flaws.html) (30/12/2026), [SecurityWeek](https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/) (30/12/2026), CISA KEV

## 2026-12-10 — Turntag: 10º malware ICS conhecido atingiu centenas de CLPs Rockwell Automation (STRUVITE)
- **Tipo:** Malware ICS / Infraestrutura Crítica (Dragos / STRUVITE)
- **Resumo:** A **Dragos** revelou o **TURNTAG** (10º malware ICS catalogado na história), operado pelo grupo **STRUVITE** (com apoio de LLMs para reconhecimento e geração de ferramentas). Em julho de 2026, os invasores atingiram ~2.000 controladores Rockwell MicroLogix em 100+ empresas de água/saneamento e implantaram o TURNTAG (em Python/Pylogic) contra ~300 **CompactLogix** expostos diretamente na porta TCP `44818` (EtherNet/IP/CIP), alterando limites de segurança, alarmes e temporizadores sem precisar de exploits.
- **Afetados / Correção:** Remover imediatamente CLPs da internet pública, aplicar segmentação OT estrita e manter backups validados das configurações dos controladores.
- **Fontes:** SecurityWeek (10/12/2026), Dragos, BleepingComputer

## 2026-12-04 — PLC2Shell: cerca de 40 falhas no runtime CODESYS permitem RCE sem senha em CLPs
- **CVE / Severidade:** CVE-2026-127148 (Crítica / CVSS 9.8 — escrita fora dos limites no CODESYS Control) + ~40 falhas
- **Status:** Pesquisa pública (Limes Security) / Atualizações por fabricante
- **Resumo:** A pesquisa **PLC2Shell** (*Limes Security*) revelou ~40 vulnerabilidades no runtime **CODESYS Control** e ferramentas de engenharia, destacando a `CVE-2026-127148` (RCE sem autenticação e sem interação do usuário em rede adjacente). Afeta milhões de controladores lógicos programáveis (CLPs) de fabricantes como WAGO, Beckhoff e Schneider Electric.
- **Afetados / Correção:** Aplicar atualizações de firmware baseadas em CODESYS disponibilizadas pelos respectivos fabricantes e segmentar redes OT.
- **Fontes:** SecurityWeek (04/12/2026), The Hacker News, Limes Security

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

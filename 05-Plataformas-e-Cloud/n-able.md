---
tecnologia: N-able
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-23
tags: [plataformas-cloud, cisa-kev, zero-day, exploracao-ativa, rce]
---

# N-able

## 2026-11-23 — N-able corrige SSRF crítico no Mail Assure / SpamExperts descoberto na investigação de invasão
- **CVE / Severidade:** CVE-2026-134624 (Crítica / CVSS 9.3)
- **Status:** Exploração ativa / CISA KEV / Patch disponível
- **Resumo:** Durante a investigação da invasão de 16/11 em um servidor web do **Mail Assure / SpamExperts Hosted Cloud**, a N-able descobriu uma falha crítica de SSRF na verificação de conexão LDAP Sync. Sem restrições de destino, um usuário autenticado de API conseguia forçar conexões a hosts/portas internos arbitrários. A CISA incluiu a falha no catálogo KEV.
- **Afetados / Correção:** Corrigido nas builds **20261121.1943** e posteriores; a N-able rotacionou credenciais da plataforma, revogou tokens API/OAuth e restaurou o painel (filtragem e entrega de e-mails não foram interrompidas).
- **Fontes:** The Hacker News (23/11/2026), SecurityWeek (23/11/2026), CISA KEV

## 2026-11-19 — N-able desativa APIs legadas e corrige 17 zero-days no N-central (Able2Shell)
- **CVE / Severidade:** 17 CVEs (Crítica a Média — cadeia *Able2Shell* / *4EverAble2Shell* / *Agent2Shell*)
- **Status:** Exploração ativa / PoC pública / Patch disponível
- **Resumo:** Após a divulgação pública com PoCs de um conjunto de falhas zero-day no **N-able N-central** apelidado de *Able2Shell*, atacantes passaram a explorar servidores desatualizados para implantar mineradores de criptomoedas via cadeias de RCE sem autenticação em interfaces legadas. A N-able lançou o **Hotfix 3**, corrigindo 17 CVEs e bloqueando permanentemente as APIs legadas.
- **Afetados / Correção:** Aplicar imediatamente o **N-central 2026.4 Hotfix 3** e atualizar todos os Agents e Probes.
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News, Huntress

## 2026-11-19 — Invasão a servidor na nuvem da N-able interrompe gestão de segurança de e-mail em 3 regiões
- **Tipo:** Incidente de Segurança
- **Resumo:** A N-able confirmou que invasores obtiveram acesso não autorizado a um servidor das plataformas **Mail Assure** e **SpamExperts Hosted Cloud**, afetando clientes nas Américas, Europa e Ásia-Pacífico (APAC). Como contenção, a empresa desativou interfaces de gerenciamento, APIs, logs de quarentena e sincronização de caixas de entrada. O roteamento de e-mails e a filtragem de spam continuaram funcionando, e não há evidência de comprometimento de dados de clientes.
- **Fontes:** The Hacker News (19/11/2026), SecurityWeek (20/11/2026)

---
tecnologia: Firewalls
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-31
tags: [redes-infra, zero-day, exploracao-ativa, sem-patch, rce, ia, cisa-kev]
---

# Firewalls

## 2026-12-18 — SonicWall corrige falha crítica no SMA 1000 (CVE-2026-152654) após suspeitas de tentativas de exploração
- **CVE / Severidade:** CVE-2026-152654 (Crítica / CVSS 9.8)
- **Status:** Exploração ativa confirmada / **CISA KEV** (28/12/2026, com triagem forense exigida) / Patch emergencial disponível
- **Resumo:** A **SonicWall** liberou correção emergencial para uma falha crítica de bypass de autenticação na REST API da console de gerenciamento dos appliances **SMA 1000** (descoberta por Vlad Stolyarov da **Anthropic**). Um atacante remoto sem login com acesso à interface de gerência (TCP `8443`) pode ler a configuração completa, alterar parâmetros de segurança e, caso o **SSH** esteja acessível, assumir o controle total do sistema operacional. Após o alerta inicial sobre suspeitas em campo, a **CISA** incluiu a falha no catálogo **KEV** em **28/12/2026** determinando atualização imediata e triagem forense para verificar comprometimento prévio.
- **Afetados / Correção:** Afeta **SMA 1000** modelos `6210`, `7210` e `8200v` no firmware `12.4.x` (`<= 12.4.3-03670`; o ramo `12.5.x`, a linha `SMA 100` e firewalls SonicOS não são afetados). Atualizar imediatamente para **`12.4.3-04052` (platform-hotfix)**, restringir gerência (`8443`) e SSH (`22`) a IPs administrativos confiáveis e auditar exportações de config, `authorized_keys`, logins SSH e contas/tarefas suspeitas.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/sonicwall-warns-of-suspected.html) (18/12/2026), [SecurityWeek](https://www.securityweek.com/sonicwall-fixes-sma-1000-flaw-after-suspected-attacks/) (18/12/2026 e [30/12/2026 — CISA KEV](https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/)), SonicWall, CISA KEV

## 2026-12-17 — Falha crítica no Fortinet FortiWeb sofre exploração ativa para criar backdoors admin persistentes (CVE-2026-142383)
- **CVE / Severidade:** CVE-2026-142383 (Crítica / CVSS 9.8)
- **Status:** Exploração ativa / CISA KEV (BOD 26-04 — prazo 19/12/2026) / PoC pública / Patch disponível
- **Resumo:** Atacantes estão explorando ativamente desde 15/12/2026 (dias após PoC pública e patch de 09/12) uma falha de *path traversal* na GUI do **Fortinet FortiWeb** (`CVE-2026-142383`) que permite bypass de autenticação e execução de ações administrativas sem login. Segundo a **Lava Security**, invasores criam contas de administrador *backdoor* (como `atlas_poc_c7e7f496`, `wafadmin`, `sys_admin`, `test_admin`, `e74392a7`, `2254f1f9`) que **sobrevivem à atualização**, extraem o backup completo da configuração (com senhas e chaves privadas TLS de sites protegidos), redirecionam tráfego e pivotam para servidores internos atrás do WAF. A **CISA** incluiu a falha no catálogo **KEV**.
- **Afetados / Correção:** Afeta FortiWeb `8.0.2–8.0.5` (atualizar para **`8.0.6+`**), `7.6.5–7.6.9` (**`7.6.10+`**), `7.4.10–7.4.13` (**`7.4.14+`**) e `7.2.12` (**`7.2.13+`**). Remover a interface de gerenciamento da internet, auditar contas admin desconhecidas e, se houver comprometimento, rotacionar todas as credenciais armazenadas e reemitir certificados TLS.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hackers-exploit-critical-fortiweb-flaw.html) (17/12/2026), [SecurityWeek](https://www.securityweek.com/recently-patched-fortiweb-vulnerability-comes-under-attack/) (16/12/2026), Lava Security, CISA KEV

## 2026-12-12 — Palo Alto Networks corrige falha SAML no PAN-OS sob tentativas de exploração ativa (CVE-2026-0342)
- **CVE / Severidade:** CVE-2026-0342 (Alta / CVSS 4.0: 8.3 — CWE-347)
- **Status:** Exploração ativa / Patch disponível
- **Resumo:** A **Palo Alto Networks** corrigiu uma falha de verificação inadequada de assinatura criptográfica na implementação **SAML** do **PAN-OS** (PA-Series, VM-Series e Panorama). Um invasor remoto não autenticado pode enviar uma resposta SAML malformada para causar negação de serviço (forçando reinicialização e entrada em modo de manutenção) ou realizar requisições não autorizadas a serviços internos; há tentativas ativas de exploração em campo.
- **Afetados / Correção:** Afeta versões do PAN-OS `10.2`, `11.1`, `11.2`, `12.1` e `12.2` anteriores aos hotfixes publicados (Cloud NGFW não é afetado). Aplicar os patches imediatamente, restringir acesso de gerenciamento e Captive Portal a IPs confiáveis ou usar perfis não-SAML como mitigação temporária.
- **Fontes:** Palo Alto Networks, SecurityWeek (12/12/2026), CIS

## 2026-12-10 — Fortinet alerta para bypass de autenticação no FortiManager e FortiAnalyzer sob exploração ativa (CVE-2026-147577)
- **CVE / Severidade:** CVE-2026-147577 (Crítica / CVSS 9.6–9.8)
- **Status:** Exploração ativa / CISA KEV / Patch disponível
- **Resumo:** A **Fortinet** alertou para exploração ativa de um bypass de autenticação (`CWE-287`) na interface HTTP/HTTPS administrativa do **FortiManager** e **FortiAnalyzer** (`8.0.1–8.0.2` e `7.6.8`; ramos `7.4` e `7.2` não são afetados), permitindo execução remota de código sem autenticação. A CISA incluiu a falha no catálogo **KEV**; um IoC observado é `/tmp/a_auth_keys.bak`.
- **Afetados / Correção:** Atualizar imediatamente para **8.0.3+** ou **7.6.9+**. Como mitigação temporária, restringir acesso HTTP/HTTPS administrativo apenas a IPs confiáveis ou desabilitá-lo.
- **Fontes:** Fortinet (10/12/2026), SecurityWeek (10/12/2026), The Hacker News, BleepingComputer, CISA KEV

## 2026-12-09 — WatchGuard corrige falhas críticas em Fireware OS, Endpoint Security e System Manager
- **CVE / Severidade:** CVE-2026-137823 (escalonamento de privilégios em driver), CVE-2026-103632 (*type confusion* em módulos SIP/H.323)
- **Status:** Patch disponível
- **Resumo:** A **WatchGuard** publicou atualizações de segurança para **Fireware OS**, **Endpoint Security** e **System Manager**, corrigindo falhas de escalonamento local de privilégios em drivers de kernel, vazamento de memória e negação de serviço em proxies SIP/H.323.
- **Afetados / Correção:** Atualizar os appliances Firebox e clientes Endpoint Security para as versões corrigidas de dezembro/2026 no portal da WatchGuard.
- **Fontes:** The Hacker News (09/12/2026), WatchGuard

## 2026-11-25 — Palo Alto Networks corrige falha Fragnesia encadeada com PHP2Shell para obter root em firewalls
- **CVE / Severidade:** CVE-2026-46300 / PAN-SA-2026-0015 (Alta / Crítica em cadeia)
- **Status:** Exploração ativa / Patch disponível
- **Resumo:** A **Palo Alto Networks** corrigiu a falha de escalação local de privilégios no kernel Linux apelidada de **Fragnesia** (`CVE-2026-46300`), explorada ativamente em conjunto com o **PHP2Shell** (`CVE-2026-109618` / `CVE-2026-109619`) para comprometer interfaces de gerenciamento PAN-OS expostas na internet e escalar privilégios até `root`. Alvos incluíram ambientes ligados ao governo dos EUA, Japão, Taiwan e Coreia do Sul.
- **Afetados / Correção:** Aplicar imediatamente as atualizações de kernel do **PAN-SA-2026-0015** nos ramos PAN-OS `10.2, 11.1, 11.2, 12.1, 12.2+` e nunca expor interfaces de gerenciamento à internet pública.
- **Fontes:** SecurityWeek (25/11/2026), Palo Alto Networks
- **Relacionado:** [PHP](./../02-Linguagens-e-Runtimes/php.md)

## 2026-11-24 — Servidores Check Point Security Management são comprometidos em campanha assistida por IA (GT13)
- **Tipo:** Campanha Ativa / Ameaças com IA (GreyNoise Threat 13)
- **Resumo:** A **GreyNoise** revelou uma campanha ativa (rastreada como **GT13**) entre outubro e início de novembro de 2026 que comprometeu servidores **Check Point Security Management** em 22 a 24 organizações globais (energia, finanças, governo, manufatura e transporte nos EUA, Reino Unido, Austrália, Europa e Ásia). Combinando frameworks agênticos de IA para descoberta/exploração rápida com operadores humanos, os atacantes forjaram cookies administrativos, obtiveram acesso SSH e exfiltraram dados por meio de ~99 IPs (VPNs comerciais e dispositivos comprometidos).
- **Fontes:** SecurityWeek (24/11/2026), The Hacker News (25/11/2026), GreyNoise

## 2026-11-20 — SonicWall alerta que firewalls Gen 6 não receberão mais patches nem para falhas críticas
- **Tipo:** Aviso de Fim de Suporte (EOS) / Risco Crítico
- **Resumo:** A **SonicWall** emitiu alerta urgente recomendando que clientes aposentem imediatamente firewalls **Generation 6 (Gen 6 e Gen 6.5 / SonicOS 6.x)** e os removam da borda da internet. Por estarem em *End-of-Support*, esses equipamentos (como séries TZ350/500/600, NSa, SuperMassive, SOHO e NSv) não receberão correções nem para zero-days críticos, diante do aumento de ataques automatizados por IA que fazem engenharia reversa de patches de gerações mais novas.
- **Afetados / Correção:** Remover dispositivos SonicWall Gen 6/6.5 expostos à internet e migrar para gerações suportadas (ex.: **Gen 8 / SonicOS 8**).
- **Fontes:** The Hacker News (20/11/2026), SonicWall

## 2026-11-19 — Firewalls Palo Alto Networks alvo de exploração do PHP2Shell
- **CVE / Severidade:** CVE-2026-109618 (Crítica / CVSS 9.2) e CVE-2026-109619
- **Status:** Exploração ativa confirmada
- **Resumo:** A Palo Alto Networks confirmou que atacantes exploraram as falhas críticas do PHP conhecidas como **PHP2Shell** diretamente contra painéis administrativos web de firewalls expostos na internet. O bug decorre de tratamento incorreto de falta de memória (`longjmp()`), permitindo execução remota de código (RCE) sem autenticação no nível do sistema do appliance.
- **Afetados / Correção:** Aplicar os hotfixes do fabricante (PAN-OS) e atualizações do runtime PHP. **Boa prática crítica:** Nunca expor interfaces web de gerenciamento de firewalls diretamente à internet pública; restringir via VPN, ZTNA ou IPs internos autorizados.
- **Fontes:** The Hacker News (19/11/2026)
- **Relacionado:** [PHP](./../02-Linguagens-e-Runtimes/php.md)

---
tecnologia: Drupal
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-18
tags: [plataformas-cloud, cisa-kev, exploracao-ativa, vazamento, zero-day]
---

# Drupal

## 2026-12-17 — Drupal alerta para falha crítica no módulo core JSON:API (CVE-2026-154269) sob exploração ativa (CISA KEV)
- **CVE / Severidade:** CVE-2026-154269 (Crítica — 17/25 Drupal / CVSS 5.3 NVD), CVE-2026-154272 (Crítica — módulo contrib *JSON:API Resources* < `1.10.0`) e CVE-2026-154271 (GraphQL)
- **Status:** Exploração ativa (zero-day) / CISA KEV (BOD 26-04 — prazo 20/12/2026) / Patch disponível
- **Resumo:** A equipe de segurança do **Drupal** alertou em 16/12/2026 para exploração ativa (já no dia do lançamento do patch, caracterizando uso como zero-day) de uma falha crítica no módulo core **JSON:API** (`CVE-2026-154269`, descoberta pelo *OSS Scanner* da **Anthropic**, que identificou três fraquezas subjacentes, além de 8 pesquisadores). Por verificações insuficientes de acesso, atacantes sem autenticação conseguem ler dados restritos do site em instalações com o módulo habilitado. Em **17–18/12**, a **CISA** incluiu a `CVE-2026-154269` no catálogo **KEV** (prazo até **20/12/2026**). As correções também restringem `meta.omitted` apenas quando `jsonapi.debug: true` estiver ativo.
- **Afetados / Correção:** Atualizar imediatamente para **Drupal `12.0.1`**, **`11.5.1`** ou **`11.4.15`** (e `8.x-1.10` se usar *JSON:API Resources*, além de atualizar módulos como GraphQL). Excepcionalmente, foi lançado um patch único para o **Drupal 10** (**`10.6.24`**, já em EOL), recomendando-se migrar em seguida para `11.4+`. O *Drupal Steward* bloqueia apenas parte dos vetores; caso o patch atrase, desinstalar temporariamente o módulo JSON:API.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/drupal-warns-of-actively-exploited.html) (17/12/2026 e [18/12/2026](https://thehackernews.com/2026/12/cisa-flags-21-flaws-under-active-attack.html)), [SecurityWeek](https://www.securityweek.com/second-anthropic-found-drupal-flaw-comes-under-attack/) (18/12/2026), Drupal, CISA KEV

## 2026-12-04 — Invasão na Acquia (nuvem Drupal) coloca credenciais e segredos de clientes em risco
- **Tipo:** Incidente / Violação de Dados (Acquia)
- **Resumo:** A **Acquia** (plataforma em nuvem para Drupal) confirmou acesso não autorizado entre 19 e 22/11/2026, levando à suspensão temporária de painéis de gestão (Cloud UI, Code Studio, Content Hub). Invasores podem ter copiado variáveis de ambiente, chaves de API, senhas de banco/SMTP, chaves SSH e segredos de CI/CD; a empresa revogou chaves do *Code Studio* e exige que clientes rotacionem todos os segredos e atualizem o módulo Acquia DAM (`1.1.21`).
- **Fontes:** SecurityWeek (04/12/2026)

## 2026-11-26 — Nova falha altamente crítica no Drupal Core permite tomada total de sites sob exploração ativa
- **CVE / Severidade:** CVE-2026-136716 / SA-CORE-2026-019 (Altamente Crítica)
- **Status:** Exploração ativa / Patch disponível
- **Resumo:** O projeto Drupal alertou para exploração ativa de uma falha residual no instalador (`install.php`) que mantém vulneráveis sites em estados de instalação incomuns ou incompletos mesmo após o patch inicial do *Fail2Install*. O estado vulnerável não é visível na interface administrativa e sites já comprometidos podem limpar automaticamente os vestígios.
- **Afetados / Correção:** Atualizar imediatamente para **Drupal 11.4.14, 11.3.23 ou 10.6.23**, executar `update.php`, bloquear acesso público ao `install.php` no servidor web e auditar a conta administrativa (*user 1*) e logs (versões `11.0–11.2` e `<= 10.5` estão em EOL).
- **Fontes:** The Hacker News (26/11/2026), Drupal

## 2026-11-25 — Falha crítica Fail2Install no Drupal (descoberta pela Anthropic) sofre exploração ativa e entra no CISA KEV
- **CVE / Severidade:** CVE-2026-132165 / SA-CORE-2026-017 (Crítica / CVSS 9.8)
- **Status:** Exploração ativa / CISA KEV (prazo 27/11/2026) / Patch disponível
- **Resumo:** Descoberta pelo *OSS Scanner* da **Anthropic**, a falha **Fail2Install** permite que atacantes esgotem recursos do servidor (ex.: conexões de banco) para fazer o `install.php` falhar de forma aberta (*fail open*), reabrindo o assistente de instalação em sites em produção para criar contas administrativas e executar código PHP arbitrário.
- **Afetados / Correção:** Aplicar os patches do SA-CORE-2026-017 e subsequente SA-CORE-2026-019 (**11.4.14 / 11.3.23 / 10.6.23**) e restringir acesso ao `install.php`.
- **Fontes:** The Hacker News (25/11/2026), SecurityWeek (25/11/2026), CISA KEV

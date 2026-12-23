---
tecnologia: Ivanti
categoria: Plataformas e Cloud
ultima_atualizacao: 2026-12-23
tags: [plataformas-cloud, exploracao-ativa, rce]
---

# Ivanti

## 2026-12-21 — Ivanti tira Cloud ITSM do ar após roubo de credenciais de integração usadas pela campanha Storm-3429 contra Microsoft 365
- **Tipo:** Incidente / Cloud, Credenciais e Cadeia de Identidade (Ivanti / Microsoft `Storm-3429` / Nomios UK / Obsidian)
- **Resumo:** A **Ivanti** suspendeu proativamente seu **Cloud ITSM** e **IT Asset Management** em nuvem em 20/12 (FedRAMP segue online sem impacto) e atualizou o alerta em 22/12 confirmando que o banco de credenciais compartilhadas por clientes foi acessado — classificando **todas as credenciais de clientes comerciais** como comprometidas (centenas reportaram tentativas de uso e 1 cliente teve dados de tickets acessados). A **Microsoft** batizou a campanha de **Storm-3429** (ativa desde 19/12 com ferramentas de IA como **ARTEX**, sem zero-day): usando tokens das integrações do Microsoft Entra/Graph, os atacantes **criaram novos *client secrets* (expiração dez/2028) e certificados (expiração jan/2027) em outros aplicativos nos tenants entre 18 e 21/12**, voltaram a logar com essas credenciais persistentes, coletaram chaves de storage e credenciais admin de clusters **AKS**, e vasculharam caixas de correio por termos como *password*, *secret*, *VPN* e *API key*. Além dos 23 IPs da Tencent Cloud (HK/CN/SG), a Ivanti divulgou mais 4 IPs (`20.190.144.170`, `43.135.107.74`, `43.135.107.146`, `40.126.35.153`).
- **Afetados / Correção:** Rotacionar imediatamente todos os **30 tipos de segredos** de conectores (Exchange, Gmail, Entra/ADFS/LDAP, GitHub, Azure DevOps, SAP, Salesforce, etc.) e também segredos presentes em e-mails lidos; **auditar todos os apps e service principals em busca de secrets, certificados, donos ou permissões adicionados desde 17/12** (logs gratuitos do Entra expiram em 7 dias!) e bloquear tráfego entrante suspeito.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html) (21/12/2026, [21/12 tarde](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html) e [23/12/2026](https://thehackernews.com/2026/12/hackers-behind-ivanti-breach-signed-in.html)), Ivanti, Microsoft, Nomios UK, Obsidian Security

## 2026-12-09 — Atacantes miram Ivanti Neurons for ITSM um dia após divulgação de falha CVSS 10.0 (CVE-2026-126124)
- **CVE / Severidade:** CVE-2026-126124 (Crítica / CVSS 10.0), CVE-2026-141275 (Crítica / CVSS 9.8 — vTM) e CVE-2026-126125/26/27 (Altas / CVSS 8.8 — SQLi)
- **Status:** Exploração ativa / Patch disponível
- **Resumo:** Menos de 24 horas após a **Ivanti** corrigir uma falha de desserialização insegura (`CVE-2026-126124`, CVSS 10.0) no **Ivanti Neurons for ITSM** *on-premises* (permitindo RCE sem login), atacantes iniciaram tentativas ativas de exploração. O pacote também corrigiu bypass de autenticação administrativa no **Ivanti Virtual Traffic Manager (vTM)** (`CVE-2026-141275`).
- **Afetados / Correção:** Instâncias em nuvem já foram atualizadas; clientes *on-premises* (versões `2025.3` a `2026.2`) devem aplicar imediatamente o *Nov 2026 Security Patch* e restringir interfaces administrativas.
- **Fontes:** The Hacker News (09/12/2026), SecurityWeek (09/12/2026)

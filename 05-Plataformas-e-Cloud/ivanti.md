---
tecnologia: Ivanti
categoria: Plataformas e Cloud
ultima_atualizacao: 2026-12-21
tags: [plataformas-cloud, exploracao-ativa, rce]
---

# Ivanti

## 2026-12-21 — Ivanti tira Cloud ITSM do ar após roubo de credenciais de integração usadas contra Microsoft 365
- **Tipo:** Incidente / Cloud, Credenciais e Cadeia de Identidade (Ivanti / Nomios UK / Microsoft 365)
- **Resumo:** A **Ivanti** suspendeu proativamente seu serviço **Cloud ITSM** às 03:22 UTC de 20/12 (após quatro dias de instabilidade iniciados com queda global de VPN e bloqueio da região WAZ, após atividade suspeita detectada desde **17/12**), depois que invasores acessaram um banco de credenciais de integração compartilhadas por clientes. Segundo a parceira **Nomios UK**, desde 01:38 UTC de 20/12 os atacantes usaram segredos de aplicativos do **Microsoft Entra** (autenticando sem senha ou MFA) para consultar **Microsoft Graph** (`Mail.ReadWrite`, `Mail.Send`, `User.Read.All`, `Directory.Read.All`) em um número limitado de clientes, a partir de 23 IPs ligados à nuvem da Tencent (HK/CN/SG). A Ivanti não liga o incidente a zero-days (a nuvem já tinha o patch de nov/2026 para `CVE-2026-126124`), cita suspeita de ferramentas automatizadas de IA/ARTEX sem evidência publicada e descarta failover para DR, sem previsão de retorno.
- **Afetados / Correção:** Listar e rotacionar imediatamente os 30 tipos de credenciais/segredos de conectores (e-mail, diretórios, APIs) compartilhados com o Ivanti Cloud ITSM, auditar logins de aplicativos e logs do Microsoft Graph desde **17/12/2026**, aplicar menor privilégio e bloquear IPs suspeitos da Tencent Cloud.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html) (21/12/2026), Ivanti, Nomios UK

## 2026-12-09 — Atacantes miram Ivanti Neurons for ITSM um dia após divulgação de falha CVSS 10.0 (CVE-2026-126124)
- **CVE / Severidade:** CVE-2026-126124 (Crítica / CVSS 10.0), CVE-2026-141275 (Crítica / CVSS 9.8 — vTM) e CVE-2026-126125/26/27 (Altas / CVSS 8.8 — SQLi)
- **Status:** Exploração ativa / Patch disponível
- **Resumo:** Menos de 24 horas após a **Ivanti** corrigir uma falha de desserialização insegura (`CVE-2026-126124`, CVSS 10.0) no **Ivanti Neurons for ITSM** *on-premises* (permitindo RCE sem login), atacantes iniciaram tentativas ativas de exploração. O pacote também corrigiu bypass de autenticação administrativa no **Ivanti Virtual Traffic Manager (vTM)** (`CVE-2026-141275`).
- **Afetados / Correção:** Instâncias em nuvem já foram atualizadas; clientes *on-premises* (versões `2025.3` a `2026.2`) devem aplicar imediatamente o *Nov 2026 Security Patch* e restringir interfaces administrativas.
- **Fontes:** The Hacker News (09/12/2026), SecurityWeek (09/12/2026)

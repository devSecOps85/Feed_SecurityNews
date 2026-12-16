---
tecnologia: ONLYOFFICE Workspace
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-16
tags: [plataformas-cloud, cisa-kev, exploracao-ativa, zero-day, rce]
---

# ONLYOFFICE Workspace

## 2026-12-16 — CISA inclui falha crítica do ONLYOFFICE Workspace no catálogo KEV após exploração como zero-day
- **CVE / Severidade:** CVE-2026-142119 (Crítica / CVSS 9.8)
- **Status:** Exploração ativa (zero-day em out/2026) / CISA KEV (BOD 26-04 — prazo 18/12/2026) / Patch disponível
- **Resumo:** Em 15/12/2026, a **CISA** adicionou ao catálogo **KEV** uma falha crítica de verificação insuficiente de autenticidade de dados no **ONLYOFFICE Workspace / Community Server** em ambientes **Linux/Docker** executando sobre **Mono** (versões `1.0` a `12.8.0`). O arquivo `Web.config` distribuído desabilitava `enableViewStateMac="false"` sem definir `machineKey` (configuração ignorada pelo .NET Framework moderno no Windows, mas respeitada pelo Mono), permitindo que atacantes enviem um `__VIEWSTATE` manipulado para `/Auth.aspx` e obtenham **RCE sem autenticação** via desserialização com `BinaryFormatter` (gadget `TypeConfuseDelegate`). A **Barricade Cyber Solutions** descobriu o ataque em outubro/2026 antes do patch, observando envio de *webshells*, cópia de configs e implantação de cliente `reverse_ssh` conectado a `46.8.102[.]144:443`.
- **Afetados / Correção:** Atualizar imediatamente para o **ONLYOFFICE Workspace / Community Server 12.9.0+** (lançado em 18/11/2026, que ativa validação MAC do ViewState e gera chave secreta única por instalação). Caso o patch atrase, definir `enableViewStateMac="true"` e adicionar `<machineKey>` aleatório único em `WebStudio/Web.config`, reiniciando o serviço, e inspecionar logs de `POST /Auth.aspx` e arquivos suspeitos sob `/var/www/onlyoffice/`.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/cisa-flags-critical-vmware-vcenter-and.html) (16/12/2026), [SecurityWeek](https://www.securityweek.com/cisa-urges-immediate-patching-of-onlyoffice-flaw-exploited-as-zero-day/) (16/12/2026), Barricade Cyber Solutions, CISA KEV

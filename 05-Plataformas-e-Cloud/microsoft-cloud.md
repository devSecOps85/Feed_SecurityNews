---
tecnologia: Microsoft Cloud e Segurança
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-18
tags: [plataformas-cloud, zero-day, exploracao-ativa, cisa-kev]
---

# Microsoft Cloud e Segurança

## 2026-12-18 — Varredura interna de segurança da Microsoft provocou grande queda no Azure em 13–14/12
- **Tipo:** Incidente Operacional / Nuvem (Microsoft Azure)
- **Resumo:** A **Microsoft** confirmou que a interrupção global no **Azure** ocorrida entre 13 e 14/12/2026 (impactando >24 serviços em múltiplas regiões — incluindo Key Vault, Kubernetes, DevOps, VMs e bancos de dados — por ~18,5 horas até recuperação total, com 99,9% dos dados acessíveis em ~11 horas) foi desencadeada por uma **varredura interna de segurança** que ativou um bug dormente no **Host Agent**. A falha levou servidores de armazenamento a serem desligados automaticamente como medida de proteção; não houve atividade maliciosa nem perda de durabilidade de dados. A correção definitiva está prevista para **abril de 2027**.
- **Fontes:** [SecurityWeek](https://www.securityweek.com/microsoft-security-scan-triggered-major-azure-outage/) (18/12/2026), Microsoft

## 2026-12-14 — Campanha SoftSeal abusou do Microsoft 365 para falsificar mais de 100 marcas passando por SPF/DMARC/ARC
- **Tipo:** Campanha Ativa / Segurança de E-mail (Microsoft 365 / Guardio Labs)
- **Resumo:** A **Guardio Labs** revelou a campanha **SoftSeal**, que enviou dezenas de milhões de e-mails de phishing totalmente autenticados falsificando **101 marcas globais** (como GitHub, Cisco, Accenture, Hilton e UBS) desde outubro/2026. Encadeando um tenant M365 malicioso com *connectors* locais e *Enhanced Filtering* (`-EFSkipLastIP`), os atacantes injetavam IPs legítimos de SPF em cabeçalhos `Received:`, levando o Exchange Online Protection a marcar `spf=pass` e assinar a mensagem com selo criptográfico **ARC** da Microsoft.
- **Afetados / Correção:** A Microsoft corrigiu o comportamento no **Microsoft Defender for Office 365** em **06/12/2026** (atualização *out-of-band*) e derrubou os tenants envolvidos, sem acesso a dados de clientes.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/microsoft-365-flaw-let-attackers-spoof.html) (14/12/2026), Guardio Labs

## 2026-12-07 — Zero-day no Microsoft Exchange Server (CVE-2026-145693) sob ataque ativo sem patch permanente
- **CVE / Severidade:** CVE-2026-145693 (Crítica / CVSS 9.3)
- **Status:** Zero-day sem patch permanente / Exploração ativa
- **Resumo:** A Microsoft alertou que atacantes estão explorando ativamente uma falha zero-day de XSS/spoofing no **Outlook Web Access (OWA)** do **Exchange Server on-premises** (`Subscription Edition`). Um e-mail especialmente elaborado permite executar JavaScript arbitrário na sessão do usuário ao abrir a mensagem, possibilitando leitura e envio de e-mails como a vítima. O Exchange Online não é afetado.
- **Afetados / Correção:** Aplicar imediatamente as mitigações temporárias via **Exchange Emergency Mitigation (EM) Service** ou **Exchange On-premises Mitigation Tool (EOMT)** (mesma proteção da `CVE-2026-42897`); servidores Exchange 2016/2019 sem suporte devem ser isolados.
- **Fontes:** Microsoft Exchange Team (06/12/2026), The Hacker News (07/12/2026), SecurityWeek (07/12/2026)

## 2026-12-07 — CISA inclui falha explorada no Azure API Management (CVE-2026-139934) no catálogo KEV
- **CVE / Severidade:** CVE-2026-139934 (Crítica / CVSS 9.8)
- **Status:** Exploração ativa / CISA KEV
- **Resumo:** A CISA adicionou ao catálogo KEV a vulnerabilidade de autorização incorreta nos tiers **Classic** do **Azure API Management (APIM)**, explorada ativamente contra empresas de energia na Noruega para roubar segredos, chaves de assinatura, client secrets OIDC e tokens administrativos.
- **Afetados / Correção:** Embora a Microsoft tenha corrigido o serviço em novembro, é obrigatório **rotacionar todos os segredos, tokens e chaves** potencialmente expostos e realizar triagem forense.
- **Fontes:** CISA (07/12/2026), SecurityWeek (07/12/2026), BleepingComputer

## 2026-11-24 — Falha no Azure API Management Classic explorada para roubar segredos de empresas de energia na Noruega
- **Status:** Exploração ativa / Mitigação aplicada pela Microsoft em 19/11/2026
- **Resumo:** A autoridade de segurança nacional da Noruega (**NSM**) alertou que invasores exploraram um bypass de autenticação nas camadas **Classic do Azure API Management (APIM)** (descoberto em 18/11) contra empresas norueguesas, incluindo as companhias de energia **Equinor** e **Skagerak Energi**. Instâncias que armazenavam segredos diretamente no APIM (em vez de Azure Key Vault) tiveram *Named Values*, segredos OIDC/IdP, chaves de assinatura e tokens de gerenciamento expostos (camadas **v2** não são afetadas).
- **Afetados / Correção:** A Microsoft bloqueou o vetor automaticamente em 19/11/2026, mas **não invalida credenciais já extraídas**. Clientes em camadas Classic devem auditar logs e rotacionar manualmente todos os segredos, chaves e tokens.
- **Fontes:** SecurityWeek (23/11/2026), The Hacker News (24/11/2026), NSM
- **Relacionado:** [Violações e Incidentes (Equinor / Skagerak Energi)](./../07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md)

## 2026-11-19 — Microsoft descarta ciberataque em falha global e alerta para phishing usando código EX1550543
- **Tipo:** Incidente Operacional / Phishing
- **Resumo:** A Microsoft confirmou que a interrupção global no Microsoft 365 (Exchange Online, Outlook, Teams, SharePoint e Copilot) decorreu de uma falha técnica após alteração de rede ligada a uma atualização de capacidade, descartando ciberataque. Criminosos aproveitaram o incidente enviando e-mails de phishing com o código real **EX1550543**, alegando que mensagens em fila seriam excluídas em 24h caso o usuário não clicasse em um link falso de recuperação.
- **Fontes:** SecurityWeek (19/11/2026)

## 2026-11-19 — Microsoft lança plataforma agêntica Perception em Disponibilidade Geral (GA)
- **Tipo:** Produto / Plataforma de Segurança
- **Resumo:** Anunciada no Ignite, a plataforma de segurança agêntica **Perception** saiu de *preview* com disponibilidade geral do **Recon Agent** (time vermelho) e de quatro agentes de time azul (triagem de alertas — capaz de lidar com ~80% da fila padrão do Defender —, investigação de ataques, criação de detecções e inteligência de ameaças), além do recurso *Posture Prioritization*. Suporta coordenação multi-cloud (Microsoft, AWS e Google Cloud).
- **Fontes:** SecurityWeek (19/11/2026)

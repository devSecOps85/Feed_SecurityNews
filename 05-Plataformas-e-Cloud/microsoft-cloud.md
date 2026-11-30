---
tecnologia: Microsoft Cloud e Segurança
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-24
tags: [plataformas-cloud, exploracao-ativa]
---

# Microsoft Cloud e Segurança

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

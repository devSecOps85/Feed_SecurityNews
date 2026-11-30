---
tecnologia: ConnectWise ScreenConnect
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-19
tags: [plataformas-cloud, exploracao-ativa]
---

# ConnectWise ScreenConnect

## 2026-11-19 — Servidores ScreenConnect de MSPs são alvo de campanha de um mês com toolkit SCKit
- **CVE / Severidade:** CVE-2026-84869 (Crítica — bypass de autorização), CVE-2026-127603 (extensão RMM+)
- **Status:** Exploração ativa / Patch disponível
- **Resumo:** Pesquisadores da Huntress e da Microsoft Threat Intelligence revelaram uma campanha de um mês contra servidores **ConnectWise ScreenConnect** de MSPs. Os atacantes exploram falhas no cliente e na extensão *RMM+* para atingir técnicos durante sessões remotas (*waterholing*), implantando o toolkit **SCKit** para persistência, exclusões no Defender e roubo de cookies de sessão (`.aspxauth`) visando pivotar para redes de clientes gerenciados.
- **Afetados / Correção:** Atualizar clientes host do ScreenConnect para a versão **26.6.5** ou superior, desabilitar extensões de terceiros não confiáveis (como RMM+ já bloqueada pela ConnectWise) e auditar logs de acesso e scripts em pastas `Temp`.
- **Fontes:** SecurityWeek (19/11/2026), Microsoft Threat Intelligence

---
tecnologia: Apple (iOS / iPadOS / macOS)
categoria: Endpoints, Browsers e Mobile
ultima_atualizacao: 2026-11-17
tags: [endpoints-mobile, ia]
---

# Apple (iOS / iPadOS / macOS)

## 2026-11-17 — Apple restringe permissões de apps no macOS diante de riscos de agentes de IA
- **Tipo:** Segurança de Plataforma / Privacidade (macOS 27.3 beta)
- **Resumo:** A Apple introduziu controles mais granulares no **macOS 27.3 beta** para limitar o acesso amplo a dados exigido por aplicativos e agentes de IA autônomos. A configuração unificada anterior foi dividida em *System & App Protection Override* e *Accessibility*, permitindo restringir agentes a pastas e apps específicos, exigir aprovação a cada ação (*Ask First*) e exibir um indicador visual na barra de menus quando um app controla outro.
- **Fontes:** The Hacker News (17/11/2026), TechCrunch

## 2026-11-17 — Falha no iOS/iPadOS permitia gravação de áudio mesmo com permissão de microfone negada
- **CVE / Severidade:** CVE-2026-65339
- **Status:** Patch disponível (sem indícios de exploração ativa)
- **Resumo:** Pesquisadores detalharam uma falha no daemon de áudio `audiomxd` do iOS e iPadOS que validava incorretamente *audit tokens* enviados pelo chamador, permitindo que apps em sandbox falsificassem identidade de serviço do sistema e burlassem o framework TCC. Em testes, apps conseguiam gravar áudio em segundo plano mesmo após o usuário negar o microfone e sem acionar o indicador laranja na Dynamic Island.
- **Afetados / Correção:** Corrigido nas atualizações de segurança da Apple lançadas a partir de 17 de agosto de 2026; manter iPhones e iPads atualizados.
- **Fontes:** The Hacker News (17/11/2026)

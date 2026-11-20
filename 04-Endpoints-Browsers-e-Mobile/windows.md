---
tecnologia: Windows
categoria: Endpoints, Browsers e Mobile
ultima_atualizacao: 2026-11-20
---

# Windows

## 2026-11-20 — Zero-day sem patch FastUnlock permite executar programas a partir da tela de bloqueio
- **Tipo:** Vulnerabilidade / Zero-Day Local (FastUnlock)
- **Status:** PoC pública / Sem patch oficial
- **Resumo:** O pesquisador Abdelhamid Naceri divulgou a técnica **FastUnlock**, que afeta o Windows 11 (incluindo 26H2 com atualizações de novembro de 2026). Com acesso físico a um PC bloqueado, o atacante aciona o **Narrador** pela tela de login e navega até as Configurações para executar programas (ex.: via USB) no contexto limitado `WsiAccount`, podendo encadear falhas de LPE (como *SignDrop*) enquanto o BitLocker já está descriptografado.
- **Afetados / Correção:** Sem patch oficial da Microsoft até o momento. Como mitigação, desligar completamente notebooks ao deixá-los sem supervisão (em vez de apenas bloquear/suspender) e restringir portas USB e recursos de acessibilidade na tela de bloqueio via política.
- **Fontes:** The Hacker News (20/11/2026)

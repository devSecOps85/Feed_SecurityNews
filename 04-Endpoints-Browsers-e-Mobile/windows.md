---
tecnologia: Windows
categoria: Endpoints, Browsers e Mobile
ultima_atualizacao: 2026-11-24
tags: [endpoints-mobile, zero-day, sem-patch]
---

# Windows

## 2026-11-24 — Alteração de 1 bit em arquivos .NET burlou o Windows Code Integrity (Project Zero)
- **CVE / Severidade:** CVE-2026-108398 (Windows Code Integrity / UMCI) e CVE-2026-87268 (Oracle VirtualBox)
- **Status:** Patch disponível (outubro e setembro de 2026)
- **Resumo:** James Forshaw (Google Project Zero) detalhou como limpar um único bit no cabeçalho COFF (`IMAGE_FILE_EXECUTABLE_IMAGE`) de um binário **.NET Framework 4** fazia o mapeamento padrão de imagem falhar e acionar um *fallback* em memória que ignorava as verificações do **Windows Code Integrity (UMCI)**. Uma lógica semelhante permitia executar código em processos protegidos do Oracle VirtualBox no Windows.
- **Afetados / Correção:** Corrigido pela Microsoft em outubro de 2026 (`CVE-2026-108398`) e pela Oracle em setembro de 2026 (`CVE-2026-87268`).
- **Fontes:** The Hacker News (24/11/2026), Google Project Zero

## 2026-11-20 — Zero-day sem patch FastUnlock permite executar programas a partir da tela de bloqueio
- **Tipo:** Vulnerabilidade / Zero-Day Local (FastUnlock)
- **Status:** PoC pública / Sem patch oficial
- **Resumo:** O pesquisador Abdelhamid Naceri divulgou a técnica **FastUnlock**, que afeta o Windows 11 (incluindo 26H2 com atualizações de novembro de 2026). Com acesso físico a um PC bloqueado, o atacante aciona o **Narrador** pela tela de login e navega até as Configurações para executar programas (ex.: via USB) no contexto limitado `WsiAccount`, podendo encadear falhas de LPE (como *SignDrop*) enquanto o BitLocker já está descriptografado.
- **Afetados / Correção:** Sem patch oficial da Microsoft até o momento. Como mitigação, desligar completamente notebooks ao deixá-los sem supervisão (em vez de apenas bloquear/suspender) e restringir portas USB e recursos de acessibilidade na tela de bloqueio via política.
- **Fontes:** The Hacker News (20/11/2026)

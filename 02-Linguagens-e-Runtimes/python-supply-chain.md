---
tecnologia: Python / Supply Chain (PyPI)
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-18
tags: [linguagens-runtimes, supply-chain]
---

# Python / Supply Chain (PyPI)

## 2026-11-18 — Pacote oficial Microsoft `agent-framework` no PyPI infectado com ladrão de credenciais
- **Tipo:** Ataque à Cadeia de Suprimentos (Supply Chain)
- **Status:** Versões removidas do PyPI / Remediação urgente recomendada
- **Resumo:** Atacantes comprometeram lançamentos oficiais do pacote **`agent-framework`** da Microsoft no PyPI. As versões trojanizadas utilizavam ganchos de inicialização do Python (arquivos `.pth`) para executar automaticamente um ladrão de credenciais a cada execução do Python, visando tokens do **Azure, Azure DevOps, GitHub Actions** e chaves de API de IA.
- **Afetados / Correção:** Versões **1.26.1** e **1.26.2**. Equipes afetadas devem isolar *runners* de CI/CD, revogar e rotacionar todos os segredos/tokens potencialmente expostos e atualizar para versões limpas.
- **Fontes:** SecurityWeek (19/11/2026), The Hacker News (18/11/2026)

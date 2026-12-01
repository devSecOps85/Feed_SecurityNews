---
tecnologia: TYPO3 CMS
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-01
---

# TYPO3 CMS

## 2026-12-01 — Falha no TYPO3 CMS sofre exploração ativa e entra no catálogo CISA KEV
- **CVE / Severidade:** CVE-2026-125160 (Média / CVSS 6.3)
- **Status:** Exploração ativa / CISA KEV / Patch disponível
- **Resumo:** A CISA incluiu no catálogo KEV uma falha no *Form Framework* (`ext:form`) do **TYPO3 CMS** que exibe mensagens de erro brutas em falhas de upload, revelando o caminho temporário no servidor. Atacantes combinam o vazamento com uploads mal configurados (HTML/SVG) na ausência de CSP restritivo para executar **XSS** no domínio da vítima.
- **Afetados / Correção:** Atualizar imediatamente para **TYPO3 10.4.63 ELTS, 11.5.57 ELTS, 12.4.52 ELTS, 13.4.40 LTS ou 14.3.12 LTS** e aplicar política CSP restritiva em pastas de upload (`fileadmin/`).
- **Fontes:** SecurityWeek (01/12/2026), CISA KEV

---
tecnologia: WHMCS
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-24
tags: [plataformas-cloud]
---

# WHMCS

## 2026-11-24 — SQL Injection sem autenticação no WHMCS expõe dados de clientes e hashes de administradores
- **CVE / Severidade:** CVE-2026-82981 (Alta / CVSS 8.7), CVE-2026-82979 (CVSS 7.1) e CVE-2026-93700
- **Status:** Patch disponível
- **Resumo:** A WebPros corrigiu falhas críticas de SQL Injection na plataforma de cobrança e automação de hospedagem **WHMCS**. A mais grave (`CVE-2026-82981`) afeta o carrinho de compras e permite que qualquer atacante remoto, sem login, extraia registros pessoais e de suporte de clientes além de hashes de senhas de administradores.
- **Afetados / Correção:** Instâncias *self-hosted* devem atualizar imediatamente para **WHMCS 9.1.2**, **9.0.10** ou **8.13.8** (instâncias WHMCS Cloud foram corrigidas automaticamente). Auditar logs de login administrativo e considerar rotação de senhas/chaves de API.
- **Fontes:** The Hacker News (24/11/2026)

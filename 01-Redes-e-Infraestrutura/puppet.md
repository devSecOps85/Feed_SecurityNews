---
tecnologia: Perforce Puppet
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-11-19
tags: [redes-infra, cisa-kev, exploracao-ativa, rce]
---

# Perforce Puppet

## 2026-11-19 — RCE crítica no Perforce Puppet sob exploração ativa (CISA KEV)
- **CVE / Severidade:** CVE-2026-115731 (Crítica / CVSS 9.4) e CVE-2026-115732
- **Status:** Exploração ativa / Adicionada ao catálogo KEV da CISA
- **Resumo:** Falha de desserialização de dados não confiáveis no componente de processamento de relatórios do Puppet Enterprise e Puppet Core. Qualquer cliente com certificado assinado pela CA do agente pode executar código arbitrário no servidor Puppet; se a CA estiver configurada para assinatura automática, atacantes não autenticados conseguem obter certificados e explorar a falha. Também afeta implementações open-source como OpenVox.
- **Afetados / Correção:** Atualizar para **Puppet Enterprise 2026.0.1, 2025.12.1 ou 2023.8.13**, ou **Puppet Core 9.1.3 / 8.22.2**. Desabilitar assinatura automática de certificados (*autosign*).
- **Fontes:** SecurityWeek (19/11/2026)

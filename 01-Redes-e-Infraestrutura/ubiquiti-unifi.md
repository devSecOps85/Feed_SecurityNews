---
tecnologia: Ubiquiti UniFi OS
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-31
tags: [redes-infra, autenticacao, vazamento]
---

# Ubiquiti UniFi OS

## 2026-12-30 — Ubiquiti corrige 10 falhas no UniFi OS, incluindo bypass crítico de autenticação e exposição via caminho (CVE-2026-162355, CVSS 9.6)
- **CVE / Severidade:** `CVE-2026-162355` (Crítica / CVSS 9.6 — controle externo de nome/caminho de arquivo) + 9 falhas no UniFi OS
- **Status:** Patch disponível (dezembro/2026; sem exploração ativa relatada)
- **Resumo:** A **Ubiquiti** lançou atualizações corrigindo **10 vulnerabilidades** em roteadores, gateways, firewalls e servidores **UniFi OS**. A principal falha (`CVE-2026-162355`, CVSS 9.6) permite a um atacante autenticado em rede com baixo privilégio ler informações sensíveis e promover alterações não autorizadas em contas de diretórios externos, além de outras falhas críticas/altas de bypass de autenticação e vazamento de dados no pacote.
- **Afetados / Correção:** Atualizar imediatamente para **UniFi OS `6.1.13+`** (Cloud Keys, Dream Machines, Dream Routers, Dream Wall, Cloud Gateways, Enterprise Firewalls, NVRs e NAS), **`5.2.18+`** (Express 7), **`4.0.38+`** (variantes Express v4) e **`6.0.27+`** (UniFi OS Server).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/ubiquiti-patches-critical.html) (30/12/2026), Ubiquiti, Arctic Wolf

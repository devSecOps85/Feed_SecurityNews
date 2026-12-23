---
tecnologia: OpenWrt
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-22
tags: [redes-infra, rce]
---

# OpenWrt

## 2026-12-22 — OpenWrt 25.12.7 corrige falha de 13 anos no uhttpd com RCE como root sem autenticação (GHSA-788h-w5m4-j5xv)
- **CVE / Severidade:** `GHSA-788h-w5m4-j5xv` (Crítica / CVSS 9.8 — aguardando atribuição de CVE)
- **Status:** Patch disponível (sem relatos de exploração ativa)
- **Resumo:** O projeto **OpenWrt** lançou a versão **`25.12.7`** para corrigir uma corrupção de memória presente desde 2013 no módulo `uhttpd-mod-ubus` do servidor web **`uhttpd`** (usado pela interface **LuCI**). Uma requisição pré-autenticação ao endpoint `/ubus` listando repetidamente o mesmo caminho faz a resposta crescer acima do limite de 16 MiB sem checagem de erro, causando escrita fora dos limites (*out-of-bounds write*) — com execução de código como **`root`** demonstrada em OpenWrt `25.12.6` (`armsr/armv8`, reporte assistido por IA). A mesma atualização corrige mais duas falhas sem login no `uhttpd` (DoS CVSS 7.5 e *memory over-read* CVSS 3.7).
- **Afetados / Correção:** Afeta todas as versões desde 2013 com `uhttpd-mod-ubus` (embora o firewall padrão bloqueie acesso WAN). Atualizar para **OpenWrt `25.12.7+`** (ou pacote `uhttpd >= 2026.11.05~93b05e0b`); o ramo **`24.10` atingiu EOL em set/2026** e não receberá correção. Como mitigação temporária, restringir LuCI apenas a redes gerenciadas ou desabilitar `uhttpd` e administrar via SSH.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/openwrt-patches-13-year-old-router-web.html) (22/12/2026), OpenWrt

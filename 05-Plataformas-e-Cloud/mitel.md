---
tecnologia: Mitel MiCollab
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-14
tags: [plataformas-cloud, cisa-kev, exploracao-ativa, ransomware, sem-patch]
---

# Mitel MiCollab

## 2026-12-14 — Mitel publica script revisado de hardening para falhas sob exploração ativa no MiCollab e MiVB SVI (KB000129466)
- **Status:** Exploração ativa / Sem patch permanente (mitigação via script)
- **Resumo:** A **Mitel** divulgou uma versão revisada de seu script de *hardening* e orientações de configuração (**KB000129466** / **MISA-2026-0015**) diante da exploração ativa de vulnerabilidades críticas no **MiCollab** (`10.3.0.18` e anteriores) e no **MiVoice Business Solution Virtual Instance (MiVB SVI `R2.1.0.9` e anteriores)**, especialmente em instâncias expostas a redes não confiáveis. Como os patches definitivos ainda estão em desenvolvimento, o fabricante orienta aplicar o script imediatamente (com possível impacto operacional).
- **Afetados / Correção:** Aplicar as restrições do **KB000129466**, bloquear acesso externo/internet aos componentes expostos e planejar janela para execução do script revisado.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/mitel-issues-revised-micollab-hardening.html) (14/12/2026), Mitel

## 2026-11-26 — Cinco vulnerabilidades no Mitel MiCollab (incluindo CVSS 10.0) entram no catálogo CISA KEV
- **CVE / Severidade:** CVE-2026-133323 (Crítica / CVSS 10.0 — OS Command Injection), CVE-2026-133303 (CVSS 9.0 — XML Injection), CVE-2026-133311 (CVSS 5.9), CVE-2026-133275 (CVSS 5.3) e CVE-2026-133324 (CVSS 5.3)
- **Status:** Exploração ativa (incluindo ransomware) / CISA KEV (BOD 26-04) / Patch disponível
- **Resumo:** A CISA adicionou cinco falhas do componente AWV (Audio, Web, and Video Conferencing) do **Mitel MiCollab** (`<= 10.3`) ao catálogo KEV após confirmação de exploração ativa para acesso inicial, implantação de *web shells* e movimentação lateral até controladores de domínio.
- **Afetados / Correção:** Aplicar imediatamente os patches oficiais da Mitel para MiCollab e buscar IoCs de *web shells* e acessos indevidos.
- **Fontes:** The Hacker News (26/11/2026), CISA KEV

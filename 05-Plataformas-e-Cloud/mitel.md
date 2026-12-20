---
tecnologia: Mitel MiCollab
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-20
tags: [plataformas-cloud, cisa-kev, exploracao-ativa, ransomware, rce]
---

# Mitel MiCollab

## 2026-12-18 — Mitel lança patches e confirma exploração ativa de 8 falhas no MiCollab e MiVB SVI (15 CVEs no total; CISA KEV)
- **CVE / Severidade:** Exploradas ativamente (8): `CVE-2026-146868` (CVSS 9.9 — upload arbitrário no Client Service), `CVE-2026-146888` (9.0 — injeção de comandos no AWV), `CVE-2026-155112` (8.8 — AWV), `CVE-2026-155111` (8.1 — AWV), `CVE-2026-155117` (7.8 — escalação no NPM), `CVE-2026-146859` (7.2 — AWV), `CVE-2026-146857` (7.2 — SQLi/RCE no AWV) e `CVE-2026-146879` (6.5 — credenciais hardcoded no AWV). Outras 7 corrigidas (sem exploração confirmada): `CVE-2026-155121` (10.0), `CVE-2026-155120` (10.0), `CVE-2026-155119` (9.8), `CVE-2026-155114` (9.1), `CVE-2026-155116` (7.7), `CVE-2026-155104` (6.7) e `CVE-2026-155115` (5.3)
- **Status:** Exploração ativa (8 CVEs) / CISA KEV (BOD 26-04 — prazo 21/12/2026) / Patch disponível
- **Resumo:** Dias após publicar o script de *hardening* (`KB000129466`), a **Mitel** lançou as correções definitivas para **15 vulnerabilidades** no **MiCollab** e **MiVB SVI** e confirmou que **oito delas estão sob exploração ativa** em campo — incluindo injeção de comandos e SQLi no componente **AWV** (*Audio, Web and Video Conferencing*) e upload arbitrário no *Client Service*. Segundo a **Lupovis**, invasores ocultam comandos em nomes de arquivos enviados no agendamento de conferências (`vcs_conf_schedule`) para gravar *web shells* em `/slides/` via *path traversal* e coletar credenciais de domínio.
- **Afetados / Correção:** Afeta **MiCollab `<= 10.3.0.18`** (atualizar para **`10.3 HF1 / 10.3.0.105+`**) e **MiVB SVI `<= R2.1.0.9-5`** (atualizar para **`R2.1.0.9-6+`**). Fechar o AMW nas portas `80` e `443` e auditar `/home/e-smith/awc/slides/` por arquivos inesperados (`.php`, `.sh`, `.log`, `.out`).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hackers-exploit-eight-mitel-micollab.html) (18/12/2026), [SecurityWeek](https://www.securityweek.com/mitel-details-eight-exploited-micollab-flaws-as-cisa-sounds-alarm/) (20/12/2026), Mitel, Lupovis, CISA KEV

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

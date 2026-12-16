---
tecnologia: GitLab
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-16
tags: [plataformas-cloud, rce]
---

# GitLab

## 2026-12-16 — GitLab corrige falha crítica no ExifTool (CVE-2026-151084) que permite execução de código via imagens
- **CVE / Severidade:** CVE-2026-151084 (Crítica)
- **Status:** Patch disponível
- **Resumo:** O **GitLab** lançou atualizações de segurança para as edições Community (**CE**) e Enterprise (**EE**) corrigindo uma vulnerabilidade crítica na biblioteca `Image::ExifTool` (versões `13.20` anteriores à `13.68` para Perl). Ao copiar ou remover metadados de imagens JPEG ou TIFF enviadas (via Workhorse), um objeto JSON especialmente manipulado nos metadados pode levar à avaliação e execução de código Perl arbitrário no servidor.
- **Afetados / Correção:** Afeta GitLab CE/EE `18.7.0` a `< 19.4.13`, `19.5.x` `< 19.5.11` e `19.6.x` `< 19.6.4`. Já corrigido no GitLab.com; atualizar instâncias *self-managed* imediatamente para **19.6.4, 19.5.11 ou 19.4.13** (instalações auto-compiladas devem atualizar o `ExifTool` para **13.68+**). O GitLab também publicou regra de detecção buscando erros de runtime Perl do ExifTool nos logs do Workhorse.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/gitlab-patches-critical-exiftool-flaw.html) (16/12/2026), GitLab

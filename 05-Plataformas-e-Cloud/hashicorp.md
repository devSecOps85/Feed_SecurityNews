---
tecnologia: HashiCorp (Terraform / Vault / Packer)
categoria: Plataformas e Cloud
ultima_atualizacao: 2026-12-08
tags: [plataformas-cloud, supply-chain]
---

# HashiCorp (Terraform / Vault / Packer)

## 2026-12-08 — HashiCorp restringe releases e pede pausa em upgrades automáticos após ataque à CI (HCSEC-2026-64)
- **Tipo:** Incidente / Supply Chain (HashiCorp)
- **Resumo:** Após detectar o comprometimento de duas contas de bot no GitHub (`hc-github-team-secure-vault-core` e `hashibot-web`) em 05/12, a **HashiCorp** restringiu novos releases e recomendou pausar upgrades automáticos de **Terraform**, **Vault** e **Packer**. Segundo a Aikido Security, os invasores injetaram workflows em 12 repositórios e exfiltraram segredos de ao menos 6 deles, incluindo **chaves de assinatura de software em produção** e tokens do Artifactory.
- **Afetados / Correção:** Pausar atualizações automáticas em pipelines CI/CD, fixar versões no `.terraform.lock.hcl` e auditar logs; até o momento não há evidência de releases publicados adulterados.
- **Fontes:** HashiCorp (08/12/2026), The Hacker News (08/12/2026), SecurityWeek (08/12/2026)

---
tecnologia: HashiCorp (Terraform / Vault / Packer)
categoria: Plataformas e Cloud
ultima_atualizacao: 2026-12-12
tags: [plataformas-cloud, supply-chain]
---

# HashiCorp (Terraform / Vault / Packer)

## 2026-12-12 — HashiCorp confirma impacto a clientes na violação do HCP Terraform enquanto serviço segue fora do ar (HCSEC-2026-64)
- **Tipo:** Incidente / Supply Chain e Cloud (HashiCorp)
- **Resumo:** Em atualização ao boletim `HCSEC-2026-64`, a **HashiCorp** confirmou que o acesso não autorizado identificado em 09/12 no ambiente **HCP Terraform** (após o comprometimento de contas bot no GitHub em 05/12) impactou diretamente um subconjunto de clientes, que já estão sendo notificados. Os serviços **HCP Terraform** e **HCP Waypoint** permanecem fora do ar para contenção e endurecimento, enquanto versões auto-hospedadas (Terraform Enterprise, Vault, Packer, Consul, Nomad) e binários oficiais não foram afetados.
- **Afetados / Correção:** Clientes do HCP Terraform devem rotacionar imediatamente credenciais de nuvem (AWS/Azure/GCP), tokens de API/agente e segredos armazenados em *workspaces* e auditar logs de atividade assim que o acesso for restabelecido.
- **Fontes:** The Hacker News (12/12/2026), HashiCorp (`HCSEC-2026-64`)

## 2026-12-08 — HashiCorp restringe releases e pede pausa em upgrades automáticos após ataque à CI (HCSEC-2026-64)
- **Tipo:** Incidente / Supply Chain (HashiCorp)
- **Resumo:** Após detectar o comprometimento de duas contas de bot no GitHub (`hc-github-team-secure-vault-core` e `hashibot-web`) em 05/12, a **HashiCorp** restringiu novos releases e recomendou pausar upgrades automáticos de **Terraform**, **Vault** e **Packer**. Segundo a Aikido Security, os invasores injetaram workflows em 12 repositórios e exfiltraram segredos de ao menos 6 deles, incluindo **chaves de assinatura de software em produção** e tokens do Artifactory.
- **Afetados / Correção:** Pausar atualizações automáticas em pipelines CI/CD, fixar versões no `.terraform.lock.hcl` e auditar logs; até o momento não há evidência de releases publicados adulterados.
- **Fontes:** HashiCorp (08/12/2026), The Hacker News (08/12/2026), SecurityWeek (08/12/2026)

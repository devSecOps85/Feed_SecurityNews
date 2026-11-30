---
tecnologia: Linux KVM
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-11-20
tags: [plataformas-cloud, virtualizacao]
---

# Linux KVM

## 2026-11-20 — Falha no Linux KVM permite que VMs convidadas leiam memória do host em servidores AMD
- **CVE / Severidade:** CVE-2026-99312 (Crítica)
- **Status:** PoC / Demonstração pública / Patch disponível
- **Resumo:** Uma falha no subsistema **KVM** do kernel Linux para x86 em sistemas **AMD com virtualização aninhada (SVM) ativada** deixa de reinicializar o contexto da MMU durante a emulação de reset `INIT` com paginação desabilitada. Pesquisadores demonstraram o problema em um droplet da DigitalOcean, lendo cerca de **127 GB** de memória física do host a partir de uma VM convidada.
- **Afetados / Correção:** Afeta apenas hosts KVM em AMD com virtualização aninhada habilitada (ambientes Intel ou com `nested=0` não são afetados). Atualizar o kernel Linux com a correção ou desabilitar temporariamente a virtualização aninhada (`nested=0` no módulo `kvm_amd`).
- **Fontes:** The Hacker News (20/11/2026), Red Hat

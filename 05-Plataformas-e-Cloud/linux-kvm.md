---
tecnologia: Linux KVM
categoria: Plataformas Corporativas e Cloud
ultima_atualizacao: 2026-12-31
tags: [plataformas-cloud, virtualizacao, rce]
---

# Linux KVM

## 2026-12-29 — Falha de VM escape no QEMU (CVE-2026-137688) exige desligamento completo (power cycle) de VPS em provedores
- **CVE / Severidade:** `CVE-2026-137688` (Alta / CVSS 8.2 — *use-after-free* no `vhost-net` / `virtio-net`)
- **Status:** Patch downstream disponível (`pve-qemu-kvm 11.1.3-7+`, distros Linux) / Exige *cold power-off/on* das VMs
- **Resumo:** Uma vulnerabilidade de *use-after-free* presente desde o QEMU `5.1.0` no backend `vhost-net` (`CVE-2026-137688`) permite a um usuário com privilégios de `root` dentro de uma máquina virtual convidada rearmar uma fila de rede *virtio* cuja memória já foi liberada, corrompendo a heap do kernel/QEMU no host e viabilizando **escape de VM para execução de código no servidor hospedeiro**. A provedora alemã **netcup** alertou clientes de que um *reboot* interno do sistema operacional não basta, exigindo **desligamento completo (*power cycle*) da VPS** para instanciar o binário corrigido no hypervisor.
- **Afetados / Correção:** Aplicar os pacotes `qemu-kvm` / `pve-qemu-kvm` atualizados dos distribuidores (ex.: Proxmox VE 9 **`pve-qemu-kvm 11.1.3-7+`**) e executar parada e reinício completos de todas as VMs em execução. Mitigação temporária para VMs multi-tenant não confiáveis: alternar o backend *virtio-net* de `vhost-net` para userspace QEMU (`<backend type='qemu'/>`).
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/qemu-vm-escape-flaw-forces-vps-power.html) (29/12/2026), Red Hat, Proxmox, netcup

## 2026-11-20 — Falha no Linux KVM permite que VMs convidadas leiam memória do host em servidores AMD
- **CVE / Severidade:** CVE-2026-99312 (Crítica)
- **Status:** PoC / Demonstração pública / Patch disponível
- **Resumo:** Uma falha no subsistema **KVM** do kernel Linux para x86 em sistemas **AMD com virtualização aninhada (SVM) ativada** deixa de reinicializar o contexto da MMU durante a emulação de reset `INIT` com paginação desabilitada. Pesquisadores demonstraram o problema em um droplet da DigitalOcean, lendo cerca de **127 GB** de memória física do host a partir de uma VM convidada.
- **Afetados / Correção:** Afeta apenas hosts KVM em AMD com virtualização aninhada habilitada (ambientes Intel ou com `nested=0` não são afetados). Atualizar o kernel Linux com a correção ou desabilitar temporariamente a virtualização aninhada (`nested=0` no módulo `kvm_amd`).
- **Fontes:** The Hacker News (20/11/2026), Red Hat

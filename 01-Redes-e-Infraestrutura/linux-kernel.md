---
tecnologia: Linux Kernel
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-01
---

# Linux Kernel

## 2026-12-01 — USB2Shell: falha no kernel Linux permite acesso root via dispositivo USB sem login
- **CVE / Severidade:** CVE-2026-98232 (Alta / CVSS 8.4)
- **Status:** PoC pública / Patch disponível
- **Resumo:** Pesquisadores da Drivesec divulgaram a falha **USB2Shell** no subsistema SCSI do kernel Linux (`scsi_cdl_enable()`, introduzido no kernel `6.5`). Ao conectar um dispositivo de armazenamento USB manipulado, o kernel realiza a varredura inicial automática antes de qualquer login ou montagem e sofre estouro de pilha, vazando 64 bytes (burlado KASLR) e permitindo execução arbitrária de comandos como `root` — risco crítico para quiosques, terminais POS, carregadores EV e sistemas ICS.
- **Afetados / Correção:** Atualizar o kernel Linux para versões corrigidas (`6.6.158`, `6.12.112`, `6.18.54`, `7.2.8`, `7.3+`). Mitigação temporária: bloquear os módulos `usb-storage` e `uas` (apenas desabilitar *automount* não protege).
- **Fontes:** The Hacker News (01/12/2026), Drivesec

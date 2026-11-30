---
tecnologia: Hardware e TPM
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-11-18
tags: [redes-infra]
---

# Hardware e TPM

## 2026-11-18 — Ataque físico burla bloqueio do TPM para quebrar PINs do Windows Hello e BitLocker
- **Tipo:** Pesquisa / Vulnerabilidade de Hardware e Firmware
- **Resumo:** Pesquisadores da TU Berlin demonstraram um ataque físico (*evil maid*) contra PCs com **AMD** e alguns sistemas **Intel** (com memória flash Winbond). Como *firmware TPMs* (fTPM) armazenam seu estado — incluindo o contador de tentativas erradas — em um chip SPI flash na placa-mãe, um interpositor (ex.: Raspberry Pi Pico) permite restaurar o estado antigo (*replay attack*) ou usar *voltage glitching* para vazar a chave RPMC e zerar o bloqueio. Um PIN de 4 dígitos do Windows Hello cai em ~40 horas, e um PIN de 6 dígitos do BitLocker em ~20 dias.
- **Afetados / Mitigação:** Requer acesso físico ao equipamento aberto. Recomenda-se evitar PINs curtos de 4 dígitos, adotar PINs mais longos (8+ dígitos no BitLocker) ou senhas alfanuméricas, além de reforçar segurança física e senha de BIOS.
- **Fontes:** The Hacker News (18/11/2026)

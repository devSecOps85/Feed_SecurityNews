---
tecnologia: Hardware e TPM
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-02
tags: [redes-infra, ia, rce]
---

# Hardware e TPM

## 2026-12-02 — IAs do Google e Anthropic descobrem falha de 18 anos no EDK II (UEFI) que burla o Secure Boot
- **CVE / Severidade:** CVE-2026-97631 / "PXECUTE" (Crítica / CVSS 4.0: 9.5)
- **Status:** Patch no código-fonte TianoCore (aguardando distribuição pelos fabricantes)
- **Resumo:** Modelos de IA do Google (Gemini) e da Anthropic (Claude) descobriram de forma independente uma falha de 2008 no driver de boot em rede (PXE) do **TianoCore EDK II**, base da maioria dos firmwares UEFI. Durante o processamento de erros ICMP no pré-boot, um estouro de pilha permite RCE antes da inicialização do SO, burlando o **Secure Boot**.
- **Afetados / Correção:** Aplicar atualizações de firmware dos fabricantes assim que disponíveis; isolar redes de provisionamento e desabilitar PXE boot quando não utilizado.
- **Fontes:** The Hacker News (02/12/2026), Google, Anthropic

## 2026-11-18 — Ataque físico burla bloqueio do TPM para quebrar PINs do Windows Hello e BitLocker
- **Tipo:** Pesquisa / Vulnerabilidade de Hardware e Firmware
- **Resumo:** Pesquisadores da TU Berlin demonstraram um ataque físico (*evil maid*) contra PCs com **AMD** e alguns sistemas **Intel** (com memória flash Winbond). Como *firmware TPMs* (fTPM) armazenam seu estado — incluindo o contador de tentativas erradas — em um chip SPI flash na placa-mãe, um interpositor (ex.: Raspberry Pi Pico) permite restaurar o estado antigo (*replay attack*) ou usar *voltage glitching* para vazar a chave RPMC e zerar o bloqueio. Um PIN de 4 dígitos do Windows Hello cai em ~40 horas, e um PIN de 6 dígitos do BitLocker em ~20 dias.
- **Afetados / Mitigação:** Requer acesso físico ao equipamento aberto. Recomenda-se evitar PINs curtos de 4 dígitos, adotar PINs mais longos (8+ dígitos no BitLocker) ou senhas alfanuméricas, além de reforçar segurança física e senha de BIOS.
- **Fontes:** The Hacker News (18/11/2026)

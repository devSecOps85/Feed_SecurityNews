---
tecnologia: Hardware e TPM
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-12
tags: [redes-infra, ia, rce, virtualizacao]
---

# Hardware e TPM

## 2026-12-12 — Ledger alerta usuários para moverem fundos após falha de assinatura expor chaves privadas em 8 apps cripto
- **Tipo:** Vulnerabilidade / Criptografia e Hardware Wallet
- **Resumo:** A **Ledger** divulgou uma falha crítica na API de aleatoriedade do seu SDK (viés estatístico na geração de *nonces* em assinaturas como Schnorr), que permite reconstruir chaves privadas a partir de dados públicos da blockchain caso o endereço tenha assinado múltiplas transações em versões antigas. Foram afetados 8 aplicativos (Bitcoin Taproot `bc1p` < `2.6.0`, Kaspa, Qtum, Acre, Babylon Vault, Core, Hashi e Solar), com relatos de drenagem de milhões de dólares.
- **Afetados / Correção:** Atualizar firmware e aplicativos via Ledger Wallet (ex.: Bitcoin app `2.6.0+`) e **transferir imediatamente** os fundos de endereços potencialmente expostos para novas contas ou nova frase de recuperação, pois assinaturas históricas on-chain permanecem vulneráveis.
- **Fontes:** The Hacker News (12/12/2026), Ledger

## 2026-12-12 — Ataque "Etherscape" da Intel transforma placas de rede SR-IOV em rota de escape de VM
- **Tipo:** Pesquisa / Virtualização e Hardware (Intel INT31)
- **Resumo:** A equipe ofensiva **INT31** da **Intel** apresentou na Black Hat Europe a técnica **Etherscape**, demonstrando como um inquilino não privilegiado na nuvem pode escapar de uma VM e executar código no kernel do host (Ring 0) explorando o plano de controle de NICs e aceleradores com **SR-IOV**. A pesquisa revelou mais de 25 vulnerabilidades altas e críticas em drivers de aceleradores (como `CVE-2024-23497` no driver Linux da série Intel 800) e liberou *harnesses* de fuzzing baseados em `syzkaller`.
- **Afetados / Correção:** Aplicar as atualizações coordenadas de drivers de NIC e aceleradores nos hosts de virtualização e monitorar o plano de controle SR-IOV.
- **Fontes:** SecurityWeek (12/12/2026), Intel INT31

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

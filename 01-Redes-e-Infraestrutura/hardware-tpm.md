---
tecnologia: Hardware e TPM
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-31
tags: [redes-infra, ia, rce, virtualizacao]
---

# Hardware e TPM

## 2026-12-31 — Estudantes da TU Wien ganham recompensa de US$ 100 mil por cadeia de root em terminal Starlink da SpaceX
- **Tipo:** Pesquisa / Segurança de Hardware e Telecomunicações (SpaceX Starlink / TU Wien)
- **Resumo:** Dois estudantes da universidade austríaca **TU Wien** apresentaram no Chaos Communication Congress (**CCC**) o encadeamento de duas vulnerabilidades que concedia acesso **`root`** a um terminal de internet via satélite **Starlink**, bastando acesso à rede local (sem acesso físico ao equipamento). A **SpaceX** pagou recompensa de **US$ 100 mil** no programa de *bug bounty* e corrigiu as falhas horas após a divulgação coordenada.
- **Fontes:** [SecurityWeek — In Other News](https://www.securityweek.com/in-other-news-anthropic-foils-cyberattacks-100k-starlink-hack-linux-backdoor/) (31/12/2026)

## 2026-12-12 — Ledger alerta usuários para moverem fundos após falha de assinatura expor chaves privadas em 8 apps cripto
- **Tipo:** Vulnerabilidade / Criptografia e Hardware Wallet
- **Resumo:** A **Ledger** divulgou uma falha crítica na função de aleatoriedade `cx_bn_rng()` do Ledger OS/SDK (os 6 bits menos significativos retornavam sempre `000001`), permitindo reconstruir chaves privadas a partir de assinaturas públicas na blockchain após cerca de 52 assinaturas. Em **15/12/2026**, estudo acadêmico (Fraunhofer SIT e Ruhr University Bochum, aceito no NDSS 2027) analisou ~310 milhões de assinaturas Bitcoin **Taproot** (`bc1p`) e recuperou **678 chaves privadas** com viés de 6 bits no *nonce* que detinham **102,83 BTC** (além de >400 mil chaves na Cardano e chaves com reuso de *nonce* na Solana esvaziadas em junho). Foram afetados 8 apps na Ledger (Bitcoin < `2.6.0`, Kaspa, Qtum, Acre, Babylon Vault, Core, Hashi e Solar).
- **Afetados / Correção:** Atualizar firmware e aplicativos via Ledger Wallet (ex.: Bitcoin app `2.6.0+`, corrigido em 12/11/2026) e **transferir imediatamente** os fundos de endereços `bc1p` que assinaram transações antes da atualização para uma nova conta ou nova frase de recuperação, pois assinaturas históricas on-chain permanecem vulneráveis.
- **Fontes:** The Hacker News (12/12/2026 e [15/12/2026](https://thehackernews.com/2026/12/flawed-signatures-let-researchers.html)), Ledger, Fraunhofer SIT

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

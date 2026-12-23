---
tecnologia: Linux Kernel
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-23
---

# Linux Kernel

## 2026-12-23 — Projeto Linux publica 548 CVEs em um dia, incluindo falha de 14 anos no driver TUN que lê memória do kernel
- **CVE / Severidade:** `CVE-2026-146388` (TUN — leitura arbitrária na memória do kernel), `CVE-2026-146391` (TAP), `CVE-2026-157425` (iSCSI target — DoS pré-login) e `CVE-2026-157519` (`perf`)
- **Status:** Patch upstream disponível (Debian 12/13 ainda pendentes para TUN/iSCSI; sem relatos de exploração ativa)
- **Resumo:** Em 22/12, a lista oficial de CVEs do kernel Linux publicou **548 novos identificadores em um único dia** (+71% sobre as duas semanas anteriores). Entre os destaques está a `CVE-2026-146388`, bug de 14 anos (desde o kernel `3.6`) no driver **TUN** onde fechar o dispositivo mantém um ponteiro para memória liberada, permitindo a usuário local não privilegiado (onde namespaces de usuário/rede forem permitidos) ler 8 bytes arbitrários de memória do kernel (variante semelhante no **TAP**, `CVE-2026-146391`, existe desde o kernel `2.6.34`). Já a falha `CVE-2026-157425` no **iSCSI target** (desde o kernel `4.12`) permite a qualquer cliente de rede derrubar o servidor de storage com *kernel oops* antes mesmo do login, e a `CVE-2026-157519` expõe memória via contagens do `perf`.
- **Afetados / Correção:** Correções iniciais presentes nas séries upstream `7.4`, `7.3.10`, `6.18.69`, `6.12.123`, `6.6.166` e `6.1.196` (linhas `6.1`/`6.6` ainda sem patch listado para `perf`, ramos `5.15`/`5.10` em EOL dependem de distribuidores, e kernels de segurança do Debian 12/13 seguem pendentes para TUN/iSCSI; patch complementar de lock foi enfileirado para `< 7.1`). Restringir acesso de rede a portais iSCSI até atualizar.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/548-linux-kernel-cves-land-in-one-day.html) (23/12/2026), Kernel.org, Debian Security Tracker

## 2026-12-19 — Project Zero demonstra que falha crítica no TCP do kernel Linux (CVE-2026-98432) dispensa Multipath TCP
- **CVE / Severidade:** CVE-2026-98432 (Crítica / CVSS 9.8)
- **Status:** Teste de laboratório / Patch disponível (outubro/2026)
- **Resumo:** O pesquisador Jann Horn (**Google Project Zero**) demonstrou em laboratório que a condição de corrida (*use-after-free* no tratamento de opções IPv4 em novas conexões TCP, presente desde o kernel `4.4`) pode ser disparada por uma **única conexão TCP comum** usando pacotes IP fragmentados que distribuem o tráfego entre dois núcleos via RSS — comprovando que **desabilitar o Multipath TCP (MPTCP) não protege** servidores não atualizados (ao contrário do que se supunha após o exploit por IA da Anthropic em outubro). Embora o teste tenha usado atraso artificial de 200 ms, reforça-se que todo sistema que aceita conexões TCP IPv4 precisa do patch.
- **Afetados / Correção:** Corrigida desde outubro nas versões estáveis **`5.10.272`**, **`5.15.223`**, **`6.1.190`**, **`6.6.159`**, **`6.12.113`**, **`6.18.56`**, **`7.2.10`** e `7.3+` (Ubuntu `5.15.0-203.213` / `6.8.0-149.149` / `7.0.0-43.43`; Debian `6.1.190-1` / `6.12.113-1`; exige reinicialização). Mitigação parcial via `nftables` descartando pacotes TCP IPv4 com opções IP.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/google-finds-new-way-to-trigger.html) (19/12/2026), Google Project Zero, Red Hat

## 2026-12-16 — Exploit público 'Dirty Wrap' (CVE-2026-145930) no kTLS dá root local e escape de Docker
- **CVE / Severidade:** CVE-2026-145930 (Alta — CVSS 7.8 Red Hat)
- **Status:** PoC pública / Patch disponível (sem exploração ativa relatada)
- **Resumo:** Divulgada pelo pesquisador Juan Agustin Niccolini (descoberta com apoio de LLM; decorrente de correção incompleta da `CVE-2024-0646` em código de 2018), a falha **Dirty Wrap** no subsistema **kTLS** permite que um usuário local sem privilégios sobrescreva em memória o *page cache* de arquivos somente leitura (como `/bin/su`), escalando para **`root`** em seis grandes famílias de distribuições Linux (Ubuntu, Debian, RHEL, Fedora) e escapando de contêineres **Docker** padrão quando o módulo `kTLS` está carregado no host. Como a alteração ocorre apenas na RAM, verificações de integridade em disco não a detectam.
- **Afetados / Correção:** Afeta kernels `4.20` até as versões corrigidas em 14/12/2026: **`6.1.195`**, **`6.6.165`**, **`6.12.122`**, **`6.18.68`**, **`7.3.9`** e **`7.4-rc6+`**. Atualizar o kernel do distribuidor; como mitigação temporária (se kTLS não for necessário), impedir o carregamento com `echo "install tls /bin/false" | sudo tee /etc/modprobe.d/dirtywrap.conf` e `sudo modprobe -r bonding tls`.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html) (16/12/2026), oss-sec

## 2026-12-10 — Falha no kernel Linux (CVE-2026-52910) explorada em ataques assistidos por LLMs entra no CISA KEV
- **CVE / Severidade:** CVE-2026-52910 (Alta / Escalonamento local para root)
- **Status:** Exploração ativa / CISA KEV (BOD 26-04) / Patch disponível
- **Resumo:** A CISA incluiu no catálogo **KEV** (em 09/12/2026) uma condição de corrida (*use-after-free*) na implementação `BPF reuseport` do kernel Linux ao desanexar programas cBPF com leitores ativos, permitindo escalonamento local de privilégios para `root`. A falha tem sido visada em intrusões com agentes guiados por **LLMs** para automatizar a exploração.
- **Afetados / Correção:** Aplicar imediatamente as atualizações do kernel Linux distribuídas pelos respectivos fornecedores conforme diretriz CISA BOD 26-04.
- **Fontes:** CISA KEV (09/12/2026), SecurityWeek (10/12/2026), The Hacker News

## 2026-12-10 — Falha de 26 anos na glibc (CVE-2026-136270) permite escalonamento local de privilégios no Ubuntu e Debian
- **CVE / Severidade:** CVE-2026-136270 (Alta / CVSS 7.8)
- **Status:** Patch disponível
- **Resumo:** Mantenedores da **GNU C Library (glibc)** divulgaram uma falha introduzida em novembro de 2000 (versões `2.2` a `2.44`) na sanitização da variável de ambiente `OUTPUT_CHARSET` em modo `AT_SECURE` (binários `setuid`), permitindo que atacantes locais escalem privilégios em distribuições como Ubuntu e Debian (sistemas baseados em `musl`, como Alpine, não são afetados).
- **Afetados / Correção:** Executar `apt update && apt upgrade` para atualizar o pacote `libc6` / `glibc` nas versões corrigidas do Ubuntu (`22.04` a `26.10`) e Debian (`12` e `13`).
- **Fontes:** The Hacker News (10/12/2026)

## 2026-12-08 — Kernel Linux emite 2.300+ CVEs em 2 semanas e corrige falha de 9 anos de sequestro de porta TCP (CVE-2026-143532)
- **CVE / Severidade:** CVE-2026-143532 (Alta / CVSS 7.8)
- **Status:** Patch disponível
- **Resumo:** Em meio a uma onda de mais de 2.300 avisos de CVE publicados em duas semanas, foi corrigida uma falha de 9 anos (introduzida no kernel `4.11`) no cache de *port-binding* TCP. Um usuário local sem privilégios ou processo em sandbox pode sequestrar uma porta TCP já em uso por outro serviço (ex.: escutando em `0.0.0.0` sem IPv6), desviando novas conexões para o atacante.
- **Afetados / Correção:** Afeta kernels `4.11` até `7.4-rc3`; atualizar para versões estáveis corrigidas (`6.1.194`, `6.6.164`, `6.12.121`, `6.18.67`, `7.3.8` ou `7.4-rc4+`).
- **Fontes:** The Hacker News (08/12/2026), Openwall

## 2026-12-04 — Falha de 21 anos no Netfilter do kernel Linux permite burlar firewalls com pacotes IPv6
- **CVE / Severidade:** CVE-2026-139281 (Crítica / CVSS 9.1)
- **Status:** Patch disponível
- **Resumo:** Uma falha introduzida em 2006 (kernel `2.6.15`) na função `find_prev_fhdr()` do subsistema `nf_conntrack` (Netfilter) trunca um ponteiro `int` em um inteiro de 8 bits (`u8`) ao processar cadeias longas de cabeçalhos de extensão IPv6 fragmentados. Atacantes remotos sem autenticação podem enviar fragmentos IPv6 manipulados para burlar regras de firewalls *stateful* e alcançar serviços internos bloqueados.
- **Afetados / Correção:** Atualizar o kernel Linux nos ramos estáveis corrigidos (`5.10, 5.15, 6.1, 6.6, 6.12, 6.18+`). Mitigação temporária: desabilitar IPv6 onde não for necessário.
- **Fontes:** The Hacker News (04/12/2026), Red Hat

## 2026-12-01 — USB2Shell: falha no kernel Linux permite acesso root via dispositivo USB sem login
- **CVE / Severidade:** CVE-2026-98232 (Alta / CVSS 8.4)
- **Status:** PoC pública / Patch disponível
- **Resumo:** Pesquisadores da Drivesec divulgaram a falha **USB2Shell** no subsistema SCSI do kernel Linux (`scsi_cdl_enable()`, introduzido no kernel `6.5`). Ao conectar um dispositivo de armazenamento USB manipulado, o kernel realiza a varredura inicial automática antes de qualquer login ou montagem e sofre estouro de pilha, vazando 64 bytes (burlado KASLR) e permitindo execução arbitrária de comandos como `root` — risco crítico para quiosques, terminais POS, carregadores EV e sistemas ICS.
- **Afetados / Correção:** Atualizar o kernel Linux para versões corrigidas (`6.6.158`, `6.12.112`, `6.18.54`, `7.2.8`, `7.3+`). Mitigação temporária: bloquear os módulos `usb-storage` e `uas` (apenas desabilitar *automount* não protege).
- **Fontes:** The Hacker News (01/12/2026), Drivesec

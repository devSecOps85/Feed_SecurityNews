---
tecnologia: OpenSSH
categoria: Redes e Infraestrutura
ultima_atualizacao: 2027-01-01
tags: [redes-infra, ia]
---

# OpenSSH

## 2027-01-01 — OpenSSH 10.7 lança onda recorde de correções impulsionada por relatórios de IA (ANT-2026)
- **CVE / Severidade:** Identificadores internos `ANT-2026-*` (sem CVEs formais atribuídas nesta leva)
- **Status:** Patch disponível (`OpenSSH 10.7 / 10.7p1`, liberado em 28/12/2026)
- **Resumo:** O projeto **OpenSSH** lançou a versão **`10.7 / 10.7p1`** reunindo um volume recorde de correções de segurança e endurecimento (~2,5 meses com mais commits do que todo o ano de 2025), impulsionado em grande parte pela triagem de relatórios gerados por ferramentas de IA — como o OSS Scanner da Anthropic (`ANT-2026-*`) — e redescobertas independentes por pesquisadores humanos. Entre as falhas sanadas destacam-se colisões em multiplexação `ControlPath` (`ANT-2026-WLVAFTWQ`, `ANT-2026-S9DT2E2E`), sobrescrita de chaves com restrições em `AddKeysToAgent` (`ANT-2026-VS3UR46N`), *fail-open* por ausência de timeout no `xauth` (`ANT-2026-GJIF7KJI`), bypass de negação em CNAME/DNS por *case-sensitivity* (`ANT-2026-7MOIJVM6`), múltiplos escapes contra injeção de CRLF/caracteres de controle e bidirecionalidade UTF-8 em logs, `ssh-keygen` e `ssh-keyscan` (`ANT-2026-VF0B0B4V`, `ANT-2026-XB66N9HE`, `ANT-2026-SI5SILGH`), além de restrições e correções de estouro de buffer em autocompletar no `scp`/`sftp` (`ANT-2026-JD513QS2`, `ANT-2026-Y17T51VH`).
- **Afetados / Correção:** Atualizar clientes e servidores para **`OpenSSH 10.7 / 10.7p1`** conforme disponibilização pelas distribuições. Diante da aceleração de descobertas automatizadas por IA, a equipe do OpenSSH anunciou transição para **ciclos de lançamento mais frequentes** em vez de acumular correções.
- **Fontes:** [The Hacker News — ThreatsDay](https://thehackernews.com/2027/01/threatsday-fbi-data-breach-record.html) (31/12/2026), OpenSSH (`openssh.com` / notas da versão 10.7)

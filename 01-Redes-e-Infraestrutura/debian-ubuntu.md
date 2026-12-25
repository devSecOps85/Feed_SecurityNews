---
tecnologia: Debian / Ubuntu (Pacotes Linux)
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-25
tags: [redes-infra, supply-chain, backdoor]
---

# Debian / Ubuntu (Pacotes Linux)

## 2026-12-25 — Google descobre backdoor oculto no pacote anacron embarcado no Debian e Ubuntu (CVE-2026-159651)
- **CVE / Severidade:** `CVE-2026-159651` (Backdoor / Execução como `root`)
- **Status:** Divulgada publicamente (`oss-security`) / Patch disponível (`2.3-53.1` em 24/12/2026; sem evidência de exploração em massa conhecida)
- **Resumo:** O pesquisador de segurança do Google **Charlie Schaezlein** revelou na lista `oss-security` um backdoor furtivo inserido ainda em dezembro de 2025 no pacote **`anacron`** (versões **`2.3-46` a `2.3-53`**) sob o disfarce de melhoria para verificação de hashes em `readtab.c`. O código oculto verifica a existência de um arquivo temporário (`/tmp/anacron-XXXXXXX`) com exatamente **4 KB** cujo hash SHA-256 coincida com um valor decodificado em Base64 dentro de uma string de mensagem de erro (`env_hash_line`), executando esse payload com **privilégios de `root`**. O payload original não foi identificado nas análises iniciais.
- **Afetados / Correção:** Afeta pacotes derivados em **Debian (`unstable` / `testing`)**, **Kali Linux** e **Ubuntu** (como `2.3-50ubuntu1` no Ubuntu `26.10`); instalações estáveis padrão do **Debian 13** estavam fora do intervalo vulnerável. Os mantenedores do Debian reverteram o commit malicioso e publicaram a versão corrigida **`2.3-53.1`** em 24/12/2026 — atualizar o pacote `anacron` imediatamente em sistemas e imagens derivadas afetadas e auditar presença anômala de arquivos `/tmp/anacron-*`.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/google-uncovers-linux-backdoor-hidden.html) (25/12/2026), oss-security / Openwall, Debian

---
tecnologia: GnuPG / GPGME
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-21
tags: [linguagens-runtimes, rce, vazamento]
---

# GnuPG / GPGME

## 2026-11-21 — Falha crítica de memória no GPGME expõe dados de aplicações via chaves OpenPGP maliciosas
- **CVE / Severidade:** CVE-2026-129975 (Crítica)
- **Status:** Patch disponível (sem indícios de exploração ativa)
- **Resumo:** O projeto GnuPG alertou para uma falha crítica de *double-free* nas rotinas `read_status()` e `read_colon_line()` do **GPGME** (GnuPG Made Easy), biblioteca padrão usada por clientes de e-mail, XMPP, Flatpak, Samba e suítes como Gpg4win. Uma chave OpenPGP maliciosa com *user ID* excessivamente longo provoca erro na realocação de buffer e ponteiro pendente, permitindo vazamento de dados da aplicação ou potencial RCE.
- **Afetados / Correção:** Atualizar para **GPGME 2.3.1** (e pacotes derivados, como **Gpg4win 5.1.2**) e recompilar/atualizar softwares dependentes.
- **Fontes:** The Hacker News (21/11/2026), GnuPG, Phoronix

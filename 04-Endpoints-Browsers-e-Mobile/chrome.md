---
tecnologia: Google Chrome
categoria: Endpoints, Browsers e Mobile
ultima_atualizacao: 2026-12-04
tags: [endpoints-mobile]
---

# Google Chrome

## 2026-12-04 — Google Chrome deixará de confiar em chaves de AC ECDSA P-256 em março de 2027
- **Tipo:** Política de Segurança / Criptografia (Chrome 164+)
- **Resumo:** O Google anunciou que, a partir de **15 de março de 2027** (Chrome 164+), bloqueará certificados TLS cuja cadeia utilize alguma Autoridade Certificadora (AC) com chave **ECDSA P-256 (`secp256r1`)**, exibindo aviso de erro em tela cheia. A medida integra a aceleração do roadmap pós-quântico, recomendando migração para cadeias compatíveis com CNSA 1.0 (ex.: P-384 ou RSA >= 3072 bits).
- **Fontes:** The Hacker News (04/12/2026), Google

## 2026-12-03 — Chrome 158 (dezembro/2026) corrige 229 vulnerabilidades
- **CVE / Severidade:** 21 Críticas, 182 Altas, 21 Médias e 5 Baixas (ex.: `CVE-2026-141751`, `CVE-2026-141729`, `CVE-2026-141857`)
- **Status:** Patch disponível (sem indícios de exploração ativa)
- **Resumo:** O Google lançou atualização do **Chrome 158** corrigindo 229 falhas (101 *use-after-free*, 30 leituras/escritas fora dos limites e 20 *type confusion*) em V8, ANGLE, Skia, Blink e WebAuthn. Cerca de 80 falhas foram reportadas por pesquisadores de IA da Anthropic e OpenAI.
- **Afetados / Correção:** Atualizar para **158.0.8127.107 / .108** (Windows/macOS) e **158.0.8127.107** (Linux/Android).
- **Fontes:** SecurityWeek (03/12/2026), Google

## 2026-11-19 — Chrome 158 corrige 204 vulnerabilidades
- **CVE / Severidade:** 6 Críticas, 62 Altas, 82 Médias e 54 Baixas
- **Status:** Patch disponível / Sem registro de exploração ativa
- **Resumo:** O Google lançou o **Chrome 158** no canal estável corrigindo 204 falhas de segurança. As 6 vulnerabilidades críticas envolvem três bugs *use-after-free* (WebView, GarbageCollection e WebAudio), duas falhas *out-of-bounds write* (GPU e ANGLE) e um *buffer overflow* em Media.
- **Afetados / Correção:** Atualizar para as versões `158.0.8127.36`/`37` (Windows e macOS) e `158.0.8127.36` (Linux).
- **Fontes:** SecurityWeek (19/11/2026)

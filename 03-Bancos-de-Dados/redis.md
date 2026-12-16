---
tecnologia: Redis
categoria: Bancos de Dados
ultima_atualizacao: 2026-12-16
tags: [bancos-de-dados, supply-chain]
---

# Redis

## 2026-12-16 — Contas de dois engenheiros da Redis no GitHub são invadidas visando chave de assinatura de pacotes Linux
- **Tipo:** Incidente / Cadeia de Suprimentos (*Supply Chain* / GitHub Actions)
- **Resumo:** Em 14/12/2026, atacantes comprometeram contas no GitHub de dois engenheiros da **Redis** e enviaram 27 commits (incluindo 26 workflows maliciosos) a nove repositórios em cerca de 15 minutos, buscando exfiltrar segredos via logs de build codificados em hexadecimal ou gravados nos próprios repositórios. Segundo a **StepSecurity** e a **Aikido Security**, dois workflows no repositório `memtier_benchmark` acessaram o ambiente `Build` (sem restrição de *branch* ou aprovação), que armazenava a chave privada usada para assinar o índice APT de pacotes Linux (`packages.redis.io`), além de chaves da AWS, duas chaves privadas de GitHub App, token de publicação da crate `jsonpath_rs` e chaves da OpenAI/Claude Code. Até o momento não há evidência de releases ou imagens adulteradas, embora logs de quatro execuções tenham sido apagados.
- **Afetados / Correção:** Pausar atualizações automáticas de pacotes Redis, imagens de contêiner e do provedor Terraform, fixando versões/checksums e digests anteriores a **14/12/2026** (nota: imagens `redis:8.2`, `8.4`, `8.6` e `8.8` compilam módulos via tags não protegidas do GitHub; preferir `redis:8` / `8.10` por checksum). Monitorar a impressão digital da chave de assinatura APT e tratar segredos expostos como comprometidos até pronunciamento oficial da Redis.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/two-redis-engineers-github-accounts.html) (16/12/2026), Aikido Security, StepSecurity

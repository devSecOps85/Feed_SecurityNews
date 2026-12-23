---
tecnologia: Redis
categoria: Bancos de Dados
ultima_atualizacao: 2026-12-23
tags: [bancos-de-dados, supply-chain, vazamento]
---

# Redis

## 2026-12-16 — Redis confirma invasão em sistemas de desenvolvimento, exposição de dados do Redis Cloud e troca chaves de assinatura
- **Tipo:** Incidente / Cadeia de Suprimentos (*Supply Chain* / GitHub Actions)
- **Resumo:** Em 14/12/2026, atacantes comprometeram contas no GitHub de dois engenheiros da **Redis** (após invadir em 13/12 um serviço interno de gestão de resultados de testes) e enviaram 27 commits (26 workflows maliciosos) a nove repositórios públicos (incluindo `memtier_benchmark`, `Redis Search`, `RedisJSON` e `Redis Time Series`) e repositórios internos. Em **16–17/12**, a **Redis** confirmou oficialmente o incidente: o GitHub Actions foi desativado em **208 repositórios**, houve leitura (sem alteração) no armazenamento do Redis Software, e o invasor **exfiltrou 8,4 MB** referentes a backups de **26 bancos de dados de clientes** no *tier* inicial do **Redis Cloud** para serviços terceirizados. Em **22–23/12**, a empresa confirmou que **credenciais expostas no ataque foram efetivamente usadas para obter acesso não autorizado** (já restringido enquanto tentativas seguem bloqueadas) e também conteve tentativas automatizadas de *password-guessing* no login do Redis Cloud (sem evidência de acesso a contas de clientes nem alteração de software publicado).
- **Afetados / Correção:** A Redis substituiu a antiga chave de assinatura *open-source* por chaves separadas para APT e RPM geradas no **AWS KMS** (mantendo chaves privadas fora do GitHub Actions); **usuários devem remover a chave de assinatura antiga e configurar a nova** antes de futuras instalações ou atualizações (a orientação anterior de fixar versões pré-14/12 não se aplica mais) e habilitar MFA/SSO no Redis Cloud.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/two-redis-engineers-github-accounts.html) (16/12/2026 e [23/12/2026](https://thehackernews.com/2026/12/redis-confirms-stolen-credentials-were.html)), [SecurityWeek](https://www.securityweek.com/redis-development-systems-hacked-customer-data-exposed/) (17/12/2026), Redis, Aikido Security, StepSecurity

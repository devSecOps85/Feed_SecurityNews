---
tecnologia: Barracuda Email Security Gateway
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-12-17
tags: [redes-infra, exploracao-ativa, rce]
---

# Barracuda Email Security Gateway

## 2026-12-17 — Atacantes exploram falha crítica no Barracuda ESG (CVE-2026-151754) para obter root e apagar logs
- **CVE / Severidade:** CVE-2026-151754 (Crítica / CVSS 4.0: 9.2)
- **Status:** Exploração ativa / Patch disponível
- **Resumo:** A **Barracuda** alertou para exploração ativa (afetando um número limitado de appliances) de uma falha de injeção de comandos sem autenticação (`CVE-2026-151754`, descoberta pela **Mandiant**) no **Barracuda Email Security Gateway (ESG)**. Um invasor com acesso à interface web do gateway insere texto manipulado nos logs de e-mail, fazendo o componente de leitura de logs executar comandos do sistema operacional — com escalação possível para **`root`**, implantação de arquivos maliciosos persistentes e remoção de registros de log. Esta falha é distinta das divulgadas em 02/11/2026.
- **Afetados / Correção:** Afeta todos os firmwares ESG anteriores a `9.4.0.033`. Aplicar o patch **`BNSF-40690`** nos ramos `9.2.x`, `9.3.x` e `9.4.x` (appliances com patch automático já estão recebendo) e atualizar instalações `9.1.x` ou anteriores diretamente para **`9.4.0.033+`** (sem patch dedicado). Como o patch não remove artefatos já implantados, auditar arquivos inesperados, tarefas agendadas e lacunas nos logs, além de restringir a interface web a redes confiáveis.
- **Fontes:** [The Hacker News](https://thehackernews.com/2026/12/hackers-exploit-critical-barracuda-flaw.html) (17/12/2026), Barracuda, Mandiant

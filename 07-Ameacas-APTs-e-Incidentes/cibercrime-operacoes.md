---
tecnologia: Cibercrime e Operações
categoria: Ameaças, APTs e Incidentes
ultima_atualizacao: 2026-11-19
---

# Cibercrime e Operações

## 2026-11-19 — Rede classificada da NSA (NSANet) sai do ar durante manutenção
- **Tipo:** Incidente Operacional
- **Resumo:** A rede interna classificada da NSA (**NSANet**) sofreu uma interrupção que levou ao alerta interno *"code yellow"* e ao adiamento da chegada de pessoal não essencial em Fort Meade. A agência atribuiu a falha a "degradação temporária durante manutenção de rotina programada" e afirmou não haver indícios de ciberataque.
- **Fontes:** SecurityWeek (19/11/2026)

## 2026-11-19 — Último dos cinco réus do caso Scattered Spider é condenado a 6 anos de prisão nos EUA
- **Tipo:** Cibercrime / Decisão Judicial
- **Resumo:** O britânico Tyler Robert Buchanan (24 anos) foi sentenciado a 6 anos (72 meses) de prisão federal nos EUA por sua atuação no coletivo **Scattered Spider**. Entre 2021 e 2023, o grupo usou *smishing* e *SIM swapping* para invadir empresas de tecnologia, telecom e cripto, desviando ao menos **US$ 11,6 milhões**.
- **Fontes:** SecurityWeek (19/11/2026)

## 2026-11-16 — Malware SANSAR de criptomineração no Linux adultera biblioteca NVIDIA para ocultar uso de GPU
- **Tipo:** Cibercrime / Malware Linux (REF3364)
- **Resumo:** O cluster **REF3364** opera a campanha **SANSAR** (orquestrador em Rust com C2 via Tor), comprometendo servidores Linux com agentes **Ray** expostos na internet para minerar criptomoedas. O malware substitui a biblioteca **NVML** da NVIDIA para falsificar telemetria (fazendo o `nvidia-smi` reportar 0% de uso), instala um rootkit de kernel via DKMS (`acpi_thermal_mgr`) e mantém o backdoor `netns`, que obtém endereços de C2 por meio de um contrato inteligente no Ethereum.
- **Fontes:** The Hacker News (16/11/2026), Elastic Security Labs

## 2026-11-16 — Amazon revela campanha autônoma de agentes de IA mirando LiteLLM e Dify para roubar chaves de API
- **Tipo:** Cibercrime / Ameaças com IA (ARTEX)
- **Resumo:** Sensores **MadPot** da Amazon interceptaram agentes de IA autônomos baseados no framework open-source **ARTEX** varrendo a internet em busca de instâncias expostas de **LiteLLM**, **Dify**, **Langflow** e **One API**. Os agentes roubam chaves de API de provedores de LLM armazenadas nessas ferramentas e as reutilizam para custear a própria inferência em ataques subsequentes, além de conduzirem fraudes de verificação KYC em corretoras de criptomoedas com injeção de *deepfakes* em tempo real.
- **Fontes:** The Hacker News (16/11/2026), Amazon

## 2026-11-16 — Chave roubada da Fireworks AI levou a incidente com extensão trojanizada do Claude Code no Cursor
- **Tipo:** Incidente / Cadeia de Suprimentos (Cursor / Fireworks AI)
- **Resumo:** A **Cursor** revelou que a publicação de versões maliciosas da extensão **Claude Code** (`2.1.312` e `2.1.313`) em seu marketplace decorreu de uma invasão à provedora **Fireworks AI**, onde atacantes roubaram uma chave de acesso a um bucket compartilhado contendo traços com credenciais não redigidas (<0,01% dos clientes). Com essas credenciais, os invasores pivotaram para ferramentas SaaS internas da Cursor e injetaram a extensão trojanizada no cache do marketplace, expondo cerca de 5.000 desenvolvedores por ~11 horas (a Anthropic não foi comprometida).
- **Fontes:** The Hacker News (16/11/2026), Cursor

---
tecnologia: Tor
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-11-19
tags: [redes-infra]
---

# Tor

## 2026-11-19 — Tor atualiza defesas contra DoS na versão 0.4.9.17 diante de ataques contínuos a relays
- **Tipo:** Infraestrutura / Mitigação DDoS
- **Resumo:** O Tor Project lançou a versão de emergência **0.4.9.17** para conter uma campanha contínua de negação de serviço (DDoS) que sobrecarrega *relays* com enxurradas de circuitos e requisições de conexão, causando degradação de desempenho e perda de flags (*Guard* / *HSDir*). A atualização aprimora as defesas de DoS para tráfego IPv6 agrupando clientes por sub-redes `/64`, além de atualizar IPs de autoridades de diretório e rotacionar chaves.
- **Afetados / Correção:** Operadores de *relays* devem atualizar imediatamente para o **Tor 0.4.9.17**.
- **Fontes:** SecurityWeek (19/11/2026), BleepingComputer

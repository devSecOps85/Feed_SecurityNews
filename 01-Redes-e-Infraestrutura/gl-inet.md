---
tecnologia: GL.iNet
categoria: Redes e Infraestrutura
ultima_atualizacao: 2026-11-23
tags: [redes-infra, exploracao-ativa]
---

# GL.iNet

## 2026-11-23 — Atacantes exploram falha na nuvem GoodCloud da GL.iNet para instalar malware em roteadores e KVMs
- **Status:** Exploração ativa / Patch na nuvem e firmware disponíveis
- **Resumo:** A **GL.iNet** confirmou que invasores exploraram uma vulnerabilidade no serviço de gerenciamento remoto **GoodCloud** para executar comandos como `root` e instalar malware, backdoors e chaves SSH em roteadores de viagem e dispositivos **KVM** (como a linha Comet) com firmware `4.7.0+` e GoodCloud habilitado. O malware altera utilitários como `netstat` para ocultar conexões e cria persistência (IoC inicial: `crond -i /tmp/.log`).
- **Afetados / Correção:** A GL.iNet corrigiu o servidor na nuvem em 20/11/2026, mas **a correção não remove malware de dispositivos já infectados**. Atualizar imediatamente o firmware dos roteadores/KVMs e auditar máquinas conectadas aos KVMs.
- **Fontes:** The Hacker News (23/11/2026), SecurityWeek (23/11/2026)

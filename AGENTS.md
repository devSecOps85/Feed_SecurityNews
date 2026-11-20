# Instruções do Agente — Curadoria de Notícias de Cibersegurança

Este documento define as regras para processar links, e-mails e newsletters de cibersegurança e organizá-los na base de conhecimento em `/home/wellington/#DriveTCU/SEG/News`.

---

## 1. Princípios de Organização

- **Organização por tema/tecnologia:** As notícias devem ser armazenadas em arquivos Markdown (`.md`) agrupados por tecnologia ou tema dentro das pastas de categoria. **Não** criar arquivos diários separados (`YYYY-MM-DD.md`).
- **Ordem cronológica inversa dentro de cada `.md`:** As notícias mais recentes devem ficar sempre **no topo** do arquivo (logo abaixo do título `# ...`), empurrando as mais antigas para baixo.
- **Deduplicação obrigatória:** Nunca registrar a mesma notícia, CVE ou incidente duas vezes. Se uma nova fonte trouxer detalhes adicionais sobre um item já registrado, **atualizar a entrada existente** e acrescentar a nova fonte.
- **Idioma:** Todo o conteúdo resumido deve ser escrito em **Português (PT-BR)**, mantendo termos técnicos, nomes de CVEs, flags e versões originais.
- **Compatibilidade com Obsidian (Vault):** Este repositório é utilizado como um *Vault* do Obsidian. Use sempre links relativos padrão (`[texto](./pasta/arquivo.md)`) entre notas e evite âncoras no estilo slug do GitHub (`#titulo-com-hifens`), pois não resolvem no Obsidian (se precisar referenciar uma seção interna, use `[[#Nome Exato da Seção]]`).

---

## 2. Estrutura de Pastas e Arquivos

```text
/home/wellington/#DriveTCU/SEG/News/
├── AGENTS.md                             # Este arquivo de instruções
├── README.md                             # Índice geral + alertas críticos ativos
├── 01-Redes-e-Infraestrutura/            # cisco.md, nginx-f5.md, firewalls.md, puppet.md, hardware-tpm.md...
├── 02-Linguagens-e-Runtimes/             # java-openjdk.md, php.md, ruby.md, python-supply-chain.md...
├── 03-Bancos-de-Dados/                   # oracle.md, postgresql.md, mysql.md...
├── 04-Endpoints-Browsers-e-Mobile/       # chrome.md, windows-bitlocker.md, android-apps.md...
├── 05-Plataformas-e-Cloud/               # splunk.md, apache-atlassian.md, microsoft-cloud.md, n-able.md...
├── 06-IA-e-Seguranca/                    # governanca-e-riscos-ia.md, mercado-e-ferramentas.md...
├── 07-Ameacas-APTs-e-Incidentes/         # ransomware.md, apts-espionagem.md, cibercrime-operacoes.md...
└── 08-Gestao-e-Governanca/               # ciso-estrategia.md...
```

> **Criação de novos arquivos:** Caso uma notícia trate de uma tecnologia ou assunto que ainda não possui arquivo `.md`, crie-o na pasta temática mais adequada usando nomes curtos em minúsculas separados por hífen (ex.: `kubernetes.md`, `fortinet.md`) e adicione-o ao `README.md`.

---

## 3. Fluxo de Execução (a partir dos links fornecidos)

Ao receber uma lista de links ou conteúdo de newsletter do usuário, execute os seguintes passos:

1. **Coleta e Leitura:**
   - Busque/leia o conteúdo de cada link fornecido (ou pesquise pela manchete/URL caso o link seja um redirecionamento de newsletter).
   - **Descarte** anúncios, conteúdos patrocinados, convites para webinars/eventos e guias comerciais sem relevância técnica.

2. **Deduplicação:**
   - Compare os itens entre si (caso haja múltiplas fontes na mesma leva) e com o conteúdo já existente nos arquivos `.md` de destino.
   - Se a CVE ou o incidente já estiver registrado, apenas complemente a entrada existente com informações novas e adicione a nova fonte/data.

3. **Classificação e Atualização:**
   - Identifique o arquivo `.md` correspondente à tecnologia ou tema principal.
   - Se a notícia envolver mais de uma tecnologia relevante (ex.: falha no PHP explorada em Firewalls), registre no arquivo principal da tecnologia afetada (ou em ambos de forma cruzada com link relativo, se fizer sentido operacional).
   - Insira a nova entrada **no topo** da lista de notícias do arquivo (imediatamente abaixo do título `# Nome da Tecnologia`), mantendo o histórico anterior intacto.
   - Atualize o campo `ultima_atualizacao` no frontmatter YAML do arquivo.

4. **Atualização do `README.md`:**
   - Se algum novo arquivo `.md` foi criado, inclua-o no índice do `README.md`.
   - Se alguma notícia envolver **vulnerabilidade crítica com exploração ativa**, **PoC pública de alto impacto** ou **alerta CISA KEV**, destaque-a na seção de **Atenção Imediata** no topo do `README.md` com link para o arquivo correspondente.

5. **Commit no Git:**
   - Ao concluir qualquer atualização na base de conhecimento, execute `git add` nos arquivos criados/modificados e realize um `git commit` com mensagem descritiva em português resumindo as notícias ou alterações adicionadas.

---

## 4. Padrão de Formatação dos Arquivos

### Frontmatter e Cabeçalho

```markdown
---
tecnologia: Nome da Tecnologia ou Tema
categoria: Nome da Pasta Temática
ultima_atualizacao: YYYY-MM-DD
---

# Nome da Tecnologia ou Tema
```

### Modelo de Entrada de Notícia

Para **vulnerabilidades / patches**:

```markdown
## YYYY-MM-DD — Título curto e objetivo
- **CVE / Severidade:** CVE-XXXX-XXXXX (Crítica / CVSS X.X) *(omitir se não houver CVE)*
- **Status:** Exploração ativa / PoC pública / Patch disponível
- **Resumo:** Explicação objetiva em 2 a 4 linhas sobre a falha, vetor de ataque e impacto.
- **Afetados / Correção:** Versões afetadas, versões corrigidas e mitigações/workarounds temporários.
- **Fontes:** [Nome do Veículo](URL) *(ou nome e data da newsletter)*
```

Para **incidentes, ameaças, mercado ou artigos de análise**:

```markdown
## YYYY-MM-DD — Título curto e objetivo
- **Tipo:** Incidente / APT / Ransomware / Mercado / Análise
- **Resumo:** Principais fatos, atores envolvidos, impacto e conclusões relevantes (2 a 4 linhas).
- **Fontes:** [Nome do Veículo](URL)
```

---

## 5. Regras de Integridade

- Nunca invente números de CVE, versões ou detalhes técnicos não observados nas fontes consultadas.
- Nunca apague ou sobrescreva entradas de datas anteriores ao atualizar um arquivo `.md`.
- Ao finalizar a execução, informe ao usuário quais arquivos foram criados ou atualizados e quais itens foram ignorados por duplicidade ou por serem patrocinados.

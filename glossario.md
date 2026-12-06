---
tecnologia: Glossário de Siglas e Termos Técnicos
categoria: Base de Conhecimento
ultima_atualizacao: 2026-12-06
tags: [glossario, referencia, ciberseguranca]
---

# Glossário de Siglas e Termos Técnicos

Biblioteca de referência rápida com definições breves das siglas, frameworks e conceitos técnicos recorrentes nas notícias deste repositório.

---

## Vulnerabilidades, Padrões e Órgãos

- **BOD (Binding Operational Directive):** Diretiva operacional obrigatória emitida pela CISA para agências federais civis dos EUA (ex.: *BOD 22-01*, que exige correção de falhas do catálogo KEV dentro de prazos rígidos).
- **CISA (Cybersecurity and Infrastructure Security Agency):** Agência norte-americana de segurança cibernética e infraestrutura crítica, responsável por alertas oficiais e pelo catálogo KEV.
- **CISA KEV (Known Exploited Vulnerabilities):** Catálogo oficial da CISA que lista vulnerabilidades com **exploração ativa comprovada** no mundo real, servindo como prioridade máxima de correção.
- **CVE (Common Vulnerabilities and Exposures):** Identificador público padrão para vulnerabilidades de segurança conhecidas (formato `CVE-AAAA-NNNNN`).
- **CVSS (Common Vulnerability Scoring System):** Sistema padrão de pontuação (de `0.0` a `10.0`) que mede a severidade técnica de uma vulnerabilidade (Baixa, Média, Alta, Crítica).
- **GHSA (GitHub Security Advisory):** Identificador de avisos de segurança publicados no ecossistema do GitHub, muito comum em falhas de pacotes e *supply chain* (formato `GHSA-xxxx-xxxx-xxxx`).
- **NCSC (National Cyber Security Centre):** Centro Nacional de Segurança Cibernética do Reino Unido, referência em orientações técnicas e alertas de ameaças.
- **NSA (National Security Agency):** Agência de Segurança Nacional dos EUA, responsável também por diretrizes criptográficas (como suítes CNSA) e alertas de espionagem.

---

## Tipos de Falhas e Vetores de Ataque

- **Bypass de Autenticação (*Authentication Bypass*):** Falha que permite ao atacante contornar mecanismos de login ou verificação de identidade e acessar recursos restritos sem credenciais válidas.
- **Desserialização Insegura:** Vulnerabilidade em que dados serializados não confiáveis são reconstruídos pelo sistema sem validação, frequentemente levando a **RCE**.
- **Out-of-Bounds Read/Write:** Leitura ou escrita fora dos limites de um *buffer* de memória, podendo causar vazamento de dados, travamentos ou execução de código.
- **PoC (Proof of Concept):** Prova de conceito — código ou instrução pública que demonstra como explorar uma vulnerabilidade na prática, elevando o risco de ataques em massa.
- **RCE (Remote Code Execution):** Execução Remota de Código — uma das falhas mais graves, permitindo que um atacante execute comandos arbitrários no sistema alvo pela rede.
- **SQLi (SQL Injection):** Injeção de comandos SQL maliciosos em entradas não tratadas, permitindo ler, alterar ou apagar dados em bancos de dados.
- **SSRF (Server-Side Request Forgery):** Falsificação de Solicitação no Lado do Servidor — permite induzir o servidor a fazer requisições internas ou externas não autorizadas (ex.: acessar metadados de nuvem).
- **Supply Chain (Cadeia de Suprimentos):** Ataque que compromete fornecedores, bibliotecas, pacotes (npm, PyPI, etc.) ou atualizações legítimas para atingir múltiplas vítimas a jusante.
- **Type Confusion:** Erro em que um programa aloca um recurso de um tipo e o manipula como se fosse de outro, comum em motores de navegador (V8) e explorável para RCE.
- **Use-After-Free (UAF):** Falha de gerenciamento de memória em que um ponteiro continua sendo usado após a memória ter sido liberada, permitindo corrupção de memória ou RCE.
- **XSS (Cross-Site Scripting):** Injeção de scripts maliciosos em páginas web confiáveis, executados no navegador da vítima para roubo de sessão ou ações não autorizadas.
- **Zero-Day:** Vulnerabilidade desconhecida pelo fabricante ou ainda sem correção oficial (*sem patch*) no momento em que é descoberta ou explorada.

---

## Ameaças, Malware e Operações

- **APT (Advanced Persistent Threat):** Ameaça Persistente Avançada — grupo cibernético altamente capacitado (geralmente patrocinado por Estados) focado em espionagem prolongada ou sabotagem.
- **C2 (Command and Control):** Infraestrutura (servidores, repositórios ou canais) usada por atacantes para enviar comandos e receber dados de máquinas comprometidas.
- **Exfiltração:** Extração não autorizada de dados sensíveis de uma rede ou sistema comprometido para fora do ambiente da vítima.
- **RAT (Remote Access Trojan):** Malware que concede ao atacante controle remoto completo sobre o dispositivo infectado (arquivos, tela, microfone, câmera).
- **Ransomware:** Malware que criptografa arquivos ou bloqueia sistemas da vítima, exigindo pagamento de resgate (muitas vezes combinado com extorsão por vazamento de dados).
- **Spyware:** Software malicioso projetado para espionar a vítima silenciosamente, coletando áudio, localização, mensagens, fotos ou credenciais.

---

## Infraestrutura, Criptografia e IA

- **CISO (Chief Information Security Officer):** Executivo responsável pela estratégia, governança e gestão de riscos de segurança da informação em uma organização.
- **CNSA (Commercial National Security Algorithm Suite):** Conjunto de algoritmos criptográficos aprovados pela NSA para sistemas críticos e transição pós-quântica (CNSA 1.0 e 2.0).
- **ECDSA P-256 (`secp256r1`):** Algoritmo de assinatura digital baseado em curvas elípticas amplamente usado em certificados TLS/SSL, em processo de substituição gradual rumo à criptografia pós-quântica.
- **ICS / OT (Industrial Control Systems / Operational Technology):** Sistemas e tecnologias operacionais que controlam infraestruturas físicas, fábricas, energia e refrigeração industrial.
- **KVM (Kernel-based Virtual Machine):** Tecnologia de virtualização nativa do kernel Linux (também usada para designar dispositivos de acesso remoto a console *Keyboard, Video, Mouse*).
- **PQC (Post-Quantum Cryptography):** Criptografia Pós-Quântica — algoritmos projetados para resistir a ataques de futuros computadores quânticos (ex.: ML-KEM, ML-DSA).
- **Prompt Injection:** Técnica de ataque contra modelos e agentes de IA em que instruções maliciosas (diretas ou ocultas em dados/respostas) sequestram o comportamento do agente.
- **Sandbox:** Ambiente isolado de execução que restringe o acesso de aplicativos ou processos ao restante do sistema operacional e dados sensíveis.
- **SSH (Secure Shell):** Protocolo criptográfico para administração remota segura de servidores e dispositivos de rede.
- **TCC (Transparency, Consent, and Control):** Framework de privacidade da Apple (macOS/iOS) que controla permissões de acesso de apps a câmera, microfone, arquivos e localização.
- **TLS (Transport Layer Security):** Protocolo criptográfico que garante confidencialidade e integridade nas comunicações web (HTTPS) e serviços de rede.
- **TPM (Trusted Platform Module):** Chip ou módulo de segurança dedicado em hardware para armazenamento seguro de chaves criptográficas e integridade de inicialização.
- **WMI (Windows Management Instrumentation):** Infraestrutura nativa do Windows para administração local e remota, frequentemente abusada por atacantes para movimentação lateral.

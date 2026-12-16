---
tecnologia: .NET / ASP.NET
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-12-16
tags: [linguagens-runtimes, cisa-kev, exploracao-ativa, sem-patch, rce, supply-chain, apt]
---

# .NET / ASP.NET

## 2026-12-11 — Microsoft lança patch emergencial para outra falha no IIS sob exploração ativa (CVE-2026-105519)
- **CVE / Severidade:** CVE-2026-105519 (Alta / Crítica — CVSS 8.1)
- **Status:** Exploração ativa / Patch emergencial (*out-of-band*) disponível
- **Resumo:** A Microsoft publicou atualização de emergência (*out-of-band*) para uma falha de bypass de restrição de acesso por equivalência de caminho no **Microsoft IIS** (em apps que combinam *ASP.NET Forms authentication* e regras de acesso em configuração), explorada ativamente em ataques que podem levar a RCE. É distinta da `NemesIIS` (`CVE-2026-142748`) e da `IIS2Bleed` (`CVE-2026-145705`).
- **Afetados / Correção:** Aplicar imediatamente os patches emergenciais do Windows/IIS, reiniciar os servidores, rotacionar `machineKey` se houver dúvida de exposição e aplicar regras WAF temporárias se necessário.
- **Fontes:** Microsoft (10/12/2026), The Hacker News (11/12/2026), CISA

## 2026-12-09 — Falha crítica NemesIIS no ASP.NET (CVE-2026-142748, CVSS 9.8) sofre exploração ativa em massa e worm autopropagável
- **CVE / Severidade:** CVE-2026-142748 (Crítica / CVSS 9.8)
- **Status:** Exploração ativa / PoC pública / Patch disponível
- **Resumo:** Uma falha crítica de injeção de código no pipeline de compilação dinâmica do **ASP.NET clássico** (.NET Framework) em servidores **IIS** permite **RCE sem autenticação via uma única requisição HTTP**, mesmo sem aplicações customizadas instaladas (usando arquivos `.aspx` padrão). A exploração disparou em horas e, em 15–16/12, já somava mais de **289 mil tentativas** (3.647 IPs em 76 países, Previdian) e **3.722+ servidores comprometidos em ~3.354 organizações** (Huntress), incluindo agências governamentais dos EUA, a **Etherscan** e o portal de parceiros da **Trend Micro** (ver [violacoes-e-incidentes.md](../07-Ameacas-APTs-e-Incidentes/violacoes-e-incidentes.md)). A **ESET** e a **Microsoft** também detalharam o worm autopropagável **NemesIIS Autohunt** (de provável origem chinesa, que varre blocos `/16` em 512 *threads*, instala `iis.exe`, cria tarefas agendadas `WinDefUpd`/`WinDefUpdBoot`, adiciona exclusões no Defender e reporta a `x.trustx[.]cc/iispost.php`), além de campanhas com framework agêntico **ARTEX**, conta backdoor `nmsadm`, loader *fileless* `NmsLoader`, *Cobalt Strike*, mineradores e ransomwares (**Mallox**, **Weaxor** e **Sorry**).
- **Afetados / Correção:** Afeta .NET Framework `3.5` e `4.6.2`–`4.8.1` no Windows/IIS. Aplicar imediatamente os patches de dezembro/2026, reiniciar o servidor e auditar execuções anômalas de `vbc.exe` / `w3wp.exe`, tarefas agendadas (`WinDefUpd*`), exclusões do Defender e contas locais suspeitas (`nmsadm`).
- **Fontes:** The Hacker News (09/12/2026, 12/12/2026, 14/12/2026 e [15/12/2026](https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html)), SecurityWeek (09/12/2026, 14/12/2026 e [16/12/2026](https://www.securityweek.com/trend-micro-hacked-via-nemesiis-vulnerability/)), Huntress, ESET, Microsoft, Sophos, Unit 42

## 2026-11-26 — Campanha usa 13 pacotes NuGet maliciosos em testes falsos de emprego para infectar devs .NET
- **Tipo:** Cadeia de Suprimentos / Malware (NuGet / Socket)
- **Resumo:** Pesquisadores da **Socket** identificaram **13 pacotes NuGet maliciosos** disfarçados de controles WinUI 3 e utilitários Windows, distribuídos em projetos de testes técnicos falsos (*take-home job assessments*) enviados a desenvolvedores .NET. Ao compilar o projeto, alvos **MSBuild** e *DLL sideloading* executam payloads persistentes para roubo de credenciais, carteiras cripto e espionagem.
- **Fontes:** The Hacker News (26/11/2026), Socket

## 2026-11-23 — Falha crítica na biblioteca ASP.NET Idunno.AntiCsrf permite RCE sem autenticação e entra no CISA KEV
- **CVE / Severidade:** CVE-2026-131914 (Crítica / CVSS 9.3)
- **Status:** Exploração ativa / CISA KEV / Sem patch (biblioteca descontinuada)
- **Resumo:** Pesquisadores e a Mandiant alertaram para exploração ativa de uma falha de desserialização insegura (`CWE-502`) na biblioteca legada `Idunno.AntiCsrf` (`Idunno.AntiCsrf.dll`, até a versão `0.9.1.0`), usada em aplicações ASP.NET WebForms. O módulo HTTP usa `ObjectStateFormatter` sobre cookies/tokens antes de validar sua integridade criptográfica, permitindo RCE sem autenticação.
- **Afetados / Correção:** Por ser um projeto arquivado/sem manutenção, **não haverá patch oficial**. Remover imediatamente a biblioteca `Idunno.AntiCsrf`, migrar para os mecanismos nativos anti-CSRF do ASP.NET, auditar logs e rotacionar segredos/machine keys.
- **Fontes:** The Hacker News (23/11/2026), SecurityWeek (25/11/2026), Mandiant, CISA KEV

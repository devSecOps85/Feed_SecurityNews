---
tecnologia: .NET / ASP.NET
categoria: Linguagens e Runtimes
ultima_atualizacao: 2026-11-23
---

# .NET / ASP.NET

## 2026-11-23 — Falha crítica na biblioteca ASP.NET Idunno.AntiCsrf permite RCE sem autenticação e entra no CISA KEV
- **CVE / Severidade:** CVE-2026-131914 (Crítica / CVSS 9.3)
- **Status:** Exploração ativa / CISA KEV / Sem patch (biblioteca descontinuada)
- **Resumo:** Pesquisadores e a Mandiant alertaram para exploração ativa de uma falha de desserialização insegura (`CWE-502`) na biblioteca legada `Idunno.AntiCsrf` (`Idunno.AntiCsrf.dll`, até a versão `0.9.1.0`), usada em aplicações ASP.NET WebForms. O módulo HTTP usa `ObjectStateFormatter` sobre cookies/tokens antes de validar sua integridade criptográfica, permitindo RCE sem autenticação.
- **Afetados / Correção:** Por ser um projeto arquivado/sem manutenção, **não haverá patch oficial**. Remover imediatamente a biblioteca `Idunno.AntiCsrf`, migrar para os mecanismos nativos anti-CSRF do ASP.NET, auditar logs e rotacionar segredos/machine keys.
- **Fontes:** The Hacker News (23/11/2026), Mandiant, CISA KEV

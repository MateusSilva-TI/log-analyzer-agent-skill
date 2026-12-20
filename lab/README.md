# Laboratório de AppSec (Uso Educacional)

Esta pasta reúne dois scripts Python simples usados exclusivamente para testes locais e estudo defensivo de **SQL Injection**:

- [`app.py`](app.py): exemplo **intencionalmente vulnerável**, que monta a consulta SQL concatenando diretamente `usuario` e `senha`. **Não use este código em produção.**
- [`app_secure.py`](app_secure.py): versão mitigada, com:
  - consulta SQL parametrizada (`?`);
  - validação básica de tipo;
  - armazenamento/verificação de senha com `PBKDF2-HMAC-SHA256`, salt aleatório e comparação em tempo constante (`hmac.compare_digest`);
  - fechamento seguro da conexão (`finally`);
  - mitigação simples de enumeração de usuário por tempo (hash descartável quando o usuário não existe).

> ⚠️ **Aviso:** utilize estes arquivos somente em ambiente de laboratório local e autorizado.

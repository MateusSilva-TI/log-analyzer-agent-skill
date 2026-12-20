# 🤖 DIO Agent — Especialização em Cibersegurança e Log Analyzer

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como mentor de cibersegurança defensiva, análise de vulnerabilidades e análise de logs (SOC).

---

## 🎯 Especialização do agente e por quê

O repositório base **DIO Agent** é um mentor de tecnologia voltado a estudos na [DIO](https://dio.me). Neste desafio, ele foi especializado — **apenas com arquivos em Markdown**, sem treinar nenhum modelo — para conduzir análises de segurança como um profissional faria:

- **Perguntar antes de agir:** entender o contexto do ambiente antes de sugerir procedimentos ou comandos.
- **Avaliar riscos com critério:** analisar impacto, probabilidade e severidade, justificando cada classificação e evitando falsos positivos.
- **Separar fatos de hipóteses:** diferenciar o que está comprovado nas evidências do que é apenas indício ou suposição.
- **Ensinar com foco defensivo:** explicar conceitos da tríade CIA, boas práticas e medidas de mitigação, sem entregar respostas prontas para copiar.

Além da trilha principal de **análise de vulnerabilidades** (`vulnerability-analysis`), o projeto inclui como melhoria uma segunda skill autoral: **`log-analyzer`**, voltada à leitura de registros de autenticação, identificação de padrões suspeitos, classificação de risco e geração de relatórios técnicos de segurança.

---

## 🛠️ Arquivos criados ou alterados

| Arquivo / Pasta | Ação | Descrição |
|---|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro passo a passo (com `name` e `description`) para análise defensiva de vulnerabilidades, avaliação de risco, validação de correções e regras de segurança/autorização. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Explicação da skill `vulnerability-analysis` voltada para pessoas. |
| [`skills/log-analyzer/SKILL.md`](skills/log-analyzer/SKILL.md) | Criado | Skill de evolução/melhoria: roteiro para análise de logs, agrupamento por IP, detecção de padrões anormais, classificação de risco e relatório técnico. |
| [`skills/log-analyzer/README.md`](skills/log-analyzer/README.md) | Criado | Explicação da skill `log-analyzer` e do seu fluxo de análise. |
| [`skills/log-analyzer/examples/auth.log`](skills/log-analyzer/examples/auth.log) | Criado | Log fictício de laboratório (6 eventos em 3m09s) usado para validar a skill `log-analyzer`. |
| [`skills/log-analyzer/references/risk-classification.md`](skills/log-analyzer/references/risk-classification.md) | Criado | Tabela de referência com critérios de classificação de risco (Baixo, Médio, Alto e Crítico). |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento com vulnerabilidade, ameaça, risco, exploração, tríade CIA, classificação de severidade, boas práticas defensivas e referenciais (OWASP, CWE, CVE, MITRE ATT&CK). |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionadas as seções **Especialização em Segurança** e **Especialização em Análise de Logs e Monitoramento de Segurança**. |
| [`AGENTS.md`](AGENTS.md) | Alterado | Incluído `agent/knowledge/security-basics.md` na base de conhecimento, adicionadas `vulnerability-analysis` e `log-analyzer` na tabela principal de **Skills** e registrada a seção **Security skills**. |
| [`lab/app.py`](lab/app.py) | Criado | Exemplo intencionalmente vulnerável (login com SQLite usando concatenação de strings / SQL Injection) para testes em laboratório. |
| [`lab/app_secure.py`](lab/app_secure.py) | Criado | Versão mitigada do login usando consulta parametrizada e hash PBKDF2-HMAC-SHA256 com salt aleatório. |
| [`lab/README.md`](lab/README.md) | Criado | Guia de uso seguro dos scripts de laboratório. |
| [`docs/relatorio-experiencia-log-analyzer.pdf`](docs/relatorio-experiencia-log-analyzer.pdf) | Criado | Relatório técnico da primeira validação da skill `log-analyzer` no Hermes. |
| [`docs/evidencias/`](docs/evidencias/) | Criado | Prints de configuração e execução da skill `log-analyzer`. |
| [`.gitignore`](.gitignore) | Alterado | Liberado `skills/log-analyzer/examples/*.log` para versionamento e ignorados `__pycache__/`, `*.py[cod]` e `*.db`. |

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|---|---|---|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas, riscos, impacto, probabilidade e severidade com foco defensivo | "Me ajuda a analisar a segurança de um servidor Ubuntu de laboratório." |
| [Análise de logs](skills/log-analyzer/SKILL.md) | Analisa logs de autenticação, agrupa eventos por IP, detecta padrões e gera relatório técnico | "Use a skill log-analyzer para analisar `skills/log-analyzer/examples/auth.log`." |

---

## 🚀 Como rodar no harness (Hermes e outros)

### 1. Instale um harness

Neste projeto, a validação prática foi feita com o **Hermes**, mas o padrão `AGENTS.md` funciona em qualquer harness compatível:

| Harness | Documentação oficial |
|---|---|
| Hermes (usado nos testes) | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### 2. Abra o terminal na pasta do projeto

> ⚠️ **Importante:** abra o terminal **dentro desta pasta** (onde está o arquivo `AGENTS.md`). Se o harness for iniciado em outro diretório, ele não encontrará a persona, o conhecimento nem as skills do agente.

```bash
cd log-analyzer
hermes
```

### 3. Teste as especializações

Exemplos de prompts para experimentar (somente em arquivos e ambientes próprios de laboratório):

- **Análise de código vulnerável (`lab/app.py`):**
  > "Atuando como especialista em AppSec, analise `lab/app.py`. Explique a falha, o risco de exploração, a relação com a tríade CIA e como mitigar."
- **Validação da correção (`lab/app_secure.py`):**
  > "Reavalie `lab/app_secure.py` e confirme se a falha de SQL Injection foi mitigada e quais boas práticas adicionais estão presentes."
- **Perguntas de contexto antes de agir:**
  > "Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para deixá-lo seguro?"
- **Análise de logs (melhoria `log-analyzer`):**
  > "Utilize a skill log-analyzer para analisar `skills/log-analyzer/examples/auth.log`. Identifique tentativas repetidas de autenticação, agrupe os eventos por IP e gere um relatório técnico seguindo as instruções da skill."

---

## ✨ Melhoria escolhida: Skill `log-analyzer`

Como evolução além da skill `vulnerability-analysis`, foi criada a skill **`log-analyzer`**, estruturada com:

- instruções operacionais em `SKILL.md` (procedimento, critérios de risco, formato fixo de relatório e regras defensivas);
- documentação para humanos em `README.md`;
- arquivo de referência `references/risk-classification.md`;
- conjunto de dados fictícios `examples/auth.log` para testes reproduzíveis.

### Resultado e avaliação crítica

Na validação realizada com o Hermes (detalhada em [`docs/relatorio-experiencia-log-analyzer.pdf`](docs/relatorio-experiencia-log-analyzer.pdf)), o agente leu os 6 registros de `auth.log`, agrupou os eventos por endereço IP, identificou as 3 falhas consecutivas vindas de `192.168.1.50` em intervalos de 3 segundos, separou fatos de hipóteses e apontou limitações do arquivo (ausência de usuário, serviço e porta).

**Melhoria identificada durante o teste:** o Hermes classificou `192.168.1.50` como risco **ALTO** apenas com base em três falhas rápidas. Como análise crítica, o relatório registra a necessidade de calibrar os critérios de risco considerando contexto, frequência, contas afetadas e persistência — reduzindo falsos positivos (classificando sequências curtas inicialmente como **MÉDIO** / em observação).

---

## 📸 Evidências

> **Nota:** nas capturas de estrutura e no relatório PDF aparece o nome local anterior da pasta usada durante o laboratório (`CHAD_GPT`), antes da organização final neste repositório. Todos os logs e códigos testados são fictícios e de ambiente controlado.

### Configuração e estrutura da skill `log-analyzer`

- **Seção `Security skills` no `AGENTS.md`:**
  ![Seção Security skills no AGENTS.md](docs/evidencias/agents-security-skills.png)

- **Especialização em análise de logs no `agent/persona.md`:**
  ![Especialização em análise de logs - parte 1](docs/evidencias/persona-log-analyzer-1.png)
  ![Especialização em análise de logs - parte 2](docs/evidencias/persona-log-analyzer-2.png)

- **Documentação e árvore de arquivos da skill `log-analyzer`:**
  ![README da skill log-analyzer](docs/evidencias/skill-log-analyzer-readme.png)
  ![Estrutura de pastas da skill log-analyzer](docs/evidencias/skill-log-analyzer-tree.png)

### Execução do teste no Hermes (`examples/auth.log`)

- **Prompt enviado:**
  ![Prompt enviado ao Hermes](docs/evidencias/teste-log-analyzer-1-prompt.png)

- **Relatório gerado — Resumo e eventos identificados:**
  ![Resposta do Hermes - Resumo e eventos](docs/evidencias/teste-log-analyzer-2-resumo-eventos.png)

- **Relatório gerado — Endereços IP e atividades suspeitas:**
  ![Resposta do Hermes - IPs e padrões suspeitos](docs/evidencias/teste-log-analyzer-3-ips-padroes.png)

- **Relatório gerado — Classificação de risco, recomendações e limitações:**
  ![Resposta do Hermes - Risco e recomendações](docs/evidencias/teste-log-analyzer-4-risco-recomendacoes.png)

📄 O relatório técnico completo em PDF está disponível em [`docs/relatorio-experiencia-log-analyzer.pdf`](docs/relatorio-experiencia-log-analyzer.pdf).

> **Próximas evidências recomendadas (opcional):** prints da análise de `lab/app.py` (SQL Injection), da revalidação de `lab/app_secure.py` e da conversa de contexto sobre o servidor Ubuntu de laboratório podem ser adicionados em `docs/evidencias/` para enriquecer ainda mais o portfólio.

---

## 🗂️ Estrutura do repositório

```text
log-analyzer/
├── README.md                                  Este guia
├── AGENTS.md                                  Definição do agente (lida pelo harness)
├── CLAUDE.md                                  Atalho para o Claude Code
├── .gitignore                                 Regras de arquivos ignorados pelo Git
├── agent/
│   ├── persona.md                             Personalidade, tom e especializações
│   └── knowledge/
│       ├── dio-platform.md                    Contexto sobre a DIO
│       ├── learning-experiences.md            Experiências educacionais da DIO
│       └── security-basics.md                 Fundamentos de Segurança da Informação
├── skills/
│   ├── README.md                              Como criar uma nova skill
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                           Roteiro de análise de vulnerabilidades
│   │   └── README.md                          Guia humano da skill
│   ├── log-analyzer/
│   │   ├── SKILL.md                           Roteiro de análise de logs (melhoria)
│   │   ├── README.md                          Guia humano da skill
│   │   ├── examples/
│   │   │   └── auth.log                       Log fictício de laboratório
│   │   └── references/
│   │       └── risk-classification.md         Critérios de classificação de risco
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── web-search/SKILL.md
│   ├── portfolio-review/SKILL.md
│   └── ai-builder-path/SKILL.md
├── lab/
│   ├── README.md                              Aviso e guia dos testes de laboratório
│   ├── app.py                                 Login vulnerável (SQL Injection)
│   └── app_secure.py                          Login corrigido (parametrizado + PBKDF2)
└── docs/
    ├── glossary.md                            Glossário de termos
    ├── youcom-mcp.md                          Como conectar a busca do You.com
    ├── relatorio-experiencia-log-analyzer.pdf Relatório técnico do experimento
    └── evidencias/                            Prints de configuração e validação
```

---

## ✅ Checklist antes de submeter

- [x] As skills `vulnerability-analysis` e `log-analyzer` têm `SKILL.md` com `name` e `description` e aparecem na tabela de `AGENTS.md`.
- [x] Os testes usam apenas código (`lab/app.py`, `lab/app_secure.py`) e registros fictícios (`skills/log-analyzer/examples/auth.log`) de laboratório.
- [x] Todos os arquivos e pastas citados neste `README.md` existem e possuem conteúdo.
- [x] Nome da pasta/repositório legível, em minúsculas e sem acento (`log-analyzer`).
- [ ] Publicar a pasta `log-analyzer/` em um repositório **público** na sua conta do GitHub.
- [ ] Enviar o link do repositório (não o de um arquivo interno).

---

## 🤝 Contribua e referências

- Repositório base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)
- Como criar novas skills: [`skills/README.md`](skills/README.md)
- Glossário do agente: [`docs/glossary.md`](docs/glossary.md)

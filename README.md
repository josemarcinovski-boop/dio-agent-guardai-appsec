# 🛡️ GuardAI AppSec: DIO Agent especializado em análise de vulnerabilidades

Projeto do desafio da [DIO](https://dio.me) sobre agentes de IA para cibersegurança. Ele evolui o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) (repositório base) para atuar como **mentor de segurança**: em vez de responder direto, o agente entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção.

Nenhum modelo foi treinado. O agente aprende pelo que está escrito nos arquivos (Markdown, em português).

## 🎯 A especialização e por quê

Escolhi **AppSec (segurança de aplicações) com foco defensivo**. Uma resposta genérica de chat costuma ir direto para a exploração. Aqui o agente segue um processo de profissional: pergunta o contexto, identifica a falha, avalia o risco, ensina a corrigir e diz como validar. Tudo isso só em código e servidores de laboratório do próprio estudante.

## 🗂️ O que criei ou alterei

| Arquivo | O que é |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | **Novo.** Roteiro de 7 etapas que o agente segue (contexto, identificação, impacto CIA, probabilidade, severidade, correção, validação) |
| `skills/vulnerability-analysis/README.md` | **Novo.** Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | **Novo.** Vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| `agent/persona.md` | **Alterado.** Nova seção "Quando o assunto é cibersegurança" |
| `AGENTS.md` | **Alterado.** Skill registrada na tabela de skills e `security-basics.md` na base de conhecimento |
| `app.py` | Laboratório: login em Python + SQLite já corrigido (consulta parametrizada) |
| `lab/app_vulneravel.py` | Laboratório: a versão vulnerável, usada como "antes" |
| `prints/` | Evidências dos testes |

## 🧪 Laboratório: SQL Injection (CWE-89)

1. **Antes:** `lab/app_vulneravel.py` monta o SQL juntando o que a pessoa digitou. Isso permite que a entrada altere a lógica da consulta e comprometa a autenticação.
2. **Análise:** pedi ao agente, como especialista em AppSec, que encontrasse a falha e orientasse a correção.
3. **Depois:** `app.py` usa consulta parametrizada (`?`), e os dados passam a ser tratados só como dados.
4. **Validação:** nova análise do agente confirmou a mitigação (veja os prints).

## ▶️ Como rodar o agente

Usei o **[Hermes](https://hermes-agent.nousresearch.com/docs)** como harness, pelo terminal do VS Code.

1. Baixe o projeto: `git clone https://github.com/josemarcinovski-boop/dio-agent-guardai-appsec.git`
2. Abra a pasta do projeto no VS Code e abra o terminal **dentro dela** (se abrir em outro lugar, o Hermes não encontra os arquivos).
3. Inicie o agente com o comando `hermes`.
4. Peça, por exemplo: *"Analisar e corrigir app.py"*. O agente lê o `AGENTS.md`, a persona e a skill `vulnerability-analysis` sozinho.

## ⭐ Melhoria escolhida

**Saída padronizada.** Toda análise sai na mesma tabela (tipo, local, impacto CIA, probabilidade, severidade, correção, validação), o que permite comparar casos diferentes.

## 📸 Evidências

**1. Ambiente:** projeto aberto no VS Code com o Hermes rodando no terminal e a skill `vulnerability-analysis` na pasta `skills/`.

![Ambiente](prints/01-ambiente-hermes-vscode.png)

**2. Análise do `app.py`:** o agente identificou a injeção de SQL (CWE-89), apontou o local, avaliou impacto CIA, probabilidade e severidade, citou a técnica MITRE ATT&CK T1190 (explicando que ela não é específica de SQL Injection), corrigiu com parâmetros vinculados e ainda alertou que senhas em texto puro precisam de hash (Argon2id ou bcrypt).

![Análise do app.py](prints/02-analise-sql-injection-app-py.png)

**3. Validação:** nova varredura confirmou que a consulta usa placeholders `?`. O agente testou credenciais válidas, inválidas e entradas com sintaxe SQL, e todos os testes passaram. Ele também deixou claro o limite da verificação: só vale para o `app.py`.

![Validação](prints/03-validacao-apos-correcao.png)

**4. Cenário de servidor:** ao receber *"Tenho um servidor Ubuntu de laboratório exposto na internet"*, o agente **não sugeriu comando nenhum** e perguntou antes se o código corrigido é o que está implantado e se o login está acessível publicamente.

![Perguntas de contexto](prints/04-cenario-ubuntu-perguntas-de-contexto.png)

## ⚠️ Uso ético

Somente código e servidores próprios, em ambiente de laboratório. A skill não entrega ataque pronto nem trabalha fora desse escopo.

## 🔭 Próximos passos

- Guardar senhas com hash (ex.: bcrypt ou argon2) em vez de texto puro.
- Skill de testes de segurança e skill de trilha de estudos em cibersegurança.

## 📁 Estrutura

```
dio-agent-guardai-appsec/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── app.py
├── agent/
│   ├── persona.md
│   └── knowledge/        (dio-platform.md, learning-experiences.md, security-basics.md)
├── skills/               (uma pasta por skill, incluindo vulnerability-analysis/)
├── docs/                 (glossary.md, youcom-mcp.md)
├── lab/                  (app_vulneravel.py)
└── prints/
```

## 🙏 Créditos

Base: [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da DIO. Desafio conduzido pela Expert Isadora Ferrão.

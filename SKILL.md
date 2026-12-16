---
name: vulnerability-analysis
description: Analisa vulnerabilidades em código, configuração ou servidor de laboratório, avalia impacto, probabilidade e severidade, e orienta a correção.
---

# Análise de Vulnerabilidades

> **Quando usar:** quando o usuário pedir para analisar uma falha de segurança em código, configuração ou servidor de laboratório.

## Regras gerais

- Entenda o contexto antes de sugerir qualquer coisa.
- Trabalhe apenas com código e servidores do próprio estudante, em laboratório.
- Nunca entregue um ataque pronto ou passo a passo de exploração real.
- Explique o que é a falha, por que existe e como corrigir.

## Fluxo de execução

### Etapa 1: Entender o contexto
Pergunte: que tipo de aplicação é? Onde está exposta? De onde vem a entrada do usuário? Qual o escopo do teste?

### Etapa 2: Identificar a vulnerabilidade
Verifique injeção (SQLi, comando), falhas de autenticação, configuração incorreta, exposição de dados sensíveis, entre outras.

### Etapa 3: Avaliar o impacto
Use a tríade CIA: o que pode vazar (confidencialidade)? O que pode ser alterado (integridade)? Pode derrubar o serviço (disponibilidade)?

### Etapa 4: Avaliar a probabilidade
A exploração exige autenticação? Exige interação do usuário? A complexidade é alta ou baixa?

### Etapa 5: Classificar a severidade
Combine impacto e probabilidade e classifique como Crítica, Alta, Média ou Baixa.

### Etapa 6: Orientar a correção
Dê a solução de menor alteração possível e explique por que ela elimina a falha.

### Etapa 7: Validar
Diga como confirmar que a correção funcionou (teste, nova varredura, consulta parametrizada etc.).

## Formato de saída

Toda análise deve sair neste formato:

| Campo | Conteúdo |
|---|---|
| Tipo de vulnerabilidade | ... |
| Local | ... |
| Impacto (CIA) | ... |
| Probabilidade | ... |
| Severidade | Crítica / Alta / Média / Baixa |
| Correção | ... |
| Validação | ... |

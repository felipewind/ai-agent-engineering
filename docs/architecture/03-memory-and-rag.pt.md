# Memória e recuperação (RAG)

**Nível:** Intermediário · **Etapa:** 2. Desenvolvimento de agentes

Um modelo só conhece seus dados de treino e o que está na janela de contexto. Memória e recuperação permitem que o agente use informações privadas, recentes ou de longa duração sem retreinar.

## Tipos de memória

| Tipo | Guarda | Armazenamento típico | Duração |
|---|---|---|---|
| De trabalho | Mensagens atuais, resultados de ferramentas, plano | Janela de contexto | Uma execução |
| Episódica | O que aconteceu em execuções passadas | Log de eventos, resumos | Dias a meses |
| Semântica | Fatos e preferências | Chave-valor, store vetorial ou de grafo | Longa |
| Procedural | Como fazer as coisas (playbooks, regras aprendidas) | Arquivos de prompt, skills, definições de ferramentas | Longa, versionada |

## Geração aumentada por recuperação

O RAG busca trechos relevantes na hora da pergunta e os coloca no prompt.

```mermaid
flowchart LR
  Q[Pergunta] --> E[Embedding da consulta]
  E --> S[Busca no índice]
  D[(Documentos: dividir, embutir, indexar)] --> S
  S --> R[Melhores trechos]
  R --> P[Prompt com fontes]
  P --> M[Resposta + citações]
```

**Embeddings** transformam texto em vetores, de modo que significado parecido vira vetores próximos. Um banco vetorial encontra vizinhos próximos rapidamente.

## Como melhorar a recuperação

- **Chunking:** divida por significado (seções, parágrafos) com pouca sobreposição; pequeno demais perde contexto, grande demais dilui a relevância.
- **Busca híbrida:** combine busca por palavras-chave (nomes exatos, códigos) com busca vetorial (paráfrases) e una os rankings.
- **Reranking:** repontue os melhores candidatos com um modelo mais forte antes de usá-los.
- **Filtros de metadados:** restrinja por data, tenant ou tipo de documento para reduzir ruído e aplicar regras de acesso.
- **Citações:** devolva ids das fontes para que as respostas possam ser conferidas.

## Memória como ferramenta

Trate operações de memória como ferramentas que o agente chama: `remember(fato)`, `recall(consulta)`, `forget(id)`. Assim, as escritas ficam explícitas e auditáveis. Grafos ajudam quando relações importam (quem reporta a quem); vetores ajudam na lembrança aproximada; combiná-los é comum.

## Mantendo a memória saudável

- **Resuma** turnos antigos em vez de reenviá-los.
- **Deduplique e una** fatos quase idênticos.
- **Expire ou esqueça** entradas obsoletas ou de pouco valor, e permita que usuários apaguem as suas.
- **Nunca guarde segredos ou dados pessoais desnecessários**; aplique as mesmas regras de acesso da fonte.

## Modos de falha

| Sintoma | Causa provável |
|---|---|
| Respostas erradas e confiantes | Recuperação ruim ou sem checagem de fundamentação |
| Fatos óbvios ausentes | Chunks pequenos demais ou filtros restritos demais |
| Vazamento entre usuários | Falta filtro de tenant no índice |
| Respostas envenenadas | Documentos não confiáveis indexados sem revisão ([segurança](../quality/02-security-and-governance.md)) |

Avalie a recuperação separadamente da geração: primeiro confirme que o trecho certo foi buscado, depois que a resposta o usou. Veja [Avaliando agentes](../quality/01-evaluating-agents.md).

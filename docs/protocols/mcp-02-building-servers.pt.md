# MCP: Construindo servidores

**Nível:** Intermediário · **Etapa:** 3. Agentes avançados

O [MCP básico](mcp-01-basics.md) mostrou como um cliente descobre e chama ferramentas. Esta página cobre o lado do servidor: o que expor, como expor e como operar com segurança.

## O que um servidor expõe

| Primitiva | Controlada por | Use para |
|---|---|---|
| Tools | O modelo | Ações e consultas que o agente pode chamar |
| Resources | A aplicação | Dados legíveis, como arquivos, registros ou documentos |
| Prompts | O usuário | Modelos de instrução reutilizáveis e parametrizados |

A maioria dos servidores começa só com tools. Adicione resources quando o conteúdo é melhor anexado como contexto do que buscado por chamada.

## Projetando boas ferramentas

- **Poucas e focadas.** Um propósito claro por ferramenta; uma lista longa de ferramentas sobrepostas confunde o modelo.
- **Formato de tarefa, não de API.** Agrupe várias chamadas de baixo nível em uma ferramenta que corresponda ao que o usuário quer.
- **Nomes e descrições claros.** A descrição é o prompt que o modelo lê; diga quando usar e quando não usar.
- **Schema de entrada estrito.** Tipos, enums, intervalos e campos obrigatórios; rejeite o resto com erro claro.
- **Saída compacta.** Devolva só o que o próximo passo precisa, mais ids para chamadas seguintes. Payloads grandes desperdiçam contexto.
- **Erros acionáveis.** Diga o que estava errado e como corrigir, para o agente se recuperar.
- **Marque o risco.** Sinalize ferramentas somente leitura versus destrutivas para que clientes peçam aprovação.

## Transportes

| Transporte | Onde roda | Notas |
|---|---|---|
| Entrada/saída padrão | Subprocesso local iniciado pelo cliente | Mais simples; um cliente; ótimo para ferramentas locais |
| HTTP (streamable) | Serviço remoto | Vários clientes; exige autenticação, TLS e rate limit |

Escolha local para ferramentas pessoais ou de desenvolvimento, e remoto quando muitos usuários ou agentes compartilham uma capacidade.

## Ciclo de construção e teste

1. Defina primeiro as ferramentas e seus schemas.
2. Implemente com um SDK oficial da sua linguagem.
3. Teste com uma ferramenta inspetora que lista capacidades e permite chamar cada uma à mão.
4. Conecte um agente e rode tarefas realistas; observe quais ferramentas ele escolhe e onde falha.
5. Transforme as falhas em casos de regressão ([Avaliando agentes](../quality/01-evaluating-agents.md)).

## Operando um servidor

- Autentique todo chamador remoto e limite o que cada um pode fazer (menor privilégio; veja [Segurança e governança](../quality/02-security-and-governance.md)).
- Valide as entradas de novo no servidor; nunca confie no cliente nem no modelo.
- Registre cada chamada com chamador, ferramenta, argumentos (ocultando dados sensíveis) e resultado.
- Adicione timeouts, rate limits e chaves de idempotência para ações com efeito colateral.
- Versione os schemas; mudar um nome ou campo quebra agentes silenciosamente.
- Trate servidores de terceiros como dependências: revise o código, fixe versões e use sandbox.

!!! tip "Converta, não reescreva"
    Funções que já existem no código do agente são os candidatos mais fáceis. Envolva-as como ferramentas de servidor para compartilhá-las entre agentes e clientes.

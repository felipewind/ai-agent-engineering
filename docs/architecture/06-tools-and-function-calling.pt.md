# Ferramentas e function calling

**Nível:** Iniciante–Intermediário · **Etapa:** 2. Construir

Uma LLM só produz texto. **Ferramentas** são como um agente toca o mundo real: ler dados, chamar APIs, executar código, enviar mensagens. Function calling é o contrato que permite ao modelo pedir uma ferramenta em vez de descrevê-la.

## O contrato

```mermaid
sequenceDiagram
  participant M as Modelo
  participant A as Código do agente
  participant T as Ferramenta
  M->>A: chamada de ferramenta (nome + argumentos JSON)
  A->>A: validar argumentos, checar permissões
  A->>T: executar
  T-->>A: resultado (ou erro)
  A-->>M: resultado no contexto
  M->>M: decidir o próximo passo ou responder
```

O modelo nunca executa nada. Ele emite um pedido estruturado; **o seu código** valida, autoriza e executa, e devolve o resultado como contexto para o próximo turno do [loop do agente](01-agent-loop.md).

## Desenhando uma ferramenta

Uma ferramenta é uma API cujo único chamador é um modelo. Desenhe para esse chamador:

| Aspecto | Orientação |
|---|---|
| Nome | Verbo + substantivo, sem ambiguidade: `search_orders`, não `orders` nem `do_search_v2` |
| Descrição | Diga quando usar, quando não usar e o que retorna. A descrição é prompt, não documentação |
| Parâmetros | Poucos, tipados, com enums e formatos. Todo parâmetro opcional é uma decisão que o modelo pode errar |
| Resultado | Compacto e estruturado. Retorne o que a próxima decisão precisa, não a linha crua do banco |
| Erros | Retorne erros como dados aos quais o modelo pode reagir ("pedido 123 não encontrado; confira o id"), não stack traces |
| Efeitos colaterais | Leituras são baratas de repetir; escritas precisam de chaves de idempotência e, para ações irreversíveis, de [aprovação humana](05-human-in-the-loop.md) |

## Modos de falha para tratar

- **Argumentos alucinados:** ids, datas e valores de enum inventados pelo modelo. Valide contra o schema e contra a realidade antes de executar; rejeite com uma mensagem que ensine a correção.
- **Escolha errada de ferramenta:** geralmente é problema de descrição. Ferramentas sobrepostas confundem a seleção — junte-as ou afie a fronteira nas duas descrições.
- **Envenenamento pelo resultado:** texto retornado por uma ferramenta (uma página web, um ticket, um e-mail) pode conter instruções. Trate a saída de ferramentas como dado não confiável, nunca como comando; veja [Segurança e governança](../quality/02-security-and-governance.md).
- **Loops descontrolados:** limite chamadas por tarefa e por ferramenta, e faça chamadas idênticas repetidas falharem rápido.
- **Falha parcial silenciosa:** se uma de cinco chamadas paralelas falhar, diga isso no resultado em vez de deixar o modelo presumir sucesso.

## Quantas ferramentas?

Poucas e afiadas vencem muitas sobrepostas. Cada definição de ferramenta custa tokens de contexto em todo turno e adiciona uma decisão de seleção. Quando o catálogo cresce, agrupe por domínio e carregue só o grupo relevante por tarefa, ou exponha a busca de ferramentas como uma ferramenta. Protocolos como o [MCP](../protocols/mcp-01-basics.md) padronizam como ferramentas são descritas e servidas, mas as regras de desenho acima valem de qualquer forma.

**Lab:** [Lab 1: Agente com ferramentas](../labs/01-tool-using-agent.md).
Próxima: [Engenharia de contexto](07-context-engineering.md).

# Comparando frameworks sem o hype

**Nível:** Intermediário · **Etapa:** 2. Construir

Esta página compara **estilos**, não produtos: nomes e rankings apodrecem em meses, enquanto os trade-offs abaixo permanecem. Use-a com a [visão geral de frameworks](01-overview.md) para rodar o seu próprio comparativo.

## Os quatro estilos, comparados

| Critério | Grafo / máquina de estados | Baseado em handoff | Baseado em papéis / equipes | Code-first (loop puro) |
|---|---|---|---|---|
| Fluxo de controle | Nós e arestas explícitos | Agentes decidem transferências | Tarefas declaradas, framework agenda | Seu código, linha a linha |
| Melhor para | Workflows de produção, auditabilidade | Roteamento conversacional, suporte | Protótipos rápidos com vários papéis | Agentes pequenos, controle máximo |
| Depuração | Percorrer estados; repetir checkpoints | Rastrear quem tinha o controle e por quê | A mais difícil: interação emergente | Debugger e testes comuns |
| Estado | Checkpointing embutido é comum | Histórico da conversa | Abstrações de memória compartilhada | Você é dono do schema |
| Aprovação humana | Pausar num nó | Desajeitada no meio do handoff | Só no nível da tarefa | Onde você colocar o `if` |
| Risco de lock-in | Médio: DSL de grafo | Baixo–médio | Médio–alto: modelo de papéis/tarefas | O menor |
| Curva de aprendizado | A mais íngreme | Suave | Suave para começar, difícil de ajustar | Nenhuma além da sua stack |

## Rode um comparativo justo

1. **Escolha uma tarefa representativa** com ferramentas, um caso de falha e um ponto de aprovação. Demos de brinquedo escondem todas as diferenças que importam.
2. **Implemente de três formas:** seus dois finalistas e um loop puro. Limite cada um às mesmas horas.
3. **Pontue o que você vai viver:** linhas de código suas, como uma falha aparece nos traces, como testar um passo isolado, como o estado sobrevive a um restart, como um humano aprova uma ação.
4. **Confira sinais de manutenção:** cadência de releases, política de breaking changes, qualidade da documentação, licença, e se o projeto sobrevive a mudanças de estratégia do patrocinador.
5. **Precifique a saída.** Prompts, ferramentas e conjuntos de avaliação mantidos fora do framework (veja [evitando lock-in](01-overview.md)) transformam uma reescrita em um porte.

## Sinais de alerta

- A demo só funciona com o modelo ou a nuvem hospedados do fornecedor.
- O estado vive em objetos opacos que você não consegue inspecionar, exportar ou migrar.
- Tracing é um adicional pago e não exporta para backends padrão.
- "Multiagente" é obrigatório até para um loop único com duas ferramentas.
- Breaking changes chegam sem guias de migração.

!!! note "Comece simples"
    Se uma página de código de loop mais [ferramentas](../architecture/06-tools-and-function-calling.md) e [saídas estruturadas](../architecture/08-structured-outputs.md) resolve a tarefa, um framework precisa merecer o lugar contra essa base — não contra uma página em branco.

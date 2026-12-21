# Chain-of-Thought (CoT)

**Em uma linha:** peça ao modelo que escreva passos intermediários de raciocínio antes de dar a resposta final.

## Como funciona

Sem orientação, um modelo sem modo de raciocínio responde numa única passada e muitas vezes pula para uma resposta plausível, porém rasa. O prompt de CoT entrega um processo de pensamento reutilizável, e a saída vira uma cadeia de passos que termina na resposta.

```mermaid
flowchart LR
  P[Problema] --> S1[Passo 1] --> S2[Passo 2] --> S3[Passo 3] --> A[Resposta]
```

## Exemplo

Um enigma de viagem no tempo (do livro): Alex volta 100 anos para um evento que dura 10 dias, chega 3 dias antes, fica 6 dias, salta 50 anos para frente por 20 dias e depois volta para ver o fim do evento. Quantos dias Alex passou no passado? Modelos costumam responder 6, 13 ou 27. A resposta certa é **26**.

Anexar uma estratégia como esta ajuda:

```text
Estratégia de raciocínio CoT
Passo 1: Defina o presente como Ano 0 e o passado como anos negativos.
Passo 2: Mapeie a jornada: para onde ele vai e quanto tempo fica.
Passo 3: Identifique quais períodos contam como "no passado" do ponto de vista do viajante.
Passo 4: Conte os dias de cada visita ao passado.
Passo 5: Some todos os dias no passado antes do fim do evento.
Passo 6: Verifique se a soma inclui todo o tempo no passado e exclui presente/futuro.
```

## Pontos fortes e limites

- ✅ Barato; funciona com um único prompt; os passos visíveis mostram *onde* o raciocínio errou.
- ⚠️ Mais tokens, mais latência, saída mais longa.
- ⚠️ Não cria capacidade nova: ajuda mais modelos fortes do que salva modelos fracos. Se falhar, adapte os passos ao estilo do seu modelo.
- ⚠️ Sem feedback do mundo: se um passo precisa de um dado que o modelo não tem, use [ReAct](02-react.md).

**Use para:** enigmas de lógica e matemática, decisões com várias restrições. **Evite em:** perguntas factuais simples.

Próximo: [ReAct](02-react.md)

# Lab 1: um agente com ferramentas

**Nível:** Iniciante–Intermediário · **Tempo:** ~30 minutos · **Etapa:** 5. Laboratórios

**Objetivo:** construir um pequeno agente que responde perguntas chamando ferramentas, com limite de passos e logs. É neutro quanto a provedor: você pluga qualquer cliente de modelo atrás de uma função.

**Pré-requisitos:** Python 3.10+. Leia [O loop do agente](../architecture/01-agent-loop.md) primeiro. O código executável com testes fica em [`labs/tool-using-agent`](https://github.com/felipewind/ai-agent-engineering/tree/main/labs/tool-using-agent) e roda offline com um modelo demo roteirizado — conecte qualquer LLM com suporte a ferramentas quando estiver pronto.

## 1. Defina as ferramentas

```python
import datetime

def get_time() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def add(a: float, b: float) -> float:
    return a + b

TOOLS = {"get_time": get_time, "add": add}
```

Descreva cada ferramenta ao modelo com nome, finalidade em uma linha e JSON schema das entradas (o formato exato depende do seu cliente de modelo).

## 2. Encapsule o modelo em uma função

```python
def call_model(messages, tool_specs):
    """Retorne {"type": "answer", "content": str}
    ou {"type": "tool", "name": str, "args": dict}."""
    raise NotImplementedError("adapte seu cliente de modelo aqui")
```

Manter essa fronteira torna o agente neutro: trocar de provedor muda só esta função.

## 3. Rode o loop com proteções

```python
import json

def run(goal, max_steps=6):
    messages = [{"role": "user", "content": goal}]
    for i in range(max_steps):
        step = call_model(messages, list(TOOLS))
        print(f"passo {i}: {json.dumps(step)[:120]}")     # tracing simples
        if step["type"] == "answer":
            return step["content"]
        if step["name"] not in TOOLS:
            messages.append({"role": "tool", "content": "ferramenta desconhecida"}); continue
        try:
            out = TOOLS[step["name"]](**step["args"])
        except Exception as e:                            # informe erros ao modelo
            out = f"erro: {e}"
        messages.append({"role": "tool", "name": step["name"], "content": str(out)})
    return "Parou: limite de passos atingido"
```

## Resultado esperado

`run("Quanto é 17.5 + 24.25, e que horas são em UTC?")` deve imprimir dois passos de ferramenta e depois uma resposta final com `41.75` e um timestamp.

## Estenda

- Adicione uma ferramenta que pode falhar e verifique se o agente se recupera.
- Adicione uma confirmação antes de uma ferramenta com efeitos colaterais.
- Escreva 5 objetivos de teste com resultados esperados (veja [Avaliando agentes](../quality/01-evaluating-agents.md)).

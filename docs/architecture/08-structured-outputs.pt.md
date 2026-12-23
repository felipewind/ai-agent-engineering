# Saídas estruturadas

**Nível:** Iniciante–Intermediário · **Etapa:** 2. Construir

Texto livre é para humanos. Quando o próximo passo é código — uma escrita no banco, uma interface, outro agente — o modelo deve retornar **dados com schema**, validados antes de qualquer ação. Saídas estruturadas transformam "parsear e rezar" em contrato.

## O contrato

```mermaid
flowchart LR
  S[Schema JSON] --> M[Modelo]
  M --> V{Validar}
  V -- ok --> C[Seu código]
  V -- inválido --> R[Reparar: devolver o erro, repetir com limite]
  R --> M
```

1. **Defina o schema primeiro.** Campos, tipos, enums, obrigatórios vs. opcionais, faixas numéricas. O schema é a especificação; as descrições dos campos são instruções para o modelo.
2. **Peça JSON conforme o schema**, usando o mecanismo de saída estruturada ou de ferramentas do seu provedor quando disponível — ele restringe a geração muito melhor que "por favor responda em JSON".
3. **Valide mesmo assim.** Válido no schema não é o mesmo que verdadeiro: confira se ids existem, se totais fecham, se datas fazem sentido, se valores de enum são permitidos para este usuário.
4. **Repare com limite.** Na falha de validação, devolva o erro específico e repita um número limitado de vezes; depois use um fallback ou escale, em vez de entrar em loop.

## Regras de desenho

| Regra | Por quê |
|---|---|
| Plano vence aninhado | Aninhamento profundo multiplica as formas de ser inválido |
| Enums em vez de strings livres | `status: "pending" \| "paid" \| "failed"` não pode ser grafado errado virando um estado novo |
| Opcional significa "pode faltar" | Não faça o modelo inventar valores para campos obrigatórios que ele não tem como saber; permita `null` com um campo de motivo |
| Um schema por decisão | Um schema gigante para toda tarefa convida contaminação entre campos; divida por passo |
| Versione o schema | Consumidores quebram quando campos mudam; trate como uma API |
| Raciocínio fora dos dados | Se precisar da justificativa, peça em campo ou passo separado, não misturada aos dados |

## Onde se encaixa

- **Argumentos de ferramentas** são saídas estruturadas com efeitos colaterais — veja [Ferramentas e function calling](06-tools-and-function-calling.md).
- **Extração** (notas fiscais, tickets, formulários) é o caso clássico: schema entra, linhas saem, humanos revisam campos de baixa confiança — veja [Humano no loop](05-human-in-the-loop.md).
- **Mensagens entre agentes** precisam de schemas que os dois lados possam validar; protocolos como o [A2A](../protocols/a2a-01-basics.md) padronizam o envelope.

!!! warning "JSON válido, fatos errados"
    Saída estruturada garante a forma, não a verdade. Um `{"total": 41.75, "currency": "USD"}` perfeitamente válido ainda pode ser o total errado na moeda errada. Ancore valores em ferramentas e recuperação, e avalie com casos reais — veja [Avaliando agentes](../quality/01-evaluating-agents.md).

Próxima: [Raciocínio e planejamento](02-reasoning-and-planning.md).

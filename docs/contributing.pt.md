# Contribuindo

Este é um guia open source e neutro quanto a fornecedores. Contribuições de qualquer tamanho são bem-vindas.

## Princípios

- **Neutro:** explique primeiro o padrão de engenharia; mostre código de framework ou provedor apenas como um exemplo.
- **Prático:** problema primeiro, depois diagramas, exemplos curtos e trade-offs.
- **Bilíngue:** toda página tem um arquivo em inglês (`page.md`) e um irmão em português do Brasil (`page.pt.md`).
- **Honesto:** marque tópicos planejados como planejados; nunca crie links para páginas inexistentes.

## Como contribuir

1. Abra uma [issue](https://github.com/felipewind/ai-agent-engineering/issues) para propor um tópico ou reportar um erro.
2. Faça um fork do repositório e crie uma branch.
3. Adicione ou edite páginas em `docs/` e inclua páginas novas em `nav` no `mkdocs.yml` (e o título PT em `nav_translations`).
4. Visualize localmente e verifique erros:

```bash
pip install -r requirements.txt
python scripts/check_docs.py
mkdocs serve
mkdocs build --strict
```

O `check_docs.py` verifica se toda página em inglês tem uma irmã em português (e vice-versa), se todo destino do `nav` existe e se os links internos em Markdown resolvem. O CI roda as mesmas verificações em todo pull request.

5. Abra um pull request descrevendo a mudança.

## Template de página

Páginas novas do guia começam com uma linha de metadados e terminam com ponteiros, para o leitor sempre saber onde está na trilha:

```markdown
# Título da página

**Nível:** Iniciante | Intermediário | Avançado · **Etapa:** 1. Fundamentos | 2. Construir | 3. Arquitetura e protocolos | 4. Qualidade e produção | 5. Laboratórios

Uma ou duas frases: o problema que esta página resolve.

## ...conteúdo: diagrama ou tabela primeiro, depois exemplos curtos e trade-offs...

**Lab:** link para o lab relacionado, quando existir.
**Fontes:** artigos, especificações ou livros em que a página se baseia.
Próxima: link para a próxima página da trilha.
```

Dicas e slides são material de Referência: resumem uma página do guia, não a substituem. Planos internos e o guia de estilo visual ficam no repositório, mas fora da navegação pública.

## Licença

Código e texto são distribuídos sob a [Licença MIT](https://github.com/felipewind/ai-agent-engineering/blob/main/LICENSE).

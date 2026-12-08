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
pip install mkdocs-material mkdocs-static-i18n
mkdocs serve
mkdocs build --strict
```

5. Abra um pull request descrevendo a mudança.

## Licença

Código e texto são distribuídos sob a [Licença MIT](https://github.com/felipewind/ai-agent-engineering/blob/main/LICENSE).

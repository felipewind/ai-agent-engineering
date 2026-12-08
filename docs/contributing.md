# Contributing

This is an open-source, vendor-neutral guide. Contributions of any size are welcome.

## Principles

- **Vendor-neutral:** explain the engineering pattern first; show framework or provider code only as one example.
- **Practical:** problem first, then diagrams, short examples and trade-offs.
- **Bilingual:** every page has an English file (`page.md`) and a Brazilian Portuguese sibling (`page.pt.md`).
- **Honest:** mark planned topics as planned; never link to pages that do not exist.

## How to contribute

1. Open an [issue](https://github.com/felipewind/ai-agent-engineering/issues) to propose a topic or report a mistake.
2. Fork the repository and create a branch.
3. Add or edit pages under `docs/`, and add new pages to `nav` in `mkdocs.yml` (plus the PT title in `nav_translations`).
4. Preview locally and check for errors:

```bash
pip install mkdocs-material mkdocs-static-i18n
mkdocs serve
mkdocs build --strict
```

5. Open a pull request describing the change.

## License

Code samples and text are released under the [MIT License](https://github.com/felipewind/ai-agent-engineering/blob/main/LICENSE).

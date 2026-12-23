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
pip install -r requirements.txt
python scripts/check_docs.py
mkdocs serve
mkdocs build --strict
```

`check_docs.py` verifies that every English page has a Portuguese sibling (and vice versa), that every `nav` target exists, and that internal Markdown links resolve. CI runs the same checks on every pull request.

5. Open a pull request describing the change.

## Page template

New guide pages start with a metadata line and end with pointers, so readers always know where they are in the path:

```markdown
# Page title

**Level:** Beginner | Intermediate | Advanced · **Stage:** 1. Foundations | 2. Build | 3. Architecture and protocols | 4. Quality and production | 5. Labs

One or two sentences: the problem this page solves.

## ...content: diagram or table first, then short examples and trade-offs...

**Lab:** link to the related lab, when one exists.
**Sources:** papers, specs or books the page is based on.
Next: link to the next page in the learning path.
```

Tips and slide decks are Reference material: they summarize a guide page, they do not replace it. Internal plans and the visual style guide stay in the repository but out of the public navigation.

## License

Code samples and text are released under the [MIT License](https://github.com/felipewind/ai-agent-engineering/blob/main/LICENSE).

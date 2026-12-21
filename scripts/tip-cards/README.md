# Tip cards

Each tip has a shareable 1080×1350 card (EN + PT-BR) rendered from HTML, so it stays editable and consistent.

## How to make a new tip card

1. Copy `tip-02-reasoning-patterns.py` to `tip-NN-<slug>.py` and edit the `T` dictionary (title, subtitle, cards, footer) for `en` and `pt`.
2. Generate and render (Playwright + Chromium):

   ```bash
   cd scripts/tip-cards && mkdir -p out
   python3 tip-NN-<slug>.py en && python3 tip-NN-<slug>.py pt
   node render.js 2          # 2 = retina scale
   ```

3. Copy `out/en.jpg` and `out/pt.jpg` to `docs/assets/img/tip-NN-<slug>.{en,pt}.jpg`.
4. Add `docs/tips/NN-<slug>.md` and `.pt.md` (image + short cards + key takeaway) and a nav entry in `mkdocs.yml`.

## Style rules (same as tip 1)

- Dark navy title pill, one-line subtitle, one highlighted sentence.
- One colored panel per concept, each with a mini flow diagram.
- A bottom "i" box with the key takeaway.
- Source of facts: the guide pages, not new claims.

---

# Cards de dicas (PT-BR)

Cada dica tem um card 1080×1350 (EN + PT-BR) gerado a partir de HTML. Para criar um novo: copie o script `tip-02-reasoning-patterns.py`, edite o dicionário `T`, rode os comandos acima, copie as imagens para `docs/assets/img/` e crie as páginas `docs/tips/NN-<slug>.md` e `.pt.md`.

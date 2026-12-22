# Instructions for agents

This repository is the Glass design system. It has two uses.

**Using it to reskin or build an app:** read `SKILL.md` and follow it. You need nothing else in this file.

**Changing the system itself:**
- `css/glass.tokens.css` (values) and `css/ui.components.css` (components) are the source of truth. If a document disagrees with them, fix the document.
- No colour, radius or shadow literal goes in `ui.components.css`. Add a token to `glass.tokens.css` and to `_template.tokens.css`.
- `examples/` and `tokens.json` are generated. Do not edit them by hand: edit `canvas/*.dc.html` or the CSS, then run `python3 tools/build.py`.
- Before committing run the checks:
  ```
  python3 scripts/audit.py css
  python3 scripts/audit.py --tokens css/glass.tokens.css
  python3 scripts/audit.py --tokens css/_template.tokens.css
  python3 tools/build.py --check
  ```
- A visual change needs a look in a browser, in dark and in light. Say what you did not check.
- Write commit messages and documents in English.

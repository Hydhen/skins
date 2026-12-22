---
name: glass-design-system
description: Reskin or build an app interface in the Glass look (thin lit glass, dark or light, five accents, three densities). Use when asked for the glass theme, a glass reskin, or a new theme based on its model.
---

# Glass reskin

Apply the Glass design system to an existing app, or build a new screen with it. A reskin changes the look only: never behaviour, copy, routes, data, ids or test hooks.

## Read
1. `SPEC.md`: the look, the rules, the four settings, known limits. Always read it.
2. `references/reskin-protocol.md`: the eight steps with exit tests. Read before changing an existing app.
3. As needed: `references/mapping.md` (what replaces what), `references/components.md` (markup), `references/scenarios.md` (full screens), `references/new-theme.md` (a different look on the same model).

Load only what the step needs. `examples/*.html` are long; search them for a class name instead of reading them whole.

## Install in the app
Copy `css/glass.tokens.css` and `css/ui.components.css` into the repo unchanged, load them in that order after the app's base styles, and set the attributes on the root element:

```html
<html data-theme="glass" data-mode="dark" data-accent="sky" data-density="default" data-intensity="balanced">
```

Put app-specific additions in a separate file that uses `var(--ui-*)`.

## Work
Follow the protocol in order. Choose the surface by the first match: passes over the page, float; region of the screen, panel; joined by lines, node; groups facts, card; repeats, item or table; takes input, field; quoted, inset; otherwise flat.

## Check
- `python3 scripts/audit.py <src>`: colour literals, double top lines, misplaced blur, nested surfaces. Read-only. A line containing `audit-ok` is skipped; add a reason beside it.
- `python3 scripts/contrast.py --mode dark --accent "R G B" --tint "R G B" --ink "#hex"`: for any accent not shipped here.
- `python3 scripts/audit.py --tokens <file>`: for a new theme.
- Look at every screen in a browser, in ready, empty, loading and failed states. If you cannot, say so.

## Report
Settings chosen and why, what changed, parts with no match, and what was not checked.

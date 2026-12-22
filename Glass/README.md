# Glass design system

Thin, lit glass for app interfaces: two CSS files, dark and light, five accents, three densities. No build step, no JavaScript.

![People directory in dark mode with the sky accent](docs/people-dark.png)
![Ticket explorer in light mode with the sky accent](docs/tickets-light.png)

## Quick start

Copy `css/glass.tokens.css` and `css/ui.components.css` into your app, then:

```html
<html data-theme="glass" data-mode="dark" data-accent="sky">
  <link rel="stylesheet" href="glass.tokens.css">
  <link rel="stylesheet" href="ui.components.css">
  <section class="ui-panel">
    <header class="ui-panel-head"><h2 class="ui-h2">Hello</h2></header>
    <div class="ui-panel-body"><button type="button" class="ui-btn ui-btn--primary">Save</button></div>
  </section>
</html>
```

The settings are in `SPEC.md`, section 3, and the markup of each part in `references/components.md`.

## What is inside

For people: open any file in `examples/` in a browser, or the "Glass design bible" canvas.
For agents: start at `SKILL.md`. In a repo, point `AGENTS.md` or `CLAUDE.md` to it: "For any interface work, follow design/glass/SKILL.md."

| Path | What |
|---|---|
| `SPEC.md` | The look, rules, settings, limits |
| `css/glass.tokens.css` | Every value, and the four settings |
| `css/ui.components.css` | Components, shared by all themes |
| `css/_template.tokens.css` | A plain working theme to start another look from |
| `tokens.json` | The same values as data, one block per setting |
| `references/` | Reskin protocol, mapping, components, use cases, new themes |
| `scripts/` | Audit and contrast checks. Python 3, no dependencies |
| `examples/` | Components and six full screens as plain HTML. Buttons in them are static. Generated |
| `canvas/` | Source of the 20 boards |
| `tools/build.py` | Rebuilds `examples/` and `tokens.json` |

The main design decisions are at the end of `references/mapping.md`.

## Use it in Claude Code

Copy this folder as a personal skill, and it is available in every project:

```
git clone https://github.com/Hydhen/skins.git
mkdir -p ~/.claude/skills
cp -r skins/Glass ~/.claude/skills/glass-design-system
```

Then ask for "the glass theme" in any app.

## Licence

[MIT](../LICENSE).

## Credits

IBM Plex is under the SIL Open Font License and is not included here. The pages in `examples/` load it from Google Fonts, so opening them contacts Google; the CSS itself loads nothing. The check icon in `.ui-steps` is an outline from DejaVu Sans Mono.

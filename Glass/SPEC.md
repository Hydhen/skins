# Glass: specification

Single source of truth: `css/glass.tokens.css` (values) and `css/ui.components.css` (components).
If this text and the CSS disagree, the CSS wins. `examples/` holds working markup for every part.

## 1. The look

Thin, lit glass on a flat page. Light comes from the top left. Two levels of depth in the page, one level above it, and everything that carries data stays flat.

| Level | Class | Fill | Edge | Radius | Blur |
|---|---|---|---|---|---|
| Page | `[data-theme]` | flat `--ui-bg`, no gradient | none | 0 | no |
| 1 Panel | `.ui-panel` | solid | gradient on the border box, floor 22% | 14 | no |
| 2 Card | `.ui-card` | translucent gloss | masked ring on `::before`, floor 14% | 12 | 14 px |
| 2 Node | `.ui-node` | as card, accent tint when selected | as card | 12 | 14 px |
| 3 Floating | `.ui-float` | translucent, over `.ui-scrim` for dialogs | gradient on the border box | 18 (menu and toast 13) | 20 px |
| Flat | rows, fields, insets | faint or none | hairline | 9 to 10, tags 6, pills round | never |

## 2. Rules

MUST
1. Colours, radii and shadows come from `--ui-*` tokens. No literals in components.
2. The panel fill stays solid. Its edge is painted under it; a translucent fill would show the gradient. Need translucency? Use the card recipe.
3. One top line. A bordered part has a brighter `border-top-color` and no `inset 0 1px 0` highlight. Cards and nodes are the exception: their ring and highlight share the same pixel.
4. Edge floors never drop: 22% on panels, 14% on cards. Large panels lose two corners otherwise.
5. One `.ui-btn--primary` per view. An open dialog counts as its own view.
6. State is a word plus a colour. Severity also carries rank bars.
7. Every control has a visible focus ring and a name. Icon-only buttons have `aria-label`.
8. Titles are weight 600, sentence case, with no divider under them.
9. Text reaches 4.5:1. The shipped combinations do; run `scripts/contrast.py` for a new accent.

MUST NOT
1. Put a panel in a panel or a card in a card.
2. Put `backdrop-filter` on rows, chips or fields.
3. Add a page gradient, or a glow behind a panel.
4. Use uppercase, letter-spaced section labels.
5. Go below 11 px.

## 3. Configuration

Four independent attributes, all on the same element as `data-theme="glass"`, normally `<html>`.

| Attribute | Values (first = default) | Changes |
|---|---|---|
| `data-mode` | `dark` `light` | Page, text, edges. Light is frosted white: light stays white, edges become ink |
| `data-accent` | `sky` `violet` `rose` `amber` `mint` | Accent, its tint, its ink. Amber moves warn to yellow, mint moves success to lime |
| `data-density` | `default` `compact` `comfortable` | Heights, padding, type size |
| `data-intensity` | `balanced` `subtle` `strong` | Glow, edge ends, halo, shadow. Never the floors |

Choosing without instructions:
- Mode: keep the app's current one. New app: `dark`.
- Accent: nearest to the app's brand hue. `rose` is close to danger, so avoid it where deletions are frequent.
- Density: `compact` when the main screen is a table of 30 rows or more used with a mouse, `comfortable` for long forms and occasional use.
- Intensity: `subtle` for all-day tools and weak GPUs, `strong` for a demo or a single focal screen.

A nested `data-theme="glass"` element starts again from the defaults: repeat every attribute you want there.
Touch (`pointer: coarse`) raises controls to 44 px whatever the density; for a checkbox, radio or switch the target is its whole `.ui-check` label. `prefers-contrast`, `prefers-reduced-transparency`, `prefers-reduced-motion` and forced colours are handled in the CSS.

## 4. Type

IBM Plex Sans 300, 400, 500, 600 and IBM Plex Mono 400, 500. Bundle them; do not rely on a CDN in a desktop app.
300 body and cells (400 in light), 400 controls and values, 500 active tab and buttons, 600 titles.
Mono is for machine values: ids, counts, times, code, tags.

## 5. Layout

- Shell: page padding 16, gap `--ui-gap`, side navigation 190 to 212 wide, then one to three panels.
- Use a wrapping flex row (`flex: 1 1 <basis>`) so panels stack on narrow windows.
- Wrap a wide table in `.ui-table-wrap`; it scrolls inside its panel.
- A dialog is `.ui-scrim > .ui-float.ui-dialog`. The app supplies the focus trap, Escape and focus return.

## 6. Known limits

- Field borders measure about 2:1 against the panel (dark 1.9, light 2.1). The label, fill and focus ring identify the field. `prefers-contrast: more` raises them. If your policy requires 3:1 at all times, set `--ui-control-border` to `rgb(var(--ui-line) / .55)`.
- Contrast was computed from token values at the text band, not sampled from photographs of a screen.
- Rendered in Chromium only. Check ring masks, half-pixel borders and blur in Safari and Firefox.
- `.5px` borders round to 1 px on some 1x displays.
- CSS needs `color-mix()`, `mask-composite`, individual transforms and space-separated `rgb()`: Chrome 120+, Safari 16.4+, Firefox 121+ is a safe floor, to confirm for your targets.

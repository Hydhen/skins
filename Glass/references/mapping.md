# Mapping

Look up the role a part plays, not its old name.

| You find | Use | Notes |
|---|---|---|
| App shell | `data-theme` on the root | Page colour, type, tokens |
| Sidebar, column, main pane | `.ui-panel` | Remove its old border and shadow |
| Pane header | `.ui-panel-head` + `.ui-h2` | No divider below |
| Box, tile, widget in a pane | `.ui-card` | Already in a card? Use a heading |
| Org chart or workflow box | `.ui-node`, `.ui-edge` | `.is-selected`; `.is-solid` on the path to it |
| Table, data grid | `.ui-table` in `.ui-table-wrap` | `aria-selected` on the row, `.is-num` on numbers, `.ui-table--prose` when cells wrap |
| Feed, inbox, listbox | `.ui-list > li > .ui-item` | `aria-current="true"` on the selection |
| Definition list, metadata | `.ui-kv` | Write "Not set", not a dash |
| Submit, call to action | `.ui-btn .ui-btn--primary` | One per view |
| Default, outline, secondary | `.ui-btn` | They merge into one |
| Link button, subtle | `.ui-btn .ui-btn--ghost` | Dismissals, toolbars |
| Destructive | `.ui-btn .ui-btn--danger` | Confirm in a dialog |
| Icon button | `.ui-btn .ui-btn--icon` | `aria-label` required |
| Text, select, textarea | `.ui-field > .ui-label + .ui-input` | `aria-invalid` + `.ui-hint.is-danger` |
| Checkbox, radio, switch | `.ui-check > input` | Switch is `type=checkbox role=switch` |
| Settings line | `.ui-formrow` | Label and help left, control right |
| Main menu | `.ui-nav > .ui-nav-item` | `aria-current="page"` |
| Tabs heading a panel | `.ui-tabs > .ui-tab` | `aria-selected` |
| View switch | `.ui-seg > button` | `aria-pressed` |
| Pill showing state | `.ui-status .is-success/warn/danger/info/neutral` | Keep the word |
| Pill showing rank | `.ui-sev .ui-sev--critical/high/medium` | Plain `.ui-sev` is low |
| Pill showing category | `.ui-tag` | Read-only |
| Count | `.ui-badge` | |
| Pill that filters | `.ui-chip` | Button with `aria-pressed` |
| Name that opens a record | `.ui-pill` | Accent, truncates |
| Modal, sheet, drawer | `.ui-scrim > .ui-float.ui-dialog` | Keep the existing focus trap |
| Dropdown, context menu | `.ui-float.ui-menu` | Rows are `.ui-nav-item` |
| Snackbar | `.ui-float.ui-toast` | `role=status`, Undo, 7 s |
| Banner, callout | `.ui-alert .is-*` | Cause, then the way out |
| Chat | `.ui-msg`, `.ui-msg--me`, `.ui-composer` | Agents: `.ui-avatar--agent` and an AGENT tag |
| Tool calls, job log | `details.ui-run` + `.ui-timeline` | Summary states the result |

## Names used in earlier versions

| Older | Now |
|---|---|
| `.glass-panel`, `.glass`, `.glass-tl` | `.ui-panel` |
| `.glass-card`, `.card2` | `.ui-card` |
| `.glass-node`, `.graph-link` | `.ui-node`, `.ui-edge` |
| `.pill` as a manager link / as a dialog chip | `.ui-pill` / `.ui-chip` |
| `.chip` as a filter / as a ticket status | `.ui-chip` / `.ui-status` |
| `.sq`, `.ibtn`, `.sq-pin` | `.ui-btn--icon`, pin uses `aria-pressed` |
| `.btn` | `.ui-btn` |
| `.lift`, `.inset` | `.ui-input`, `.ui-inset` |
| `.it`, `.it-sel` | `.ui-item`, `[aria-current="true"]` |
| `.seg` with `.tab`, `.tab-on` | `.ui-seg > button[aria-pressed]` |
| `.tab[aria-selected]` | `.ui-tab[aria-selected]` |
| `.gh`, `.sec`, `.exp` | `.ui-group` |
| `.key` | `.ui-mono.ui-dim` |
| `--accent` | `--ui-accent-rgb` (channels) or `--ui-accent` |
| `--panel-*`, `--card-*`, `--chip-*`, `--pill-*` | same with the `--ui-` prefix |

Upgrading an earlier build: load both sheets, rename classes, then delete the old `tokens.css` and `recipes.css`. The default configuration keeps its panel, card, node and pill values.

## Design decisions

No inner top line on panels, 22% floor, sentence case, 10 px row radius. Also covered: dialog, scrim, form cards, flat fields, segmented control, pinned toggle, solid primary button, danger, severity, light mode, accents, densities, intensities, agent parts. Type floor raised from 10 to 11 px.

# Making another theme from this model

Glass is one set of values. `ui.components.css` is shared and contains no colour, so a new look is a new token file.

1. Copy `css/_template.tokens.css` to `css/<name>.tokens.css` and rename the selector.
2. Fill the values. Keep every name: `python3 scripts/audit.py --tokens css/<name>.tokens.css` lists what is missing.
3. Keep the value types:
   - `*-rgb`: three channels, `143 208 255`
   - `*-glare`, `*-gloss`, `*-edge`, `*-fill` of chip, pill, primary and node: images. A flat colour is `linear-gradient(red, red)`
   - `--ui-panel-fill`, `--ui-float-fill`: plain colours
   - `*-shadow`: a shadow list or `0 0 #0000`
   - `*-blur`: a filter or `none`
4. Decorations a theme alone needs (bevels, scanlines, clipped corners) go at the end of its token file, scoped by `[data-theme="<name>"]`.
5. Support the axes that make sense and say which are ignored. Density needs no work if you keep the density block.
6. Run the contrast script and the acceptance checklist in `reskin-protocol.md` step 7.

If an existing theme has its values under other token names, match them by role: `--bg` to `--ui-bg`, `--panel` to `--ui-panel-fill`, `--line` to the edges and dividers, `--muted` to `--ui-dim`, `--accent` to `--ui-accent-rgb`, `--accent-ink` to `--ui-accent-ink`.

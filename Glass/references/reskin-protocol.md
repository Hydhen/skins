# Reskin protocol

A reskin changes how an app looks. It does not change behaviour, copy, routes, data, ids or test hooks.
Work in this order. Do not start a step before the previous one's exit test passes.

## 1. Look before touching
Run the app. Record: screens; theme mechanism (attribute, class, provider, Tailwind config); component library; shared components; font loading. Run `python3 scripts/audit.py <src>` for the literals. Screenshot each screen.
**Exit:** an inventory naming every screen and shared component.
If the app cannot run, say so now and continue from code, marking every visual check as not done.

## 2. Choose the configuration
Take mode, accent, density, intensity from the request; else use the defaults in SPEC.md section 3. State the choice in one line.
**Exit:** the attributes are on the root element before first paint and survive a reload.
Follow the app's own theme switch if it has one. Do not add a second mechanism.

## 3. Install
Order: app base styles, `glass.tokens.css`, `ui.components.css`. Bundle fonts.
- Tailwind: keep it for layout. Map theme colours to the variables, for example `accent: 'rgb(var(--ui-accent-rgb) / <alpha-value>)'`.
- CSS-in-JS or a component library: point its theme object at `var(--ui-*)`; add `ui-*` classes in the wrappers.
- CSS modules: compose the global classes, or copy the declarations while keeping the tokens.
- Shadow DOM: custom properties pass through, classes do not. Import the component sheet inside.
**Exit:** a bare `<section class="ui-panel">` shows a lit edge on all four corners.

## 4. Map, then replace
Fill a row per shared component using `mapping.md`. Restyle the shared component, not its uses. Keep props, handlers, ids, text and DOM order unless a class needs a wrapper.
**Exit:** every component has a row. Unmatched ones are listed with the token recipe you used.

## 5. Assign the levels
First match wins: passes over the page -> float. Region of the screen -> panel. Joined to others by lines -> node. Groups facts in a region -> card. Repeats many times -> item or table. Takes input -> field. Quoted -> inset or code. Otherwise flat, no class.
**Exit:** `audit.py` reports no nested panels or cards. It reads markup only, so check composed components by eye.

## 6. Remove the leftovers
Delete replaced styles. Run `audit.py` again.
**Exit:** zero colour literals outside token files, or a written reason for each (brand logos, chart palettes, user content).

## 7. Check every state
Per screen: ready, empty, loading, failed. Per control: hover, focus by keyboard, disabled, busy. Then long names, 390 px wide, light mode, compact.
**Exit:** seen in a browser. Run the app's own type-check, lint and tests; update snapshots only for visual reasons.

## 8. Report
Configuration chosen; what changed; parts with no match; what was not checked and why. Never claim a visual check that was not made.

## When to stop and ask
- The request conflicts with a MUST in SPEC.md, such as a page gradient.
- Reaching contrast would change a fixed brand colour.
- A screen can only fit by removing content.

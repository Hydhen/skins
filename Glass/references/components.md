# Components

Minimal markup. Full pages are in `examples/`. Icons are 24-unit stroke SVGs with class `ui-icon` and `aria-hidden="true"`.

## Panel with a card
```html
<section class="ui-panel">
  <header class="ui-panel-head"><h2 class="ui-h2">Details</h2><span class="ui-status is-success ui-push">Enabled</span></header>
  <div class="ui-panel-body">
    <div class="ui-card"><h3 class="ui-h2">Security</h3>
      <dl class="ui-kv"><dt>MFA</dt><dd>On</dd><dt>Office</dt><dd class="ui-dim">Not set</dd></dl></div>
  </div>
</section>
```

## Buttons
```html
<button type="button" class="ui-btn ui-btn--primary">Save</button>
<button type="button" class="ui-btn">Export</button>
<button type="button" class="ui-btn ui-btn--ghost">Cancel</button>
<button type="button" class="ui-btn ui-btn--danger">Revoke</button>
<button type="button" class="ui-btn ui-btn--icon" aria-label="Pin" aria-pressed="true"><svg class="ui-icon">...</svg></button>
```
Busy: `aria-busy="true"`, a `.ui-spinner` before the label, and block repeat clicks in code. Labels are verbs. Group in `.ui-btns`; `.ui-push` sends an item to the end.

## Field
```html
<label class="ui-field"><span class="ui-label">Callback URL</span>
  <input class="ui-input" aria-invalid="true" aria-describedby="e1">
  <span class="ui-hint is-danger" id="e1">Use https. Plain http is refused.</span></label>
```
Hint, warning and error share one line. Search: `.ui-input-wrap > svg + input`. Setting line: `.ui-formrow > div + control`.

## Choice
```html
<label class="ui-check"><input type="checkbox">Send alerts</label>
<label class="ui-check"><input type="checkbox" role="switch" checked>Auto sync</label>
```
A switch applies at once; a checkbox waits for Save.

## Table
```html
<div class="ui-table-wrap"><table class="ui-table">
  <thead><tr><th scope="col" style="width:70%">Name</th><th scope="col" class="is-num" style="width:30%">Accounts</th></tr></thead>
  <tbody><tr aria-selected="true"><th scope="row">Alex Martin</th><td class="is-num">2</td></tr></tbody>
</table></div>
```
Layout is fixed: give each header cell a width. A state column needs about 130 px. In a grid with selectable rows use `role="grid"` so `aria-selected` is announced.

## List, tabs, navigation, segmented control
```html
<ul class="ui-list"><li><button type="button" class="ui-item" aria-current="true">...</button></li></ul>
<div class="ui-tabs" role="tablist"><button class="ui-tab" role="tab" aria-selected="true">People</button></div>
<nav class="ui-nav"><a class="ui-nav-item" aria-current="page" href="/people">People</a></nav>
<div class="ui-seg" role="group" aria-label="View"><button type="button" aria-pressed="true">List</button></div>
```

## State and category
```html
<span class="ui-status is-warn">Expires soon</span>  <span class="ui-status is-neutral is-hollow">Draft</span>
<span class="ui-sev ui-sev--high">High</span>  <span class="ui-tag">GCP</span>  <span class="ui-badge">12</span>
<a class="ui-pill" href="...">Charlie Martin</a>  <button type="button" class="ui-chip" aria-pressed="false">Managers</button>
<span class="ui-avatar" style="--c: var(--ui-av-3)">CM</span>
```

## Feedback
```html
<div class="ui-alert is-danger" role="alert"><svg class="ui-icon">...</svg><div><b>Sync stopped</b><p class="ui-dim">Replace the token to resume.</p></div></div>
<div class="ui-float ui-toast" role="status"><span>Moved to Resolved</span><button type="button" class="ui-btn ui-push">Undo</button></div>
<div class="ui-empty"><b class="ui-h2">No connections yet</b><p>Add a provider to start.</p></div>
<div class="ui-skeleton" style="width:60%"></div>
```

## Dialog
```html
<div class="ui-scrim"><div class="ui-float ui-dialog" role="dialog" aria-modal="true" aria-labelledby="t">
  <header><h2 class="ui-h2" id="t">Revoke prod-deploy?</h2></header>
  <div><p>3 pipelines stop deploying at once.</p></div>
  <footer><button type="button" class="ui-btn ui-btn--ghost ui-push">Cancel</button><button type="button" class="ui-btn ui-btn--danger">Revoke token</button></footer>
</div></div>
```
`.ui-scrim` is absolute: its parent must be positioned, or set `position: fixed` for the whole window. Name the consequence; the button repeats the title's verb.

## Graph
Place `.ui-node` with absolute coordinates over an SVG whose paths are `.ui-edge`. Add `.is-solid` to the path that leads to the `.is-selected` node.

## Agents
```html
<div class="ui-msg"><span class="ui-avatar ui-avatar--agent">DB</span><div>
  <div class="ui-row"><b class="ui-h2">Database agent</b><span class="ui-tag">AGENT</span></div>
  <details class="ui-run"><summary>Compared 3 query plans</summary><ol class="ui-timeline"><li class="is-success">Read slow query log</li></ol></details>
  <p>...</p></div></div>
```
Approval is a `.ui-card` in the thread: the object, the consequence, then a primary button that says what happens. Show what the agent may read, write and must ask for next to the composer, with a way to stop it.

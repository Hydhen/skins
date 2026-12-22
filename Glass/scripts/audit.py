#!/usr/bin/env python3
"""Audit a codebase for what a reskin leaves behind. Standard library only, read-only.
  python3 audit.py SRC [--max 200]        colour literals, double top lines, misplaced blur, nested surfaces
  python3 audit.py --tokens FILE.css      tokens a theme file is missing
Token files (*.tokens.css) hold the values, so their literals are not reported.
Exit code 1 when something is found, or when there was nothing to scan."""
import re, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent.parent
EXT = {'.css','.scss','.sass','.less','.html','.vue','.svelte','.jsx','.tsx','.js','.ts','.astro'}
SKIP = {'node_modules','dist','build','.git','vendor','coverage','.next','target'}
COLOR = re.compile(r'#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b(?![\w-])|\b(?:rgba?|hsla?|oklch|oklab)\(\s*[\d.]')
TOP = re.compile(r'inset\s+0\s+1px\s+0\b')
BLUR = re.compile(r'([^{}]*)\{[^{}]*backdrop-filter\s*:(?!\s*none)[^{}]*\}')
MASK = re.compile(r'(?:-webkit-)?mask(?:-image)?\s*:[^;}]*')   # a mask uses black for shape, not for colour
GLASS = re.compile(r'\.ui-(?:card|node|float|scrim)\b')          # the surfaces that may blur
TAG = re.compile(r'<(/?)([a-zA-Z][\w.-]*)((?:"[^"]*"|\'[^\']*\'|\{[^{}]*\}|[^>"\'{])*?)(/?)>', re.S)
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr','path','circle','rect','line','ellipse','polygon','polyline','stop','use'}

def nested(text):
    stack, out = [], []
    for m in TAG.finditer(text):
        close, name, attrs, selfc = m.groups()
        if close:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == name: del stack[i:]; break
            continue
        c = re.search(r'class(?:Name)?\s*=\s*\{?["\'`]([^"\'`]*)', attrs)
        cls = set(c.group(1).split()) if c else set()
        kind = next((k for k in ('ui-panel', 'ui-card') if k in cls), None)
        reset = 'ui-scrim' in cls
        if kind:
            for n, k, r in reversed(stack):
                if r: break
                if k == kind: out.append((text.count('\n', 0, m.start()) + 1, f'{kind} inside {kind}')); break
        if not selfc and name.lower() not in VOID: stack.append((name, kind, reset))
    return out

def scan(root, cap):
    found = []
    files = [root] if root.is_file() else sorted(p for p in root.rglob('*') if p.is_file() and p.suffix in EXT and not SKIP & set(p.relative_to(root).parts[:-1]))
    files = [f for f in files if '.min.' not in f.name]
    if not files: sys.exit(f'Nothing to scan in {root}: no source files found.')
    themes = sum(f.name.endswith('.tokens.css') for f in files)
    for f in files:
        if f.name.endswith('.tokens.css'): continue
        own = f.name == 'ui.components.css'
        t = f.read_text(encoding='utf-8', errors='ignore')
        for i, line in enumerate(t.split('\n'), 1):
            if 'audit-ok' in line: continue
            if own: line = MASK.sub('', line)
            for m in COLOR.finditer(line):
                if re.search(r'(?:href|url\(|id|for)=?["\'(]*$', line[:m.start()]): continue
                if re.fullmatch(r'#\d{3,4}', m.group()) and not re.search(r'[:,(]\s*$|["\']$', line[:m.start()]): continue  # ticket numbers
                found.append(('literal', f, i, line[max(0, m.start()-30):m.end()+20].strip()))
            if TOP.search(line): found.append(('double-top-line', f, i, line.strip()[:90]))
        for m in BLUR.finditer(t):
            sel = m.group(1).strip().split('\n')[-1]
            if own and all(GLASS.search(s) for s in sel.split(',')): continue
            found.append(('blur', f, t.count('\n', 0, m.start(1) + len(m.group(1))) + 1, sel[:90] + ' (only cards and floating surfaces blur)'))
        for i, msg in nested(t): found.append(('nested', f, i, msg))
    for k, f, i, msg in found[:cap]: print(f'{k:16} {f}:{i}  {msg}')
    if len(found) > cap: print(f'... {len(found) - cap} more')
    counts = {}
    for k, *_ in found: counts[k] = counts.get(k, 0) + 1
    print(f'{len(files) - themes} files scanned, {themes} token files skipped. ' + (', '.join(f'{k}: {n}' for k, n in counts.items()) or 'Nothing found.'))
    print('Markup nesting is read per file. Components composed at runtime need a look in the browser.')
    return bool(found)

def tokens(path):
    names = lambda t: set(re.findall(r'(--ui-[\w-]+)\s*:', t))
    used = set(re.findall(r'var\((--ui-[\w-]+)', (HERE / 'css/ui.components.css').read_text(encoding='utf-8')))
    own = path.read_text(encoding='utf-8'); have = names(own); need = used | set(re.findall(r'var\((--ui-[\w-]+)', own))
    miss = sorted(need - have)
    print('Missing: ' + ', '.join(miss) if miss else f'Complete: all {len(need)} tokens in use are defined.')
    return bool(miss)

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'): print(__doc__); sys.exit(0)
    if a[0] == '--tokens': sys.exit(tokens(pathlib.Path(a[1])))
    cap = int(a[a.index('--max') + 1]) if '--max' in a else 200
    p = pathlib.Path(a[0])
    if not p.exists(): sys.exit(f'No such path: {p}')
    sys.exit(scan(p, cap))

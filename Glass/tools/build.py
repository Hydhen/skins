#!/usr/bin/env python3
"""Rebuild examples/*.html and tokens.json from canvas/ and css/.
  python3 tools/build.py           write the files
  python3 tools/build.py --check   write nothing, fail if they are out of date
  python3 tools/build.py --shots   also save a picture of each example in dist/
Needs Playwright: pip install playwright && playwright install chromium"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
CHECK, SHOTS = '--check' in sys.argv, '--shots' in sys.argv
if '-h' in sys.argv or '--help' in sys.argv: print(__doc__); sys.exit(0)
from playwright.sync_api import sync_playwright

# A small stand-in for the canvas runtime: holes, sc-for, sc-if and event handlers.
RUNTIME = r'''
class DCLogic{constructor(p){this.props=p||{};this.state={}}setState(){}forceUpdate(){}}
const get=(c,p)=>p.trim().split('.').reduce((a,k)=>a==null?a:a[k],c);
function inst(n,c,out){
 if(n.nodeType==3){out.append(n.data.replace(/\{\{(.*?)\}\}/g,(m,p)=>get(c,p)??''));return}
 if(n.nodeType!=1)return;const t=n.localName;
 if(t=='sc-for'){get(c,n.getAttribute('list').slice(2,-2)).forEach((x,i)=>{const d={...c,[n.getAttribute('as')]:x,$index:i};n.childNodes.forEach(k=>inst(k,d,out))});return}
 if(t=='sc-if'){if(get(c,n.getAttribute('value').slice(2,-2)))n.childNodes.forEach(k=>inst(k,c,out));return}
 if(t=='helmet')return;
 const e=n.cloneNode(false);
 for(const a of [...e.attributes]){const w=a.value.match(/^\{\{(.*)\}\}$/);
  if(w){const v=get(c,w[1]);if(typeof v=='function'||v===false||v==null)e.removeAttribute(a.name);else e.setAttribute(a.name,v===true?'':v)}
  else if(a.value.includes('{{'))e.setAttribute(a.name,a.value.replace(/\{\{(.*?)\}\}/g,(m,p)=>get(c,p)??''))}
 n.childNodes.forEach(k=>inst(k,c,e));out.append(e)}
'''
PAGE = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&amp;family=IBM+Plex+Sans:wght@300;400;500;600&amp;display=swap">
<link rel="stylesheet" href="../css/glass.tokens.css">
<link rel="stylesheet" href="../css/ui.components.css">
<style>body{margin:0}</style>
</head>
<body>
%s
</body>
</html>
'''

def board(browser, path):
    page, errors = browser.new_page(), []          # a fresh tab: scripts from the last board would clash
    page.on('pageerror', lambda e: errors.append(str(e)))
    src = path.read_text(encoding='utf-8')
    body = re.search(r'<x-dc>(.*?)</x-dc>', src, re.S).group(1)
    m = re.search(r"data-dc-script[^>]*?(?:data-props='(.*?)')?\s*>(.*?)</script>", src, re.S)
    props = {k: v.get('default') for k, v in json.loads(m.group(1) or '{}').items() if not k.startswith('$')}
    page.set_content(f'<template id="t">{body}</template><div id="o"></div><script>{RUNTIME}{m.group(2)};'
                     f'const c=new Component({json.dumps(props)}).renderVals(),o=document.getElementById("o");'
                     'document.getElementById("t").content.childNodes.forEach(k=>inst(k,c,o))</script>')
    out = page.evaluate("document.getElementById('o').innerHTML").strip()
    page.close()
    if errors or len(out) < 500: sys.exit(f'{path.name} did not render: {errors or "empty result"}')
    return re.sub(r'min-height: \d{3,4}px; padding', 'min-height: 100vh; padding', out, count=1)

def tokens():
    css = re.sub(r'/\*.*?\*/', '', (ROOT / 'css/glass.tokens.css').read_text(encoding='utf-8'), flags=re.S).split('@media')[0]
    data = {'theme': 'glass', 'note': 'Generated from css/glass.tokens.css. Values may reference other tokens with var().',
            'attributes': {'data-mode': ['dark', 'light'], 'data-accent': ['sky', 'violet', 'rose', 'amber', 'mint'],
                           'data-density': ['default', 'compact', 'comfortable'], 'data-intensity': ['balanced', 'subtle', 'strong']},
            'base': {}, 'overrides': {}}
    for sel, body in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
        key = ','.join(f'{a}={v}' for a, v in re.findall(r'data-(mode|accent|density|intensity)="(\w+)"', sel))
        vals = {n: ' '.join(v.split()) for n, v in re.findall(r'(--ui-[\w-]+):\s*([^;]+);', body)}
        if key: data['overrides'][key] = vals
        else: data['base'].update(vals)
    return json.dumps(data, indent=1) + '\n'

out = {ROOT / 'tokens.json': tokens()}
with sync_playwright() as p:
    browser = p.chromium.launch()
    for name, entry in json.loads((ROOT / 'canvas/canvas.json').read_text(encoding='utf-8'))['boards'].items():
        if entry['page'] not in ('start', 'agents'):
            out[ROOT / 'examples' / name.replace('.dc.html', '.html')] = PAGE % (entry['title'], board(browser, ROOT / 'canvas' / name))
    stale = [str(f.relative_to(ROOT)) for f, t in out.items() if not f.exists() or f.read_text(encoding='utf-8') != t]
    if not CHECK:
        for f, t in out.items(): f.parent.mkdir(exist_ok=True); f.write_text(t, encoding='utf-8', newline='\n')
        if SHOTS:
            (ROOT / 'dist').mkdir(exist_ok=True)
            shot = browser.new_page(viewport={'width': 1440, 'height': 900})
            for f in out:
                if f.suffix == '.html': shot.goto(f.as_uri()); shot.wait_for_timeout(300); shot.screenshot(path=ROOT / 'dist' / (f.stem + '.png'), full_page=True)
    browser.close()
if CHECK and stale: sys.exit('Out of date: ' + ', '.join(stale) + '\nRun python3 tools/build.py')
print('Up to date.' if CHECK else f'{len(out)} files written, {len(stale)} changed.')

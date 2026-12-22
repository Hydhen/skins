#!/usr/bin/env python3
"""Check a glass accent before shipping it. Standard library only.
  python3 contrast.py --mode dark  --accent "143 208 255" --tint "185 228 255" --ink "#06131F"
  python3 contrast.py --mode light --accent "10 92 156"   --tint "8 74 128"    --ink "#FFFFFF"
Surfaces are taken at the height where text sits. Exit code 1 if a pair fails."""
import argparse, sys
def rgb(s):
    s = s.strip()
    if s.startswith('#'): return tuple(int(s[i:i+2], 16) for i in (1, 3, 5))
    return tuple(float(x) for x in s.replace(',', ' ').split())
def over(bg, c, a): return tuple(c[i] * a + bg[i] * (1 - a) for i in range(3))
def lum(c):
    f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    r, g, b = (f(v / 255) for v in c); return .2126 * r + .7152 * g + .0722 * b
def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True); return (x + .05) / (y + .05)
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument('--mode', choices=['dark', 'light'], default='dark')
for n in ('accent', 'tint', 'ink'): p.add_argument('--' + n, required=True)
a = p.parse_args(); A, T, K = rgb(a.accent), rgb(a.tint), rgb(a.ink)
W = (255, 255, 255)
if a.mode == 'dark':
    panel = rgb('#0C0C0C'); card = over(over(panel, W, .075), W, .055); strong = over(over(panel, W, .1125), W, .0825); pill, dim, da = .22, (222, 230, 255), .68
else:
    panel = card = strong = rgb('#F3F5F9'); pill, dim, da = .16, (36, 48, 76), .80
sel = over(panel, A, .20)
rows = [('Accent text on panel', T, panel, 4.5), ('Accent text on card', T, card, 4.5), ('Accent text on card, strong', T, strong, 4.5),
        ('Accent text on a selected row', T, sel, 4.5), ('Secondary text on a selected row', over(sel, dim, da), sel, 4.5),
        ('Linked name on card', T, over(card, A, pill), 4.5), ('Text on the primary button', K, A, 4.5), ('Top of the primary button', K, T, 4.5),
        ('Focus ring on panel', A, panel, 3.0)]
bad = 0
for n, f, b, m in rows:
    r = ratio(f, b); ok = r >= m; bad += not ok
    print(f'{"pass" if ok else "FAIL"}  {r:5.1f}  (min {m})  {n}')
sys.exit(bool(bad))

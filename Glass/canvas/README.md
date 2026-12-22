# Canvas sources

The 20 boards of the "Glass design bible" canvas, with `canvas.json` as their index.

These files need the canvas runtime (`support.js`) and an uploaded stylesheet (`/_blob/...`), so they do not open on their own. Open `../examples/` instead: `tools/build.py` turns 16 of these boards into plain HTML there. The configurator and the three agent boards have no example; their content is in `SKILL.md`, `SPEC.md` and `references/`.

Nothing keeps the live canvas and this folder in step. After a change on one side, update the other by hand.

"""Revision 2.3: write Table A1 (every model input, its meaning, value and basis) into the working paper from PARAMETERS.md.

Reads PARAMETERS.md (the markdown table of every input of gz_v5.run() in the fitted design) and replaces the block between
<!-- parameter-table:start --> and <!-- parameter-table:end --> in public/guangzhou-explorer/paper.html.
"""
import html, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAPER = ROOT.parents[1] / 'public' / 'guangzhou-explorer' / 'paper.html'
rows = []
for line in (ROOT / 'PARAMETERS.md').read_text().splitlines():
    if line.startswith('|') and not line.startswith('|---') and not line.startswith('| Input'):
        cells = [x.strip() for x in line.strip().strip('|').split('|')]
        assert len(cells) == 4, line
        rows.append(cells)
FIX = (('widened to 0.05-0.6 in v2', 'widened to 0.05-0.6 in Revision 2.1'), ('None in v3 design', 'None in the Revision 2.2 and 2.3 designs'),
       ('False in v2/v3 design', 'False in the Revision 2.1 to 2.3 designs'), ('True in v3', 'True in the Revision 2.2 design'),
       ('fixed 0.5 in v3', 'fixed 0.5 in Revision 2.2'), ('in v4', 'in Revision 2.3'), ('Value in v3 design', 'Value in the fitted design'))
def plain(t):
    for a, b in FIX:
        t = t.replace(a, b)
    return t.replace('`', '')
esc = lambda t: html.escape(plain(t), quote=False)
body = []
for name, meaning, value, basis in rows:
    code = esc(name.replace('(design variable, not a run() input)', '').strip())
    note = ' (design variable, not an input of <code>run()</code>)' if 'design variable' in name else ''
    body.append(f'          <tr><td><code>{code}</code>{note}</td><td>{esc(meaning)}</td><td>{esc(value)}</td><td>{esc(basis)}</td></tr>')
block = ('<!-- parameter-table:start -->\n    <p class="table-caption">Table A1. Every input of the model in the fitted design (Revision 2.3): plain meaning, value and basis</p>\n'
         '    <div class="table-wrap">\n      <table class="text-table">\n'
         '        <thead><tr><th>Input</th><th>Meaning</th><th>Value in the fitted design</th><th>Source or basis</th></tr></thead>\n        <tbody>\n'
         + '\n'.join(body) + '\n        </tbody>\n      </table>\n    </div>\n    <!-- parameter-table:end -->')
s = PAPER.read_text()
a, b = s.index('<!-- parameter-table:start -->'), s.index('<!-- parameter-table:end -->') + len('<!-- parameter-table:end -->')
PAPER.write_text(s[:a] + block + s[b:])
print('rows', len(rows))

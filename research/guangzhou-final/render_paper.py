"""Fill every {{ALIAS/path/to/key|fmt}} token in a template from the saved result files. No number is typed by hand.

Aliases: R26 summary_rev26.json, SL sorting_losses_rev26_summary.json, BK baked_in_check.json, R27 rev27_summary.json,
         FN final_numbers.json, AB final_appendix_b.json, SB final_sobol_summary.json,
         ST final_stages.json.
Formats: p0/p1 = x100 with 0/1 decimals; f0/f1/f2/f3 = fixed decimals; i = integer; m1 = (x-1)*100, 1 decimal (ratio -> percent ahead);
         m0 = same, 0 decimals; neg1 = -x, 1 decimal.
Usage: python3 render_paper.py TEMPLATE OUT. Writes OUT and OUT.tokens.tsv (every token, value used, and source file).
"""
import json, re, sys
from pathlib import Path

H = Path(__file__).resolve().parent; R = H.parent
FILES = {'R26': R / 'guangzhou-revision-2.6/summary_rev26.json', 'SL': R / 'guangzhou-revision-2.6/sorting_losses_rev26_summary.json',
         'BK': R / 'guangzhou-revision-2.6/baked_in_check.json', 'R27': R / 'guangzhou-revision-2.7/rev27_summary.json',
         'FN': H / 'final_numbers.json', 'AB': H / 'final_appendix_b.json', 'SB': H / 'final_sobol_summary.json', 'ST': H / 'final_stages.json'}
DATA = {k: json.loads(p.read_text()) for k, p in FILES.items() if p.exists()}


def get(alias, path):
    x = DATA[alias]
    for part in path.split('/'):
        x = x[int(part)] if isinstance(x, list) else x[part]
    return x


def fmt(v, f):
    v = float(v)
    if f[0] == 'p':
        return f'{100 * v:.{int(f[1])}f}'
    if f[0] == 'f':
        return f'{v:.{int(f[1])}f}'
    if f == 'i':
        return f'{int(round(v)):,}'
    if f[0] == 'm':
        return f'{100 * (v - 1):.{int(f[1])}f}'
    if f.startswith('neg'):
        return f'{-v:.{int(f[3])}f}'
    raise ValueError(f)


def render(text, log):
    def sub(m):
        alias, path, f = m.group(1), m.group(2), m.group(3)
        try:
            v = get(alias, path)
        except (KeyError, IndexError):
            log.append(f'{alias}/{path}\t{f}\tPENDING\t[pending]\t{FILES[alias].relative_to(R)}')
            return '[pending]'
        s = fmt(v, f).replace('-', '−')
        log.append(f'{alias}/{path}\t{f}\t{v}\t{s}\t{FILES[alias].relative_to(R)}')
        return s
    return re.sub(r'\{\{(\w+)/([^|}]+)\|(\w+)\}\}', sub, text)


if __name__ == '__main__':
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    log = []
    text = render(src.read_text(), log)
    left = re.findall(r'\{\{[^}]*\}\}', text)
    assert not left, f'unrendered tokens: {left[:5]}'
    out.write_text(text)
    Path(str(out) + '.tokens.tsv').write_text('token\tformat\tvalue\tprinted\tfile\n' + '\n'.join(log) + '\n')
    print('rendered', len(log), 'tokens ->', out)

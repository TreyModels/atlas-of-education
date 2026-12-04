"""Build the 183-equation inventory table for Appendix B.
Class A and C lists and the per-section counts are from the published mapping (public/guangzhou-explorer/paper.html,
Appendix B, Tables B1 and B3). That mapping printed counts only for classes B and D; the B/D split inside mixed sections
is reconstructed here and checked against the published counts."""
import re
from pathlib import Path
H = Path(__file__).resolve().parent
rows = []
for l in (H / 'education-equation-inventory-20261124.txt').open():
    m = re.match(r'^(\d{1,3})\t(.*)\t(.*)$', l.rstrip('\n'))
    if m: rows.append((int(m[1]), m[3].strip()))
A = {10, 12, 19, 20, 21, 23, 24, 26, 27, 29, 33, 34, 35, 36, 38, 39, 57, 70, 71, 73, 75, 79, 119, 145, 179, 181}
C = {178, 81, 82, 31, 30, 80, 40, 83, 13, 28, 171}
D = ({1, 2, 3, 8, 9} | {11, 14, 15, 16, 17, 18} | {37} | set(range(42, 57)) | {67, 84, 85} | set(range(87, 106))
     | {106, 107, 109, 110, 111, 112, 113, 114, 115, 120, 122} | {142, 143, 160, 161, 162, 163, 164}
     | {168, 169, 172, 173, 174, 175, 176, 177, 180, 182, 183})
cls = {n: 'A' if n in A else 'C' if n in C else 'D' if n in D else 'B' for n, _ in rows}
SECT = [(1, 10, 'Access and measurement', (1, 4, 0, 5)), (11, 25, 'Household investment', (6, 2, 1, 6)),
        (26, 41, 'Production', (9, 2, 4, 1)), (42, 56, 'Returns and wages', (0, 0, 0, 15)),
        (57, 86, 'Shadow education', (6, 17, 4, 3)), (87, 105, 'Growth and development', (0, 0, 0, 19)),
        (106, 122, 'Finance and cost-benefit', (1, 5, 0, 11)), (123, 137, 'Inequality and mobility', (0, 15, 0, 0)),
        (138, 167, 'Econometrics', (1, 22, 0, 7)), (168, 183, 'Additional', (2, 1, 2, 11))]
out = ['| # | Equation (inventory purpose) | Class |', '|---|---|---|']
for lo, hi, name, want in SECT:
    got = tuple(sum(cls[n] == k for n in range(lo, hi + 1)) for k in 'ABCD')
    assert got == want, (name, got, want)
    out.append(f'| **{lo}–{hi}** | **{name}** (A {want[0]}, B {want[1]}, C {want[2]}, D {want[3]}) | |')
    out += [f'| {n} | {p} | {cls[n]} |' for n, p in rows if lo <= n <= hi]
(H / 'inventory_table.md').write_text('\n'.join(out) + '\n')
print('ok', len(rows), {k: sum(v == k for v in cls.values()) for k in 'ABCD'})

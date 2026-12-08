#!/usr/bin/env python3
"""Rewrite provenance.json: hashes of every source file and every served file behind the Explorer's 342-setting charts.
Usage: build_provenance_342.py REPO_ROOT"""
import hashlib, json, sys
from pathlib import Path
R = Path(sys.argv[1]); E = R / 'public/guangzhou-explorer'; X = R / 'research/guangzhou-explorer-342'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
src = {}
for rel in ('research/guangzhou-revision-2.6/rev26_results_0_20480.csv', 'research/guangzhou-final/final_common.py', 'research/guangzhou-final/final_campus.csv',
            'research/guangzhou-final/final_appendix_b.json', 'research/guangzhou-final/final_numbers.json', 'research/guangzhou-final/final_arms.csv',
            'research/guangzhou-revision-1.6-home-input/gz_v5.py', 'research/guangzhou-revision-1.6-home-input/sweep.py'):
    src[rel.split('/', 1)[1]] = sha(R / rel)
for f in sorted(X.iterdir()):
    if f.is_file(): src[f'guangzhou-explorer-342/{f.name}'] = sha(f)
served = {n: sha(E / n) for n in ('data.json', 'assumptions.json', 'story_paths.json', 'parameter-sweep.json', 'dials.json')}
out = {'release': 'Guangzhou Education Explorer, final model: 342 retained of 20,480 settings, 8 December 2026',
       'saved_simulation_baseline': 'Final model (Revision 2.4 working-paper design): 20,480 settings, four calibration targets plus a local-demand screen below 0.9, 342 retained; 40,000 pupils each. Every chart and data file is rerun on the 342 retained settings at their saved seeds; each rerun first reproduces the saved rev26 results to 1e-12.',
       'atlas_collection_doi': '10.5281/zenodo.24369167',
       'design': 'rev26_results_0_20480.csv (kept = rev26_accepted4 = 1 and local_demand < 0.9). Reruns: research/guangzhou-explorer-342 (rerun_342_all.py, rerun_342_analytic.py, naive_342.py, story_paths_342.py, notut_all.py; builders build_gz_explorer_rev24.py, build_gz_explorer_342_topics.py, build_assumptions_342.py, apply_i18n_342.py, patch_pages_342.py, build_provenance_342.py).',
       'source_hashes': src, 'served_hashes': served}
json.dump(out, open(E / 'provenance.json', 'w'), indent=1, ensure_ascii=False)
print(len(src), 'source files', len(served), 'served')

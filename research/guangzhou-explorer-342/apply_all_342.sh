#!/bin/sh
# Apply every saved 342-setting output to the Explorer, starting from the Explorer files as committed in the first (fitted-block) commit.
# Run from the repo root after the reruns (rerun_342_all.py, rerun_342_analytic.py, naive_342.py, story_paths_342.py, summarize_342.py).
set -e
X=research/guangzhou-explorer-342; E=public/guangzhou-explorer; RES=research/guangzhou-revision-2.6/rev26_results_0_20480.csv
python3 $X/build_gz_explorer_342_topics.py $X/explorer_342_numbers.json $RES $X/story_paths_342.json $E
python3 $X/build_assumptions_342.py $E/paper.html $RES $X/assumptions_before_342.json $E/assumptions.json
python3 $X/apply_i18n_342.py $E
python3 $X/patch_pages_342.py $E $X/explorer_342_numbers.json $X/naive342.json
# The guided story was then rewritten on top of the result (run once on the committed i18n.js; idempotent):
python3 $X/build_storyboard_342.py $E
python3 $X/build_provenance_342.py .

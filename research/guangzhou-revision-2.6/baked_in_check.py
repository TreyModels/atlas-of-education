"""Which results are forced by the model's sign assumptions? (Rev 2.6 saved results, no new runs.)
Reads rev26_results_0_20480.csv; writes baked_in_check.json."""
import csv, json, statistics as st
R = [r for r in csv.DictReader(open('rev26_results_0_20480.csv')) if not r['error'] and r['rev26_Sstar'] not in ('', 'nan')]
A = [r for r in R if r['rev26_accepted4'] == '1']
f = lambda r, k: float(r[k])
def summ(rows, k):
    v = sorted(f(r, k) for r in rows if r[k] not in ('', 'nan'))
    if not v: return None
    return {'n': len(v), 'min': v[0], 'p05': v[int(.05*(len(v)-1))], 'median': st.median(v), 'max': v[-1],
            'share_gt1': sum(x > 1 for x in v)/len(v)}
out = {'all_settings': {m: summ(R, 'rev26_'+m) for m in ('Sstar', 'S', 'T')},
       'accepted': {m: summ(A, 'rev26_'+m) for m in ('Sstar', 'S', 'T')},
       'poor_below_rich_all': sum(f(r,'rev26_poor40') < f(r,'rev26_rich40') for r in R)/len(R),
       'input_ranges_all': {k: [min(f(r,'in_'+k) for r in R), max(f(r,'in_'+k) for r in R)] for k in ('HOME','DECAY','HOME_FADE_RATIO','HOME_HS','DYN_COMP','TAL_WEALTH')}}
# corners: weakest persistence of advantage
def corner(rows, home, dec, dyn):
    sub = [r for r in rows if f(r,'in_HOME') <= home and f(r,'in_DECAY') >= dec and f(r,'in_DYN_COMP') <= dyn]
    return {'cond': f'HOME<={home}, DECAY>={dec}, DYN_COMP<={dyn}', 'Sstar': summ(sub,'rev26_Sstar'), 'T': summ(sub,'rev26_T')}
out['corners_all'] = [corner(R, .05, .7, .3), corner(R, .1, .6, .5), corner(R, .03, .8, .2)]
# Sstar by HOME fifth (all settings)
hs = sorted(R, key=lambda r: f(r,'in_HOME')); k = len(hs)//5
out['Sstar_by_HOME_fifth_all'] = [{'HOME_range': [f(hs[i*k],'in_HOME'), f(hs[min((i+1)*k, len(hs))-1],'in_HOME')], 'Sstar_median': st.median(f(r,'rev26_Sstar') for r in hs[i*k:(i+1)*k])} for i in range(5)]
json.dump(out, open('baked_in_check.json','w'), indent=1)
print(json.dumps(out, indent=1))

# Home switched off after 15 (Trey, 4 Dec 2026: boarders go home only Friday evening to Sunday evening, no phones)
def sub(cond, lab):
    rows = [r for r in R if cond(r)]
    return {'cond': lab, 'Sstar': summ(rows, 'rev26_Sstar'), 'S': summ(rows, 'rev26_S')}
out['home_off_after_15'] = [
    sub(lambda r: f(r,'in_HOME_HS') < 0.1, 'HOME_HS<0.1 (almost no continuing home input)'),
    sub(lambda r: f(r,'in_HOME_HS') < 0.1 and f(r,'in_HOME_FADE_RATIO') > 0.9, '+ home head start fades as fast as school advantages'),
    sub(lambda r: f(r,'in_HOME_HS') < 0.1 and f(r,'in_HOME_FADE_RATIO') > 0.8 and f(r,'in_DECAY') > 0.8, '+ DECAY>0.8'),
    sub(lambda r: f(r,'in_HOME_HS') > 0.9 and f(r,'in_HOME_FADE_RATIO') < 0.1, 'strong home after 15')]
json.dump(out, open('baked_in_check.json','w'), indent=1)

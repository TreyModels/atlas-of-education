import sys, csv, time
sys.path.insert(0,'research/guangzhou-revision-2.6')
from concurrent.futures import ProcessPoolExecutor
from rev26_common import v4, gz_v5, metrics, N_PUPILS, arms26
def one(i):
    *_, seed, kw = v4.setting(i)
    a = arms26(kw, i)['rev26']
    out = {'draw': i}
    for tag, mod in ((('base', {}),) if i%97==0 else ()) + (('notut', {'PRE_EFF': 0.0, 'POST_EFF': 0.0}),):
        d = gz_v5.run(n=N_PUPILS, seed=seed, **{**a, **mod})
        m = metrics(d, tag)
        out.update({f'{tag}_{k}': m[f'{tag}_{k}'] for k in ('poor40','rich40','S')})
    return out
if __name__ == '__main__':
    lo, hi, w = map(int, sys.argv[1:4])
    t=time.time()
    with ProcessPoolExecutor(w) as p:
        rows = list(p.map(one, range(lo, hi), chunksize=8))
    with open(sys.argv[4], 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0])+['base_poor40','base_rich40','base_S'],restval=''); wr.writeheader(); wr.writerows(rows)
    print('done', len(rows), time.time()-t)

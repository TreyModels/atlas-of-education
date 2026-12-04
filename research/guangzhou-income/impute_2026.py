"""Impute Guangzhou 2026 income quintiles from official anchors.

Anchors (all official):
  2021 urban quintile means (年鉴2022 表8-4), 2021 urban mean 74,416.17
  2021 household size by quintile (年鉴2013 表8-1, 2012 survey): 3.43/3.26/3.16/3.01/2.94
  2025 urban 86,069; rural 43,145; all-resident 80,591; pop urban share 87.56%
  2026 Q1-Q3 actual: all 67,503 (+4.9%), urban 71,649 (+4.7%), rural 38,324 (+6.1%)
"""
import numpy as np, csv
from math import erf, sqrt
from scipy.optimize import brentq, least_squares
Phi = lambda x: 0.5 * (1 + erf(x / sqrt(2)))

Q21 = np.array([37849.50, 55472.76, 75947.16, 92787.27, 127548.05])
MEAN21 = 74416.17
HH = np.array([3.43, 3.26, 3.16, 3.01, 2.94])      # persons per household, by quintile (2012)
W = HH / HH.sum()                                    # person weights

def calibrate(q, target_mean, w):
    """rescale survey quintiles so the person-weighted mean equals the official mean"""
    return q * (target_mean / np.dot(w, q))

Q21C = calibrate(Q21, MEAN21, W)

def gini_from_quintiles(q, w=None):
    """lognormal fit to person-weighted quintile means -> Gini, and quantile stats"""
    qs = np.array([.1, .3, .5, .7, .9])
    def model(m, s):
        return np.exp(m + s * np.array([brentq(lambda z: Phi(z) - x, -9, 9) for x in qs]))
    r = least_squares(lambda p: np.log(model(p[0], abs(p[1]))) - np.log(q),
                      [np.log(q.mean()), .5])
    s = abs(r.x[1])
    return 2 * Phi(s / sqrt(2)) - 1, s

G21, S21 = gini_from_quintiles(Q21C)
print(f"2021 calibrated quintiles: {np.round(Q21C,0)}")
print(f"2021 mean {np.dot(W,Q21C):,.0f}  Gini {G21:.3f}  sigma {S21:.3f}  hi/lo {Q21C[4]/Q21C[0]:.2f}")

# ---- 2026 anchors -------------------------------------------------------
U25, R25 = 86069, 43145
U26 = U25 * 1.044          # Q1-Q3 +4.7%, full-year damping assumption
R26 = R25 * 1.058          # Q1-Q3 +6.1%
URB_SHARE = 0.8756
ALL26 = URB_SHARE * U26 + (1 - URB_SHARE) * R26
print(f"2026: urban {U26:,.0f}  rural {R26:,.0f}  all-resident {ALL26:,.0f}")

# ---- shape scenarios ----------------------------------------------------
SH21 = Q21C / MEAN21
Q12 = np.array([14061.67, 26511.86, 37608.13, 45592.75, 67310.86])
SH12 = Q12 / Q12.mean()
DRIFT = (SH21 - SH12) / 9            # per-year change in relative position, 2012-21

scen = {
    "A frozen shape":            SH21,
    "B continued compression":   SH21 + DRIFT * 5 * 0.30,
    "C full 2012-21 pace":       SH21 + DRIFT * 5,
    "D mild widening":           SH21 - DRIFT * 5 * 0.30,
}

rows = []
for name, sh in scen.items():
    sh = sh / np.dot(W, sh)          # renormalise so person-weighted mean is preserved
    q = sh * U26
    g, s = gini_from_quintiles(q)
    top = sh[4] * W[4] / np.dot(W, sh) * 100 / 100   # share of total income held by top group
    top_share = (q[4] * W[4]) / np.dot(W, q) * 100
    rows.append(dict(scenario=name, **{f"Q{i+1}": round(q[i]) for i in range(5)},
                     mean=round(np.dot(W, q)), hi_lo=round(q[4] / q[0], 2),
                     top20_share=round(top_share, 1), gini=round(g, 3),
                     p90_p10=round(np.exp(2.5631 * s), 1)))

hdr = ["scenario", "Q1", "Q2", "Q3", "Q4", "Q5", "mean", "hi_lo", "top20_share", "gini", "p90_p10"]
with open(__import__("pathlib").Path(__file__).with_name("gz_2026_quintiles.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=hdr); w.writeheader(); w.writerows(rows)

for r in rows:
    print(r)

# ---- all-resident mixture (urban lognormal + rural lognormal) -----------
def logn_params(mean, gini):
    s = brentq(lambda x: 2 * Phi(x / sqrt(2)) - 1 - gini, 0.05, 3)
    mu = np.log(mean) - s**2 / 2
    return mu, s

R21 = np.array([19329.42, 27488.29, 34779.46, 43452.47, 62751.17])
G21_r, S21_r = gini_from_quintiles(R21)
mu_u, s_u = logn_params(U26, G21)
mu_r, s_r = logn_params(R26, G21_r)
N = 4_000_000
rng = np.random.default_rng(7)
n_u = int(N * URB_SHARE)
draws = np.concatenate([rng.lognormal(mu_u, s_u, n_u), rng.lognormal(mu_r, s_r, N - n_u)])
draws.sort()
qcuts = np.percentile(draws, [20, 40, 60, 80]).astype(int)
bounds = [0] + list(qcuts) + [N]
means = [draws[bounds[i]:bounds[i+1]].mean() for i in range(5)]
shares = [0.0]
for i in range(5):
    shares.append(draws[int(bounds[i]):int(bounds[i+1])].sum() / draws.sum())
# Gini of draws (exact-ish)
cum = np.cumsum(draws) / draws.sum()
gini_all = 1 - 2 * np.trapezoid(np.concatenate([[0], cum]), np.linspace(0, 1, N + 1))
print("\nALL-RESIDENT 2026 (mixture, urban 87.56% / rural 12.44%)")
print("quintile means:", [round(m) for m in means])
print("quintile shares:", [round(s * 100, 1) for s in shares[1:]])
print(f"Gini {gini_all:.3f}  P90/P10 {np.percentile(draws,90)/np.percentile(draws,10):.2f}  mean {draws.mean():,.0f}")

# F7b boarding-share reruns and D3 filter sensitivity (restored 14 Dec 2026)

Original evidence. Three files extracted byte-for-byte from the Atlas Bridge attachment
20261207093451-0119b4fe__guangzhou_cfps_calibration_2026-12-07.zip (codex, 7 Dec 2026, "Guangzhou CFPS microdata local
aggregates: SES filter and boarding sensitivity"). The two cfps_* scripts in that zip read CFPS microdata on Trey's Mac and
were deliberately not extracted or opened. Only simulated outputs and model scripts are here.

- boarding_sim.py, boarding_per_setting.csv: 2026b Table F7b (BOARD_SHARE 0.846 / 0.7924 / 0.7101 / 0.6739 / 0.5648 on the
  342 kept settings, gate: exact baseline replay). Re-executed on the MacBook 14 Dec 2026 (paths adapted only):
  per-setting output byte-identical; medians T 1.7248/1.7225/1.7279/1.7241/1.7318, S 1.0478/1.0501/1.0512/1.0531/1.0582,
  paired gap change 0/+0.058/+0.168/+0.206/+0.381 pp, as in the table.
- filter_probe.py: 2026b Table D3, from saved draws only. Re-executed 14 Dec 2026: n 342/437/541/753, T 1.7248/1.7279/
  1.6860/1.6420, S 1.0478/1.0471/1.0506/1.0503, gap 25.720/25.761/24.895/24.127 pp, as in the table.

"""NAV-path metrics on the POST-STRIP ledger (2026-06-22 mint removed; Nilesh/Manas
transfer priced at 2026-07-06 NAV per Chat ruling). Whole-book only.
Benchmark period returns consumed from benchmark_periods.csv (same SI/CYTD/FYTD
windows, sourced from nse_indices.csv in Dispatch 1)."""
import pandas as pd, numpy as np

LABEL = ("Code-path reference (BUILDPRO at zero MV) - for the Cowork engine-patch gate; "
         "not a closing figure (L77).")
reg = pd.read_csv('ma_daily_register_Task1b_v3_final.csv'); reg['Date'] = pd.to_datetime(reg['Date'])
reg = reg.set_index('Date').sort_index()
EV = [('2025-09-26', 'Manas', 8712.2333, 'cash'), ('2025-10-09', 'Manas', 17684.8379, 'cash'),
      ('2025-12-30', 'Mukesh', 30000.0, 'cash'), ('2025-12-30', 'Nilesh', 30000.0, 'cash'),
      ('2026-01-21', 'Manas', 71991.2538, 'cash'), ('2026-04-08', 'Manas', 6313.3695, 'cash'),
      ('2026-07-06', 'PAIR', 30000.0, 'transfer')]
WKND_FIN = 31976.29 - 31593.01


def walk(strip_fin):
    NA = reg['Net_Assets_MTF_v3'] + (reg['Financing_Cost_Cum_SOF_Billed'] if strip_fin else 0)
    na_on = lambda d: float(NA[NA.index <= pd.Timestamp(d)].iloc[-1])
    um, uk, un, cum = 14796.70, 1100.0, 0.0, 0.0
    up = {pd.Timestamp('2025-09-21'): um + uk}; cp = {pd.Timestamp('2025-09-21'): 0.0}
    for d, w, a, k in EV:
        u = a / ((na_on(d) + cum) / (um + uk + un))
        if k == 'transfer': un += u; um -= u
        else:
            if w == 'Manas': um += u
            elif w == 'Mukesh': uk += u
            else: un += u
            cum += a
        up[pd.Timestamp(d)] = um + uk + un; cp[pd.Timestamp(d)] = cum
    idx = NA.index.union(list(up))
    units = pd.Series(up).reindex(idx).ffill().reindex(NA.index)
    cash = pd.Series(cp).reindex(idx).ffill().reindex(NA.index)
    nav = (NA + cash) / units; nav.iloc[0] = 100.0
    NAend = na_on('2026-08-28') - (0 if strip_fin else WKND_FIN) + cum
    return nav, NAend, um + uk + un


nav, NAe, ue = walk(False); NAV_END = NAe / ue
print(LABEL)
print(f"terminal NAV {NAV_END:.4f} | units {ue:.6f} | NA {NAe:,.2f} | "
      f"check vs 102.6775: {'PASS' if abs(NAV_END - 102.6775) < 0.00005 else 'FAIL'}")
yrs = (pd.Timestamp('2026-08-30') - pd.Timestamp('2025-09-21')).days / 365.0
ann = lambda x: ((1 + x / 100) ** (1 / yrs) - 1) * 100
base = lambda st: float(nav[nav.index < pd.Timestamp(st)].iloc[-1]) if st != '2025-09-21' else 100.0
bp = pd.read_csv('benchmark_periods.csv').set_index('Period')
bmap = {'SI': 'Since Inception', 'CYTD': 'CYTD', 'FYTD': 'FYTD'}
rows = []
for lab, st in [('SI', '2025-09-21'), ('CYTD', '2026-01-01'), ('FYTD', '2026-04-01')]:
    ma = (NAV_END / base(st) - 1) * 100
    n5, ms = bp.loc[bmap[lab], 'Nifty50'], bp.loc[bmap[lab], 'MidSmall400']
    rows.append((lab, ma, n5, ms, ma - n5, ma - ms))
s = rows[0]
rows.append(('SI ann', ann(s[1]), ann(s[2]), ann(s[3]), ann(s[1]) - ann(s[2]), ann(s[1]) - ann(s[3])))
print(f"\n{'Period':<8}{'MA':>9}{'N50':>9}{'MS400':>9}{'a N50':>9}{'a MS400':>9}")
for x in rows: print(f"{x[0]:<8}" + "".join(f"{v:>+9.2f}" for v in x[1:]))
r = nav.pct_change().dropna(); vol = r.std() * np.sqrt(252)
maann = rows[3][1]; dd = nav / nav.cummax() - 1
print(f"\nvol {vol*100:.2f}% | Sharpe {(maann/100-0.065)/vol:.3f} (Rf 6.50%) | "
      f"maxDD {dd.min()*100:.2f}% on {dd.idxmin().date()} | Calmar {maann/100/abs(dd.min()):.3f}")
_, NAf, uf = walk(True); nf = NAf / uf
print(f"\nNO-FIN (whole book): NA {NAf:,.2f} | units {uf:.6f} | NAV {nf:.4f} | SI {(nf/100-1)*100:+.2f}%")

# HANDOFF — task1a workspace (branch `claude/hopeful-johnson-izbi9y`)

## Status: Code-path CHECK only

Everything in this directory is a **Code-path reference / cross-check**. The
**canonical MA figures come from `managed_account_colab.py` on the device**,
not from here. Use these outputs only to gate or diff the device engine (L77).
Nothing here is a closing figure.

## What this workspace built

- **Task 1a register**: daily MA register 2025-09-21 → 2026-08-28. Rs15,89,670
  anchor (76 tagged names + Rs1,10,000 cash), with NATSEC, SKYAIR and the 4 untagged
  names excluded. It uses Day-1-mark FIFO cost basis and applies corporate
  actions on the ex-date.
- **Task 1b register (v1 → v3)**: MTF-aware version of the register.
  `Cash_MTF = Cash_1a + Loan`. Net Assets = MV + Cash_MTF − Loan − Financing.
  v3 uses full SOF-billed interest + pledge.
- **MTF_Loan_Ledger_extended.xlsx**: daily MTF loan ledger 2026-04-27 → 2026-09-05,
  parsed from 10 raw SOF PDFs (9 weekly + 1 quarterly). 88/88 GATE1 anchors
  exact. Pledge on DN basis (SOF × 1.18). Financing Rs31,976.29 to 2026-08-30.
- **fee_scan**: full particulars enumeration across all SOFs. Per-row
  running-balance continuity gives 0 breaks / 2,602 rows. It flags the
  interest/pledge "recovered" credits as ambiguous scope (open ruling).
- **Unified unit ledger (v2)**: per-contributor units on the Rs15,89,670 anchor.
  The NATSEC sale is treated as a Manas injection. The unsourced 2026-06-22 mint
  (Rs18,451.51) is stripped. Terminal NAV 102.6775, 17,613.330296 units, NA
  Rs18,08,493.53.
- **perf_suite_v2**: whole-book NAV-path metrics on the post-strip ledger, with
  the Nilesh/Manas transfer priced at 2026-07-06 NAV. Terminal NAV reproduces
  102.6775 (PASS).

## NATSEC unit finding

The original Dispatch 1 script (`perf_suite.py`) hard-coded a stale unit path.
That path priced the 2025-10-09 NATSEC injection (Rs17,684.84) at NAV 96.44,
which minted **183.38 units**. The ledger's own event walk prices it at
**99.3857 → 177.94 units**, a difference of 5.44 units. This is why the Dispatch 1
CYTD/FYTD/max-DD differ from perf_suite_v2 by 0.01–0.03pp. **perf_suite_v2
(177.94) is correct**; the device engine should be checked against it.

## File list

| File | Purpose |
|---|---|
| `build_register_task1a.py` | Builds the Task 1a unlevered daily register |
| `ma_daily_register_task1a.csv` | Task 1a register output |
| `qty_reconciliation.csv` | Computed vs broker holdings qty check |
| `_computed_final_qty.csv` | Final open qty per symbol (Task 1a) |
| `_holdings.pkl` | Cached broker holdings snapshot |
| `run_log.txt` | Task 1a run log |
| `build_register_task1b.py` | Task 1b v1 (advisory financing) |
| `ma_daily_register_task1b_mtf.csv` | Task 1b v1 output |
| `run_log_task1b.txt` | Task 1b v1 run log |
| `task1b_gate1_recheck.csv` | GATE1 anchor re-match for 1b v1 |
| `task1b_conversion_check.csv` | MTF→CNC conversions vs ledger repays |
| `build_register_task1b_v2.py` | Task 1b v2 (partial SOF financing) |
| `ma_daily_register_Task1b_v2_SOF_billed.csv` | Task 1b v2 output |
| `task1b_v2_loan_balance_diff.csv` | v2 vs v1 loan balance diff |
| `run_log_task1b_v2.txt` | Task 1b v2 run log |
| `build_register_task1b_v3.py` | Task 1b v3 (full SOF financing) |
| `ma_daily_register_Task1b_v3_final.csv` | Task 1b v3 output (input to unit ledger and perf_suite_v2) |
| `task1b_v3_loan_balance_diff.csv` | v3 vs v2 loan balance diff |
| `run_log_task1b_v3.txt` | Task 1b v3 run log |
| `parse_sof.py` | Parses SOF text → daily balance/draw/repay/interest/pledge |
| `sof_txt/` | Extracted text of the 10 SOF PDFs |
| `sof_extract.csv` | Parsed SOF daily figures |
| `extend_ledger.py` | Extends MTF ledger forward (9 weekly SOFs) |
| `extend_ledger_v2.py` | Backfills MTF ledger from the quarterly SOF |
| `MTF_Loan_Ledger_extended.xlsx` | Canonical-for-this-workspace MTF loan/financing ledger |
| `MTF_Loan_Ledger_extended_v1_backup.xlsx` | Pre-backfill ledger (50 anchors) |
| `fee_scan.py` | Particulars enumeration + continuity/Total reconciliation |
| `fee_scan_all_rows.csv` | Every parsed SOF transaction row |
| `fee_scan_labels.csv` | Rows grouped by segment and label |
| `fee_scan_reconciliation.csv` | Parsed vs printed Total per segment block |
| `fee_scan_continuity_breaks.csv` | Running-balance breaks (empty = none) |
| `equity_v2_extend.py` | Whole-account EQUITY v2 extension (superseded by unified ledger) |
| `run_log_equity_v2_extend.txt` | EQUITY v2 extension run log |
| `unified_unit_ledger.py` | Unified ledger v1 (includes 06-22 mint; superseded) |
| `run_log_unified_unit_ledger.txt` | Unified ledger v1 run log |
| `unified_unit_ledger_v2.py` | Unified ledger v2 (06-22 mint stripped) |
| `run_log_unified_unit_ledger_v2.txt` | Unified ledger v2 run log |
| `perf_suite.py` | Dispatch 1 NAV metrics (stale unit path; superseded) |
| `ma_daily_nav_unified.csv` | Dispatch 1 daily NAV path (pre-strip) |
| `run_log_perf_suite.txt` | Dispatch 1 perf run log |
| `benchmark_compare.py` | Period returns vs Nifty 50 / MidSmall 400 |
| `benchmark_periods.csv` | SI/CYTD/FYTD benchmark returns (input to perf_suite_v2) |
| `run_log_benchmark_compare.txt` | Benchmark run log |
| `trade_stats.py` | FIFO closed-trade stats, R-multiples, MFE/MAE |
| `closed_trades.csv` | 1,533 post-Day-1 closed legs |
| `run_log_trade_stats.txt` | Trade stats run log |
| `mtf_efficacy.py` | Dispatch 2 MTF vs CNC efficacy + conversions |
| `mtf_legs.csv` | MTF/CNC/converted legs with allocated financing |
| `run_log_mtf_efficacy.txt` | Dispatch 2 run log |
| `perf_suite_v2.py` | Post-strip whole-book metrics (code-path reference) |
| `perf_suite_v2_output.txt` | perf_suite_v2 output |

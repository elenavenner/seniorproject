"""
scale_ev_adoption.py

Takes the res_withEV load profile and generates scaled versions at
different EV adoption rates (30%, 50%) for use as OpenDSS yearly LoadShapes.

Why we can't just use the two CSV files directly:
  The res.csv and res_withEV.csv files are DIFFERENT building samples —
  EV owners in ResStock tend to be higher-income with larger homes, so their
  non-EV baseline load is also higher. We must scale only the EV charging
  column, keeping the rest of the withEV profile intact.

Formula:
  new_total(t) = base(t) + ev_charging(t) × (target_pct / current_pct)
  where base(t) = res_withEV.total(t) − ev_charging(t)

Current adoption estimate:
  ~6% based on annual EV kWh ÷ (estimated homes × avg kWh/EV/year).
  Update CURRENT_EV_PCT if you find the exact value in your dataset docs.
"""

import pandas as pd
import os

# ── Parameters — adjust if you find the exact value in dataset documentation ──
CURRENT_EV_PCT = 6.0          # estimated EV adoption % in the res_withEV file
TARGET_ADOPTIONS = [30, 50]   # % adoptions to generate profiles for

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(SCRIPT_DIR, '15_min_res_withEV.csv')

ELEC_TOTAL = 'baseline.out.electricity.total.energy_consumption.kwh'
EV_COL     = 'baseline.out.electricity.ev_charging.energy_consumption.kwh'
OUTPUT_DIR = os.path.join(SCRIPT_DIR, 'loadshapes')
os.makedirs(OUTPUT_DIR, exist_ok=True)


# ── Load data ─────────────────────────────────────────────────────────────────

df = pd.read_csv(INPUT_FILE, index_col='Timestamp (EST)', parse_dates=True,
                 usecols=['Timestamp (EST)', ELEC_TOTAL, EV_COL])

total      = df[ELEC_TOTAL]
ev_charge  = df[EV_COL]
base_load  = total - ev_charge  # non-EV load of EV-owner homes


# ── Generate scaled profiles ──────────────────────────────────────────────────

print(f"Current EV adoption assumed: {CURRENT_EV_PCT}%")
print(f"{'Profile':<25} {'15-min pts':>12} {'Hourly pts':>12} {'Peak avg kW':>14} {'EV scale factor':>18}")
print('─' * 85)

for target_pct in TARGET_ADOPTIONS:
    scale = target_pct / CURRENT_EV_PCT

    # Scale EV charging, keep base load unchanged
    new_total = base_load + ev_charge * scale

    # Aggregate 15-min → hourly (end-of-period timestamps, see aggregate_loadshapes.py)
    hourly = new_total.resample('h', closed='right', label='left').sum()

    if len(hourly) != 8760:
        print(f"  WARNING: got {len(hourly)} hourly points (expected 8760)")

    # Normalize to peak = 1.0
    peak = hourly.max()
    multipliers = hourly / peak

    name = f'res_EV{target_pct}pct'
    print(f"{name:<25} {len(total):>12,} {len(hourly):>12,} {peak:>14.1f} {scale:>17.2f}x")

    out_path = os.path.join(OUTPUT_DIR, f'loadshape_{name}.csv')
    multipliers.to_csv(out_path, header=False, index=False)

print()
print(f"Output: {OUTPUT_DIR}")

print(f"""
─── OpenDSS LoadShape definitions ──────────────────────────────────────────────
  New Loadshape.res_EV30pct  npts=8760 interval=1 csvfile="loadshapes/loadshape_res_EV30pct.csv"
  New Loadshape.res_EV50pct  npts=8760 interval=1 csvfile="loadshapes/loadshape_res_EV50pct.csv"

  ! Note: kWrated should still match your actual building's peak kW.
  ! The shape gives the temporal pattern — kWrated sets the scale.
────────────────────────────────────────────────────────────────────────────────
""")

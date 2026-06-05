"""
aggregate_loadshapes.py

Converts 15-minute interval building load profiles (ResStock / ComStock format)
into hourly (8760-point) load multipliers for OpenDSS yearly LoadShapes.

Steps:
  1. Read the total electricity column from each CSV.
  2. Aggregate from 15-min → hourly by summing the 4 intervals per hour.
     (Summing kWh over a 1-hour window gives kWh/hr, which equals average kW.)
  3. Normalize by the annual peak so the peak hour = 1.0 (all values 0–1).
  4. Save a single-column CSV per profile, ready for OpenDSS `csvfile=`.
"""

import pandas as pd
import os

# ── Input files ───────────────────────────────────────────────────────────────
# Paths are relative to this script's directory so the script is portable.

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_FILES = {
    'res':           os.path.join(SCRIPT_DIR, '15_min_res.csv'),
    'res_withEV':    os.path.join(SCRIPT_DIR, '15_min_res_withEV.csv'),
    'large_office':  os.path.join(SCRIPT_DIR, '15_min_large_office_nodatacenter.csv'),
    'medium_office': os.path.join(SCRIPT_DIR, '15_min_medium_office_nodatacenter.csv'),
    'restaurant':    os.path.join(SCRIPT_DIR, '15_min_resturant20.csv'),
}

# Column present in all files — total electricity consumed in each 15-min interval
ELEC_COL = 'baseline.out.electricity.total.energy_consumption.kwh'
OUTPUT_DIR = os.path.join(SCRIPT_DIR, 'loadshapes')
os.makedirs(OUTPUT_DIR, exist_ok=True)


# ── Processing ────────────────────────────────────────────────────────────────

print(f"{'Profile':<20} {'15-min pts':>12} {'Hourly pts':>12} {'Peak avg kW':>14}")
print('─' * 62)

for name, filepath in INPUT_FILES.items():
    df = pd.read_csv(filepath, index_col='Timestamp (EST)', parse_dates=True)
    series = df[ELEC_COL]

    # ── Step 1: 15-min → hourly ───────────────────────────────────────────────
    # Timestamps are end-of-period: 00:15 marks the END of the 00:00–00:15 slot.
    # So 00:15, 00:30, 00:45, 01:00 all belong to the first hour (00:00–01:00).
    #
    # closed='right' → each bucket is (start, end], so (00:00, 01:00] grabs all four.
    # label='left'   → label each bucket by its start time (00:00 for that bucket).
    hourly = series.resample('h', closed='right', label='left').sum()

    if len(hourly) != 8760:
        print(f"  WARNING: {name} produced {len(hourly)} hourly points (expected 8760).")

    # ── Step 2: Normalize to load multipliers ─────────────────────────────────
    # Divide every hour's kWh/hr value by the annual peak → peak becomes 1.0.
    # In OpenDSS: set kWrated = the peak value printed below; the loadshape then
    # scales that rated value up and down throughout the year.
    peak = hourly.max()
    multipliers = hourly / peak

    print(f"{name:<20} {len(series):>12,} {len(hourly):>12,} {peak:>14.1f}")

    # ── Step 3: Save ─────────────────────────────────────────────────────────
    # Single column, no header, no index — exactly what OpenDSS csvfile= expects.
    out_path = os.path.join(OUTPUT_DIR, f'loadshape_{name}.csv')
    multipliers.to_csv(out_path, header=False, index=False)

print()
print(f"Output: {OUTPUT_DIR}")


# ── OpenDSS usage reminder ────────────────────────────────────────────────────

print("""
─── OpenDSS LoadShape definitions ──────────────────────────────────────────────
  New Loadshape.res           npts=8760 interval=1 csvfile="loadshapes/loadshape_res.csv"
  New Loadshape.res_withEV    npts=8760 interval=1 csvfile="loadshapes/loadshape_res_withEV.csv"
  New Loadshape.large_office  npts=8760 interval=1 csvfile="loadshapes/loadshape_large_office.csv"
  New Loadshape.medium_office npts=8760 interval=1 csvfile="loadshapes/loadshape_medium_office.csv"
  New Loadshape.restaurant    npts=8760 interval=1 csvfile="loadshapes/loadshape_restaurant.csv"

  ! Assign to a Load element (kWrated = the "Peak avg kW" printed above):
  New Load.house1 bus1=650.1 phases=1 kV=0.12 kWrated=<peak_kW> yearly=res
────────────────────────────────────────────────────────────────────────────────
""")

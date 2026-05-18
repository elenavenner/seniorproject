# Power Systems Simulation — IEEE 123-Bus Analysis

Power systems simulation and analysis using OpenDSS and Python, focused on the IEEE 123-bus distribution test case.

---

## Repository Structure

```
senior_project_master/
├── elena_opendss/              # Main project — simulation code
│   ├── notebooks/
│   │   ├── ieee123.ipynb           # Circuit exploration and yearly simulation
│   │   ├── ieee123_analysis.ipynb  # Comprehensive system analysis
│   │   ├── yearly_loadshape.ipynb  # Yearly simulation with voltage analysis
│   │   ├── daily_loadshape.ipynb   # Daily simulation (13-bus and 123-bus)
│   │   └── solar_ramp.ipynb        # Solar ramp and battery storage simulation
│   ├── data/                       # DSS test case files (not tracked in git)
│   ├── settings.py                 # Path configuration
│   └── pyproject.toml              # Python dependencies
│
├── ochoa_training/             # Prof. Ochoa's OpenDSS training series (Parts 4–7)
├── opendss_reference/          # Reference PDFs and technical papers
└── opendss_testcases/          # Browsable copy of the electricdss-tst test case library
```

---

## Notebooks

| Notebook | Description |
|---|---|
| `ieee123.ipynb` | Entry point — one-line diagram, per-unit voltages, yearly simulation |
| `ieee123_analysis.ipynb` | Static analysis: inventory, voltage profile, phase imbalance, regulator taps, circuit plots |
| `yearly_loadshape.ipynb` | 8760-hour QSTS simulation, voltage duration curve at bus 65 |
| `daily_loadshape.ipynb` | 24-hour simulation on the 13-bus and 123-bus feeders |
| `solar_ramp.ipynb` | Duty-cycle solar ramp event with and without battery storage |

---

## Setup

### Prerequisites
- Python 3.11
- [uv](https://github.com/astral-sh/uv) (recommended) or pip

### Install dependencies

```bash
cd elena_opendss
uv sync
```

Or with pip:
```bash
pip install dss-python numpy matplotlib pandas altdss notebook
```

### Test case data

The IEEE test case DSS files are not tracked in this repository. Place them at:

```
elena_opendss/data/electricdss-tst/Version8/Distrib/IEEETestCases/
```

Source: https://github.com/tshort/OpenDSS/tree/master/Distrib/IEEETestCases/123Bus

### Run notebooks

```bash
cd elena_opendss
uv run jupyter notebook notebooks/
```


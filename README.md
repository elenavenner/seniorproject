# Power Systems Simulation — IEEE 123-Bus Analysis

Python-based power systems simulation and analysis using OpenDSS, built on the [IEEE test cases from dss-extensions](https://github.com/dss-extensions/electricdss-tst/tree/master/Version8/Distrib/IEEETestCases). All notebooks use the IEEE 123-bus distribution feeder as the primary test system.

## Prerequisites
- Python 3.11+
- [uv](https://docs.astral.sh/uv/getting-started/installation/) (recommended) or pip

## Quickstart

```bash
git clone https://github.com/elenavenner/seniorproject.git
cd seniorproject/elena_opendss
uv sync
uv run jupyter notebook notebooks/
```

No separate OpenDSS installation required — the simulation engine is bundled via `dss-python`.

### Without uv

```bash
pip install dss-python numpy matplotlib pandas notebook
jupyter notebook notebooks/
```

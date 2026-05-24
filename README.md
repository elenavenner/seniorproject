# Power Systems Simulation — IEEE 123-Bus Analysis

Python-based power systems simulation and analysis using OpenDSS, built on the [IEEE test cases from dss-extensions](https://github.com/dss-extensions/electricdss-tst/tree/master/Version8/Distrib/IEEETestCases). All notebooks use the IEEE 123-bus distribution feeder as the primary test system.

---

## Notebooks

| Notebook | Description |
|---|---|
| `ieee123.ipynb` | Entry point — one-line diagram, per-unit voltages, yearly simulation |
| `ieee123_analysis.ipynb` | Static analysis: inventory, voltage profile, phase imbalance, regulator taps, circuit plots |
| `yearly_loadshape.ipynb` | 8760-hour QSTS simulation, voltage duration curve at bus 65 |
| `daily_loadshape.ipynb` | 24-hour simulation on the 13-bus and 123-bus feeders |
| `solar_ramp.ipynb` | Duty-cycle solar ramp event with and without battery storage |

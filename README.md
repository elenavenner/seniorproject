# Power Systems Simulation — IEEE 123-Bus Analysis

Python-based distribution system modeling and analysis using OpenDSS, developed as part of a senior project exploring solar and storage impacts on grid performance. Simulations are built on the IEEE test cases from dss-extensions, using the IEEE 123-bus distribution feeder as the primary test system, extended with aggregated NREL ComStock/ResStock load profiles for quasi-static (daily and yearly) load flow analysis and transient solar-plus-storage simulations.

All notebooks use the IEEE 123-bus distribution feeder as the primary test system built on the [IEEE test cases from dss-extensions](https://github.com/dss-extensions/electricdss-tst/tree/master/Version8/Distrib/IEEETestCases).

## Prerequisites
- Python 3.11+
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Install

```bash
git clone https://github.com/elenavenner/seniorproject.git
cd seniorproject/elena_opendss
uv sync
uv run jupyter notebook notebooks/
```



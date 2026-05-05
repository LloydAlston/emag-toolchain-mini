# EMAG Toolchain Mini Project

## Overview
This project implements a simplified electromagnetic simulation toolchain for analyzing the magnetic field of a circular coil. It demonstrates modular simulation, automation, parameter sweeps, and optimization.

## Project Structure
- core/: physics, simulation, optimization
- scripts/: CLI and execution logic
- results/: generated outputs
- docs/: report

## Setup

pip install -r requirements.txt

## Run

Single simulation:
python scripts/cli.py --mode single

Parameter sweep:
python scripts/cli.py --mode sweep

2D heatmap:
python scripts/cli.py --mode heatmap

Export CSV:
python scripts/cli.py --mode single --export

Optimization:
python scripts/cli.py --mode optimize

## Output
All plots and CSV files are stored in the results/ directory.

## Concept
Magnetic field is computed using an analytical expression derived from electromagnetic theory. The toolchain layers include physics computation, simulation, and automation.
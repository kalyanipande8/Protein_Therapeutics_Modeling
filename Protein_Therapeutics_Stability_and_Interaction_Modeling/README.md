# Protein Therapeutics Stability and Interaction Modeling

Mar 2025 – May 2025

• Applied molecular dynamics simulations to model protein structure, stability, and interaction dynamics relevant to biologics design.
• Calculated protein descriptors such as aggregation propensity, hydrophobicity, and charge variant profiles, correlating computational predictions with experimental data.
• Developed integrated workflows combining computational modeling and physico-chemical analytics to assess biologics candidates, improving prediction accuracy for stability.
• Documented methodologies and results in reproducible formats and collaborated with cross-functional teams to propose actionable insights for protein therapeutic optimization.

Quick start
----------

1. Create a virtual environment and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the descriptor demo:

```bash
python -m src.workflow data/sample_sequence.fasta
```

Notes
-----
- This repository contains minimal, runnable stubs for descriptor calculations and a placeholder for MD workflows. Full molecular dynamics requires OpenMM, GROMACS, or other MD engines and non-trivial compute resources; see `docs/USAGE.md` for guidance.

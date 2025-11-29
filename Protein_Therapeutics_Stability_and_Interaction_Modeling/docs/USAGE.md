# Usage & Notes

This project provides scaffolded code for descriptor calculations and placeholders for MD workflows.

Running descriptors (quick):

```bash
python -m src.workflow data/sample_sequence.fasta
```

MD workflows:
- Real MD requires OpenMM, GROMACS, or similar. The `src/md_simulation.py` file contains a placeholder and raises `NotImplementedError`. Integrate with the engine of your choice and follow recommended practices for system preparation, force fields, water model, and equilibration.

Compute recommendations:
- Small descriptor calculations run on laptop CPU.
- MD (production) benefits from GPUs (NVIDIA CUDA) and multi-node clusters for long simulations.

Reproducibility:
- Use `environment.yml` or `requirements.txt` to pin environment versions.
- Use containers (see `Dockerfile`) for consistent environments.

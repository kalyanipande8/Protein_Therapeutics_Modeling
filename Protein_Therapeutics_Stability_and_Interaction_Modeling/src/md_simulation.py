"""Minimal MD workflow placeholders.

This module contains a lightweight placeholder for running molecular dynamics.
Implementations should integrate with OpenMM, GROMACS, or other engines for real runs.
"""
from pathlib import Path


def run_minimal_md(pdb_path: str, out_traj: str, steps: int = 1000) -> None:
    """Placeholder: run a minimal MD or energy minimization.

    Args:
        pdb_path: Path to input PDB file.
        out_traj: Path for output trajectory.
        steps: Number of MD steps (small for testing).

    Raises:
        NotImplementedError: Real MD engines are not bundled in this scaffold.
    """
    pdb = Path(pdb_path)
    if not pdb.exists():
        raise FileNotFoundError(f"PDB not found: {pdb_path}")
    # For real use: integrate OpenMM or call an external GROMACS workflow here.
    raise NotImplementedError(
        "MD execution is a placeholder. Integrate OpenMM/GROMACS as needed."
    )


if __name__ == "__main__":
    print("md_simulation module loaded. This is a placeholder for real MD runs.")

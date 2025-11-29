"""Simple workflow to run descriptor calculations on a FASTA/sequence file.

Usage:
    python -m src.workflow data/sample_sequence.fasta
"""
import sys
from pathlib import Path
from src import descriptors


def read_fasta(path: str) -> str:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(path)
    seq = []
    with p.open() as fh:
        for line in fh:
            if line.startswith(">"):
                continue
            seq.append(line.strip())
    return "".join(seq)


def run(path: str) -> None:
    seq = read_fasta(path)
    hyd = descriptors.compute_hydrophobicity(seq)
    agg = descriptors.compute_aggregation_propensity(seq)
    charge = descriptors.compute_charge_variants(seq)
    print(f"Sequence length: {len(seq)}")
    print(f"Hydrophobicity (KD avg): {hyd:.3f}")
    print(f"Aggregation-propensity (proxy): {agg:.3f}")
    print(f"Charge profile: {charge}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m src.workflow data/sample_sequence.fasta")
        sys.exit(1)
    run(sys.argv[1])

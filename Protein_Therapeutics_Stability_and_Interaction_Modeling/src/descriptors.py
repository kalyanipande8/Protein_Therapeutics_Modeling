"""Descriptor calculation utilities for protein sequences.

These are light-weight placeholder implementations suitable for small-scale testing
and demonstration. Replace or extend with production-grade methods as needed.
"""
from typing import Dict

KD_SCALE = {
    'A': 1.8, 'R': -4.5, 'N': -3.5, 'D': -3.5, 'C': 2.5,
    'Q': -3.5, 'E': -3.5, 'G': -0.4, 'H': -3.2, 'I': 4.5,
    'L': 3.8, 'K': -3.9, 'M': 1.9, 'F': 2.8, 'P': -1.6,
    'S': -0.8, 'T': -0.7, 'W': -0.9, 'Y': -1.3, 'V': 4.2
}

def compute_hydrophobicity(seq: str) -> float:
    """Compute average Kyte-Doolittle hydrophobicity for a sequence.

    Args:
        seq: Protein sequence (one-letter codes)

    Returns:
        Average hydrophobicity (float)
    """
    seq = seq.upper()
    vals = [KD_SCALE.get(aa, 0.0) for aa in seq if aa.isalpha()]
    if not vals:
        return 0.0
    return sum(vals) / len(vals)


def compute_aggregation_propensity(seq: str) -> float:
    """Simple aggregation propensity proxy: fraction of strongly hydrophobic residues.

    This is a placeholder — consider replacing with Tango/AGGRESCAN or ML models.
    """
    seq = seq.upper()
    hydrophobic = {"A", "V", "I", "L", "M", "F", "Y", "W"}
    counted = [aa for aa in seq if aa.isalpha()]
    if not counted:
        return 0.0
    frac = sum(1 for aa in counted if aa in hydrophobic) / len(counted)
    return frac


def compute_charge_variants(seq: str, pH: float = 7.0) -> Dict[str, float]:
    """Estimate net charge using simple pKa values for side chains (Henderson-Hasselbalch).

    Returns a dict with `net_charge` and `positive_fraction`/`negative_fraction`.
    This is an approximation — for accurate charge variants consider using PROPKA or PEAKS.
    """
    # simplified pKa values
    pka = {'D': 4.0, 'E': 4.4, 'C': 8.3, 'Y': 10.1, 'K': 10.5, 'R': 12.5, 'H': 6.0}
    counts = {aa: seq.upper().count(aa) for aa in pka.keys()}
    # N-term and C-term approximations
    n_term = 9.0
    c_term = 2.0
    pos = 0.0
    neg = 0.0
    # basic groups
    # positive: K, R, H (partially)
    for aa in ['K', 'R', 'H']:
        if counts.get(aa, 0):
            ka = pka[aa]
            frac = 1.0 / (1.0 + 10 ** (pH - ka))
            pos += counts[aa] * frac
    # negative: D, E, C, Y
    for aa in ['D', 'E', 'C', 'Y']:
        if counts.get(aa, 0):
            ka = pka[aa]
            frac = 1.0 / (1.0 + 10 ** (ka - pH))
            neg += counts[aa] * frac
    # termini
    pos += 1.0 / (1.0 + 10 ** (pH - n_term))
    neg += 1.0 / (1.0 + 10 ** (c_term - pH))

    net = pos - neg
    total = len([c for c in seq if c.isalpha()]) or 1
    return {
        'net_charge': net,
        'positive_fraction': pos / total,
        'negative_fraction': neg / total,
    }


if __name__ == "__main__":
    s = "MVKVYAPASSANMSVGFDVLGAAVTPVDGALLGDVVTVEAAETFSLNNLGQ"
    print("Hydrophobicity:", compute_hydrophobicity(s))
    print("Agg propensity:", compute_aggregation_propensity(s))
    print("Charge:", compute_charge_variants(s))

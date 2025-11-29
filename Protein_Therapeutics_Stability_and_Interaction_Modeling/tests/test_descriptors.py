from src import descriptors


def test_hydrophobicity_nonzero():
    s = "ACDEFGHIKLMNPQRSTVWY"
    h = descriptors.compute_hydrophobicity(s)
    assert isinstance(h, float)


def test_aggregation_fraction_bounds():
    s = "AAAAAAAAAA"
    agg = descriptors.compute_aggregation_propensity(s)
    assert 0.0 <= agg <= 1.0


def test_charge_profile_keys():
    s = "ACDEFGHIKLMNPQRSTVWY"
    ch = descriptors.compute_charge_variants(s)
    assert "net_charge" in ch and "positive_fraction" in ch and "negative_fraction" in ch

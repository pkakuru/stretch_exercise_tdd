from tax.calculator import calculate_tax


def test_no_tax_under_threshold():
    assert calculate_tax(10_000) == 0

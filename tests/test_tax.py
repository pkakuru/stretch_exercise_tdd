from tax.calculator import calculate_tax

def test_no_tax_under_threshold():
    assert calculate_tax(10_000) == 0

def test_tax_at_20000_is_20_percent():
    assert calculate_tax(20_000) == 0.2 * 20_000

def test_tax_at_40000_is_40_percent():
    assert calculate_tax(40_000) == 0.4 * 40_000

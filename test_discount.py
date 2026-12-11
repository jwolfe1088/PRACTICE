from discount import apply_discount
import pytest

@pytest.mark.parametrize("total, expected", [
    (500, 450.00),
    (100, 90.00),
    (501, 400.80),
    (99, 99.00),
    (101, 90.90),
    (99.99, 99.99),
    (500.01, 400.01),
    (0, 0.00)
])
def test_discount(total, expected):
    assert apply_discount(total) == expected

@pytest.mark.parametrize("total", [
    -0.01,
    -40
])
def test_negative_input(total):
    with pytest.raises(ValueError):
        apply_discount(total)
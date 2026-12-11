def apply_discount(total):
    """Return the order total after discount

    $100 or more: 10% off.
    Over $500: 20% off.
    Negative totals raise ValueError.
    """
    if total < 0:
        raise ValueError("total cannot be negative")
    if total > 500:
        return round(total * 0.8, 2)
    elif total >= 100:
        return round(total * 0.9, 2)
    return total
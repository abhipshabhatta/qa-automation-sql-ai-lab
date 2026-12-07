
def test_order_remaining_balance_demo():
    # Example order from OrderSprout
    total = 50
    paid = 10

    # Correct remaining balance: 50 - 10 = 40
    actual_remaining = total - paid

    # Intentionally incorrect expectation
    expected_remaining = 30

    assert actual_remaining == expected_remaining, (
        f"Expected €{expected_remaining} remaining, "
        f"but calculated €{actual_remaining}"
    )

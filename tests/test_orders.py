from orders import calculate_order_total


def test_order_total():
    assert calculate_order_total([10, 20]) == 35
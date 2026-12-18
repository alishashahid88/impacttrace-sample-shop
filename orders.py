from pricing import calculate_subtotal
from shipping import get_shipping_fee


def calculate_order_total(item_prices):
    subtotal = calculate_subtotal(item_prices)
    shipping_fee = get_shipping_fee()

    return subtotal + shipping_fee
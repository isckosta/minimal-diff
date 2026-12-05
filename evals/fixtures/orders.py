def filter_by_status(orders, status):
    return [order for order in orders if order["status"] == status]


def list_orders(orders):
    return list(orders)


def discount_percent(customer_type):
    return 5 if customer_type == "member" else 0


def total_cents(subtotal_cents, customer_type):
    if subtotal_cents < 0:
        raise ValueError("subtotal must be nonnegative")
    return subtotal_cents - subtotal_cents * discount_percent(customer_type) // 100


def can_cancel(order, user_id):
    return order["owner_id"] == user_id and order["status"] == "pending"

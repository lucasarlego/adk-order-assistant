from ..data import ORDERS


def get_order(number: str) -> dict:
    """Looks up the items, status, expected delivery and total of an order.

    Args:
        number: Order number, digits only.
    """
    if number not in ORDERS:
        return {"result": "error", "message": f"Order {number} not found."}
    return {"result": "ok", **ORDERS[number]}

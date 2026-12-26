from ..data import EXCHANGE_POLICIES


def get_exchange_policy(reason: str) -> dict:
    """Looks up the deadline and conditions to exchange or return a product.

    Args:
        reason: "change_of_mind" or "defect".
    """
    if reason not in EXCHANGE_POLICIES:
        return {"result": "error", "message": f"Accepted reasons: {', '.join(EXCHANGE_POLICIES)}."}
    return {"result": "ok", "policy": EXCHANGE_POLICIES[reason]}

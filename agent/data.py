"""Fictional data, in place of the shop's system. Prices in Brazilian reais."""

ORDERS = {
    "1001": {"items": ["Moka pot"], "status": "shipped", "expected_delivery": "Friday", "total_brl": 189.90},
    "1002": {
        "items": ["Manual grinder", "Coffee 500 g"],
        "status": "being prepared",
        "expected_delivery": "Tuesday",
        "total_brl": 264.80,
    },
    "1003": {"items": ["Electric kettle"], "status": "delivered", "expected_delivery": None, "total_brl": 219.00},
}

EXCHANGE_POLICIES = {
    "change_of_mind": "Up to 7 days after delivery, with the product unused. The shop pays for the return shipping.",
    "defect": "Up to 90 days after delivery. The shop replaces the product or refunds the amount.",
}

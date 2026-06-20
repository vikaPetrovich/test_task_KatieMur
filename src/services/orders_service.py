from datetime import datetime
from decimal import Decimal

from src.schemas.order import OrderData


def normalize_order(raw_order: dict) -> OrderData:
    status = (
        "cancelled"
        if raw_order.get("isCancel")
        else "active"
    )

    return OrderData(
        order_date=datetime.fromisoformat(
            raw_order["date"]
        ),
        article=raw_order["nmId"],
        product_name=raw_order["subject"],
        status=status,
        price=Decimal(
            str(raw_order["finishedPrice"])
        ),
    )


def normalize_orders(
    raw_orders: list[dict],
) -> list[OrderData]:
    return [
        normalize_order(raw_order)
        for raw_order in raw_orders
    ]
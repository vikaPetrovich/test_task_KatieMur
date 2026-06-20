from datetime import date, timedelta

from src.clients.telegram import send_message
from src.clients.wildberries import get_orders
from src.core.config import OUTPUT_DIR
from src.services.orders_service import normalize_orders
from src.services.report_service import (
    build_telegram_message,
    get_top_articles,
    save_orders_to_csv,
)


def main() -> None:
    yesterday = date.today() - timedelta(days=1)

    raw_orders = get_orders(yesterday)
    orders = normalize_orders(raw_orders)

    output_path = (
        OUTPUT_DIR
        / f"orders_{yesterday.isoformat()}.csv"
    )

    save_orders_to_csv(
        orders=orders,
        output_path=output_path,
    )

    top_articles = get_top_articles(orders)

    message = build_telegram_message(
        report_date=yesterday,
        orders_count=len(orders),
        top_articles=top_articles,
    )

    send_message(message)

    print(f"Дата: {yesterday}")
    print(f"Получено заказов: {len(raw_orders)}")
    print(f"Преобразовано заказов: {len(orders)}")
    print(f"CSV сохранён: {output_path}")
    print("Сообщение отправлено в Telegram")


if __name__ == "__main__":
    main()
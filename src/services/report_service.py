import csv
from collections import Counter
from datetime import date
from pathlib import Path

from src.schemas.order import OrderData


CSV_COLUMNS = [
    "order_date",
    "article",
    "product_name",
    "status",
    "price",
]


def save_orders_to_csv(
    orders: list[OrderData],
    output_path: Path,
) -> None:
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with output_path.open(
        mode="w",
        encoding="utf-8-sig",
        newline="",
    ) as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=CSV_COLUMNS,
            delimiter=";",
        )

        writer.writeheader()

        for order in orders:
            writer.writerow(
                {
                    "order_date": order.order_date.strftime("%d-%m-%Y"),
                    "article": order.article,
                    "product_name": order.product_name,
                    "status": order.status,
                    "price": format(order.price, ".2f").replace(".", ","),
                }
            )


def get_top_articles(
    orders: list[OrderData],
    limit: int = 3,
) -> list[tuple[int, str, int]]:
    article_counts = Counter(
        order.article
        for order in orders
    )

    product_names = {}

    for order in orders:
        product_names.setdefault(
            order.article,
            order.product_name,
        )

    return [
        (
            article,
            product_names[article],
            count,
        )
        for article, count in article_counts.most_common(limit)
    ]


def get_orders_word(count: int) -> str:
    if count % 10 == 1 and count % 100 != 11:
        return "заказ"

    if count % 10 in {2, 3, 4} and count % 100 not in {12, 13, 14}:
        return "заказа"

    return "заказов"


def build_telegram_message(
    report_date: date,
    orders_count: int,
    top_articles: list[tuple[int, str, int]],
) -> str:
    lines = [
        f"Отчёт по заказам за {report_date.strftime('%d.%m.%Y')}",
        "",
        f"Всего заказов: {orders_count}",
        "",
        "Топ-3 товара по количеству заказов:",
    ]

    if not top_articles:
        lines.append("Заказы за выбранную дату отсутствуют.")
        return "\n".join(lines)

    for position, (article, product_name, count) in enumerate(
        top_articles,
        start=1,
    ):
        lines.extend(
            [
                "",
                f"{position}. {product_name}",
                f"Артикул: {article}",
                f"Количество: {count} {get_orders_word(count)}",
            ]
        )

    return "\n".join(lines)
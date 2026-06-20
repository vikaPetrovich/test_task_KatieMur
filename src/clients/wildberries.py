import time
from datetime import date

import requests

from src.core.config import WB_API_TOKEN


ORDERS_URL = (
    "https://statistics-api.wildberries.ru"
    "/api/v1/supplier/orders"
)

REQUEST_TIMEOUT = (20, 60)
MAX_ATTEMPTS = 3


def get_orders(order_date: date) -> list[dict]:
    params = {
        "dateFrom": order_date.isoformat(),
        "flag": 1,
    }

    headers = {
        "Authorization": WB_API_TOKEN,
    }

    with requests.Session() as session:
        session.trust_env = False

        for attempt in range(1, MAX_ATTEMPTS + 1):
            try:
                response = session.get(
                    url=ORDERS_URL,
                    params=params,
                    headers=headers,
                    timeout=REQUEST_TIMEOUT,
                )

                response.raise_for_status()
                break

            except requests.HTTPError as error:
                raise RuntimeError(
                    "Wildberries API вернул ошибку "
                    f"{response.status_code}: {response.text}"
                ) from error

            except (
                requests.Timeout,
                requests.ConnectionError,
            ) as error:
                if attempt == MAX_ATTEMPTS:
                    raise RuntimeError(
                        "Не удалось получить данные от Wildberries "
                        f"после {MAX_ATTEMPTS} попыток"
                    ) from error

                delay = 2 ** (attempt - 1)

                print(
                    "Ошибка соединения с Wildberries. "
                    f"Повтор через {delay} сек."
                )

                time.sleep(delay)

            except requests.RequestException as error:
                raise RuntimeError(
                    "Ошибка при обращении к Wildberries API: "
                    f"{error}"
                ) from error

    try:
        orders = response.json()
    except ValueError as error:
        raise RuntimeError(
            "Wildberries API вернул некорректный JSON"
        ) from error

    if not isinstance(orders, list):
        raise RuntimeError(
            "Wildberries API вернул данные "
            "в неожиданном формате"
        )

    return orders
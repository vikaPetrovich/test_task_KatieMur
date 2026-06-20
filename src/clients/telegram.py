import requests

from src.core.config import (
    TELEGRAM_BOT_TOKEN,
    TELEGRAM_CHAT_ID,
)


REQUEST_TIMEOUT = 30


def send_message(text: str) -> None:
    if not TELEGRAM_BOT_TOKEN:
        raise RuntimeError(
            "Environment variable TELEGRAM_BOT_TOKEN is not set"
        )

    if not TELEGRAM_CHAT_ID:
        raise RuntimeError(
            "Environment variable TELEGRAM_CHAT_ID is not set"
        )

    url = (
        f"https://api.telegram.org/"
        f"bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    )

    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": text,
    }

    with requests.Session() as session:
        try:
            response = session.post(
                url=url,
                json=payload,
                timeout=REQUEST_TIMEOUT,
            )

            response.raise_for_status()

        except requests.Timeout as error:
            raise RuntimeError(
                "Превышено время ожидания ответа от Telegram"
            ) from error

        except requests.ConnectionError as error:
            raise RuntimeError(
                "Не удалось подключиться к Telegram API"
            ) from error

        except requests.HTTPError as error:
            raise RuntimeError(
                "Telegram API вернул ошибку "
                f"{response.status_code}: {response.text}"
            ) from error

        except requests.RequestException as error:
            raise RuntimeError(
                f"Ошибка при обращении к Telegram API: {error}"
            ) from error
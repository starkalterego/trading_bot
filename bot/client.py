import os

from dotenv import load_dotenv

from bot.exceptions import ApiConnectionError, ConfigurationError, OrderPlacementError
from bot.logging_config import setup_logger

logger = setup_logger(__name__)


def _load_credentials() -> tuple[str, str]:
    load_dotenv()

    api_key = os.getenv("BINANCE_API_KEY")
    secret_key = os.getenv("BINANCE_SECRET_KEY")

    if not api_key or api_key == "your_testnet_api_key_here":
        raise ConfigurationError(
            "BINANCE_API_KEY is not set. "
            "Copy .env.example to .env and add your testnet API key."
        )
    if not secret_key or secret_key == "your_testnet_secret_key_here":
        raise ConfigurationError(
            "BINANCE_SECRET_KEY is not set. "
            "Copy .env.example to .env and add your testnet secret key."
        )

    return api_key, secret_key


def _create_client():
    from binance.client import Client
    from binance.exceptions import BinanceRequestException

    api_key, secret_key = _load_credentials()

    try:
        client = Client(api_key, secret_key, testnet=True)
        logger.info("Binance Futures Testnet client initialized successfully.")
        return client
    except BinanceRequestException as exc:
        raise ApiConnectionError(f"Failed to connect to Binance Testnet: {exc}") from exc
    except Exception as exc:
        raise ApiConnectionError(
            f"Unexpected error during client initialization: {exc}"
        ) from exc


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None = None,
) -> dict:
    from binance.exceptions import BinanceAPIException, BinanceRequestException
    import requests.exceptions

    client = _create_client()

    # Build order parameters
    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": str(quantity),
    }

    if order_type.upper() == "LIMIT":
        params["timeInForce"] = "GTC"
        params["price"] = str(price)

    logger.info("Placing order: %s", params)

    try:
        response = client.futures_create_order(**params)
        logger.info(
            "Order placed successfully: orderId=%s status=%s",
            response.get("orderId"),
            response.get("status"),
        )
        return response

    except BinanceAPIException as exc:
        logger.error("Binance API error: code=%s message=%s", exc.code, exc.message)
        raise OrderPlacementError(code=exc.code, api_message=exc.message) from exc

    except BinanceRequestException as exc:
        logger.error("Binance request error: %s", exc)
        raise ApiConnectionError(f"Binance request failed: {exc}") from exc

    except requests.exceptions.ConnectionError as exc:
        logger.error("Network connection error: %s", exc)
        raise ApiConnectionError("Network connection failed. Check your internet.") from exc

    except requests.exceptions.Timeout as exc:
        logger.error("Request timed out: %s", exc)
        raise ApiConnectionError("Request to Binance timed out.") from exc

    except Exception as exc:
        logger.error("Unexpected error placing order: %s", exc)
        raise ApiConnectionError(f"Unexpected error: {exc}") from exc

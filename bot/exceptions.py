
class TradingBotError(Exception):
    pass


class ValidationError(TradingBotError):
    def __init__(self, field: str, message: str) -> None:
        self.field = field
        self.message = message
        super().__init__(f"Validation failed for '{field}': {message}")


class ConfigurationError(TradingBotError):
    pass


class OrderPlacementError(TradingBotError):
    def __init__(self, code: int | None, api_message: str) -> None:
        self.code = code
        self.api_message = api_message
        prefix = f"[Binance Error {code}] " if code else ""
        super().__init__(f"{prefix}{api_message}")


class ApiConnectionError(TradingBotError):
    pass

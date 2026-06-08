from __future__ import annotations

from typing import TYPE_CHECKING

from bot.exceptions import ValidationError

if TYPE_CHECKING:
    from bot.orders import OrderRequest

VALID_SIDES = ("BUY", "SELL")
VALID_ORDER_TYPES = ("MARKET", "LIMIT")


def validate_order(order: OrderRequest) -> None:
    _validate_symbol(order.symbol)
    _validate_side(order.side)
    _validate_order_type(order.order_type)
    _validate_quantity(order.quantity)
    _validate_price(order.price, order.order_type)


def _validate_symbol(symbol: str) -> None:
    if not symbol or not symbol.strip():
        raise ValidationError("symbol", "Symbol must not be empty.")


def _validate_side(side: str) -> None:
    if side.upper() not in VALID_SIDES:
        raise ValidationError(
            "side",
            f"Side must be one of {VALID_SIDES}. Got '{side}'.",
        )


def _validate_order_type(order_type: str) -> None:
    if order_type.upper() not in VALID_ORDER_TYPES:
        raise ValidationError(
            "order_type",
            f"Order type must be one of {VALID_ORDER_TYPES}. Got '{order_type}'.",
        )


def _validate_quantity(quantity: float) -> None:
    if not isinstance(quantity, (int, float)):
        raise ValidationError("quantity", f"Quantity must be numeric. Got '{quantity}'.")
    if quantity <= 0:
        raise ValidationError("quantity", f"Quantity must be positive. Got {quantity}.")


def _validate_price(price: float | None, order_type: str) -> None:
    if order_type.upper() == "LIMIT":
        if price is None:
            raise ValidationError("price", "Price is required for LIMIT orders.")
        if not isinstance(price, (int, float)):
            raise ValidationError("price", f"Price must be numeric. Got '{price}'.")
        if price <= 0:
            raise ValidationError("price", f"Price must be positive. Got {price}.")

from __future__ import annotations

from dataclasses import dataclass

from bot import client
from bot.logging_config import setup_logger
from bot.validators import validate_order

logger = setup_logger(__name__)


@dataclass
class OrderRequest:
    symbol: str
    side: str
    order_type: str
    quantity: float
    price: float | None = None

    def __post_init__(self) -> None:
        self.symbol = self.symbol.upper().strip()
        self.side = self.side.upper().strip()
        self.order_type = self.order_type.upper().strip()


@dataclass
class OrderResult:
    order_id: int
    symbol: str
    side: str
    order_type: str
    status: str
    executed_qty: str
    avg_price: str


def execute_order(request: OrderRequest) -> OrderResult:
    logger.info("Processing order request: %s", request)

    # Step 1: Validate
    validate_order(request)

    # Step 2: Submit
    response = client.place_order(
        symbol=request.symbol,
        side=request.side,
        order_type=request.order_type,
        quantity=request.quantity,
        price=request.price,
    )

    # Step 3: Normalize
    result = OrderResult(
        order_id=response.get("orderId", 0),
        symbol=response.get("symbol", request.symbol),
        side=response.get("side", request.side),
        order_type=response.get("type", request.order_type),
        status=response.get("status", "UNKNOWN"),
        executed_qty=response.get("executedQty", "0"),
        avg_price=response.get("avgPrice", "0"),
    )

    logger.info("Order result: %s", result)
    return result


def format_request_summary(request: OrderRequest) -> str:
    lines = [
        "─── Order Request ───────────────────────",
        f"  Symbol     : {request.symbol}",
        f"  Side       : {request.side}",
        f"  Type       : {request.order_type}",
        f"  Quantity   : {request.quantity}",
    ]
    if request.order_type == "LIMIT" and request.price is not None:
        lines.append(f"  Price      : {request.price}")
    lines.append("─────────────────────────────────────────")
    return "\n".join(lines)


def format_result_summary(result: OrderResult) -> str:
    lines = [
        "─── Order Result ────────────────────────",
        f"  Order ID   : {result.order_id}",
        f"  Symbol     : {result.symbol}",
        f"  Side       : {result.side}",
        f"  Type       : {result.order_type}",
        f"  Status     : {result.status}",
        f"  Filled Qty : {result.executed_qty}",
        f"  Avg Price  : {result.avg_price}",
        "─────────────────────────────────────────",
    ]
    return "\n".join(lines)

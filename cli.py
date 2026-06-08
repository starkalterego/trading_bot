import sys

import click

from bot import OrderRequest, execute_order
from bot.exceptions import TradingBotError
from bot.logging_config import setup_logger
from bot.orders import format_request_summary, format_result_summary

logger = setup_logger(__name__)


@click.command(context_settings={"help_option_names": ["-h", "--help"]})
@click.option(
    "--symbol",
    required=True,
    type=str,
    help="Trading pair symbol (e.g., BTCUSDT).",
)
@click.option(
    "--side",
    required=True,
    type=click.Choice(["BUY", "SELL"], case_sensitive=False),
    help="Order side: BUY or SELL.",
)
@click.option(
    "--order-type",
    required=True,
    type=click.Choice(["MARKET", "LIMIT"], case_sensitive=False),
    help="Order type: MARKET or LIMIT.",
)
@click.option(
    "--quantity",
    required=True,
    type=float,
    help="Order quantity (must be positive).",
)
@click.option(
    "--price",
    required=False,
    type=float,
    default=None,
    help="Limit price (required for LIMIT orders).",
)
def main(symbol: str, side: str, order_type: str, quantity: float, price: float | None) -> None:
    """Binance Futures Testnet Trading Bot."""
    request = OrderRequest(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
    )

    click.echo()
    click.echo(click.style(format_request_summary(request), fg="cyan"))
    click.echo()

    try:
        result = execute_order(request)

        click.echo(click.style(format_result_summary(result), fg="green"))
        click.echo()
        click.echo(click.style("✓ Order placed successfully.", fg="green", bold=True))
        click.echo()

    except TradingBotError as exc:
        click.echo()
        click.echo(click.style(f"✗ {exc}", fg="red", bold=True))
        click.echo()
        logger.error("Order failed: %s", exc)
        sys.exit(1)

    except Exception as exc:
        click.echo()
        click.echo(click.style("✗ An unexpected error occurred.", fg="red", bold=True))
        click.echo(click.style(f"  Details: {exc}", fg="red"))
        click.echo()
        logger.error("Unexpected error: %s", exc, exc_info=True)
        sys.exit(2)


if __name__ == "__main__":
    main()

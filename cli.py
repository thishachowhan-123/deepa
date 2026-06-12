import argparse

from bot.client import MockBinanceClient
from bot.orders import OrderManager
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)


def main():

    parser = argparse.ArgumentParser(
        description="Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True
    )

    parser.add_argument(
        "--side",
        required=True
    )

    parser.add_argument(
        "--type",
        required=True
    )

    parser.add_argument(
        "--quantity",
        required=True
    )

    parser.add_argument(
        "--price"
    )

    args = parser.parse_args()

    try:

        symbol = args.symbol.upper()

        side = validate_side(
            args.side
        )

        order_type = validate_order_type(
            args.type
        )

        quantity = validate_quantity(
            args.quantity
        )

        client = MockBinanceClient()

        manager = OrderManager(
            client
        )

        print("\n===== ORDER SUMMARY =====")
        print(f"Symbol : {symbol}")
        print(f"Side   : {side}")
        print(f"Type   : {order_type}")
        print(f"Qty    : {quantity}")

        if order_type == "LIMIT":

            if not args.price:
                raise ValueError(
                    "Price is required for LIMIT order"
                )

            price = validate_price(
                args.price
            )

            response = manager.place_limit_order(
                symbol,
                side,
                quantity,
                price
            )

        else:

            response = manager.place_market_order(
                symbol,
                side,
                quantity
            )

        print("\n===== ORDER RESPONSE =====")
        print(
            f"Order ID: {response.get('orderId')}"
        )

        print(
            f"Status: {response.get('status')}"
        )

        print(
            f"Executed Qty: {response.get('executedQty')}"
        )

        print(
            f"Avg Price: {response.get('avgPrice', 'N/A')}"
        )

        print("\n✅ Success")

    except Exception as e:

        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    main()
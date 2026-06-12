from bot.logging_config import logger


class OrderManager:

    def __init__(self, client):
        self.client = client

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):

        logger.info(
            f"MARKET | {symbol} | {side} | {quantity}"
        )

        response = self.client.create_order(
            symbol=symbol,
            side=side,
            order_type="MARKET",
            quantity=quantity
        )

        logger.info(f"Response: {response}")

        return response

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        logger.info(
            f"LIMIT | {symbol} | {side} | {quantity} | {price}"
        )

        response = self.client.create_order(
            symbol=symbol,
            side=side,
            order_type="LIMIT",
            quantity=quantity,
            price=price
        )

        logger.info(response)

        return response
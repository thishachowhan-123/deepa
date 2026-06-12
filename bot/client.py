class MockBinanceClient:

    def create_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None
    ):

        if order_type == "MARKET":
            return {
                "orderId": 123456,
                "status": "FILLED",
                "executedQty": str(quantity),
                "avgPrice": "105000"
            }

        return {
            "orderId": 123457,
            "status": "NEW",
            "executedQty": "0",
            "price": str(price)
        }
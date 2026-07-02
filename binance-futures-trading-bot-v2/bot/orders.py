from bot.client import BinanceClient
from bot.validators import validate_order
from bot.logging_config import get_logger


logger = get_logger()


class OrderService:

    def __init__(self):

        self.client = BinanceClient()

    def place_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None,
    ):

        data = validate_order(
            symbol,
            side,
            order_type,
            quantity,
            price,
        )

        logger.info(
            f"Request -> {data}"
        )

        response = self.client.place_order(
            symbol=data["symbol"],
            side=data["side"],
            order_type=data["order_type"],
            quantity=data["quantity"],
            price=data["price"],
        )

        logger.info(
            f"Response -> {response}"
        )

        return response
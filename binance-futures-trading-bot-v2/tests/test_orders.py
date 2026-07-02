from unittest.mock import patch

from bot.orders import OrderService


def test_place_order():

    with patch(
        "bot.client.BinanceClient.place_order"
    ) as mocked:

        mocked.return_value = {
            "orderId": 12345,
            "status": "NEW",
            "executedQty": "0",
        }

        service = OrderService()

        result = service.place_order(
            "BTCUSDT",
            "BUY",
            "LIMIT",
            0.01,
            30000,
        )

        assert result["orderId"] == 12345
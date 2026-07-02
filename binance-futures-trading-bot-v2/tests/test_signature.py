from bot.client import BinanceClient


def test_signature():

    client = BinanceClient()

    params = {
        "symbol": "BTCUSDT",
        "side": "BUY",
    }

    signature = client._sign(params)

    assert isinstance(signature, str)

    assert len(signature) == 64
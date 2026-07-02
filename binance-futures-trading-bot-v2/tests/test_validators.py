import pytest

from bot.validators import (
    validate_order,
    ValidationError,
)


def test_market_order():

    order = validate_order(
        "BTCUSDT",
        "BUY",
        "MARKET",
        0.01,
    )

    assert order["symbol"] == "BTCUSDT"
    assert order["side"] == "BUY"
    assert order["order_type"] == "MARKET"


def test_limit_requires_price():

    with pytest.raises(ValidationError):

        validate_order(
            "BTCUSDT",
            "BUY",
            "LIMIT",
            0.01,
        )


def test_negative_quantity():

    with pytest.raises(ValidationError):

        validate_order(
            "BTCUSDT",
            "BUY",
            "MARKET",
            -1,
        )
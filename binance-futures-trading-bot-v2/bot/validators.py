from decimal import Decimal

from bot.exceptions import ValidationError


VALID_SIDES = {"BUY", "SELL"}

VALID_TYPES = {"MARKET", "LIMIT"}


def validate_symbol(symbol: str):

    if not symbol:
        raise ValidationError("Symbol cannot be empty")

    return symbol.upper()


def validate_side(side: str):

    side = side.upper()

    if side not in VALID_SIDES:
        raise ValidationError(
            "Side must be BUY or SELL"
        )

    return side


def validate_order_type(order_type: str):

    order_type = order_type.upper()

    if order_type not in VALID_TYPES:
        raise ValidationError(
            "Order type must be MARKET or LIMIT"
        )

    return order_type


def validate_quantity(quantity):

    try:

        quantity = Decimal(str(quantity))

    except Exception:

        raise ValidationError(
            "Invalid quantity"
        )

    if quantity <= 0:
        raise ValidationError(
            "Quantity must be greater than 0"
        )

    return quantity


def validate_price(price):

    try:

        price = Decimal(str(price))

    except Exception:

        raise ValidationError(
            "Invalid price"
        )

    if price <= 0:
        raise ValidationError(
            "Price must be greater than 0"
        )

    return price


def validate_order(
    symbol,
    side,
    order_type,
    quantity,
    price=None,
):

    symbol = validate_symbol(symbol)

    side = validate_side(side)

    order_type = validate_order_type(
        order_type
    )

    quantity = validate_quantity(
        quantity
    )

    if order_type == "LIMIT":

        if price is None:

            raise ValidationError(
                "LIMIT order requires price"
            )

        price = validate_price(price)

    return {
        "symbol": symbol,
        "side": side,
        "order_type": order_type,
        "quantity": quantity,
        "price": price,
    }
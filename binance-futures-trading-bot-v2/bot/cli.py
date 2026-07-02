import argparse

from bot.orders import OrderService


def run():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading Symbol (BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
    )

    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"],
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Price (Required only for LIMIT orders)",
    )

    args = parser.parse_args()

    # Validate LIMIT order price
    if args.type == "LIMIT" and args.price is None:
        parser.error("--price is required for LIMIT orders")

    service = OrderService()

    print("\n========== ORDER REQUEST ==========")

    print(f"Symbol     : {args.symbol}")
    print(f"Side       : {args.side}")
    print(f"Type       : {args.type}")
    print(f"Quantity   : {args.quantity}")

    if args.type == "LIMIT":
        print(f"Price      : {args.price}")

    print("===================================\n")

    response = service.place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price,
    )

    print("\n========== ORDER RESPONSE ==========")

    print(f"Order ID      : {response.get('orderId')}")
    print(f"Status        : {response.get('status')}")
    print(f"Executed Qty  : {response.get('executedQty')}")
    print(f"Average Price : {response.get('avgPrice')}")

    print("\n✅ SUCCESS")
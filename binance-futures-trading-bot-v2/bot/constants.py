"""
Project constants.

Keeping constants in one place avoids "magic strings"
throughout the application.
"""

from enum import Enum


class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderType(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"


DEFAULT_TIMEOUT = 10

DEFAULT_RECV_WINDOW = 5000

LOG_FILE = "logs/trading_bot.log"

API_VERSION = "/fapi/v1"
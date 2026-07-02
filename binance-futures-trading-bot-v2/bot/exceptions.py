"""
Custom exceptions for the trading bot.
"""


class TradingBotError(Exception):
    """Base exception for the project."""


class ValidationError(TradingBotError):
    """Raised when user input is invalid."""


class BinanceAPIError(TradingBotError):
    """Raised when Binance returns an error."""


class NetworkError(TradingBotError):
    """Raised for network related problems."""
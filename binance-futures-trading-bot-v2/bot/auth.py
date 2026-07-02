"""
Authentication utilities for Binance API.
"""

from __future__ import annotations

import hashlib
import hmac
import time
from urllib.parse import urlencode


class BinanceAuth:
    """
    Handles Binance HMAC SHA256 authentication.
    """

    def __init__(self, secret_key: str):
        self.secret_key = secret_key.encode("utf-8")

    @staticmethod
    def timestamp() -> int:
        """
        Current timestamp in milliseconds.
        """
        return int(time.time() * 1000)

    def sign(self, params: dict) -> str:
        """
        Generate HMAC SHA256 signature.
        """

        query_string = urlencode(params, doseq=True)

        signature = hmac.new(
            self.secret_key,
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()

        return signature
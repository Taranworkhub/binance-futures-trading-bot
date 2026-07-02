import hashlib
import hmac
import time
from urllib.parse import urlencode

import requests

from bot.config import get_settings
from bot.constants import DEFAULT_TIMEOUT, DEFAULT_RECV_WINDOW
from bot.exceptions import BinanceAPIError, NetworkError


class BinanceClient:
    """
    Binance Futures Testnet REST Client.
    """

    def __init__(self):
        settings = get_settings()

        self.api_key = settings.api_key
        self.secret_key = settings.secret_key
        self.base_url = settings.base_url.rstrip("/")

        self.session = requests.Session()
        self.session.headers.update(
            {
                "X-MBX-APIKEY": self.api_key
            }
        )

    @staticmethod
    def _timestamp():
        return int(time.time() * 1000)

    def _sign(self, params: dict) -> str:
        query_string = urlencode(params, doseq=True)

        return hmac.new(
            self.secret_key.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()

    def _request(self, method: str, endpoint: str, params=None):

        if params is None:
            params = {}

        params["timestamp"] = self._timestamp()
        params["recvWindow"] = DEFAULT_RECV_WINDOW
        params["signature"] = self._sign(params)

        url = self.base_url + endpoint

        try:

            if method.upper() == "GET":

                response = self.session.get(
                    url,
                    params=params,
                    timeout=DEFAULT_TIMEOUT,
                )

            elif method.upper() == "POST":

                response = self.session.post(
                    url,
                    params=params,
                    timeout=DEFAULT_TIMEOUT,
                )

            else:
                raise ValueError(f"Unsupported HTTP method: {method}")

        except requests.exceptions.RequestException as exc:
            raise NetworkError(str(exc))

        if not response.ok:

            try:
                error = response.json()

                raise BinanceAPIError(
                    f"{error.get('code')} : {error.get('msg')}"
                )

            except ValueError:
                raise BinanceAPIError(response.text)

        return response.json()

    def ping(self):

        try:

            response = self.session.get(
                self.base_url + "/fapi/v1/ping",
                timeout=DEFAULT_TIMEOUT,
            )

            return response.status_code == 200

        except requests.exceptions.RequestException:
            return False

    def place_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None,
    ):

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": str(quantity),
        }

        if order_type.upper() == "LIMIT":

            params["price"] = str(price)
            params["timeInForce"] = "GTC"

        return self._request(
            "POST",
            "/fapi/v1/order",
            params,
        )
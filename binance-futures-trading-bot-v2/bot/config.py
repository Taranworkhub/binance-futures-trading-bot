"""
Configuration loader.
"""

from dataclasses import dataclass
from pathlib import Path
import os

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    api_key: str
    secret_key: str
    base_url: str


def get_settings() -> Settings:

    return Settings(
        api_key=os.getenv("BINANCE_API_KEY", ""),
        secret_key=os.getenv("BINANCE_SECRET_KEY", ""),
        base_url=os.getenv(
            "BINANCE_BASE_URL",
            "https://testnet.binancefuture.com",
        ),
    )
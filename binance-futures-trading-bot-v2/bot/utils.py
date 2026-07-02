"""
Utility helper functions.
"""

from decimal import Decimal


def to_decimal(value) -> Decimal:
    """
    Convert user input into Decimal.
    """

    return Decimal(str(value))
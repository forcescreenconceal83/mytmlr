# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Tiingo provider package."""

from crocodile.equity.providers.tiingo.client import (
    TiingoClient,
    TiingoError,
    TiingoQuotaError,
    TiingoRateLimitError,
    TiingoTicker,
)

__all__ = [
    "TiingoClient",
    "TiingoError",
    "TiingoQuotaError",
    "TiingoRateLimitError",
    "TiingoTicker",
]

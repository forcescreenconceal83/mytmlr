# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

from typing import Protocol, runtime_checkable

from crocodile.core.schema.records import DepthProfile


@runtime_checkable
class DepthSource(Protocol):
    async def snapshot(self, symbol: str) -> DepthProfile: ...

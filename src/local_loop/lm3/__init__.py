"""LM3（Local Multiplier 3）循環測定ツール.

地域内でお金が3ラウンド循環する度合いを測る実務指標 LM3 を算出する。
詳細な手法は docs/methods/lm3-methodology.md を参照。
"""

from local_loop.lm3.calculator import calculate_lm3
from local_loop.lm3.io import load_transactions, save_result
from local_loop.lm3.leakage import LeakageReport, analyze_leakage
from local_loop.lm3.models import (
    CATEGORIES,
    ROUNDS,
    LM3Error,
    LM3Result,
    Transaction,
)

__all__ = [
    "CATEGORIES",
    "ROUNDS",
    "LM3Error",
    "LM3Result",
    "LeakageReport",
    "Transaction",
    "analyze_leakage",
    "calculate_lm3",
    "load_transactions",
    "save_result",
]

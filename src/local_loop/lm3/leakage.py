"""漏れ（leakage）分析.

各ラウンドの域外流出額・域内調達率と、漏れの大きいカテゴリを算出する。
漏れ = そのラウンドの総額 - 域内額。
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass, field

from local_loop.lm3.models import Transaction


@dataclass(frozen=True, slots=True)
class LeakageReport:
    """漏れ分析の結果.

    Attributes:
        round2_total: Round2の総支出額。
        round2_leakage: Round2の域外流出額（漏れ）。
        round3_total: Round3の総支出額。
        round3_leakage: Round3の域外流出額（漏れ）。
        total_leakage: Round2・Round3を合わせた漏れの合計。
        leakage_by_category: カテゴリ別の漏れ合計（Round2・Round3合算）。

    """

    round2_total: float
    round2_leakage: float
    round3_total: float
    round3_leakage: float
    total_leakage: float
    leakage_by_category: dict[str, float] = field(default_factory=dict)

    def __str__(self) -> str:
        """人が読めるサマリ文字列を返す."""
        cats = ", ".join(f"{k}: {v:,.0f}" for k, v in sorted(self.leakage_by_category.items()))
        return (
            f"漏れ合計             : {self.total_leakage:,.0f}\n"
            f"  Round2 漏れ        : {self.round2_leakage:,.0f} / {self.round2_total:,.0f}\n"
            f"  Round3 漏れ        : {self.round3_leakage:,.0f} / {self.round3_total:,.0f}\n"
            f"  カテゴリ別漏れ     : {cats}"
        )


def analyze_leakage(transactions: Iterable[Transaction]) -> LeakageReport:
    """取引の集合から漏れレポートを作成する.

    Args:
        transactions: Transaction の集合。

    Returns:
        LeakageReport。ラウンド別・カテゴリ別の漏れを保持する。

    """
    txs = list(transactions)

    def total(round_no: int) -> float:
        return sum(t.amount for t in txs if t.round == round_no)

    def local(round_no: int) -> float:
        return sum(t.amount for t in txs if t.round == round_no and t.is_local)

    round2_total = total(2)
    round3_total = total(3)
    round2_leakage = round2_total - local(2)
    round3_leakage = round3_total - local(3)

    by_category: dict[str, float] = defaultdict(float)
    for t in txs:
        if t.round in (2, 3) and not t.is_local:
            by_category[t.category] += t.amount

    return LeakageReport(
        round2_total=round2_total,
        round2_leakage=round2_leakage,
        round3_total=round3_total,
        round3_leakage=round3_leakage,
        total_leakage=round2_leakage + round3_leakage,
        leakage_by_category=dict(by_category),
    )

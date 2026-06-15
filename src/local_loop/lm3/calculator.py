"""LM3スコアの計算ロジック.

計算式（docs/methods/lm3-methodology.md と一致）:
    LM3 = (Round1 + Round2_local + Round3_local) / Round1
"""

from __future__ import annotations

from collections.abc import Iterable

from local_loop.lm3.models import LM3Error, LM3Result, Transaction


def _sum_amount(transactions: Iterable[Transaction], round_no: int, *, local_only: bool) -> float:
    """指定ラウンドの金額を合計する.

    Args:
        transactions: 取引の集合。
        round_no: 対象ラウンド（1/2/3）。
        local_only: True なら is_local が True の取引のみ合計する。

    Returns:
        合計金額。

    """
    return sum(
        t.amount for t in transactions if t.round == round_no and (t.is_local or not local_only)
    )


def calculate_lm3(transactions: Iterable[Transaction]) -> LM3Result:
    """取引の集合から LM3 スコアを計算する.

    Args:
        transactions: Transaction の集合（Round1〜3を含む）。

    Returns:
        LM3Result。スコアと補助指標を保持する。

    Raises:
        LM3Error: Round1が存在しない、または0以下で乗数を定義できない場合。

    """
    txs = list(transactions)

    round1 = _sum_amount(txs, 1, local_only=False)
    if round1 <= 0:
        raise LM3Error("Round1（起点額）が0以下のため LM3 を計算できません。")

    round2_local = _sum_amount(txs, 2, local_only=True)
    round3_local = _sum_amount(txs, 3, local_only=True)

    lm3 = (round1 + round2_local + round3_local) / round1
    local_ratio_r2 = round2_local / round1
    local_ratio_r3 = round3_local / round2_local if round2_local > 0 else 0.0

    return LM3Result(
        round1=round1,
        round2_local=round2_local,
        round3_local=round3_local,
        lm3=lm3,
        local_ratio_r2=local_ratio_r2,
        local_ratio_r3=local_ratio_r3,
    )

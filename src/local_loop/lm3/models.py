"""LM3のデータモデルと定数.

地域に依存しない汎用スキーマとして取引（Transaction）と結果（LM3Result）を定義する。
"""

from __future__ import annotations

from dataclasses import dataclass

# --- 定数 ---------------------------------------------------------------
ROUNDS: tuple[int, int, int] = (1, 2, 3)  # LM3で扱うラウンド番号

# カテゴリ（支出区分）
CATEGORY_SUPPLY = "supply"  # 仕入・外注
CATEGORY_WAGE = "wage"  # 給与
CATEGORY_OTHER = "other"  # その他
CATEGORIES: frozenset[str] = frozenset({CATEGORY_SUPPLY, CATEGORY_WAGE, CATEGORY_OTHER})

LM3_MIN = 1.0  # LM3スコアの理論下限
LM3_MAX = 3.0  # LM3スコアの理論上限


class LM3Error(ValueError):
    """LM3の入力データ・計算が不正なときに送出する例外."""


@dataclass(frozen=True, slots=True)
class Transaction:
    """1件の支出を表す取引レコード.

    Attributes:
        amount: 金額（単位は分析内で統一。例: 円）。0以上。
        round: ラウンド番号（1, 2, 3 のいずれか）。
        is_local: 域内への支出なら True。
        category: 支出区分（CATEGORIES のいずれか）。
        payer: 支払元（記録用・任意）。
        payee: 支払先（記録用・任意）。

    """

    amount: float
    round: int
    is_local: bool
    category: str = CATEGORY_OTHER
    payer: str = ""
    payee: str = ""

    def __post_init__(self) -> None:
        """フィールドの妥当性を検証する."""
        if self.amount < 0:
            raise LM3Error(f"amount は0以上である必要があります: {self.amount}")
        if self.round not in ROUNDS:
            raise LM3Error(f"round は {ROUNDS} のいずれかである必要があります: {self.round}")
        if self.category not in CATEGORIES:
            raise LM3Error(
                f"category は {sorted(CATEGORIES)} のいずれかである必要があります: {self.category}"
            )


@dataclass(frozen=True, slots=True)
class LM3Result:
    """LM3計算の結果.

    Attributes:
        round1: Round1の総額（分析の起点）。
        round2_local: Round2のうち域内へ支出された額。
        round3_local: Round3のうち域内へ再支出された額。
        lm3: LM3スコア（1.0〜3.0）。
        local_ratio_r2: 域内調達率（round2_local / round1）。
        local_ratio_r3: 域内再支出率（round3_local / round2_local）。

    """

    round1: float
    round2_local: float
    round3_local: float
    lm3: float
    local_ratio_r2: float
    local_ratio_r3: float

    def __str__(self) -> str:
        """人が読めるサマリ文字列を返す."""
        return (
            f"LM3 = {self.lm3:.2f}\n"
            f"  Round1（起点額）        : {self.round1:,.0f}\n"
            f"  Round2（域内支出）      : {self.round2_local:,.0f} "
            f"(域内調達率 {self.local_ratio_r2:.1%})\n"
            f"  Round3（域内再支出）    : {self.round3_local:,.0f} "
            f"(域内再支出率 {self.local_ratio_r3:.1%})"
        )

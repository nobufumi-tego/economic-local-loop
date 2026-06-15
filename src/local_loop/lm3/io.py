"""LM3の入出力.

汎用CSVスキーマ（round, amount, is_local, category, payer, payee）の読み込みと、
計算結果（LM3Result）のJSON保存を担う。
"""

from __future__ import annotations

import csv
import json
from dataclasses import asdict
from pathlib import Path

from local_loop.lm3.models import CATEGORY_OTHER, LM3Error, LM3Result, Transaction

REQUIRED_COLUMNS: frozenset[str] = frozenset({"round", "amount", "is_local"})
_TRUE_VALUES: frozenset[str] = frozenset({"true", "1", "yes", "y", "t"})
_FALSE_VALUES: frozenset[str] = frozenset({"false", "0", "no", "n", "f", ""})


def _parse_bool(value: str) -> bool:
    """文字列を真偽値に変換する.

    Args:
        value: "true"/"false"/"1"/"0" などの文字列。

    Returns:
        対応する真偽値。

    Raises:
        LM3Error: 真偽値として解釈できない場合。

    """
    normalized = value.strip().lower()
    if normalized in _TRUE_VALUES:
        return True
    if normalized in _FALSE_VALUES:
        return False
    raise LM3Error(f"is_local を真偽値として解釈できません: {value!r}")


def load_transactions(csv_path: str | Path) -> list[Transaction]:
    """CSVファイルから取引リストを読み込む.

    Args:
        csv_path: 読み込むCSVのパス。ヘッダ必須。

    Returns:
        Transaction のリスト。

    Raises:
        LM3Error: 必須列が欠けている、または値が不正な場合。
        FileNotFoundError: ファイルが存在しない場合。

    """
    path = Path(csv_path)
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        header = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - header
        if missing:
            raise LM3Error(f"必須列が不足しています: {sorted(missing)}")

        transactions: list[Transaction] = []
        for line_no, row in enumerate(reader, start=2):  # 2行目=最初のデータ行
            try:
                transactions.append(
                    Transaction(
                        amount=float(row["amount"]),
                        round=int(row["round"]),
                        is_local=_parse_bool(row["is_local"]),
                        category=(row.get("category") or CATEGORY_OTHER).strip(),
                        payer=(row.get("payer") or "").strip(),
                        payee=(row.get("payee") or "").strip(),
                    )
                )
            except (ValueError, LM3Error) as exc:
                raise LM3Error(f"{path}:{line_no} 行の解析に失敗しました: {exc}") from exc
    return transactions


def save_result(result: LM3Result, json_path: str | Path) -> None:
    """LM3Result をJSONファイルに保存する.

    Args:
        result: 保存する計算結果。
        json_path: 出力先パス。

    """
    path = Path(json_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(asdict(result), f, ensure_ascii=False, indent=2)

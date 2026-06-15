"""LM3 CLI エントリポイント.

使い方:
    uv run python -m local_loop.lm3 data/samples/transactions_sample.csv
    uv run python -m local_loop.lm3 <input.csv> --out result.json
"""

from __future__ import annotations

import argparse
import sys

from local_loop.lm3.calculator import calculate_lm3
from local_loop.lm3.io import load_transactions, save_result
from local_loop.lm3.leakage import analyze_leakage
from local_loop.lm3.models import LM3Error


def main(argv: list[str] | None = None) -> int:
    """CLIのメイン処理.

    Args:
        argv: コマンドライン引数（テスト用に注入可能）。None なら sys.argv を使う。

    Returns:
        終了コード（0=成功, 1=入力エラー）。

    """
    parser = argparse.ArgumentParser(description="LM3（地域内乗数）をCSVから算出する")
    parser.add_argument("csv_path", help="取引データCSV（round,amount,is_local,...）")
    parser.add_argument("--out", help="結果を保存するJSONパス（任意）", default=None)
    args = parser.parse_args(argv)

    try:
        transactions = load_transactions(args.csv_path)
        result = calculate_lm3(transactions)
        report = analyze_leakage(transactions)
    except (LM3Error, FileNotFoundError) as exc:
        print(f"エラー: {exc}", file=sys.stderr)
        return 1

    print(result)
    print()
    print(report)

    if args.out:
        save_result(result, args.out)
        print(f"\n結果を保存しました: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

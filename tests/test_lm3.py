"""LM3計算・漏れ分析・入出力のテスト."""

from __future__ import annotations

from pathlib import Path

import pytest

from local_loop.lm3 import (
    LM3Error,
    Transaction,
    analyze_leakage,
    calculate_lm3,
    load_transactions,
)

SAMPLE_CSV = Path(__file__).resolve().parents[1] / "data" / "samples" / "transactions_sample.csv"


def _sample_transactions() -> list[Transaction]:
    """既知のLM3=1.78になる取引セットを返す."""
    return [
        Transaction(1_000_000, 1, True, "other"),
        Transaction(300_000, 2, True, "supply"),
        Transaction(150_000, 2, True, "wage"),
        Transaction(250_000, 2, False, "supply"),
        Transaction(100_000, 2, False, "wage"),
        Transaction(180_000, 3, True, "supply"),
        Transaction(90_000, 3, True, "wage"),
        Transaction(120_000, 3, False, "supply"),
        Transaction(60_000, 3, True, "other"),
    ]


def test_calculate_lm3_known_value() -> None:
    """既知データでLM3スコアと補助指標が想定どおりか."""
    result = calculate_lm3(_sample_transactions())
    # (1,000,000 + 450,000 + 330,000) / 1,000,000 = 1.78
    assert result.lm3 == pytest.approx(1.78)
    assert result.round2_local == pytest.approx(450_000)
    assert result.round3_local == pytest.approx(330_000)
    assert result.local_ratio_r2 == pytest.approx(0.45)
    assert result.local_ratio_r3 == pytest.approx(330_000 / 450_000)


def test_lm3_bounds() -> None:
    """LM3は理論値域 1.0〜3.0 に収まる."""
    result = calculate_lm3(_sample_transactions())
    assert 1.0 <= result.lm3 <= 3.0


def test_full_local_gives_three() -> None:
    """全額が域内に回ると LM3 は理論上限の3.0になる."""
    txs = [
        Transaction(100, 1, True),
        Transaction(100, 2, True),
        Transaction(100, 3, True),
    ]
    assert calculate_lm3(txs).lm3 == pytest.approx(3.0)


def test_no_local_gives_one() -> None:
    """域内再支出がゼロなら LM3 は下限の1.0になる."""
    txs = [
        Transaction(100, 1, True),
        Transaction(100, 2, False),
        Transaction(100, 3, False),
    ]
    assert calculate_lm3(txs).lm3 == pytest.approx(1.0)


def test_round1_zero_raises() -> None:
    """Round1が無い（=0）と LM3Error を送出する."""
    with pytest.raises(LM3Error):
        calculate_lm3([Transaction(100, 2, True)])


def test_invalid_round_rejected() -> None:
    """不正なラウンド番号は構築時に弾かれる."""
    with pytest.raises(LM3Error):
        Transaction(100, 4, True)


def test_invalid_category_rejected() -> None:
    """不正なカテゴリは構築時に弾かれる."""
    with pytest.raises(LM3Error):
        Transaction(100, 1, True, "invalid")


def test_negative_amount_rejected() -> None:
    """負の金額は構築時に弾かれる."""
    with pytest.raises(LM3Error):
        Transaction(-1, 1, True)


def test_analyze_leakage() -> None:
    """漏れの合計とカテゴリ別漏れが想定どおりか."""
    report = analyze_leakage(_sample_transactions())
    # Round2漏れ: 250,000 + 100,000 = 350,000 / Round3漏れ: 120,000
    assert report.round2_leakage == pytest.approx(350_000)
    assert report.round3_leakage == pytest.approx(120_000)
    assert report.total_leakage == pytest.approx(470_000)
    assert report.leakage_by_category["supply"] == pytest.approx(370_000)
    assert report.leakage_by_category["wage"] == pytest.approx(100_000)


def test_load_sample_csv_matches() -> None:
    """同梱サンプルCSVを読み込むと既知のLM3=1.78になる."""
    transactions = load_transactions(SAMPLE_CSV)
    result = calculate_lm3(transactions)
    assert result.lm3 == pytest.approx(1.78)


def test_load_missing_column_raises(tmp_path: Path) -> None:
    """必須列が欠けたCSVは LM3Error を送出する."""
    bad = tmp_path / "bad.csv"
    bad.write_text("round,amount\n1,100\n", encoding="utf-8")
    with pytest.raises(LM3Error):
        load_transactions(bad)

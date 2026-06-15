"""LM3結果の可視化.

matplotlib の Figure を返す（plt.show は呼ばない）。Notebook・スクリプト双方で使える。
"""

from __future__ import annotations

from matplotlib.figure import Figure

from local_loop.lm3.leakage import LeakageReport
from local_loop.lm3.models import LM3Result


def plot_rounds(result: LM3Result, report: LeakageReport) -> Figure:
    """ラウンド別の域内／域外（漏れ）を積み上げ棒で描画する.

    Args:
        result: LM3計算結果（域内額を保持）。
        report: 漏れレポート（域外額を保持）。

    Returns:
        描画済みの matplotlib Figure。

    """
    rounds = ["Round1", "Round2", "Round3"]
    local = [result.round1, result.round2_local, result.round3_local]
    leak = [0.0, report.round2_leakage, report.round3_leakage]

    fig = Figure(figsize=(7, 4.5))
    ax = fig.add_subplot(111)
    ax.bar(rounds, local, label="域内 (local)", color="#2a9d8f")
    ax.bar(rounds, leak, bottom=local, label="域外・漏れ (leakage)", color="#e76f51")
    ax.set_ylabel("金額")
    ax.set_title(f"LM3 = {result.lm3:.2f}")
    ax.legend()
    fig.tight_layout()
    return fig


def plot_leakage_by_category(report: LeakageReport) -> Figure:
    """カテゴリ別の漏れを横棒で描画する.

    Args:
        report: 漏れレポート。

    Returns:
        描画済みの matplotlib Figure。

    """
    items = sorted(report.leakage_by_category.items(), key=lambda kv: kv[1])
    labels = [k for k, _ in items]
    values = [v for _, v in items]

    fig = Figure(figsize=(7, 4.0))
    ax = fig.add_subplot(111)
    ax.barh(labels, values, color="#e76f51")
    ax.set_xlabel("漏れ額")
    ax.set_title("カテゴリ別の漏れ (leakage by category)")
    fig.tight_layout()
    return fig

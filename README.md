# Economic Local Loop

地域経済の「ループを小さくする」＝**地域内でお金を循環させ、域外への漏れ（economic leakage）を
減らし、地域内乗数効果を高める**ためのナレッジと道具をまとめた研究リポジトリです。

調査（`docs/`）・アイディア出し（`ideas/`）・実装（`src/`）の3層で構成し、まずは循環を数値で
測れる **LM3（Local Multiplier 3）測定ツール**から育てます。

## なぜ「ループを小さくする」のか
お金が地域内で何度も使われるほど、同じ1円が地域にもたらす効果は大きくなります。逆に、域外の
チェーン店・域外サプライヤー・域外在住者への支払いは、その時点で地域から「漏れ」ます。漏れの
発生点を見つけ、域内調達・域内雇用・地域通貨などでループを内側に閉じることが狙いです。
→ 詳しくは [`docs/concepts/local-multiplier.md`](docs/concepts/local-multiplier.md)。

## クイックスタート
```bash
uv sync                                                  # 環境構築
uv run python -m local_loop.lm3 data/samples/transactions_sample.csv   # LM3を算出
uv run pytest -v                                         # テスト
uv run jupyter lab notebooks/                            # Notebookで体験
```

## 構成
| ディレクトリ | 役割 |
|---|---|
| `docs/`  | 調査・知識ベース（概念 / 手法 / 事例 / 文献）★中心 |
| `ideas/` | アイディアのバックログとテンプレ |
| `src/local_loop/` | 再利用ロジック（LM3測定ツール・可視化） |
| `data/`  | `raw/`(元・読取専用) / `processed/` / `samples/`(記入例) |
| `notebooks/` | 実験・分析用Notebook |
| `tests/` | テスト |

## LM3とは
分析対象（組織・事業・予算）のお金が、地域内で3ラウンド循環する度合いを測る実務指標。

```
LM3 = (Round1 + Round2 + Round3) / Round1     # 値域 1.0〜3.0、高いほど域内循環が強い
```

- **Round1**: 分析対象の総収入／支出
- **Round2**: そのうち域内へ支出された額
- **Round3**: Round2の受け手がさらに域内で再支出した額

詳細は [`docs/methods/lm3-methodology.md`](docs/methods/lm3-methodology.md)。

# Economic Local Loop

地域経済のループを小さくするための **調査・アイディア出し・実装** を1つにまとめた研究リポジトリ。
「地域内でお金を循環させ、域外への漏れ（economic leakage）を減らし、地域内乗数効果を高める」
ことをテーマに、知識ベース（`docs/`）を中心に据えつつ、循環を数値で測る最小ツール（LM3）を実装する。

## Commands
```
uv sync                                # 依存をインストール（初回・更新時）
uv run pytest -v                       # テスト実行
uv run ruff check .                     # Lint
uv run ruff format .                    # フォーマット
uv run mypy src                         # 型チェック
uv run jupyter lab notebooks/           # Notebook起動
uv run python -m local_loop.lm3 data/samples/transactions_sample.csv   # LM3をCLIで算出
```

## Architecture
- `docs/`        - ★中心：調査・知識ベース（概念 / 手法 / 事例 / 文献）
- `ideas/`       - アイディア出し（1アイディア=1ファイル＋バックログ）
- `src/local_loop/lm3/`  - LM3（Local Multiplier 3）循環測定ツール（最初の実装）
- `src/local_loop/viz/`  - 可視化
- `data/raw/`    - 元データ（読み取り専用・git管理外）
- `data/processed/` - 加工済みデータ
- `data/samples/`   - 汎用スキーマの記入例CSV
- `notebooks/`   - 実験・分析用Notebook
- `tests/`       - テストコード

## Conventions
- 型ヒント必須（Python 3.11+）、関数・クラスには必ずdocstring
- 金額・人数などの単位は変数名かコメントで必ず明記（円, 人, 比率など）
- マジックナンバーは定数化する
- エラーハンドリングを省略しない（不正入力は明示的に例外）
- LM3のCSVスキーマ列は `round, amount, is_local, category, payer, payee` で固定

## Do / Don't
DO:
- `data/raw/` は読み取りのみ。加工結果は `data/processed/` へ
- 新しい指標・関数を足したらテストも同時に追加する
- 同じ説明を2回したら本ファイルの該当セクションに追記して育てる
DON'T:
- 大容量ファイル・動画を git 管理しない（.gitignore 設定済み）
- 特定地域に決め打ちした実装をしない（汎用フレームワークを保つ）

## Watch out for
- LM3は「正確な経済モデル」ではなく実務的な近似指標。限界は `docs/methods/lm3-methodology.md` に明記
- LM3スコアの値域は 1.0〜3.0。域内額が総額を超える入力は誤りとして弾く
- 発展的な精緻化は産業連関分析（`docs/methods/input-output-analysis.md`）へ繋ぐ

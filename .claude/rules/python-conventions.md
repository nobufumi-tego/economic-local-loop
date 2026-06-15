# Python コーディング規約（このプロジェクト）

AGENTS.md の Conventions をルール化したもの。

## 必須
- 型ヒントを必ず付ける（Python 3.11+ 構文。`from __future__ import annotations` を使用）
- 関数・クラス・モジュールに docstring を書く（ruff の D ルール準拠）
- 金額・人数などの単位は変数名かコメントで明記（例: `amount` は円、`ratio` は比率）
- マジックナンバーは `models.py` などに定数化（例: `ROUNDS`, `LM3_MIN/MAX`）

## エラーハンドリング
- 不正入力は握り潰さず明示的に例外（`LM3Error`）を送出する
- 例外メッセージは日本語で、何がどう不正かを具体的に書く

## LM3固有
- CSVスキーマ列は `round, amount, is_local, category, payer, payee` で固定
- 特定地域に決め打ちしない（`is_local` は入力側で判定して与える設計を維持）
- 計算式を変えたら docs/methods/lm3-methodology.md とテストも同時に更新

## ツール
- Lint/format: `uv run ruff check . && uv run ruff format .`
- 型チェック: `uv run mypy src`
- テスト: `uv run pytest -v`

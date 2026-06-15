---
name: lm3-analysis
description: LM3・地域内乗数・域内調達率・経済の漏れ(leakage)・地域経済循環に関するタスクで使用。LM3計算ロジックの実装/修正、CSVスキーマの取り扱い、漏れ分析、循環測定の解釈を行うとき。
allowed-tools: Read, Grep, Glob
---

# LM3 Analysis Skill

地域経済のループ（地域内循環）をLM3で測る実装・分析を支援するスキル。

## When to Use
- LM3スコア・漏れ分析の計算ロジックを実装/修正するとき
- 取引データCSV（地域経済の支出データ）を扱うとき
- LM3結果や漏れの解釈・改善提案をするとき

## Core Facts
- LM3 = (Round1 + Round2_local + Round3_local) / Round1、値域 1.0〜3.0
- Round1=起点総額 / Round2=域内支出 / Round3=域内再支出
- 漏れ = ラウンド総額 - 域内額
- CSVスキーマ列は固定: `round, amount, is_local, category, payer, payee`
- category は supply / wage / other のいずれか

## Key Files
- 手法: `docs/methods/lm3-methodology.md`（仕様の正）
- モデル: `src/local_loop/lm3/models.py`
- 計算: `src/local_loop/lm3/calculator.py`
- 漏れ: `src/local_loop/lm3/leakage.py`
- 入出力: `src/local_loop/lm3/io.py`
- テスト: `tests/test_lm3.py`（既知値 LM3=1.78）

## Do / Don't
DO:
- 計算式を変えたら docs と tests を同時に更新する
- 単位（円・比率）を変数名かコメントで明記する
- 不正入力は LM3Error で明示的に弾く
DON'T:
- 特定地域に決め打ちしない（is_local は入力側で判定）
- 3ラウンドを超える近似を勝手に増やさない（LM3の定義を守る）

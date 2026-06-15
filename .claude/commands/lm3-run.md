---
description: サンプル（または指定CSV）でLM3を計算して結果を表示する
---

引数 `$ARGUMENTS` があればそのCSVパスを、無ければサンプルを使ってLM3を算出します。

!`uv run python -m local_loop.lm3 ${ARGUMENTS:-data/samples/transactions_sample.csv}`

上の出力（LM3スコアと漏れレポート）を読み、以下を簡潔に説明してください：
1. このケースの域内循環は強いか弱いか（LM3スコアの解釈）
2. 最も大きい漏れはどこか（カテゴリ・ラウンド）
3. docs/methods/plugging-the-leaks.md を踏まえた改善の方向性

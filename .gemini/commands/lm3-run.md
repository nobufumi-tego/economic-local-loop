---
description: サンプル（または指定CSV）でLM3を計算して結果を表示する
---

引数があればそのCSVパスを、無ければサンプルを使ってLM3を算出します。

!`uv run python -m local_loop.lm3 ${ARGUMENTS:-data/samples/transactions_sample.csv}`

上の出力を読み、域内循環の強さ・最大の漏れ・改善の方向性を簡潔に説明してください。

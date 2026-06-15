# 用語集（Glossary）

| 用語 | 英語 | 定義 |
|---|---|---|
| 地域内乗数効果 | Local Multiplier Effect | 域内でお金が再支出を繰り返すことで、当初の支出を上回る総効果が生まれること |
| 漏れ | Leakage | 域外への支払いにより地域内循環から抜け出るお金 |
| 域内調達率 | Local Procurement Ratio | ある支出のうち域内へ支払われた割合 |
| LM3 | Local Multiplier 3 | 3ラウンド分の域内再支出で乗数を簡易に測る実務指標。値域1.0〜3.0 |
| 域内 / 域外 | Local / Non-local | 分析対象とする地域の境界の内側／外側。境界の定義は分析者が明示する |
| ラウンド | Round | お金が再支出される巡。Round1=当初, Round2=1次再支出, Round3=2次再支出 |
| 産業連関表 | Input-Output Table | 産業間の財・サービス取引を行列で表した統計。乗数の厳密推計に用いる |
| 域内調達 | Local Sourcing / Procurement | 仕入れ・調達を域内事業者から行うこと |
| 地域通貨 | Local / Community Currency | 域内でのみ流通させ、漏れを抑え循環を促す通貨の仕組み |
| アンカー機関 | Anchor Institution | 病院・大学・自治体など、域内に根を張り大きな調達力を持つ組織 |

## 境界（域内/域外）の決め方に関する注意
「域内」の定義（市町村単位か、徒歩圏か、経済圏か）でLM3の値は大きく変わる。
分析時には必ず境界の定義を記録すること。汎用ツールとしては `is_local` を入力側で
判定して与える設計にしている（→ [../methods/lm3-methodology.md](../methods/lm3-methodology.md)）。

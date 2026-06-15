# 理論的背景（Theoretical Background）

「地域経済のループを小さくする」という発想が、どの経済理論とつながっているかを整理する。
本リポジトリの手法（特にLM3）が「なぜこの形なのか」を後から辿れるようにするためのマップ。

## 理論の地図

```
ケインズ乗数理論 ──┬─→ LM3（簡易・実務）           ← NEF
                   └─→ 産業連関分析（厳密）          ← Leontief / 環境省
循環フロー（漏れ） ──→ economic-leakage の5類型
内発的発展・輸入代替 ─→ Plugging the Leaks（打ち手）
                          └─→ Community Wealth Building / 補完通貨論（具体策）
```

一言でいえば、**ケインズ乗数を地域スケールに落とし込み、漏れ（＝地域の輸入）を減らして
自立的な循環をつくる**という、マクロ経済学（乗数・産業連関）と地域開発論（内発的発展・
輸入代替）を接続する位置にある。

---

## 1. ケインズ乗数理論（Multiplier Theory）— LM3の数式の源流

- ある支出が 所得 → 消費 → 再支出 … と波及し、当初の何倍もの総需要を生む。
- マクロの乗数: `乗数 = 1 / (1 - MPC)`（MPC = 限界消費性向）。
- **LM3はこれを地域版に翻訳したもの**。「地域内で再支出される割合（域内限界消費性向）」が
  高いほど乗数が大きい、という同じ論理を3ラウンドで近似している。
- 対応: [local-multiplier.md](local-multiplier.md) / [../methods/lm3-methodology.md](../methods/lm3-methodology.md)

## 2. 循環フローと漏れ（Circular Flow & Leakage）— 開放経済の所得決定

- 教科書の循環フロー図では、漏れ＝**貯蓄・税・輸入**で、これらが乗数を弱める。
- 地域経済で「輸入」にあたるのが**域外への支出**。地域は極めて開放的（輸入性向が高い）ため
  漏れが大きく、ここを減らす余地が大きい。
- 対応: [economic-leakage.md](economic-leakage.md) の5類型（調達・雇用・消費・金融・利益）は、
  「地域からの輸入」を発生源別に分解したもの。

## 3. 産業連関分析（Input-Output Analysis）— 構造分析の精密版

- Wassily Leontief の理論。産業連関表＋レオンチェフ逆行列 `(I − A)⁻¹` で乗数を厳密推計する。
- LM3が「聞き取りベースの近似」なのに対し、こちらは「データ集約だが高精度」。
- LM3で当たりをつけ、重要案件は連関分析で精緻化する役割分担。
- 国内では**環境省「地域経済循環分析」**が生産・分配・支出の三面で地域の漏れを可視化する枠組み。
- 対応: [../methods/input-output-analysis.md](../methods/input-output-analysis.md)

## 4. 内発的発展論・輸入代替 — 「稼いだお金を逃さない」打ち手の思想

- **内発的発展論（宮本憲一ら）**: 外来型開発（企業誘致）への対抗概念。地域内の資源・主体で
  循環をつくる。
- **輸入代替（import substitution）／Jane Jacobs の都市経済論**: 域外調達を域内生産に置き換え、
  自立度を高める。
- **NEF「Plugging the Leaks」「The Money Trail」**: これらを実務ツール化したもの（LM3の出典）。
- 対応: [../methods/plugging-the-leaks.md](../methods/plugging-the-leaks.md) の打ち手カタログ。

## 5. 隣接する理論群

| テーマ | リンクする理論 | リポジトリ内の対応 |
|---|---|---|
| アンカー機関の調達改革 | Community Wealth Building（Preston / Cleveland Model） | [../../ideas/001-local-supplier-db.md](../../ideas/001-local-supplier-db.md) |
| 地域通貨 | 補完通貨論（Silvio Gesell, Bernard Lietaer） | [glossary.md](glossary.md) / 打ち手カタログ |
| 地域金融の漏れ | 関係性金融・地域金融論 | economic-leakage の「金融」類型 |
| 人の時間の循環 | 時間銀行（Cahn）・ふれあい切符・ケア経済 | [time-and-local-economy.md](time-and-local-economy.md) |
| なぜ循環が地域を豊かにするか | 基盤経済論（Foundational Economy） | docs全体の背景 |

## 関連
- [local-multiplier.md](local-multiplier.md) — 乗数効果の概念
- [economic-leakage.md](economic-leakage.md) — 漏れの類型
- [../methods/lm3-methodology.md](../methods/lm3-methodology.md) — 測定手法
- [../references/bibliography.md](../references/bibliography.md) — 各理論の出典

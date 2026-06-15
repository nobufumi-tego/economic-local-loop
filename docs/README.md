# docs — 調査・知識ベース

このリポジトリの中心。地域経済のループを小さくするための概念・手法・事例・文献を整理する。

## 索引

### 概念（concepts/）
- [local-multiplier.md](concepts/local-multiplier.md) — 地域内乗数効果とは何か
- [economic-leakage.md](concepts/economic-leakage.md) — 漏れ（leakage）の仕組みと類型
- [theoretical-background.md](concepts/theoretical-background.md) — 関連する経済理論の地図
- [time-and-local-economy.md](concepts/time-and-local-economy.md) — 人の時間（労働・ケア・互酬）の循環
- [glossary.md](concepts/glossary.md) — 用語集

### 手法（methods/）
- [lm3-methodology.md](methods/lm3-methodology.md) — LM3の定義・計算式・データ要件 ★実装の土台
- [plugging-the-leaks.md](methods/plugging-the-leaks.md) — 「漏れをふさぐ」ワークショップ手法
- [input-output-analysis.md](methods/input-output-analysis.md) — 産業連関表による循環分析（発展）

### 事例（cases/）
- [cases/README.md](cases/README.md) — 域内調達・地域通貨などの事例ストック

### 文献（references/）
- [references/bibliography.md](references/bibliography.md) — 出典・参考文献

## 読み進め方
1. まず `concepts/local-multiplier.md` と `economic-leakage.md` で全体像をつかむ
2. `methods/lm3-methodology.md` で測り方を理解する（→ `src/local_loop/lm3/` の実装に対応）
3. `methods/plugging-the-leaks.md` で「測った後どう動くか」を知る
4. アイディアが湧いたら `ideas/` に起票する

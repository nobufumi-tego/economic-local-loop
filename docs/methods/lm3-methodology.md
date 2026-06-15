# LM3（Local Multiplier 3）メソドロジー

> 出典: New Economics Foundation (NEF) "The Money Trail" / "Plugging the Leaks"。
> 本書は実装（`src/local_loop/lm3/`）の仕様の土台。

## 概要
LM3は、分析対象（組織・事業・予算）のお金が**地域内で3ラウンド循環する度合い**を測る、
データ収集の負荷を抑えた実務指標。完全な経済モデルではなく「漏れの大きい所を見つけ、
改善の前後を比較する」ための近似ツール。

## 3つのラウンド
- **Round 1**: 分析対象の総収入／支出額（分析の起点となる金額）
- **Round 2**: Round1のうち、**域内**に支出された額
  - 域内サプライヤーへの仕入れ・外注
  - 域内在住スタッフへの給与（域外在住者分は漏れ）
- **Round 3**: Round2の受け手（域内サプライヤー・域内スタッフ）が、その収入のうち
  さらに**域内**で再支出した額

## 計算式
```
LM3 = (Round1 + Round2 + Round3) / Round1
```
- 値域: **1.0 〜 3.0**
- 1.0 … Round1以降まったく域内に回らない（全部漏れる）
- 3.0 … Round2・Round3とも全額が域内に回る（理論上限）

### 補助指標
```
域内調達率(R2) = Round2_local / Round1
域内再支出率(R3) = Round3_local / Round2_local
各ラウンドの漏れ = (そのラウンドの総額) - (そのラウンドの域内額)
```

## 必要なデータ（汎用CSVスキーマ）
本ツールは地域非依存。`is_local` の判定は分析者が入力時に与える。

| 列 | 型 | 意味 |
|---|---|---|
| `round` | int (1/2/3) | どのラウンドの支出か |
| `amount` | float | 金額（単位は分析内で統一。例: 円） |
| `is_local` | bool | 域内への支出なら true |
| `category` | str | 区分（supply=仕入/外注, wage=給与, other=その他） |
| `payer` | str | 支払元（任意・記録用） |
| `payee` | str | 支払先（任意・記録用） |

記入例: [`../../data/samples/transactions_sample.csv`](../../data/samples/transactions_sample.csv)

### 集計ルール（実装と一致）
- Round1額 = `round==1` の `amount` 合計（通常は1行）
- Round2 (= 域内分) = `round==2 かつ is_local==True` の `amount` 合計
- Round3 (= 域内分) = `round==3 かつ is_local==True` の `amount` 合計
- LM3式の分子は「域内に回った額」なので Round2/Round3 は域内分のみを用いる

## データ収集の進め方（実務）
1. 域内/域外の**境界を定義**する（市域・経済圏など）。必ず記録する
2. Round1（対象の総額）を確定
3. Round2: 主要な支払先を域内/域外に仕分け（金額の大きい順に8割をカバーすれば十分なことが多い）
4. Round3: 域内の主要な受け手に「収入のうち域内で再支出した割合」を聞き取り／推計
5. ツールでスコア化し、改善施策の前後で比較

## 限界・注意
- 3ラウンドで打ち切る近似（実際は4巡目以降も続く）→ 過小評価寄り
- Round3は聞き取り／推計に依存し、精度は調査設計次第
- 「域内」の境界定義で値が変わる → 比較時は境界を揃える
- 厳密な乗数が必要なら産業連関分析へ → [input-output-analysis.md](input-output-analysis.md)

## 実装との対応
| 概念 | 実装 |
|---|---|
| データモデル | `src/local_loop/lm3/models.py` (`Transaction`, `LM3Result`) |
| スコア計算 | `src/local_loop/lm3/calculator.py` (`calculate_lm3`) |
| 漏れ分析 | `src/local_loop/lm3/leakage.py` (`analyze_leakage`) |
| CSV入出力 | `src/local_loop/lm3/io.py` |
| 可視化 | `src/local_loop/viz/plots.py` |

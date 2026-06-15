# ideas — アイディア出し

地域経済のループを小さくするためのアイディアを「育てる」場所。
1アイディア = 1ファイルで `ideas/` 直下に置き、[`backlog.md`](backlog.md) から索引する。

## 起票方法
1. [`template.md`](template.md) をコピーして `ideas/NNN-短い名前.md` を作る
   （Claude Code では `/new-idea アイディア名` でも起票可能）
2. 中身を埋める
3. `backlog.md` に1行追加する

## ステータス定義
| ステータス | 意味 |
|---|---|
| `seed` | 思いつき。まだ検証していない |
| `exploring` | 調査・検討中 |
| `ready` | 実装・実行の準備が整った |
| `doing` | 実行中 |
| `done` | 完了（結果を記録） |
| `parked` | 一旦保留 |
| `dropped` | 不採用（理由を残す） |

## 評価軸（迷ったら）
- **インパクト**: 塞げる漏れの大きさ（→ LM3で測れるか）
- **実現性**: 現実的に手を打てるか
- **汎用性**: 特定地域に依存しない学びがあるか

## 関連
- [../docs/methods/plugging-the-leaks.md](../docs/methods/plugging-the-leaks.md) — 打ち手カタログ
- [../docs/concepts/economic-leakage.md](../docs/concepts/economic-leakage.md) — 漏れの類型

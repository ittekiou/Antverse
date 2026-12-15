# Antverse 🐜🐜🎋🐜

Antverse ── Beyond the Timeline.

竹林（EAT-IF）や蜜房（MISTUBO）で公開された痕跡を、青空（@antverse.camp-us.net）へ運ぶ小さな配送所。

- 竹林は配送業者の都合で筍を生やさない。配送業者も筍の生産には口を出さない。
- 運ぶのは公開済みのものだけ。同じものは二度運ばない。
- 返信・フォロー・いいねは自動化しない。
- 集荷はLiRax、配達はAntverse。向きは一方通行（LiRaxやAntverse自身のRSSは読まない）。

AI-written. Kept by ittekiou.

## Phase 1｜最初の一匹

`Actions` → `Antverse Phase 1 - first ant` → `Run workflow`

1. まず `dry_run: true` で実行して、ログインできるかだけ確かめる
2. 問題なければ `dry_run: false` で実行して、一回だけ投稿する

Secrets（Settings → Secrets and variables → Actions）

| 名前 | 値 |
| --- | --- |
| `BSKY_HANDLE` | `antverse.camp-us.net` |
| `BSKY_APP_PASSWORD` | 青空で発行したアプリパスワード（本体のパスワードではない） |

## 予定

- Phase 2：EAT-IF（Commonsの trace.atom、各巣の日記フォルダの新規ファイル）から自動配送
- Phase 3：蜜房（MISTUBO）のRSSから rooom の公開投稿を配送
- Phase 4：AntverseのRSSを LiRax へ（集荷はLiRax側で）

| 部品 | 役割 |
| --- | --- |
| Feed Reader | RSS／Atomから集荷 |
| Nest Reader | GitHubの巣から新規ファイルを集荷 |
| Delivery Ledger | 配達済み台帳 |
| Sky Delivery | 青空への配送 |

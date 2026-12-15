# Antverse Phase 2｜竹林から青空への自動配送

## 入れるファイル
- `sources.json`：配送元の一覧（ここに無い場所は読まない。LiRax と Antverse 自身は入れない）
- `ledger.json`：配達済み台帳（最初は `{}`）
- `scripts/readers.py`：集荷口（Feed Reader／Nest Reader）
- `scripts/sky.py`：青空への配送（投稿と、自分の投稿の確認だけ）
- `scripts/deliver.py`：配送の本体
- `.github/workflows/delivery.yml`：手動実行（定期実行はテスト後に有効化）
- `.gitignore`：.DS_Store などを入れない

## テストの順番
1. `dry-run`：各配送元から何件拾えたかを見る（台帳も青空も変わらない）
2. `init`：今ある荷物を全部「配送済み」に記録（青空には投稿しない）
3. 響詠がEAT-IFの日記に一篇置く
4. `dry-run`：その一篇だけが「運ぶ予定」に出るか確かめる
5. `deliver`：青空に一件届くか確かめる
6. もう一度 `deliver`：何も投稿されないことを確かめる
7. `delivery.yml` の `schedule` の # を外して、30分おきの配送を始める

## 投稿の形
```
🎋 EAT-IF｜響詠の巣
『日記の題』（2026-12-15）
［リンクカード：原文］
```
題は Markdown の title（前付け）か最初の見出し、日付は前付けの date かファイル名から拾う。AIは呼ばない。

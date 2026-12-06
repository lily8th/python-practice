# python-practice — MihoのPython練習リポジトリ

広告クリエイティブの仕事で使うための、Python学習用のスクリプト集です。
教材は CS50P（Harvard大学のPython入門講座）の前半範囲を土台にしています。

## 何ができるか

| スクリプト | 内容 | 学ぶこと |
|---|---|---|
| scripts/01_variables.py | 変数と文字列の基本、f文字列での埋め込み | 変数・型・文字列メソッド |
| scripts/02_functions.py | 自分で関数を作って使い回す | 関数・引数・戻り値 |
| scripts/03_lists_dicts.py | リストと辞書でデータを扱う | リスト・辞書・for文 |
| scripts/04_count_appeals.py | **CSVを読み込んで、訴求の種類ごとに件数を集計する** | ファイル処理・CSV・集計 |
| scripts/05_errors.py | 数字以外が入力された／ファイルがない等のエラー処理 | try / except |

`04_count_appeals.py` は実務の練習です。
既婚者マッチング広告の訴求分類表（data/fizlee_appeals.csv、25件）を読み込み、
訴求別・出典別の件数を出します。「数える作業はAIではなくプログラムでやる」ための第一歩です。

## 使い方

必要なもの: Python 3 が入ったパソコン

```bash
# 練習1〜3, 5 (そのまま実行)
python3 scripts/01_variables.py

# 練習4: 集計したいCSVを指定して実行 (省略すると data/fizlee_appeals.csv を使う)
python3 scripts/04_count_appeals.py
python3 scripts/04_count_appeals.py data/fizlee_appeals.csv
```

## 学習中スキル

- Python基礎（変数・関数・条件分岐・ループ・リスト／辞書・ファイル処理・エラー処理）— CS50P前半
- CSVデータの集計・分析（広告クリエイティブの訴求分類への応用）
- これから: API連携、LLM／RAG実装、AIエージェント（広告分野への応用が目標）

## 作者

Miho Oya — フリーランスの広告クリエイティブディレクター。SNS広告・動画広告の企画と制作が本業で、Python×AI自動化を学習中。

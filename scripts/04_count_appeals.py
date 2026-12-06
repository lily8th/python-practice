# 練習4: ファイル処理 + 集計 (CS50P Week 4〜5 の土台)
# ★これが本番: FIZLEE訴求分類表 (CSV) を読み込んで、訴求ごとに数える
# 「数えるのはPython」という分担ルールの、まさにそのプログラム

import csv          # CSVを読むための道具 (標準ライブラリ)
import sys          # コマンドの引数を受け取る道具
from collections import Counter  # 数える専用の道具

def main():
    # 実行時にファイル名を渡す。渡されなければ練習データを使う
    path = sys.argv[1] if len(sys.argv) > 1 else "data/fizlee_appeals.csv"

    counter = Counter()   # からの集計箱
    source_counter = Counter()

    # with = ファイルを開いて、終わったら自動で閉じる書き方
    with open(path, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)   # 1行を辞書として読む (見出しがキーになる)
        for row in reader:
            counter[row["訴求の種類"]] += 1        # その訴求を+1
            source_counter[row["出典種別"]] += 1   # 出典も+1

    print("総件数:", sum(counter.values()))
    print("--- 訴求別 ---")
    for axis, n in counter.most_common():  # 多い順に出す
        print(axis, n)
    print("--- 出典別 ---")
    for src, n in source_counter.most_common():
        print(src, n)

# この書き方はお決まり: 「直接実行されたときだけ main() を呼ぶ」
if __name__ == "__main__":
    main()

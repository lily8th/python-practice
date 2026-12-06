# 練習5: エラー処理 (CS50P Week 3)
# try / except = 「失敗するかもしれない処理」を安全に試す書き方
# 失敗してもプログラム全体が止まらず、決めた対応ができる

def get_days():
    """数字を入力してもらい、整数で返す。数字以外なら聞き直す"""
    while True:  # 正しく入るまで繰り返す
        try:
            # int() は数字にできない文字だと ValueError というエラーを出す
            return int(input("継続日数を数字で入力: "))
        except ValueError:
            print("数字だけ入れてください (例: 30)")

# ファイルがない場合のエラー処理の例
try:
    with open("data/nai_file.csv", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("ファイルが見つかりませんでした。名前を確認してください")

# 対話部分は Cursor で実行して試す用 (自動テストではスキップ)
# days = get_days()
# print("入力された日数:", days)

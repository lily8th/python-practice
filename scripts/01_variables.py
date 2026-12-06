# 練習1: 変数と文字列 (CS50P Week 0)
# 変数 = 値に名前をつけた箱。あとから何度でも使える

service = "FIZLEE"          # 文字列 (str): 文字は " " で囲む
target = "既婚女性"          # 日本語の文字列もOK
days = 181                  # 整数 (int): 数字は囲まない
rate = 4.4                  # 小数 (float)

# f文字列: 文字の中に変数を埋め込む書き方。{} の中が変数に置き換わる
print(f"{service}の練習データ: 対象は{target}")
print(f"一番長く回った広告は {days} 日、レビューの星は {rate}")

# 文字列のメソッド: .strip() は前後の空白を消す、.title() は単語の頭を大文字に
messy = "  healmate  "
print(messy.strip().title())

# ★Mihoの宿題: 下の行の # を外して、自分の言葉のコメントを1行足してから実行してみる
# print(f"私の練習メモ: ")

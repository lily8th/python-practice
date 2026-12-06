# 練習2: 関数 (CS50P Week 0)
# 関数 = よく使う処理に名前をつけて、使い回す仕組み

def appeal_label(axis, days):
    """訴求の名前と継続日数から、紹介文を作る関数"""
    # return = 関数の答えを返す
    return f"【{axis}】継続{days}日"

def is_long_run(days, threshold=30):
    """長く回っている広告かどうかを True/False で答える関数
    threshold=30 は「引数の初期値」。指定しなければ30が使われる"""
    return days >= threshold

# 関数は「呼ぶ」と動く。呼ぶときに渡す値が引数
print(appeal_label("寂しさ・癒し", 67))
print(appeal_label("非日常のドキドキ", 3))
print("30日以上回ってる？", is_long_run(67))
print("30日以上回ってる？", is_long_run(3))

# ★Mihoの宿題: appeal_label を自分の言葉で書き換えてみる (例: 日数の代わりに星の数を出す)

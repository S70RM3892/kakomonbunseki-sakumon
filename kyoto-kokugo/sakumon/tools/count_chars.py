# 国語の作問用: 本文と解答の字数を数え、解答欄の行数(1 行 25 字換算)に収まるかを確かめる。
# 使い方:
#   python3 count_chars.py problems/s01-q1_地図.md          # 本文(## 問題 の中の本文)と各解答の字数
#   python3 count_chars.py --text "数えたい文字列"
# 数え方: 空白(全角・半角)と改行を除いた文字数。句読点・かぎ括弧・記号は 1 字に数える(本番の解答欄と同じ扱い)。
# <u>…</u> などのタグ、ルビ記法 ｜漢字《かな》 のかな部分、Markdown の記号(#, *, >, |)は数えない。
import math, re, sys

PER_LINE = 25  # 1 行あたりの字数の目安(Keinet の換算)


def clean(s):
    s = re.sub(r"<[^>]+>", "", s)            # タグ
    s = re.sub(r"《[^》]*》", "", s)          # ルビのかな
    s = s.replace("｜", "")
    s = re.sub(r"^[#>*\-|\s]+", "", s, flags=re.M)  # 行頭の Markdown 記号
    s = s.replace("**", "")
    return s


def count(s):
    return len(re.sub(r"[\s　]", "", clean(s)))


def lines_needed(n):
    return math.ceil(n / PER_LINE)


def section(md, name):
    m = re.search(r"^## " + name + r"\s*\n(.*?)(?=^## |\Z)", md, flags=re.S | re.M)
    return m.group(1) if m else ""


def report_file(path):
    md = open(path, encoding="utf-8").read()
    prob = section(md, "問題")
    # 本文は「本文」で始まり、最初の「問一」の前まで、という書き方を想定
    body = re.split(r"^\s*(?:\*\*)?問[一二三四五]", prob, maxsplit=1, flags=re.M)[0]
    # 指示文(「次の文章を読んで…」)、見出し(【本文】)、注(（注）で始まる行)、出典行(——で始まる行)は本文に数えない
    body = "\n".join(l for l in body.splitlines()
                     if not re.match(r"^\s*(次の文章|【|（注|\(注|——|―)", l) and l.strip() != "本文")
    print(f"本文: {count(body)} 字")
    ans = section(md, "解答")
    # 解答は「問一(3 行)」のように行数を書き、その下に答案を書く
    parts = re.split(r"^\s*(?:\*\*)?(問[一二三四五])[^\n]*?(\d+)\s*行[^\n]*\n", ans, flags=re.M)
    for i in range(1, len(parts) - 2, 3):
        q, lim, text = parts[i], int(parts[i + 1]), parts[i + 2]
        n = count(text)
        ok = "OK" if lim * PER_LINE * 0.8 <= n <= lim * PER_LINE else "要調整"
        print(f"{q}: {n} 字 / 欄 {lim} 行(上限 {lim*PER_LINE} 字、目安 {int(lim*PER_LINE*0.8)}〜{lim*PER_LINE} 字) {ok}")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--text":
        n = count(sys.argv[2])
        print(f"{n} 字 → {lines_needed(n)} 行分")
    elif len(sys.argv) == 2:
        report_file(sys.argv[1])
    else:
        print(__doc__ or "usage: count_chars.py FILE | --text STR")

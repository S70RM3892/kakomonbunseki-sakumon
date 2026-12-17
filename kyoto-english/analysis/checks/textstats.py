# 作った問題ファイルの本文・下線部・和文・英作文の分量と語彙水準を測る。
# 使い方: python3 -I textstats.py ../../sakumon/problems/s01-q1_xxx.md [--rare 3.5]
#
# 問題ファイルの中で、測りたい部分を次の HTML コメントで囲む(表示には影響しない)。
#   <!-- passage:start --> … <!-- passage:end -->      英語の本文(I・II)
#   <!-- jp:start --> … <!-- jp:end -->                和文英訳の日本語(III)
#   <!-- answer-en:start --> … <!-- answer-en:end -->  英作文の模範解答(III・IV。複数可)
# 下線部は <u>…</u> で書く(COMMON_RULES のとおり)。
#
# 語彙水準は wordfreq の Zipf 頻度(英語全体での出現頻度の対数、7 前後が the、3 で 100 万語に 1 回)で見る。
# Zipf と CEFR の対応は厳密ではない。目安として次の帯で数える(作成者の目安、検証していない):
#   >= 5.0 : A1〜A2 の基本語 / 4.0〜5.0 : B1〜B2 / 3.5〜4.0 : C1(京大で下線部によく入る水準)
#   3.0〜3.5 : C1〜C2(注釈なしなら推測させる語) / < 3.0 : C2・専門語(本番では注が付くことが多い)
# 必要: pip install wordfreq
import re, sys, argparse

try:
    from wordfreq import zipf_frequency
except ImportError:
    sys.exit("wordfreq が必要です: pip install wordfreq")

WORD = re.compile(r"[A-Za-z]+(?:['’\-][A-Za-z]+)*")


def section(text, name):
    return re.findall(rf"<!--\s*{name}:start\s*-->(.*?)<!--\s*{name}:end\s*-->", text, re.S)


def clean(s):
    s = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    s = re.sub(r"</?u>", "", s)
    s = re.sub(r"\[\s*[ア-ンA-Z0-9()（）]+\s*\]", " ", s)  # 空欄 [ ア ] は語に数えない
    s = re.sub(r"\(\s*\d+\s*\)|（\s*\d+\s*）", " ", s)       # 下線番号 (1) は数えない
    s = re.sub(r"[*_#>`]", " ", s)
    return s


def sentences(s):
    s = re.sub(r"\s+", " ", s).strip()
    parts = re.split(r"(?<=[.!?])[\"”’)]?\s+(?=[\"“(]?[A-Z])", s)
    return [p for p in parts if WORD.search(p)]


def lemma_guess(w):
    # 粗い基本形推定(複数形・過去形・-ing)。Zipf が上がる方を採る
    w = w.lower().replace("’", "'")
    cands = [w]
    for suf, rep in (("ies", "y"), ("es", ""), ("s", ""), ("ied", "y"), ("ed", ""), ("ed", "e"), ("ing", ""), ("ing", "e"), ("ly", "")):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            cands.append(w[: -len(suf)] + rep)
    return max(cands, key=lambda c: zipf_frequency(c, "en"))


def vocab(text, rare):
    sents = sentences(text)
    toks, proper = [], set()
    for s in sents:
        ws = WORD.findall(s)
        for i, w in enumerate(ws):
            if i > 0 and w[0].isupper():
                proper.add(w)
                continue
            toks.append(w)
    bands = {"A (>=5.0)": 0, "B (4.0-5.0)": 0, "C1 (3.5-4.0)": 0, "C1-C2 (3.0-3.5)": 0, "C2/専門 (<3.0)": 0}
    rare_words = {}
    for w in toks:
        lw = lemma_guess(w)
        z = zipf_frequency(lw, "en")
        if z >= 5: bands["A (>=5.0)"] += 1
        elif z >= 4: bands["B (4.0-5.0)"] += 1
        elif z >= 3.5: bands["C1 (3.5-4.0)"] += 1
        elif z >= 3: bands["C1-C2 (3.0-3.5)"] += 1
        else: bands["C2/専門 (<3.0)"] += 1
        if z < rare:
            rare_words[lw] = z
    return toks, proper, bands, rare_words


def report_passage(p, rare):
    t = clean(p)
    sents = sentences(t)
    lens = [len(WORD.findall(s)) for s in sents]
    words = sum(lens)
    print(f"  語数 {words} / 文数 {len(sents)} / 平均 {words / max(1, len(sents)):.1f} 語/文 / 最長 {max(lens) if lens else 0} 語 / 35 語以上の文 {sum(l >= 35 for l in lens)}")
    paras = [x for x in re.split(r"\n\s*\n", p) if WORD.search(x)]
    print(f"  段落数 {len(paras)}")
    toks, proper, bands, rw = vocab(t, rare)
    n = max(1, len(toks))
    print("  語彙の帯(固有名詞らしい語を除く延べ語): " + " / ".join(f"{k} {v / n:.1%}" for k, v in bands.items()))
    print(f"  Zipf < {rare} の異なり語 {len(rw)}: " + ", ".join(f"{w}({z:.1f})" for w, z in sorted(rw.items(), key=lambda x: x[1])))
    if proper:
        print("  固有名詞らしい語(語彙表の対象外か確認): " + ", ".join(sorted(proper)))
    for i, u in enumerate(re.findall(r"<u>(.*?)</u>", p, re.S), 1):
        print(f"  下線部{i}: {len(WORD.findall(clean(u)))} 語")


def kyodai_count(ans):
    # 京大の数え方: 空白区切り 1 つを 1 語、記号は直前の語に含める、短縮形は 1 語
    a = clean(ans)
    return len([x for x in a.split() if re.search(r"[A-Za-z0-9]", x)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--rare", type=float, default=3.5, help="語彙表の候補にする Zipf の上限(既定 3.5)")
    a = ap.parse_args()
    for f in a.files:
        text = open(f, encoding="utf-8").read()
        print(f"== {f}")
        for i, p in enumerate(section(text, "passage"), 1):
            print(f" [本文 {i}]")
            report_passage(p, a.rare)
        for i, j in enumerate(section(text, "jp"), 1):
            s = re.sub(r"<!--.*?-->|<[^>]+>|\s", "", j)
            print(f" [和文 {i}] {len(s)} 字 / {len(re.findall(r'[。！？]', s))} 文")
        for i, e in enumerate(section(text, "answer-en"), 1):
            print(f" [英作文の解答 {i}] 京大式の語数 {kyodai_count(e)} 語")
            toks, proper, bands, rw = vocab(clean(e), 4.0)
            print(f"   Zipf < 4.0 の語(易しい英語の方針に反しないか確認): " + (", ".join(sorted(rw)) or "なし"))


if __name__ == "__main__":
    main()

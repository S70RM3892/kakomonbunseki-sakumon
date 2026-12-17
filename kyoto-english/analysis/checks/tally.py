# data/YYYY.json を集計して trend.md の表(Markdown)を標準出力に出す。
# 使い方: python3 tally.py
import json, os, glob, collections

ANA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(os.path.join(ANA, "data", "*.json")))]


def qkind(t):
    if t.startswith("下線部和訳"):
        return "和訳"
    if t.startswith("内容説明"):
        return "説明"
    if t.startswith("空所補充"):
        return "空所"
    if "英語で説明" in t or t.startswith("自由英作文"):
        return "英作(読解内)"
    return "その他"


print("### 年度別の構成\n")
print("| 年度 | 大問数 | I 語数 | II 語数 | 読解計 | I 分野 | II 分野 | 和訳 | 説明 | 空所 | 読解内英作 | 和文英訳 | 自由英作文・会話文 | 根拠 |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
tot = collections.Counter()
fields = collections.Counter()
words = []
for d in D:
    P = {p["no"]: p for p in d["problems"]}
    c = collections.Counter()
    for no in ("I", "II"):
        for q in P[no]["questions"]:
            c[qkind(q["type"])] += 1
        fields[P[no]["field"]] += 1
    tot.update(c)
    w1, w2 = P["I"]["words"], P["II"]["words"]
    words.append((d["year"], w1, w2))
    iv = P.get("IV")
    ivs = f"{iv['kind']}({iv['word_limit'] or '語数?'})" if iv else "なし"
    base = "公式+予備校" if d["sources"].get("intent") else "予備校のみ"
    print(f"| {d['year']} | {d['exam_format']['num_problems']} | {w1} | {w2} | {w1 + w2} | {P['I']['field']} | {P['II']['field']} | "
          f"{c['和訳']} | {c['説明']} | {c['空所']} | {c['英作(読解内)']} | {P['III']['kind']} | {ivs} | {base} |")

n = len(D)
print(f"\n読解(I・II)の設問 合計 {sum(tot.values())} 問 / {n} 年: " + "、".join(f"{k} {v}({v / n:.2f}/年)" for k, v in tot.most_common()))
print("分野(I・II の 2 本 × 年数): " + "、".join(f"{k} {v}({v / (2 * n):.0%})" for k, v in fields.most_common()))
allw = [w for _, a, b in words for w in (a, b)]
print(f"本文語数: 最小 {min(allw)}、最大 {max(allw)}、平均 {sum(allw) / len(allw):.0f}、1 年の読解計の平均 {sum(a + b for _, a, b in words) / n:.0f}")
rec = [d for d in D if d["year"] >= 2023]
rw = [w for d in rec for p in d["problems"] if p["no"] in ("I", "II") for w in [p["words"]]]
print(f"2023〜2026(公式資料のある 4 年)の本文語数: 最小 {min(rw)}、最大 {max(rw)}、平均 {sum(rw) / len(rw):.0f}")
both_sci = [d["year"] for d in D if "科学" in (d["problems"][0]["field"], d["problems"][1]["field"])]
print(f"科学の本文を少なくとも 1 本含む年: {len(both_sci)}/{n}({both_sci})")

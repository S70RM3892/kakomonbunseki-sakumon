# data/*.json を集計して trend.md の表の数字を確かめる。 python3 tally.py
import json, glob, os, collections
ANA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
types = collections.Counter(); lines = collections.Counter(); diff = collections.Counter()
for p in sorted(glob.glob(os.path.join(ANA, "data", "*.json"))):
    y = json.load(open(p, encoding="utf-8"))
    per = []
    for d in y["daimon"]:
        ls = [q["lines"] for q in d["questions"]]
        per.append(sum(ls))
        for q in d["questions"]:
            types[(y["year"], q["q_type"])] += 1
            lines[q["lines"]] += 1; diff[q["difficulty"]] += 1
    print(y["year"], per, sum(per), "総行数一致" if sum(per) == y["exam_format"]["total_lines"] else "不一致!")
print("型:", sorted(types.items()))
print("行数分布:", sorted(lines.items()), "計", sum(lines.values()))
print("難易度:", dict(diff))

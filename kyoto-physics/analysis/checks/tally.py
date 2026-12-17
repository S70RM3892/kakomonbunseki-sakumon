"""data/*.json を集計して trend.md の表の数字を出す。"""
import json, pathlib, sys, collections
D = pathlib.Path(sys.argv[1])
for f in sorted(D.glob("*.json")):
    d = json.loads(f.read_text())
    row = []
    for p in d["problems"]:
        l2 = sum(1 for b in p["beyond_items"] if b["level"] == "L2")
        at = p["answer_types"]
        row.append(f'{p["problem"]}:{p["field"]}{"+"+"+".join(p["sub_fields"]) if p["sub_fields"] else ""} 空欄{p["num_blanks"]}(選択{p["num_choice_blanks"]}) 問{p["num_questions"]} 図{p["num_figures"]} 図示{at.get("問(図示)",0)} 説明{at.get("問(説明)",0)} max{p["max_level"]} L2項目{l2} {p["difficulty"]}')
    print(d["year"], d["source_basis"]); [print("   ", r) for r in row]
    tot_b = sum(p["num_blanks"] for p in d["problems"]); tot_q = sum(p["num_questions"] for p in d["problems"])
    print("    合計 空欄", tot_b, "問", tot_q, "L2大問", sum(p["max_level"]=="L2" for p in d["problems"]), "融合", sum(bool(p["sub_fields"]) for p in d["problems"]))

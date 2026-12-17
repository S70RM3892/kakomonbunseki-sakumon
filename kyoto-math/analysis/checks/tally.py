# data/*.json を集計して trend.md の表の数字を出す
import json, glob, collections, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F=collections.defaultdict(lambda: collections.defaultdict(float)); D=collections.Counter(); A=collections.Counter(); G=collections.Counter(); T=collections.Counter()
for fn in sorted(glob.glob('data/*.json')):
    Y=json.load(open(fn)); y=Y['year']
    nparts=collections.Counter(p['no'] for p in Y['problems'])
    for p in Y['problems']:
        w=1/nparts[p['no']]
        F[p['field']][y]+=w
        for s in p['sub_fields']: F['(絡む)'+s][y]+=w*0  # 参考
        if y>=2025 and p['difficulty']: D[(y,p['difficulty'])]+=w
        if y>=2025:
            for af in p['answer_form']: A[(y,af)]+=w
            G[(y,p['guidance'])]+=w
            T[(y,p['typicality'])]+=w
years=[2023,2024,2025,2026]
print('field', years)
for f,v in sorted(F.items(), key=lambda kv:-sum(kv[1].values())):
    if f.startswith('('): continue
    print(f, [round(v.get(y,0),1) for y in years], 'years_present', sum(1 for y in years if v.get(y,0)>0))
print('difficulty',dict(D)); print('answer_form',dict(A)); print('guidance',dict(G)); print('typicality',dict(T))

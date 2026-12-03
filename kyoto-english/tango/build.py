#!/usr/bin/env python3
"""analysis/data/*.json から京大英語の単語帳を作る。

    python3 build.py

出力:
    tango.md   読む用(A 多義語・熟語、B 推測語、C 和文英訳の表現)。既出のみ
    anki.tsv   Anki などに取り込む用(表<TAB>裏<TAB>タグ)。既出のみ
    ../../docs/data.json  単語帳アプリ(GitHub Pages)用。既出+未出(extra/*.json)

A と C の内容は年度別分析で記録した語句そのまま。B の「意味」だけはこのファイルの MEANING で補っている
(分析データには推測の手がかりしか記録していないため)。
"""
import collections
import glob
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'analysis', 'data', '*.json')

# B 推測語の文脈上の意味(分析の clue と本文の文脈に合わせて付けた)
MEANING = {
    'definitive': '決定的な、最終的な', 'likeness': '似姿、肖像', 'unlooked for': '予期しない',
    'formulae': '公式(formula の複数形)', 'snap': 'ポキッと割ること', 'intersect': '交わる',
    'orchestrate': '(全体を)調和させる、指揮する', 'approximation': '近似、それに近いもの', 'indigo': '藍色',
    'disintegrate': '崩壊する、ばらばらになる', 'groundbreaking': '画期的な', 'outworked': '〜より多く働いた',
    'delegated': '(仕事を人に)任せた', 'ceremonial proclamations': '儀礼的な布告', 'sanctuary': '避難所、安らぎの場',
    'overarching': '全体を覆う、包括的な', 'bedrock': '土台、基盤', 'frame of reference': '判断の基準となる枠組み',
    'loop-within-a-loop spring': '輪の中に輪があるばね', 'grooves': '溝', 'stalks': '茎',
    'rationalizations after the event': '後づけの正当化', 'marginalization': '周縁に追いやられること',
    'novelised': '小説化された', 'a pack of lies': '嘘のかたまり', 'algebra': '代数', 'electromagnetism': '電磁気学',
    'radio collar': '発信機つきの首輪', 'preordained': 'あらかじめ決められた', 'icescape': '氷の風景、氷原',
    'scent trail': 'においの跡', 'laced with': '〜を染み込ませた', 'gnaw': 'かじる', 'temperamentally': '気質的に',
    'suffer the knife': '手術を受ける', 'architecturally integral': '建築と一体になった',
    'philosophy-free': '哲学抜きの', 'set ~ off on the wrong foot': '〜の出だしをつまずかせる',
    'mental swamp': '思考の泥沼', 'nested': '入れ子になった', 'universality-diversity paradigm': '普遍性と多様性の枠組み',
    'interwoven': '織り合わされた', 'recesses': '奥まった所', 'evict': '立ち退かせる', 'exiled (faiths)': '追放された(信仰)',
    'ingrained': '深く根づいた', 'clear-cut': '明確な', 'enigma': '謎', 'neurochemical': '神経化学的な',
    'semiarid': '半乾燥の', 'conceptualize': '概念化する', 'marginalize': '周縁に追いやる', 'drylands': '乾燥地',
    'the Hereafter': '来世', 'immersion': '没入', 'fraught (with)': '(困難などを)はらんだ', 'intimations': 'ほのめかし、予感',
    'preemptive (strike)': '先制の(攻撃)', 'cognizant': '認識している', 'rendezvous': '(天体への)接近・会合',
    'trajectory': '軌道、進路', 'underutilized': '十分に活用されていない', 'hobbyist': '趣味で楽しむ人',
    'refraction': '屈折', 'normalized (to their body size)': '(体の大きさに対して)基準化した',
    'homologous': '相同の、共通の起源をもつ', 'fractured': '断片的な', 'sedentary': '定住の', 'sustenance': '食糧、生計の糧',
    'rubbery': 'ゴムのような', 'clinch (a deal)': '(取引を)まとめる', 'bookish': '本好きの', 'puzzle out': '考えて解き明かす',
    'chime with': '〜と一致する、調和する', 'legume (crops)': 'マメ科の(作物)', 'biomass': '生物量',
    'blandly': '当たり障りなく', 'spiral back on itself': 'らせん状に自分自身へ戻ってくる', 'to the detriment of': '〜を損なって',
    'purportedly': '〜と伝えられる', 'profess': '公言する、自称する', 'the uninitiated': '手ほどきを受けていない人々',
    'utilitarian': '実用本位の', 'grandiose': '壮大な、大げさな', 'pedestrian': '平凡な', 'constellation': '(関連するものの)集まり',
    'artsy': '芸術家ぶった、芸術っぽい', 'propensity': '傾向', 'construct': '構成概念、作り上げられたもの',
    'homogeneous-like': '同質に近い', 'cognitive fluidity': '認知の流暢さ', 'mark out': '区別して示す',
    'rugged': '起伏の激しい、険しい', 'well-motivated': '十分な根拠のある', 'fallacy': '誤った考え',
}


def clue_type(clue):
    if re.search(r'言い換え|既出|繰り返|同内容|説明済|並行', clue):
        return '言い換え'
    if re.search(r'対比|対置|と対|との対|逆接|落差', clue):
        return '対比'
    if re.search(r'[++]|派生|接頭|接尾|接辞|類推|複合|分解', clue):
        return '語形'
    return '文脈'


def headword(s):
    h = re.split(r'\s*[==]\s*', s, maxsplit=1)[0]
    return re.sub(r'[((].*?[))]', '', h).strip()


def load():
    poly, vocab, ja = [], [], []
    for f in sorted(glob.glob(DATA)):
        d = json.load(open(f, encoding='utf-8'))
        y = d['year']
        for p in d['parts']:
            where = f"{y} {p['problem']}"
            for q in p.get('questions', []):
                for s in q.get('polysemy_items') or []:
                    parts = re.split(r'\s*[==]\s*', s, maxsplit=1)
                    poly.append({'head': parts[0].strip(), 'key': headword(s).lower(),
                                 'meaning': parts[1].strip() if len(parts) > 1 else '', 'where': where})
                for v in q.get('vocab_items') or []:
                    vocab.append({'word': v['word'], 'clue': v.get('clue', ''), 'where': where})
            for k in (p.get('ja_translation') or {}).get('key_expressions') or []:
                ja.append({'ja': k['ja'], 'approach': k['approach'], 'where': where})
    return poly, vocab, ja


def esc(s):
    return s.replace('|', '/').replace('\n', ' ')


def main():
    poly, vocab, ja = load()
    count = collections.Counter(p['key'] for p in poly)
    repeat = sorted((k for k, n in count.items() if n >= 2), key=lambda k: (-count[k], k))
    single = [p for p in poly if count[p['key']] == 1 and ' ' not in p['key'] and '~' not in p['key']]
    phrase = [p for p in poly if count[p['key']] == 1 and (' ' in p['key'] or '~' in p['key'])]

    md = ['# 京大英語 単語帳(過去問 2004〜2026 の分析から)', '',
          '下線部和訳と和文英訳で、実際に得点に関わった語句だけを集めたもの。`build.py` が `analysis/data/*.json` から生成する。', '',
          '- **A 多義語・熟語**: 基本語が、京大の下線部で実際にどの意味で使われたか。', '- **B 推測語**: 単語帳に載らないが、文脈や語形から意味を決められた語。意味ではなく「推測の手がかり」を覚える。',
          '- **C 和文英訳の表現**: 逐語訳できない日本語と、その処理方針。', '',
          'これは市販の単語帳の代わりにはならない。標準的な単語帳 1 冊を終えたうえで、その先に何を足すかを示す補助教材。',
          '語句の右の「2023 I」は出題年度と大問。その年度の過去問を解いたあとに該当箇所を見ると定着しやすい。', '']

    md += ['## A-1 繰り返し出た語句(最優先)', '', f'23 年間で 2 回以上、解答に関わった語句。{len(repeat)} 語。', '',
           '| 語句 | 京大での意味 | 出題 |', '|---|---|---|']
    for k in repeat:
        items = [p for p in poly if p['key'] == k]
        md.append(f"| **{esc(items[0]['head'])}** | {esc(' / '.join(dict.fromkeys(i['meaning'] for i in items)))} | {'、'.join(i['where'] for i in items)} |")

    for title, items, note in [
        ('A-2 多義語(1 語)', single, '基本語の第 2・第 3 語義、品詞の転換、文脈で訳語を決める語。'),
        ('A-3 熟語・構文的な言い回し', phrase, '熟語、群前置詞、決まった言い回し。')]:
        md += ['', f'## {title}', '', f'{note}{len(items)} 項目。アルファベット順。', '', '| 語句 | 京大での意味 | 出題 |', '|---|---|---|']
        for p in sorted(items, key=lambda p: p['key']):
            md.append(f"| {esc(p['head'])} | {esc(p['meaning'])} | {p['where']} |")

    md += ['', '## B 推測語', '', f'{len(vocab)} 項目。単語帳の範囲外だが、23 年間すべて本文に手がかりがあった。',
           '覚え方: 意味を隠して「手がかりの型」を先に言い、それから意味を言う。', '',
           '- **語形**: 接頭辞・接尾辞・複合語に分解する', '- **言い換え**: 前後の文に同じ内容の別表現がある',
           '- **対比**: 反対の内容の語と並べられている', '- **文脈**: 場面や前後の論理から決める', '']
    by_type = collections.defaultdict(list)
    for v in vocab:
        by_type[clue_type(v['clue'])].append(v)
    for t in ['語形', '言い換え', '対比', '文脈']:
        md += [f'### {t}({len(by_type[t])} 項目)', '', '| 語句 | 意味 | 手がかり | 出題 |', '|---|---|---|---|']
        for v in by_type[t]:
            md.append(f"| {esc(v['word'])} | {MEANING.get(v['word'], '')} | {esc(v['clue'])} | {v['where']} |")
        md.append('')

    md += ['## C 和文英訳の表現', '', f'{len(ja)} 項目。新しい年度から順。日本語を見て、処理方針を自分で言えるか確かめる。', '',
           '| 日本語 | 処理方針 | 出題 |', '|---|---|---|']
    for k in sorted(ja, key=lambda k: -int(k['where'][:4])):
        md.append(f"| {esc(k['ja'])} | {esc(k['approach'])} | {k['where']} |")
    md.append('')
    open(os.path.join(HERE, 'tango.md'), 'w', encoding='utf-8').write('\n'.join(md))

    rows = []
    for k in repeat:
        items = [p for p in poly if p['key'] == k]
        rows.append((items[0]['head'], ' / '.join(dict.fromkeys(i['meaning'] for i in items)) + f"({'、'.join(i['where'] for i in items)})", 'A1_頻出'))
    for tag, items in [('A2_多義語', single), ('A3_熟語', phrase)]:
        rows += [(p['head'], f"{p['meaning']}({p['where']})", tag) for p in items]
    rows += [(v['word'], f"{MEANING.get(v['word'], '')}<br>手がかり[{clue_type(v['clue'])}]: {v['clue']}({v['where']})", 'B_推測語') for v in vocab]
    rows += [(k['ja'], f"{k['approach']}({k['where']})", 'C_和文英訳') for k in ja]
    with open(os.path.join(HERE, 'anki.tsv'), 'w', encoding='utf-8') as f:
        for r in rows:
            f.write('\t'.join(x.replace('\t', ' ').replace('\n', ' ') for x in r) + '\n')

    export_app(poly, vocab, ja, count)
    missing = sorted({v['word'] for v in vocab} - set(MEANING))
    print(f'A: 頻出 {len(repeat)} / 多義語 {len(single)} / 熟語 {len(phrase)}  B: {len(vocab)}  C: {len(ja)}  cards: {len(rows)}')
    if missing:
        print('MEANING にない語:', missing)


def export_app(poly, vocab, ja, count):
    """既出(分析データ)と未出(extra/*.json、自作の予想)をまとめて docs/data.json に書く。"""
    items, ids = [], set()

    def add(deck, src, front, back, **kw):
        key = f"{deck}|{src}|{front}|{kw.get('where', '')}"
        it = {'id': hashlib.sha1(key.encode()).hexdigest()[:10], 'deck': deck, 'src': src, 'front': front, 'back': back}
        it.update({k: v for k, v in kw.items() if v})
        if it['id'] not in ids:  # 同じ年度・大問で同じ語が 2 回記録されている場合は 1 つにする
            ids.add(it['id'])
            items.append(it)

    seen = set()
    for p in sorted(poly, key=lambda p: (-count[p['key']], p['key'])):
        if count[p['key']] >= 2:
            if p['key'] in seen:
                continue
            seen.add(p['key'])
            same = [q for q in poly if q['key'] == p['key']]
            add('poly' if ' ' not in p['key'] else 'phrase', '既出', p['head'], ' / '.join(dict.fromkeys(q['meaning'] for q in same)),
                where='、'.join(q['where'] for q in same), hot=True)
        else:
            add('phrase' if (' ' in p['key'] or '~' in p['key']) else 'poly', '既出', p['head'], p['meaning'], where=p['where'])
    for v in vocab:
        add('infer', '既出', v['word'], MEANING.get(v['word'], ''), clue=v['clue'], cat=clue_type(v['clue']), where=v['where'])
    for k in sorted(ja, key=lambda k: -int(k['where'][:4])):
        add('ja', '既出', k['ja'], k['approach'], where=k['where'])

    def extra(name):
        f = os.path.join(HERE, 'extra', name)
        return json.load(open(f, encoding='utf-8')) if os.path.exists(f) else []

    have = {(it['deck'], it['front'].lower()) for it in items}
    for name, deck in [('polysemy.json', 'poly'), ('phrases.json', 'phrase'), ('affixes.json', 'affix'), ('inference.json', 'infer')]:
        for e in extra(name):
            if (deck, e['head'].lower()) in have:
                continue
            have.add((deck, e['head'].lower()))
            add(deck, '未出', e['head'], e['meaning'], ex=e.get('example'), exja=e.get('example_ja'),
                note=e.get('note'), cat=e.get('clue_type'))
    for e in extra('ja.json'):
        if ('ja', e['ja'].lower()) in have:
            continue
        have.add(('ja', e['ja'].lower()))
        add('ja', '未出', e['ja'], e['approach'], ex=e.get('example_en'), exja=e.get('example_ja'), cat=e.get('category'))

    out = os.path.join(HERE, '..', '..', 'docs', 'data.json')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump({'items': items}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    c = collections.Counter((it['deck'], it['src']) for it in items)
    print('app:', len(items), dict(sorted(c.items())))


if __name__ == '__main__':
    main()

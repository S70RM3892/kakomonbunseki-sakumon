'use strict';
// 京大英語 単語帳。data.json(tango/build.py が生成)を読み、学習(間隔反復)・テスト・一覧を提供する。
// 学習記録は localStorage にだけ保存する。

const DECKS = [
  { id: 'poly', name: '多義語', desc: '基本語の第 2・第 3 語義。和訳でいちばん点になる。' },
  { id: 'phrase', name: '熟語・構文', desc: '論理や評価を担う決まった言い回し。' },
  { id: 'infer', name: '推測語', desc: '単語帳の範囲外。手がかりの型を先に言ってから意味を言う。' },
  { id: 'affix', name: '接辞・語根', desc: '知らない語を分解するための道具。' },
  { id: 'ja', name: '和文英訳の表現', desc: '逐語訳できない日本語と、その処理方針。' },
];
const INTERVAL = [0, 1, 3, 7, 14, 30, 60]; // 箱ごとの次回までの日数
const KEY = 'kyodai-tango-v1';
const DAY = 86400000;

let items = [];
let byId = new Map();
let state = load();
let view = { name: 'home' };
const app = document.getElementById('app');

function load() {
  const base = { prog: {}, settings: { newPerDay: 20, scope: 'all' }, newLog: {}, tests: [] };
  try {
    const s = JSON.parse(localStorage.getItem(KEY) || 'null');
    return s ? { ...base, ...s, settings: { ...base.settings, ...(s.settings || {}) } } : base;
  } catch (e) { return base; }
}
function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* 保存できなくても動かす */ } }

const today = () => { const d = new Date(); return new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime(); };
const dayKey = () => new Date(today()).toLocaleDateString('sv');
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const inScope = it => state.settings.scope === 'all' || it.src === state.settings.scope;
const status = it => { const p = state.prog[it.id]; return !p ? 'new' : p.box >= 3 ? 'known' : 'learn'; };
const isDue = it => { const p = state.prog[it.id]; return p && p.due <= today(); };
const pool = deck => items.filter(it => (deck === 'all' || it.deck === deck) && inScope(it));

function grade(it, g) { // g: 0 だめ / 1 あやしい / 2 覚えた
  const p = state.prog[it.id] || { box: 0, due: 0, seen: 0 };
  if (!state.prog[it.id]) state.newLog[dayKey()] = (state.newLog[dayKey()] || 0) + 1;
  p.box = g === 2 ? Math.min(p.box + 1, INTERVAL.length - 1) : g === 1 ? Math.max(p.box, 1) : 0;
  p.due = today() + (g === 0 ? 0 : g === 1 ? 1 : INTERVAL[p.box]) * DAY;
  p.seen++;
  state.prog[it.id] = p;
  save();
}

function go(name, extra = {}) { view = { name, ...extra }; render(); window.scrollTo(0, 0); }
function render() { ({ home, study, quizSetup, quiz, result, list, settings })[view.name](); }

function scopeSeg() {
  return `<div class="seg" role="group" aria-label="範囲">${[['all', 'すべて'], ['既出', '既出'], ['未出', '未出(予想)']]
    .map(([v, l]) => `<button data-scope="${v}" class="${state.settings.scope === v ? 'on' : ''}">${l}</button>`).join('')}</div>`;
}
function tags(it) {
  return `<span class="tag ${it.src === '未出' ? 'new' : ''}">${it.src}</span>`
    + (it.hot ? '<span class="tag hot">頻出</span>' : '')
    + (it.where ? `<span class="tag">${esc(it.where)}</span>` : '')
    + (it.cat ? `<span class="tag">${esc(it.cat)}</span>` : '');
}
function backHtml(it, shownEx) { // shownEx: 例文を表側に出している(推測語)ときは訳だけ出す
  return (it.back ? `<div class="meaning">${esc(it.back)}</div>` : '')
    + (it.clue ? `<p class="ex"><span>手がかり${it.cat ? `(${esc(it.cat)})` : ''}</span>${esc(it.clue)}</p>` : '')
    + (it.ex ? `<p class="ex">${shownEx ? '' : esc(it.ex)}<span>${esc(it.exja)}</span></p>` : '')
    + (it.note ? `<p class="ex"><span>${esc(it.note)}</span></p>` : '');
}

function home() {
  const all = pool('all');
  const due = all.filter(isDue).length;
  const known = all.filter(it => status(it) === 'known').length;
  const newLeft = Math.max(0, state.settings.newPerDay - (state.newLog[dayKey()] || 0));
  const last = state.tests[0];
  app.innerHTML = `
    <div class="row" style="justify-content:space-between"><h1>今日の学習</h1>${scopeSeg()}</div>
    <div class="summary">
      <div class="stat"><span class="small muted">復習</span><b>${due}</b></div>
      <div class="stat"><span class="small muted">新規の残り</span><b>${newLeft}</b></div>
      <div class="stat"><span class="small muted">定着</span><b>${known}<span class="small muted"> / ${all.length}</span></b></div>
    </div>
    <div class="row">
      <button class="btn primary" data-study="all">まとめて学習</button>
      <button class="btn" data-quiz="all">テスト</button>
      ${last ? `<span class="small muted">前回のテスト: ${last.right} / ${last.total}(${esc(last.date)})</span>` : ''}
    </div>
    <h2>デッキ</h2>
    <div class="decks">${DECKS.map(d => {
      const p = pool(d.id); if (!p.length) return '';
      const k = p.filter(it => status(it) === 'known').length, l = p.filter(it => status(it) === 'learn').length;
      const du = p.filter(isDue).length;
      return `<section class="deck"><h3>${d.name} <span class="small muted">${p.length} 項目</span></h3>
        <p class="small muted">${d.desc}</p>
        <div class="bar" title="定着 ${k} / 学習中 ${l}"><i class="b-known" style="width:${k / p.length * 100}%"></i><i class="b-learn" style="width:${l / p.length * 100}%"></i></div>
        <div class="row"><button class="btn primary" data-study="${d.id}">学習${du ? `(復習 ${du})` : ''}</button>
        <button class="btn" data-quiz="${d.id}">テスト</button>
        <button class="btn" data-list="${d.id}">一覧</button>
        <span class="small muted">定着 ${k}・学習中 ${l}</span></div></section>`;
    }).join('')}</div>`;
}

function buildQueue(deck) {
  const p = pool(deck);
  const due = shuffle(p.filter(isDue));
  const left = Math.max(0, state.settings.newPerDay - (state.newLog[dayKey()] || 0));
  const fresh = p.filter(it => !state.prog[it.id]).sort((a, b) => (b.hot ? 1 : 0) - (a.hot ? 1 : 0) || a.order - b.order).slice(0, left);
  return due.concat(fresh).map(it => it.id);
}
function study() {
  if (!view.queue) { view.queue = buildQueue(view.deck); view.total = view.queue.length; view.done = 0; view.open = false; }
  if (!view.queue.length) {
    const more = pool(view.deck).some(it => !state.prog[it.id]);
    app.innerHTML = `<h1>${view.total ? 'ここまで' : '今日やる分はない'}</h1>
      <p>${view.total ? `${view.done} 枚を終えた。` : ''}${more ? '新規は 1 日の上限に達している。増やしたければ設定で変えられるが、復習が積み上がるので勧めない。' : ''}</p>
      <div class="row"><button class="btn primary" data-go="home">ホームへ</button><button class="btn" data-quiz="${view.deck}">テストする</button></div>`;
    return;
  }
  const it = byId.get(view.queue[0]);
  app.innerHTML = `
    <div class="row small muted" style="justify-content:space-between"><span>${DECKS.find(d => d.id === it.deck).name}</span><span>残り ${view.queue.length}</span></div>
    <div class="progress"><i style="width:${view.done / Math.max(view.total, view.done + view.queue.length) * 100}%"></i></div>
    <div class="card"><div>${tags(it)}</div>
      <div class="front ${it.deck === 'ja' ? 'ja' : ''}">${esc(it.front)}</div>
      ${it.deck === 'infer' && it.ex ? `<p class="ex" style="text-align:center">${esc(it.ex)}</p>` : ''}
      ${view.open ? `<div class="back">${backHtml(it, it.deck === 'infer')}</div>` : ''}
    </div>
    ${view.open
      ? `<div class="grade"><button class="btn g-ng" data-grade="0">だめ<br><span class="small">もう一度</span></button>
         <button class="btn g-mid" data-grade="1">あやしい<br><span class="small">明日</span></button>
         <button class="btn g-ok" data-grade="2">覚えた<br><span class="small">間隔を延ばす</span></button></div>`
      : `<button class="btn primary" style="width:100%" data-reveal>答えを見る</button>`}
    <p class="small muted">キー操作: スペースで答え、1 だめ / 2 あやしい / 3 覚えた</p>`;
}

function quizSetup() {
  const d = view.deck;
  app.innerHTML = `<h1>テスト</h1>
    <div class="row"><label>デッキ <select id="qdeck"><option value="all">すべて</option>${DECKS.map(x => `<option value="${x.id}" ${x.id === d ? 'selected' : ''}>${x.name}</option>`).join('')}</select></label>
    ${scopeSeg()}</div>
    <div class="row" style="margin-top:10px"><label>出題 <select id="qfrom"><option value="any">全項目から</option><option value="seen">学習済みから</option><option value="weak">苦手(だめ・あやしい)から</option></select></label>
    <label>問題数 <select id="qn"><option>10</option><option selected>20</option><option>50</option></select></label></div>
    <p class="small muted">多義語・熟語・推測語・接辞は 4 択。和文英訳の表現は、方針を頭の中で言ってから答えを見て自己採点する。テストの結果は学習記録(次回の復習日)にも反映される。</p>
    <button class="btn primary" data-start>始める</button>`;
}
function startQuiz() {
  const deck = document.getElementById('qdeck').value, from = document.getElementById('qfrom').value, n = +document.getElementById('qn').value;
  let p = pool(deck);
  if (from === 'seen') p = p.filter(it => state.prog[it.id]);
  if (from === 'weak') p = p.filter(it => state.prog[it.id] && state.prog[it.id].box <= 1);
  if (!p.length) { alert('条件に合う項目がない。'); return; }
  const qs = shuffle(p).slice(0, n).map(it => {
    if (it.deck === 'ja') return { id: it.id, self: true };
    const others = shuffle(items.filter(o => o.deck === it.deck && o.back !== it.back && o.id !== it.id)).slice(0, 3);
    return { id: it.id, choices: shuffle([it, ...others].map(o => o.back)) };
  });
  go('quiz', { deck, qs, i: 0, right: 0, wrong: [], picked: null });
}
function quiz() {
  const q = view.qs[view.i], it = byId.get(q.id);
  const answered = view.picked !== null;
  app.innerHTML = `
    <div class="row small muted" style="justify-content:space-between"><span>テスト ${view.i + 1} / ${view.qs.length}</span><span>正解 ${view.right}</span></div>
    <div class="progress"><i style="width:${view.i / view.qs.length * 100}%"></i></div>
    <div class="card"><div>${tags({ ...it, where: answered ? it.where : '' })}</div>
      <div class="front ${it.deck === 'ja' ? 'ja' : ''}">${esc(it.front)}</div>
      ${it.deck === 'infer' && it.ex ? `<p class="ex" style="text-align:center">${esc(it.ex)}</p>` : ''}
      ${q.self
        ? (answered ? `<div class="back">${backHtml(it)}</div>` : '')
        : `<div class="choices">${q.choices.map((c, k) => `<button class="choice ${answered ? (c === it.back ? 'right' : k === view.picked ? 'wrong' : '') : ''}" data-pick="${k}" ${answered ? 'disabled' : ''}>${k + 1}. ${esc(c)}</button>`).join('')}</div>
           ${answered ? `<div class="back">${backHtml({ ...it, back: '' }, it.deck === 'infer')}</div>` : ''}`}
    </div>
    ${q.self && !answered ? '<button class="btn primary" style="width:100%" data-selfopen>答えを見る</button>' : ''}
    ${q.self && answered && view.selfGraded == null ? '<div class="grade"><button class="btn g-ng" data-self="0">言えなかった</button><button class="btn g-mid" data-self="1">一部だけ</button><button class="btn g-ok" data-self="2">言えた</button></div>' : ''}
    ${answered && (!q.self || view.selfGraded != null) ? `<button class="btn primary" style="width:100%" data-next>${view.i + 1 === view.qs.length ? '結果を見る' : '次へ'}</button>` : ''}
    <p class="small muted">キー操作: 1〜4 で選択、Enter で次へ</p>`;
}
function settle(it, g) { // g: 0/1/2
  if (g === 2) view.right++; else view.wrong.push(it.id);
  grade(it, g);
}
function result() {
  const t = { date: dayKey(), deck: view.deck, right: view.right, total: view.qs.length };
  if (!view.saved) { state.tests.unshift(t); state.tests = state.tests.slice(0, 30); save(); view.saved = true; }
  const pct = Math.round(view.right / view.qs.length * 100);
  app.innerHTML = `<h1>結果</h1><p class="score">${view.right} / ${view.qs.length} <span class="small muted">${pct}%</span></p>
    <p>${pct >= 90 ? 'この範囲は固まっている。未出や別のデッキに進め。' : pct >= 70 ? '落とした項目を下で確認して、明日もう一度。' : '同じ範囲を「学習」でやり直してからテストに戻れ。'}</p>
    <div class="row"><button class="btn primary" data-quiz="${view.deck}">もう一度</button><button class="btn" data-go="home">ホームへ</button></div>
    ${view.wrong.length ? `<h2>落とした項目(${view.wrong.length})</h2><div class="listwrap"><table><tbody>${view.wrong.map(id => { const it = byId.get(id); return `<tr><td><b>${esc(it.front)}</b></td><td>${esc(it.back)}</td></tr>`; }).join('')}</tbody></table></div>` : ''}
    ${state.tests.length > 1 ? `<h2>これまでのテスト</h2><div class="listwrap"><table><tbody>${state.tests.slice(0, 10).map(x => `<tr><td>${esc(x.date)}</td><td>${esc((DECKS.find(d => d.id === x.deck) || { name: 'すべて' }).name)}</td><td>${x.right} / ${x.total}</td></tr>`).join('')}</tbody></table></div>` : ''}`;
}

function list() {
  const d = view.deck || 'all', q = (view.q || '').toLowerCase(), st = view.st || 'any';
  const rows = pool(d).filter(it => (st === 'any' || status(it) === st) && (!q || (it.front + ' ' + it.back).toLowerCase().includes(q)));
  const shown = rows.slice(0, 300);
  app.innerHTML = `<h1>一覧</h1>
    <div class="row"><select id="ldeck"><option value="all">すべて</option>${DECKS.map(x => `<option value="${x.id}" ${x.id === d ? 'selected' : ''}>${x.name}</option>`).join('')}</select>
    <select id="lst">${[['any', '状態: すべて'], ['new', '未学習'], ['learn', '学習中'], ['known', '定着']].map(([v, l]) => `<option value="${v}" ${v === st ? 'selected' : ''}>${l}</option>`).join('')}</select>
    ${scopeSeg()}</div>
    <div class="row" style="margin:10px 0"><input type="search" id="lq" placeholder="語句・意味で検索" value="${esc(view.q || '')}" aria-label="検索"></div>
    <p class="small muted">${rows.length} 項目${rows.length > shown.length ? `(先頭 ${shown.length} 件を表示。検索で絞り込める)` : ''}</p>
    <div class="listwrap"><table><thead><tr><th></th><th>語句</th><th>意味・処理方針</th><th>出題</th></tr></thead><tbody>
    ${shown.map(it => `<tr><td><span class="dot ${status(it)}" title="${status(it)}"></span></td><td><b>${esc(it.front)}</b>${it.hot ? ' <span class="tag hot">頻出</span>' : ''}</td><td>${esc(it.back)}${it.clue ? `<div class="small muted">${esc(it.clue)}</div>` : ''}${it.ex && it.deck !== 'affix' ? `<div class="small muted">${esc(it.ex)}</div>` : ''}${it.deck === 'affix' ? `<div class="small muted">${esc(it.ex)}: ${esc(it.exja)}</div>` : ''}</td><td class="small">${it.src === '未出' ? '<span class="tag new">未出</span>' : esc(it.where)}</td></tr>`).join('')}
    </tbody></table></div>`;
  const input = document.getElementById('lq');
  if (view.focus) { input.focus(); input.setSelectionRange(input.value.length, input.value.length); }
}

function settings() {
  const seen = Object.keys(state.prog).length;
  app.innerHTML = `<h1>設定</h1>
    <p><label>1 日の新規枚数 <input type="number" id="npd" min="0" max="200" value="${state.settings.newPerDay}" style="width:6em"></label></p>
    <p class="small muted">新規を増やすと数日後の復習が同じだけ増える。20 枚なら復習込みで 1 日 15 分ほどに収まる。寝る直前に詰め込むより、朝か夕方に回すほうがよい。</p>
    <h2>学習記録</h2>
    <p class="small muted">学習済み ${seen} 項目。記録はこの端末のブラウザにだけある。別の端末に移すときは書き出して読み込む。</p>
    <div class="row"><button class="btn" data-export>書き出す</button><label class="btn">読み込む<input type="file" id="imp" accept="application/json" hidden></label>
    <button class="btn g-ng" data-reset>記録を消す</button></div>`;
}

document.addEventListener('click', e => {
  const t = e.target.closest('button, label.btn'); if (!t) return;
  const d = t.dataset;
  if (t.id === 'home' || d.go) return go(d.go || 'home', d.go === 'list' ? { deck: 'all' } : {});
  if (d.scope) { state.settings.scope = d.scope; save(); if (view.name === 'study') view.queue = null; return render(); }
  if (d.study) return go('study', { deck: d.study });
  if (d.quiz) return go('quizSetup', { deck: d.quiz });
  if (d.list) return go('list', { deck: d.list });
  if ('reveal' in d) { view.open = true; return render(); }
  if (d.grade) return doGrade(+d.grade);
  if ('start' in d) return startQuiz();
  if (d.pick) return doPick(+d.pick);
  if ('selfopen' in d) { view.picked = -1; return render(); }
  if (d.self) { view.selfGraded = +d.self; settle(byId.get(view.qs[view.i].id), +d.self); return render(); }
  if ('next' in d) return doNext();
  if ('export' in d) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([JSON.stringify(state)], { type: 'application/json' }));
    a.download = `kyodai-tango-${dayKey()}.json`; a.click(); return;
  }
  if ('reset' in d && confirm('学習記録をすべて消す。元に戻せない。消してよいか?')) { localStorage.removeItem(KEY); state = load(); return render(); }
});
function doGrade(g) {
  const id = view.queue.shift(); grade(byId.get(id), g);
  if (g === 0) view.queue.splice(Math.min(view.queue.length, 4), 0, id); else view.done++;
  view.open = false; render();
}
function doPick(k) {
  const q = view.qs[view.i], it = byId.get(q.id);
  if (view.picked !== null || q.self) return;
  view.picked = k; settle(it, q.choices[k] === it.back ? 2 : 0); render();
}
function doNext() {
  if (view.i + 1 === view.qs.length) return go('result', { ...view, name: 'result' });
  view.i++; view.picked = null; view.selfGraded = null; render(); window.scrollTo(0, 0);
}
document.addEventListener('change', e => {
  const t = e.target;
  if (t.id === 'ldeck') { view.deck = t.value; render(); }
  if (t.id === 'lst') { view.st = t.value; render(); }
  if (t.id === 'npd') { state.settings.newPerDay = Math.max(0, Math.min(200, +t.value || 0)); save(); }
  if (t.id === 'imp' && t.files[0]) t.files[0].text().then(txt => {
    try { const s = JSON.parse(txt); if (!s.prog) throw 0; localStorage.setItem(KEY, JSON.stringify(s)); state = load(); go('home'); }
    catch (err) { alert('読み込めなかった。このアプリで書き出したファイルを選べ。'); }
  });
});
document.addEventListener('input', e => { if (e.target.id === 'lq') { view.q = e.target.value; view.focus = true; render(); } });
document.addEventListener('keydown', e => {
  if (e.target.matches('input, select')) return;
  if (view.name === 'study' && view.queue && view.queue.length) {
    if (!view.open && (e.key === ' ' || e.key === 'Enter')) { e.preventDefault(); view.open = true; render(); }
    else if (view.open && '123'.includes(e.key)) doGrade(+e.key - 1);
  } else if (view.name === 'quiz') {
    const q = view.qs[view.i];
    if (!q.self && view.picked === null && '1234'.includes(e.key) && q.choices[+e.key - 1]) doPick(+e.key - 1);
    else if (e.key === 'Enter' && view.picked !== null && (!q.self || view.selfGraded != null)) { e.preventDefault(); doNext(); }
  }
});

fetch('data.json').then(r => r.json()).then(d => {
  items = d.items; items.forEach((it, i) => { it.order = i; byId.set(it.id, it); });
  render();
}).catch(() => { app.innerHTML = '<p>データを読み込めなかった。ページを再読み込みしてくれ。</p>'; });

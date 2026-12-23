/* Kvalitetslyftet omgång 130: svarsraden säger vad talet är. Se tools/svar-namnger-storheten-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const las = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };
const svar = s => [...(s || '').matchAll(/<p class="facit-svar"><strong>Svar:<\/strong> ([\s\S]*?)<\/p>/g)].map(m => m[1]);

test('Frågan "Bestäm k" får svaret "k = …", inte bara ett tal', () => {
  const FRAGA = /(?:Bestäm|Beräkna|Vad är|Hur stort är|Hur stor är)(?: värdet av| talet| konstanten| vinkeln| sidan| längden)? \\\(((?:[a-zA-Z]|(?!P\()[a-zA-Z](?:'{1,3}|\^\{(?:\\prime)+\})?\([^()]*\)))\\\)[.?]$/;
  const fel = [];
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of las(f)) {
    const delar = q.spelDelar || [];
    for (const o of delar.length ? delar : [q]) {
      const t = (o.t || (q.spelIntro || '') + (o.fraga || '')).replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
      const a = svar(o.s);
      if (FRAGA.test(t) && a.length === 1 && /^(?:\\\([-\d{},\\ ]+\\\)|[−-]?[\d  ]+(?:,\d+)?)\.?$/.test(a[0])) fel.push(`${f} ${q.id}${o.etikett || ''}: ${a[0]}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('Ett mellanvärde som slutar på 5 avrundas inte nedåt i svaret', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgiftermato1', 'uppgiftermato2']) for (const q of las(f)) {
    const s = (q.s || '').replace(/\{,\}/g, ','), a = svar(s).join(' ');
    for (const [, tal] of s.slice(0, s.lastIndexOf('facit-svar')).matchAll(/\\approx-?(\d+,\d+5)(?!\d)/g)) {
      const kort = tal.slice(0, -1);
      if (kort.endsWith(',')) continue;
      if (new RegExp(`(?<![\\d,])${kort}(?![\\d])`).test(a) && !new RegExp(`(?<![\\d,])${tal}`).test(a)) fel.push(`${f} ${q.id}: ${tal} -> ${kort}`);
    }
  }
  assert.deepEqual(fel, []);
});

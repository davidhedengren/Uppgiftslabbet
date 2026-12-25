/* Kvalitetslyftet omgång 301: facitstycken är hela meningar, och alternativen handlar om frågans föremål. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter(q => !q.historisk); };

test('ett stycke i facit som inte följs av en formel slutar med skiljetecken', () => {
  const undantag = ['uppgifterma1 2.316', 'uppgifterma1 0.1391']; // räkneexempel utan verb
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) for (const o of [q, ...(q.spelDelar || [])])
    for (const m of (o.s || '').replace(/<(svg|table)[\s\S]*?<\/\1>|<img[^>]*>/g, '').matchAll(/<p>((?:(?!<\/p>)[\s\S])*)<\/p>(\s*<div class="facit-matte">)?/g)) {
      const t = m[1].replace(/<[^>]*>/g, '').replace(/\\\([\s\S]*?\\\)/g, 'X').trim();
      if (m[2] || t.split(/\s+/).length < 4 || !/[a-zåäö]{3}/.test(t) || undantag.includes(`${f} ${q.id}`)) continue;
      assert.match(t, /[.:;?!”…)]$/, `${f} ${q.id}: ${t}`);
    }
});

test('Fy1 8.159 b talar om partiklar i både fråga och alternativ', () => {
  const q = bank('uppgifter').find(q => q.id === '8.159');
  assert.doesNotMatch(JSON.stringify(q), /[Kk]ulorna/);
  assert.equal(q.rättSvar[1], q.spelDelar[1].alternativ.find(a => a.ratt).txt);
});

test('varje formelblock i facit innehåller en formel och ingen text', () => {
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f))
    for (const m of q.s.matchAll(/<div class="facit-matte">([\s\S]*?)<\/div>/g))
      assert.match(m[1], /^\s*\\\[(?:(?!\\\])[\s\S])*\\\]\s*$/, `${f} ${q.id}`);
});

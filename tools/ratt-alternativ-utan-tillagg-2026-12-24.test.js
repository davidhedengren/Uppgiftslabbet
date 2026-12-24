// Kvalitetslyftet omgång 243: det rätta alternativet har inget förklarande tillägg som bara det har.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
// Ett tillägg: ", alltså …" eller en parentes i löpande text (inte i en formel).
// Fy1 7.226 "Värmeströmning (konvektion)": båda namnen på samma sak, låst av ett äldre test.
const GRANSKADE = new Set(['uppgifter 7.226']);
const TILLAGG = /, alltså (?!\d)|, alltså −|(?<=\p{L}) \((?!\()/u;

test('inget rätt alternativ har ett tillägg som alla felaktiga saknar', () => {
  const fel = [];
  for (const fil of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    for (const q of bank(fil)) for (const [id, alt] of [[q.id, q.alternativ], ...(q.spelDelar || []).map(d => [q.id + d.etikett, d.alternativ])]) {
      if (!alt || alt.length < 3 || GRANSKADE.has(`${fil} ${id}`)) continue;
      const har = a => TILLAGG.test((a.txt || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]*>/g, '').replace(/\\\([\s\S]*?\\\)/g, '¤'));
      if (alt.filter(a => a.ratt).every(har) && !alt.some(a => !a.ratt && har(a))) fel.push(`${fil} ${id}: ${alt.find(a => a.ratt).txt.slice(0, 90)}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('de ändrade alternativen står utan tillägg och rättSvar följer med', () => {
  const ma3 = bank('uppgiftermato1');
  for (const [id, txt] of [['2.1816', 'Föremålet rör sig åt motsatt håll'], ['3.1555', 'Den växer obegränsat'], ['4.868', 'Mitt emot varandra']]) {
    const q = ma3.find(x => x.id === id);
    assert.equal(q.alternativ.find(a => a.ratt).txt, txt, id);
    assert.equal(q['rättSvar'], txt, id);
  }
});

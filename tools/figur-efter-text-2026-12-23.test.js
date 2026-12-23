// Omgång 59: figuren står efter texten som beskriver situationen, och orden stavas lika i alla banker.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const kort = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'].flatMap((b) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
  return Object.values(w)[0].map((q) => ({ b, q }));
});

test('uppgiften börjar inte med en figur som följs av text', () => {
  const re = /^\s*<(span|div|figure)\b[^>]*>\s*<svg[\s\S]*?<\/svg>\s*<\/\1>\s*<p(?! class="fig-text")/;
  for (const { b, q } of kort) for (const s of [q.t, q.spelIntro, ...(q.spelDelar || []).map((d) => d.t)]) {
    if (typeof s === 'string') assert.ok(!re.test(s), `${b} ${q.id}`);
  }
});

test('pappret, mitt emot och i dag stavas likadant överallt', () => {
  for (const { b, q } of kort) for (const o of [q, ...(q.spelDelar || []), ...(q.alternativ || [])]) {
    for (const k of ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'rättSvar']) {
      if (typeof o[k] !== 'string') continue;
      assert.doesNotMatch(o[k].replace(/<svg[\s\S]*?<\/svg>/g, ''), /\bpapperet|\bmittemot\b|\bidag\b/i, `${b} ${q.id} ${k}`);
    }
  }
});

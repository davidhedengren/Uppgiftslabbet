// Omgång 61: i textuppgifter säger facit vad den obekanta står för innan den används.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const KORT = {
  uppgifterma1: '0.566 0.911 0.1003 0.1005 1.1372 1.1557 1.1560 1.1890 3.26 3.110 3.232 3.638 3.229 3.39 3.41 3.417 3.418 3.416 3.622 3.626 3.679 4.12 4.31 4.40 4.62 4.63 4.65 4.68 4.70 4.79 4.80 4.120 4.165 4.167 4.168 4.206 4.209 4.233 4.408 4.409 4.445 4.448 4.450 4.573 4.579 4.600 4.756 5.243 5.671 5.672 6.52 7.215 7.220 7.777 7.525 7.227 7.228 7.461 7.464 7.763 7.527 7.540 7.743 7.757 8.14',
  uppgiftermatf1: '1.492 3.293 3.306 3.309',
  uppgiftermato1: '1.938 2.258 3.80 3.145 3.189 3.347 3.525 3.575 3.909 3.104 3.1046 3.1521 4.18 4.43 4.23 4.249 4.116 4.314 4.275 4.554 4.598 4.736 4.745 4.750 4.961 4.968',
  uppgiftermato2: '2.237 2.561 3.526 3.527',
};

test('den obekanta förklaras i det steg där den används första gången', () => {
  for (const [b, ids] of Object.entries(KORT)) {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
    const kort = new Map(Object.values(w)[0].map((q) => [q.id, q]));
    for (const id of ids.split(' ')) {
      const q = kort.get(id);
      const m = q.s.match(/(?:Låt|Här är) \\\((\w+)\\\)[^<]*(?:vara|linans)[^<]*\.<\/p>/);
      assert.ok(m, `${b} ${id}`);
      // meningen kommer före den första fristående formeln med bokstaven
      const fri = [...q.s.matchAll(/\\\[([\s\S]*?)\\\]/g)].find((x) => new RegExp('(?<![A-Za-z\\\\])' + m[1] + '(?![A-Za-z])').test(x[1]));
      if (fri) assert.ok(m.index < fri.index, `${b} ${id}: ${m[1]}`);
      for (const d of q.spelDelar || []) if (d.s && d.s.includes(fri ? fri[0] : '\0')) assert.match(d.s, /(?:Låt|Här är) \\\(/, `${b} ${id}${d.etikett}`);
    }
  }
});

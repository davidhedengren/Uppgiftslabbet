// Omgång 145: samma uppgift i svarsinstruktionen skrivs på samma sätt.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const FEL = [
  /Ljudhastigheten i luft/, /Ljudets fart är/, /Tyngdaccelerationen är [\d,]+[ \u00a0]m\/s² på (månen|Mars|Venus)\./,
  /har brytningsindex/, /Koppars resistivitet/, /Ange svaret i enklaste form\./, /i varje fält/,
];
test('Samma instruktion har samma ordalydelse i alla sex banker', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk) continue;
      for (const o of [q, ...(q.spelDelar || [])]) {
        const i = o.kgInstruktion || '';
        if (FEL.some((re) => re.test(i)) || (/har densiteten/.test(i) && !/ och /.test(i))) fel.push(`${f} ${q.id}: ${i}`);
      }
    }
  }
  assert.deepEqual(fel, []);
});

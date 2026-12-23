// Omgång 66: meningar i frågorna börjar inte med en siffra, utom skalor, omvandlingar och listor.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const ren = (s) => s.replace(/<svg[\s\S]*?<\/svg>|<img[^>]*>|<table[\s\S]*?<\/table>|<ul[\s\S]*?<\/ul>/g, ' ');

test('frågornas meningar börjar med ett ord', () => {
  const fel = [];
  for (const b of BANKER) {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
    for (const q of Object.values(w)[0]) {
      if (b === 'uppgifterma1' && q.id === '7.115') continue; // svarsalternativ A–D i texten
      const texter = [q.t, q.spelIntro, ...(q.spelDelar || []).flatMap((d) => [d.t, d.fraga])];
      for (const t of texter) if (typeof t === 'string') for (const st of ren(t).split(/<\/?(?:p|li|div|ol|h\d|br)[^>]*>/)) {
        const p = st.replace(/<[^>]+>/g, '').replace(/\u00a0/g, ' ').trim();
        for (const m of p.matchAll(/(^|[.!?] )(\d[\d ,]*(?:%|[a-zåäö]+) [a-zåäö][^.!?]*[.!?])/g)) {
          if (/^1 (?:ruta|hektar|bar|tum|m³)\b/.test(m[2])) continue;
          if (m[1] === '. ' && /(?:kl|ca|t\.ex|dvs)\. $/.test(p.slice(0, m.index + 2))) continue;
          fel.push(`${b} ${q.id}: ${m[2].slice(0, 80)}`);
        }
      }
    }
  }
  assert.deepEqual([...new Set(fel)], []);
});

test('omskrivna frågor har kvar sina tal', () => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermatf1.js'), 'utf8'))(w);
  const t = (id) => Object.values(w)[0].find((q) => q.id === id).t;
  for (const [id, tal] of [['1.350', [140, 59, 54, 47, 18, 17, 19]], ['1.351', [60, 56, 50, 19, 14, 20, 121]], ['1.369', [120, 58, 56, 44, 22, 16, 20]]]) {
    for (const n of tal) assert.match(t(id), new RegExp(`\\b${n}\\b`), `${id}: ${n}`);
  }
});

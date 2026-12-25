'use strict';
// Kvalitetslyftet omgång 318: löptexten i Ma3c och Ma4 använder inte "max" och "min" som ord.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const las = (fil) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk);
};
// Minuter ("t = 5 min", "Tid (min)", "mg/(l·min)") och GeoGebra-kommandot Min är tillåtna.
const TILLATET = /(?:\\\)|\d|·|\() ?min(?!\p{L})|t\\\) min |Min i GeoGebra|kW·min|= 1 kWh/gu;

for (const fil of ['uppgiftermato1.js', 'uppgiftermato2.js']) {
  test(`${fil}: hela ord för största och minsta värdet`, () => {
    const fel = [];
    for (const q of las(fil)) {
      const falt = [q.t, q.s, q.ledtrad, ...(q.alternativ ?? []).flatMap((a) => [a.txt, a.kommentar])];
      for (const d of q.spelDelar ?? []) falt.push(d.t, d.fraga, d.s, d.ledtrad, ...(d.alternativ ?? []).flatMap((a) => [a.txt, a.kommentar]));
      for (const h of falt) {
        const t = String(h ?? '').replace(/<svg[^]*?<\/svg>|<img[^>]*>|\\\[[^]*?\\\]|<t[dh][^>]*>\s*(?:max|min)\s*<\/t[dh]>/g, ' ').replace(/\\(?:text|mathrm)\{[^}]*\}/g, ' ');
        const ren = t.replace(/<[^>]+>/g, ' ').replace(TILLATET, ' ');
        const m = ren.match(/.{0,30}(?<![\p{L}\\_{,/])(?:max|min|Max|Min)(?![\p{L}}]).{0,20}/u);
        if (m) fel.push(`${q.id}: ${m[0]}`);
      }
    }
    assert.deepEqual([...new Set(fel)], []);
  });
}

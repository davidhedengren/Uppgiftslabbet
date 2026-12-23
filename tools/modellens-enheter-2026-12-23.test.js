'use strict';
// Omgång 106: frågan nämner den enhet som svaret ska ha.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0]; };
const BANKER = ['uppgifterma1', 'uppgiftermato1', 'uppgiftermato2', 'uppgiftermatf1'];
const ORD = {
  kr: /kr|kron/i, 'kr/enhet': /kr/, '°C': /°C|\\circ|grader/i, h: /timm|\bh\b|klocka|\bkl\b|km\/h/i, min: /min/i, 's': /sekund|\bs\b|\/s/i,
  'år': /år/i, liter: /liter|dm|ml|dl|cl|\bl\b/i, mg: /mg|milligram/i, m: /meter|\bm\b|m²|m³|cm|dm|km|mm|skala/i,
};
const UNDANTAG = new Set(['4.489']); // farten står i km/h, svaret i sekunder

test('svarets enhet går att förstå av frågan', () => {
  for (const b of BANKER) for (const q of las(b)) {
    if (q.historisk || !q.svarEnhet || UNDANTAG.has(q.id)) continue;
    const t = JSON.stringify([q.t, q.spelIntro, q.kgInstruktion, (q.spelDelar || []).map((d) => [d.t, d.fraga])])
      .replace(/ d=\\"[^"]*"|data:image[^"]*|(class|style|viewBox|id|marker-end|fill|stroke)=\\"[^"]*"/g, '');
    for (const e of new Set([q.svarEnhet].flat(3))) if (ORD[e]) assert.match(t, ORD[e], b + ' ' + q.id + ' ' + e);
  }
});
test('tidsmodellerna säger vad t räknas i', () => {
  const krav = { uppgifterma1: ['2.36', '2.522', '2.524', '6.55', '6.58', '6.60', '6.84'], uppgiftermato1: ['2.29', '3.439'],
    uppgiftermato2: ['1.310', '1.328', '1.340', '2.97', '3.135', '4.631'], uppgiftermatf1: ['4.166', '4.504'] };
  for (const [b, ids] of Object.entries(krav)) {
    const bank = las(b);
    for (const id of ids) {
      const q = bank.find((x) => x.id === id);
      for (const s of [q.t, q.spelIntro, ...(q.spelDelar || []).map((d) => d.t)].filter(Boolean)) {
        assert.match(s, /\\\(t\\\) (är|sekunder|timmar|minuter|år)/, b + ' ' + id);
      }
    }
  }
});
test('vinkeln v är matematik i löptexten', () => {
  for (const b of BANKER) for (const q of las(b)) {
    assert.doesNotMatch(JSON.stringify([q.t, q.s, q.ledtrad, q.spelIntro, q.spelDelar]).replace(/<svg[\s\S]*?<\/svg>/g, ''), /inkeln [vαβθ](?![\p{L}])/u, b + ' ' + q.id);
  }
});
test('i linjär optimering är x och y mängder, inte varor', () => {
  for (const q of las('uppgiftermato1')) assert.doesNotMatch(String(q.t || ''), /(säljer|bakar|tillverkar|planterar|använder|gör) (två )?\p{L}+,? ?\p{L}* ?\\\(x\\\) och/u, q.id);
});

/* Kvalitetslyftet omgång 287. Se minustecken-och-utskrifter-2026-12-25.py. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const FILER = {fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2'};
const B = Object.fromEntries(Object.entries(FILER).map(([k, f]) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return [k, Object.values(w).find(Array.isArray).filter(q => !q.historisk)]; }));
const kort = (k, id) => B[k].find(q => q.id === id);

test('negativa tal i löptext har minustecken, inte bindestreck', () => {
  const fel = [];
  for (const [k, bank] of Object.entries(B)) for (const q of bank) {
    const ga = (o, falt) => {
      if (typeof o === 'string') {
        if (!/^(t|s|ledtrad|fraga|spelIntro|kgInstruktion|txt|kommentar)$/.test(falt)) return;
        const x = o.replace(/<(svg|code|pre)[\s\S]*?<\/\1>/g, '').replace(/<img[^>]*>/g, '').replace(/Integral\((?:[^()]|\([^()]*\))*\)/g, '')
          .replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g, '§').replace(/<[^>]+>/g, '¦');
        if (/(^|[\s¦(>])-\d/.test(x) && !(k === 'ma1' && q.id === '6.434')) fel.push(`${k} ${q.id} ${falt}`);
      } else if (o && typeof o === 'object') for (const i in o) ga(o[i], Array.isArray(o) ? falt : i);
    };
    ga(q, '');
  }
  assert.deepEqual([...new Set(fel)], []);
});

test('programmerings- och kalkylbladskort svarar med det som visas', () => {
  const svar = q => [...q.s.matchAll(/<strong>Svar:<\/strong> ([\s\S]*?)<\/p>/g)].map(m => m[1]);
  assert.equal(svar(kort('ma1', '6.434'))[0], 'Programmet skriver ut <code>is</code>.');
  assert.match(svar(kort('ma1', '6.441'))[0], /<code>1655\.06<\/code>/);
  const fel = B.ma1.filter(q => /^(programmering|kalkylprogram)$/.test(q.omr) && !(q.spelDelar || []).length && svar(q).some(s => /^[\d,\s\u00a0]+\.?$|^=/.test(s))).map(q => q.id);
  assert.deepEqual(fel, []);
});

test('formelkorten har kvar sina rätta svar', () => {
  for (const [id, r] of [['6.450', '=SUMMA(B2:B5)'], ['6.452', '=B2-C2'], ['6.456', '=A3*B3'], ['6.457', '=B3*(1+$E$1)']]) assert.equal(kort('ma1', id).rättSvar, r, id);
});

test('elektronen och neutronen i Fy2 4.503 är två partiklar', () => assert.doesNotMatch(JSON.stringify(kort('fy2', '4.503')), /En partikel har de Broglie/));

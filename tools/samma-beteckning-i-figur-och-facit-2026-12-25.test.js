// Omgång 323: samma kraft eller vinkel har samma beteckning i figuren och i facit.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');

const las = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
const FY1 = las('uppgifter.js');
const FY2 = las('uppgifter2.js');

const FAMILJER = {
  friktion: ['f', 'F_f', 'F_fr', 'F_µ'],
  normalkraft: ['N', 'F_N'],
  lyftkraft: ['F_L', 'F_A', 'F_lyft'],
  motstånd: ['F_luft', 'F_l', 'F_mot', 'F_motstånd'],
};
const iFigur = h => {
  const s = new Set();
  for (const m of String(h || '').matchAll(/<svg[\s\S]*?<\/svg>/g)) {
    for (const t of m[0].matchAll(/<text[^>]*>([\s\S]*?)<\/text>/g)) {
      s.add(t[1].replace(/<tspan[^>]*baseline-shift="sub"[^>]*>([^<]*)<\/tspan>/g, '_$1').replace(/<[^>]+>/g, '')
        .replace(/\s*=.*/, '').trim().replace(/[₁₂₃]/g, '').replace(/_?\d$/, '').replace(/,.*$/, ''));
    }
  }
  return s;
};
const iFormler = h => {
  const s = new Set();
  for (const m of String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, '').matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g)) {
    const x = (m[1] || m[2]).replace(/\\mathrm\s*\{?\s*[A-Za-z/^\d]*\}?|\\ \\text\{[^}]*\}/g, ' ')
      .replace(/\\text\s*\{([^{}]*)\}/g, '$1').replace(/_\{([^{}]*)\}/g, '_$1').replace(/\\mu/g, 'µ');
    for (const t of x.matchAll(/(?<![A-Za-z\\_])([A-Za-z](?:_[A-Za-zµåäö]+)?)/g)) s.add(t[1]);
  }
  return s;
};

test('kraften har ett enda namn i varje kort i Fy1', () => {
  const fel = [];
  for (const q of FY1) {
    const F = new Set([...iFigur(q.t), ...iFigur(q.s)]);
    const T = iFormler(String(q.s) + q.t);
    for (const [namn, l] of Object.entries(FAMILJER)) {
      const f = l.filter(x => F.has(x));
      const t = l.filter(x => T.has(x));
      if (!f.length && t.length < 2) continue;
      if ((t.length && f.some(x => !t.includes(x))) || f.length > 1 || t.length > 1) fel.push(`${q.id} ${namn}: figur ${f}, facit ${t}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('spännkraften heter F_s i facit när den gör det i figuren', () => {
  const fel = FY1.filter(q => iFigur(q.t).has('F_s') && iFormler(q.s).size && !/F_\{?s/.test(q.s)
    && /(?<![A-Za-z\\_{])F(?![A-Za-z_{])/.test(q.s.replace(/<svg[\s\S]*?<\/svg>/g, ''))).map(q => q.id);
  assert.deepEqual(fel, []);
});

test('brytningsvinkeln heter α₂ i figur och facit i Fy2', () => {
  const fel = FY2.filter(q => q.omr === 'straloptik' && /\\alpha_2/.test(q.s) && /<text[^>]*>β/.test(q.t)).map(q => q.id);
  assert.deepEqual(fel, []);
});

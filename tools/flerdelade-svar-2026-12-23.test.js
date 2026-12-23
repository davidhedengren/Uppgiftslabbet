// Omgång 182–183: i flerdelade maskinrättade kort säger varje svarsrad vad talet är, och vinkeln heter likadant i formeln och räkningen.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk); };
const TAL = /^(?:cirka )?(?:\\\()?[-−]?[\d{},\\ \u00a0]*(?:\\d?frac\{?-?\d+\}?\{?\d+\}?)?(?:\\sqrt\{?\d+\}?)?(?:\\\))?\.?$/i;
test('Svarsraderna i flerdelade kort är inte bara ett tal', () => {
  const fel = [];
  for (const f of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    for (const q of bank(f)) {
      if (q.alternativ || q.spelDelar?.length || (f === 'uppgifterma1' && q.id === '7.104')) continue; // 7.104 är ren överslagsräkning
      const svar = [...(q.s || '').matchAll(/<strong>Svar:<\/strong> ?([\s\S]*?)<\/p>/g)].map((m) => m[1].trim());
      if (svar.length > 1) svar.filter((s) => TAL.test(s) && !s.includes('\\{')).forEach((s) => fel.push(`${f} ${q.id}: ${s}`));
    }
  }
  assert.deepEqual(fel, []);
});
test('Vinkeln byter inte namn mellan formeln i rubriken och räkningen', () => {
  const fel = [];
  const namn = (s) => [...s.matchAll(/\\(?:sin|cos|tan)\s*\\?(alpha|beta|theta|varphi|u\b)/g)].map((m) => m[1]);
  for (const f of ['uppgifter', 'uppgiftermato2']) {
    for (const q of bank(f)) {
      for (const li of (q.s || '').split('<li>').slice(1)) {
        const rubrik = (li.match(/facit-rubrik">([\s\S]*?)<\/p>/) || [])[1] || '';
        const v = namn(rubrik);
        if (!v.length) continue;
        const nya = namn(li.slice(li.indexOf('</p>'))).filter((x) => !v.includes(x) && !q.t.includes(x));
        if (nya.length) fel.push(`${f} ${q.id}: ${nya}`);
      }
    }
  }
  assert.deepEqual(fel, []);
});

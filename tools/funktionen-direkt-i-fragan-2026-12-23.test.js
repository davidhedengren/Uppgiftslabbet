// Omgång 93: korta Ma3c-frågor har funktionen direkt i frågan.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'))(w);
const alla = Object.values(w)[0], Q = new Map(alla.map(q => [q.id, q]));

test('korta frågor av typen Bestäm f′(a), Lös f′(x)=0 och Förenkla inleds inte med För funktionen', () => {
  const F = '\\\\\\((?:(?!\\\\\\)).)+\\\\\\)';
  const rx = new RegExp(`^<p>För funktionen \\\\\\(f\\\\\\) gäller att \\\\\\(f\\(x\\)=(?:(?!\\\\\\)).)+\\\\\\)\\.(?:</p>\\s*<p>| )(?:Bestäm|Beräkna|Lös ekvationen|Förenkla) ${F}(?: exakt)?\\.</p>$`);
  assert.deepEqual(alla.filter(q => !(q.spelDelar || []).length && rx.test(q.t || '')).map(q => q.id), []);
});

test('de nya frågorna är hela meningar med funktionen kvar', () => {
  for (const [id, t] of [
    ['2.101', "<p>Bestäm \\(f'(2)\\) då \\(f(x)=x^3-3x\\).</p>"],
    ['2.513', "<p>Lös ekvationen \\(f'(x)=0\\) då \\(f(x)=x^2-4x+1\\).</p>"],
    ['2.595', "<p>Bestäm \\(a\\) om \\(f(x)=ax^3\\) och \\(f'(2)=24\\).</p>"],
    ['3.878', '<p>Vilket är det största värdet av \\(f(x)=-(x-4)^2+5\\)?</p>'],
    ['2.1862', '<p>Var har grafen till \\(f(x)=0{,}5x^2-3x\\) lutningen 7?</p>'],
  ]) assert.equal(Q.get(id).t, t, id);
});

test('ingen fråga har två då-satser eller tappad skiljetecken', () => {
  for (const q of alla) {
    if ((q.spelDelar || []).length || !/ då \\\(f\(x\)=/.test(q.t || '')) continue;
    const t = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').trim();
    assert.ok(!/ då [^.?]* då /.test(t), q.id);
    assert.match(t, /[.?]$/, q.id);
  }
});

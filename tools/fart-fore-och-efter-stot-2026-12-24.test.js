// Kvalitetslyftet omgång 240: i Fy1 heter farten v före stöten och u efter stöten.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const w = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'))(w);
const BANK = Object.values(w).find(Array.isArray).filter(q => !q.historisk);
const kort = id => BANK.find(q => q.id === id);
const text = q => JSON.stringify([q.t, q.s, q.ledtrad, q.spelDelar]);
// Frågan ger själv u som startfart.
const EGNA = new Set(['5.130', '5.293']);

test('föremål som fastnar i varandra får farten u', () => {
  const fel = BANK.filter(q => !EGNA.has(q.id) && /=\(m_1\+m_2\)v(?!_)/.test(q.s || '')).map(q => q.id);
  assert.deepEqual(fel, []);
  assert.ok(BANK.filter(q => /=\(m_1\+m_2\)u/.test(q.s || '')).length >= 60);
});

test("inga v' i facit om rörelsemängd", () => {
  assert.deepEqual(BANK.filter(q => /^5\./.test(q.id) && /v(?:_\d)?'/.test((q.s || '').replace(/<svg[\s\S]*?<\/svg>/g, ''))).map(q => q.id), []);
});

test('samma beteckning i fråga, figur, rubrik och räkning', () => {
  assert.match(text(kort('5.6')), /u_2-u_1=3/);
  assert.doesNotMatch(text(kort('5.6')).replace(/m_1v_1\+m_2v_2/g, ''), /v_[12]/);
  const q = kort('5.89');
  assert.match(q.t, /\\\(u_B-u_A=5\{,\}0\\\) m\/s/);
  assert.match(q.t, />u<tspan[^>]*>A<\/tspan> = \?/);
  assert.doesNotMatch(q.t, />v<tspan|[ᴬᴮ]/);
  assert.doesNotMatch(kort('5.737').s, /v_/);
  for (const id of ['5.118', '5.119', '5.129']) assert.match(kort(id).t, />v<\/text><\/svg>/, id);
});

test('kasten har formeln för rörelsemängd noll från början', () => {
  for (const id of ['5.90', '5.121']) assert.match(kort(id).s, /0=m_1u_1\+m_2u_2/, id);
});

test('inga upphöjda eller nedsänkta unicodebokstäver i formler', () => {
  assert.deepEqual(BANK.filter(q => /[ᴬᴮₖᵢₐₘ]/.test([q.t, q.s, q.ledtrad].join(' ').replace(/<svg[\s\S]*?<\/svg>/g, ''))).map(q => q.id), []);
});

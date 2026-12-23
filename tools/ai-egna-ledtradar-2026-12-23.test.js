// Fas 4 i AI-banken: egna ledtrådar i delkorten (användarbeslut 2026-12-23).
// Ledtrådarna står i tools/ai_egna_ledtradar.py och läggs in av byggkedjan (ai_kvalitetslyft.granska).
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const rot = path.join(__dirname, '..');
const c = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(rot, 'uppgifterai.js'), 'utf8'), c);
const bank = JSON.parse(JSON.stringify(c.window.BANKAI));
const delkort = new Map();
for (const q of bank) for (const d of q.spelDelar || []) delkort.set(q.id + d.etikett, {q, d});
const py = fs.readFileSync(path.join(rot, 'tools', 'ai_egna_ledtradar.py'), 'utf8');
const tabell = [...py.matchAll(/^'(\d\.\d+[a-z])': '(.*)',$/gm)].map((m) => [m[1], m[2]]);

test('tabellens ledtrådar står i delkorten', () => {
  assert.ok(tabell.length >= 785);
  for (const [k, l] of tabell) {
    assert.ok(delkort.has(k), k);
    assert.equal(delkort.get(k).d.ledtrad, '<p>' + l + '</p>', k);
  }
  assert.equal(new Set(tabell.map(([, l]) => l)).size, tabell.length, 'två delkort har samma ledtråd i tabellen');
});

test('inget delkort i AI-banken delar ledtråd med ett annat', () => {
  const m = new Map();
  for (const [k, {d}] of delkort) {
    const l = (d.ledtrad || '').replace(/<[^>]+>/g, '').trim();
    assert.ok(l, `${k} saknar ledtråd`);
    m.set(l, (m.get(l) || []).concat(k));
  }
  const delade = [...m.values()].filter((v) => v.length > 1);
  assert.deepEqual(delade, []);
});

test('notationen följer AI-reglerna', () => {
  for (const [k, l] of tabell) {
    assert.doesNotMatch(l, /(?<!\p{L})[fgh] (?:är|och|för)(?!\p{L})|(?<!\p{L})[fgh]-värde/u, k);
    assert.doesNotMatch(l, /\d+(?:,\d+)?\s*(?:steg|rutor)\b.*\b(?:svar|blir)\b/, k);
  }
});

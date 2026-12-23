// Omgång 58: rubriken i ett facitsteg har lagen, resten står i steget. Inga punkter i fristående formler i facit.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const kort = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'].flatMap((b) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
  return Object.values(w)[0].map((q) => ({ b, q }));
});
const facit = (q) => [q, ...(q.spelDelar || [])].map((o) => o.s).filter((s) => typeof s === 'string');

test('rubriken har inte en formel mitt emellan två kolon', () => {
  for (const { b, q } of kort) for (const s of facit(q)) for (const m of s.matchAll(/<p class="facit-rubrik">([\s\S]*?)<\/p>/g)) {
    const r = m[1].replace(/\\\([\s\S]*?\\\)/g, 'M');
    if (/ och /.test(r)) continue; // två lagar i samma steg
    assert.doesNotMatch(r, /^(?![a-z]\) )[^:M]+: M(?: [^:M]*)?: (?:M|[a-zåäö]{3}[^:M]*)$/, `${b} ${q.id}`);
    assert.doesNotMatch(r, /: (Hastighetsformeln|Momentjämvikt|Smältning|Cosinussatsen|Sinussatsen|Areasatsen): M$/, `${b} ${q.id}`);
  }
});

test('fristående formler i facit slutar inte med punkt', () => {
  for (const { b, q } of kort) for (const s of facit(q)) for (const m of s.matchAll(/<div class="facit-matte">\s*\\\[([\s\S]*?)\\\]/g)) {
    assert.doesNotMatch(m[1], /(?<!\\left|\\right|\\dots)\.\s*$/, `${b} ${q.id}`);
  }
});

test('taggar och formler är hela i de ändrade facit', () => {
  for (const { b, q } of kort) for (const s of facit(q)) {
    for (const [a, z] of [['<li>', '</li>'], ['<div', '</div>']]) assert.equal(s.split(a).length, s.split(z).length, `${b} ${q.id} ${a}`);
    assert.doesNotMatch(s, /<p>[^<]*\?\.<\/p>|<p>\.<\/p>/, `${b} ${q.id}`);
  }
});

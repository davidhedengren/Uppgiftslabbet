// Omgång 60: samma enhet skrivs på samma sätt i alla sex banker.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FALT = ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion'];
const objekt = [];
for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
  for (const q of Object.values(w)[0]) for (const o of [q, ...(q.spelDelar || []), ...(q.alternativ || [])]) objekt.push({ namn: `${b} ${q.id}`, o });
}

test('svarsfältens enheter skrivs liter, ml, Ns, Nm och med riktiga exponenter', () => {
  for (const { namn, o } of objekt) for (const e of [o.svarEnhet].flat(3)) {
    if (e) assert.doesNotMatch(e, /\^|(^|[^A-Za-zåäö])m?L($|\/)|N·s|N·m$|\u03bc/, `${namn}: ${e}`);
  }
});

test('liter och milliliter skrivs inte L och mL i texterna', () => {
  for (const { namn, o } of objekt) for (const k of FALT) {
    if (typeof o[k] !== 'string') continue;
    const s = o[k].replace(/<\w[^>]*>/g, ' ');
    assert.doesNotMatch(s, /\bmL\b|\d(?:\\[ ,]|\s)*\\(?:mathrm|text)\{\s*m?L[}/]/, `${namn} ${k}`);
    assert.doesNotMatch(s.replace(/\\\(.*?\\\)|\\\[[\s\S]*?\\\]/g, ''), /\d(?:\s|&nbsp;)L(?![\wåäö=])|\b(?:kg|mg|g|MJ)\/L\b|\bL\/(?:min|s)\b/, `${namn} ${k}`);
  }
});

test('mikro skrivs med µ före enheter i löptext', () => {
  for (const { namn, o } of objekt) for (const k of FALT) {
    if (typeof o[k] !== 'string') continue;
    assert.doesNotMatch(o[k].replace(/\\\(.*?\\\)|\\\[[\s\S]*?\\\]/g, ''), /\d(?:\s|&nbsp;)?μ[smFCJNgTW]\b/, `${namn} ${k}`);
  }
});

test('inbäddade bilder är hela', () => {
  for (const { namn, o } of objekt) for (const k of FALT) {
    if (typeof o[k] !== 'string') continue;
    for (const m of o[k].matchAll(/src="data:image\/\w+;base64,([^"]*)"/g)) assert.match(m[1], /^[A-Za-z0-9+/]+={0,2}$/, `${namn} ${k}`);
  }
});

const test = require('node:test'), assert = require('node:assert'), fs = require('fs'), path = require('path');
const las = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const BANKER = Object.fromEntries(['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'].map(f => [f, las(f)]));
const UTAN = /^(typ|familj.*|svarEtiketter|omr|källa)$/;
const falt = (o, fn, k = '') => { if (typeof o === 'string') fn(k, o); else if (o && typeof o === 'object') for (const [a, b] of Object.entries(o)) if (!UTAN.test(a)) falt(b, fn, Array.isArray(o) ? k : a); };
const sok = (re, urval) => { const ut = []; for (const [f, b] of Object.entries(BANKER)) for (const q of b) falt(q, (k, v) => { if (urval(f, k) && re.test(v)) ut.push(`${f} ${q.id} ${k}`); }); return ut; };

test('Elevtexter säger totalt, inte sammanlagt', () => assert.deepStrictEqual(sok(/sammanlag[dt]/i, () => true), []));
test('Facit säger cirka före tal', () => assert.deepStrictEqual(sok(/(?<![\wåäö])ungefär (<strong>|\$|\\\()?[−+-]?\d/i, (f, k) => k === 's'), []));
test('Facit i Fy1 säger vågrät och lodrät', () => assert.deepStrictEqual(sok(/(?<![\wåäö])(horisontell|vertikal)[at]?(?![\wåäö])/i, (f, k) => f === 'uppgifter.js' && k === 's'), []));

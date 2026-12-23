// Omgång 170: ekvationer i facit löses på egna rader och inget steg hoppas över.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const las = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const BANK = { mato1: las('uppgiftermato1.js'), mato2: las('uppgiftermato2.js'), matf1: las('uppgiftermatf1.js') };
const VANTAT = {
  mato1: { '2.1235': 'a=7-5=2', '2.1244': 'b=2-2a=2-3=-1', '3.1594': '6b=-54', '3.1601': 'B-2=\\frac35(B+2)', '3.1593': 'G(-1)=3+D=5', '3.1595': 'F(2)=8-6+C=14', '1.1120': 'g(-2)=2\\cdot5-17=-7', '2.740': '2\\sqrt{x}=6', '2.1205': '2a+4=10', '2.1223': 'b=\\frac{4}{2}=2', '4.561': '(2x-3)(x+1)=0', '1.956': 'A(x)=x(20-x)', '1.957': 'f(1)=1+b+4=7', '1.963': '(4-k)^2=16', '2.1250': '2t(t-4)=0' },
  mato2: { '4.639': '-2a=10', '4.195': 'b=5-3=2' },
  matf1: { '3.362': 'k=2-b=2-\\sqrt[3]{4}' },
};
for (const [kurs, kort] of Object.entries(VANTAT)) {
  test(`${kurs}: uträkningen står på egen rad`, () => {
    for (const [id, rad] of Object.entries(kort)) {
      const q = BANK[kurs].find((x) => x.id === id);
      const rader = [...q.s.matchAll(/<div class="facit-matte">\\\[([\s\S]*?)\\\]<\/div>/g)].map((m) => m[1]);
      assert.ok(rader.some((r) => r.includes(rad)), `${id}: ${rad}`);
    }
  });
}

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');

const facit = {
  "ma2": {
    "4.378d": "Man bör först kontrollera mätningen. Är det ett skrivfel rättas värdet. Att ta bort en punkt bara för att r blir högre ger en missvisande bild.",
    "4.2159": "Den är högre än 12 poäng.",
    "4.2153": "Ersätt 2 och 10 med 4 och 8."
  },
  "mato2": {
    "4.635": "\\(z^2-2z+2=0\\)",
    "4.647": "Produkten är −6. De två faktorerna \\(i\\) ger tillsammans −1.",
    "2.738": "\\(-\\dfrac{41\\pi}{36}\\)",
    "2.741": "\\(\\dfrac{\\pi}{6}+\\dfrac{\\pi t}{12}\\)",
    "2.743": "Formeln kräver radianer. Bågen är en femtedel av omkretsen och är \\(8\\pi\\) cm."
  },
  "matf1": {
    "4.676": "Rad B.",
    "2.726": "1 + 2 + 3 + 4 + 5 = 15, men summan ska vara 22.",
    "2.727": "Ada och Cleo.",
    "2.728": "Anta att \\(a-b\\) är jämnt. Då är \\(a+b=(a-b)+2b\\) också jämnt.",
    "2.729": "Alla tre är jämna. Då måste summan vara jämn.",
    "1.816": "{{1, 2}, 3}",
    "1.817": "\\(9a+7\\) för heltal \\(1\\le a\\le7\\).",
    "4.667": "\\(y=2\\)",
    "4.669": "Kurvan har en vågrät tangent vid \\(t=2\\).",
    "4.672": "Båda rör sig bort från jämviktslinjen."
  }
};

function las(kurs) {
  const s = fs.readFileSync(require.resolve('../uppgifter' + kurs + '.js'), 'utf8');
  return JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1));
}

for (const [kurs, svar] of Object.entries(facit)) {
  test(kurs + ' – alla alternativ har egna förklaringar och rätt svar är bevarade', () => {
    const bank = las(kurs);
    const kommentarer = new Set();
    for (const [id, text] of Object.entries(svar)) {
      const q = bank.find(q => q.id === id.replace(/d$/, ''));
      const d = id === q.id ? q : q.spelDelar.find(d => d.etikett === 'd');
      const alt = d.alternativ;
      assert.deepEqual(alt.filter(a => a.ratt).map(a => a.txt), [text], id);
      assert.equal(alt.length, 4, id);
      for (const a of alt) {
        assert.ok(a.kommentar?.trim() && !kommentarer.has(a.kommentar), id + ' ' + a.txt);
        assert.doesNotMatch(a.kommentar, /^(Rätt\.|Se förklaringen i facit|Pröva sambandet)/);
        kommentarer.add(a.kommentar);
      }
      if (id === '2.729') {
        assert.ok(alt.some(a => !a.ratt && a.txt.startsWith('Minst två är udda') && a.kommentar.includes('alla tre')));
        assert.ok(!alt.some(a => a.txt.startsWith('Två är jämna och ett är udda')));
      }
    }
    for (const q of bank) {
      if (q.spel === false || q.omr.endsWith('programmet')) continue;
      for (const d of [q, ...(q.spelDelar || [])]) {
        if (d.spel === false) continue;
        for (const a of d.alternativ || []) if (!a.ratt) assert.ok(a.kommentar?.trim(), q.id);
      }
    }
  });
}

test('Ma2, Ma4 och Ma5 – kontrollera exempel ur återkopplingen', () => {
  const alt = (kurs, id, index) => las(kurs).find(q => q.id === id).alternativ[index].kommentar;
  assert.ok(alt('ma2','4.2159',1).includes(String(18 + 60)));
  assert.ok(alt('mato2','2.738',0).includes(String(110 - 155).replace('-', '−')));
  assert.ok(alt('matf1','4.676',0).includes((48 * (3 / 4) ** 2) + ' kPa'));
  assert.ok(alt('matf1','4.667',1).includes(String(2 * (2 - 4)).replace('-', '−')));
});

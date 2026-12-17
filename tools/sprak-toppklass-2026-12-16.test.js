// Tredje språkomgången (2026-12-16): områden i KLARA ska inte ha de maskintextdrag som omgången tog bort.
// Logg: agent/SPRAK_TOPPKLASS_2026-12-16.md. Lägg till området i KLARA när det är klart.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const KLARA = {
  'uppgiftermato1.js': ['tangent_sekant', 'gransvarde', 'kontinuitet', 'andringskvoter', 'begreppet_derivata', 'numerisk_derivering', 'derivatans_definition', 'deriveringsregler', 'derivata_polynom', 'derivata_potens', 'tangenter', 'derivata_a_x', 'talet_e', 'naturliga_logaritmer', 'exp_tillampningar', 'derivata_exponential', 'andraderivatan', 'extrempunkter', 'derivatan_och_grafen', 'problemlosning_derivata', 'storsta_minsta', 'extremvarde_modellering', 'fler_extremvarde', 'deriverbarhet', 'primitiva', 'primitiva_villkor', 'integralberakning', 'integral_tillampningar', 'integral_area', 'polynom', 'funktioner', 'forkorta_rationella', 'absolutbelopp', 'faktorisera_polynom', 'polynomekvationer', 'rationella_ekvationer', 'algebra_polynom', 'rakna_rationella', 'polynomfunktioner', 'rationella_uttryck', 'enhetscirkeln', 'cosinussatsen', 'sinussatsen', 'sinussatsen_tva_fall', 'areasatsen', 'trig_ratvinkliga', 'trig_ekvationer', 'trig_tillampningar', 'linjar_optimering', 'geometriska_summor'],
  'uppgifter.js': ['enheter', 'matnogg', 'medelhastighet', 'densitet', 'konstacc', 'acceleration', 'vektorer', 'st_diagram', 'vt_diagram', 'at_diagram', 'kraftvektorer', 'newton1', 'newton2', 'newton3', 'normalkraft', 'friktion', 'lutande_plan', 'tyngdkraft', 'fjadrar', 'gravitation', 'moment', 'blandat_kraft', 'rorelsemangd', 'kollisioner', 'arbete', 'effekt', 'rorelseenergi', 'blandat_energi', 'tryck', 'vatsketryck', 'arkimedes', 'gaslagen', 'varme', 'fasandring', 'laddning', 'coulomb', 'falt', 'potential', 'strom', 'kretsar', 'seriekoppling', 'parallellkoppling', 'multimeter', 'kopplingar', 'aktivitet', 'stralning_materia', 'straldoser', 'medicinska_metoder', 'karnreaktioner', 'sonderfall', 'fission', 'nuklider', 'fusion', 'standardmodellen', 'fyra_krafterna', 'em_stralning'],
};

// Drag som läraren och NP inte har (se agent/SPRAKOMSKRIVNING_INSTRUKTION.md, korpusjämförelsen).
const BORT = [
  [/(?:^|[.?!] )(?:Grafen|Tabellen) visar\b/, 'inled med "Figuren visar" eller "I tabellen visas"'],
  [/Den (?:röda|streckade|blå) linjen (?:är tangent|tangerar|är sekant)/, 'skriv "Figuren visar grafen till f och tangenten i P"'],
  [/Vad är \\\(f\(/, 'skriv "Bestäm f(…)"'],
  [/tangent till grafen till/, 'skriv "tangerar grafen till f"'],
  [/de här lutningarna/, 'skriv "I tabellen visas …"'],
  [/Det värdet är tangentens lutning/, 'facit förklarar, inte frågan'],
];

const ren = (s) => String(s || '').replace(/<svg[^]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();

for (const [fil, omraden] of Object.entries(KLARA)) {
  const c = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'), c);
  const bank = Object.values(c.window).find(Array.isArray);
  for (const omr of omraden) {
    const uppg = bank.filter((q) => q.omr === omr);
    test(`${fil} ${omr}: inga borttagna maskintextdrag`, () => {
      assert.ok(uppg.length > 0, omr);
      const fel = [];
      for (const q of uppg) {
        const texter = [q.t, q.spelIntro, ...(q.spelDelar || []).flatMap((d) => [d.t, d.fraga])];
        for (const t of texter) for (const [rx, varfor] of BORT) if (rx.test(ren(t))) fel.push(`${q.id}: ${varfor}`);
      }
      assert.deepEqual([...new Set(fel)], []);
    });
    test(`${fil} ${omr}: ingen uppgiftstext är identisk med en annan`, () => {
      const sett = {};
      const dubbl = [];
      for (const q of uppg) { const k = ren(q.t); if (sett[k]) dubbl.push(`${sett[k]} = ${q.id}`); sett[k] = q.id; }
      assert.deepEqual(dubbl, []);
    });
  }
}

test('mato1: omskrivna formuleringar i tangent_sekant står kvar', () => {
  const c = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
  const Q = (id) => ren(Object.values(c.window).find(Array.isArray).find((q) => q.id === id).t);
  assert.match(Q('1.1225'), /Bestäm den genomsnittliga förändringshastigheten för antalet invånare/);
  assert.match(Q('1.1634'), /tangerar grafen till .* Bestäm/);
  assert.match(Q('1.866'), /Figuren visar grafen till .* och tangenten i punkten P/);
  assert.match(Q('1.983'), /För vilket värde på .* är bollens medelhastighet/);
});

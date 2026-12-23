'use strict';
// Kvalitetslyftet fas 5 i Ma1a (2026-12-16). Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md.
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgifterma1.js'), 'utf8'), c);
const bank = JSON.parse(JSON.stringify(c.window.BANKMA1));
const id = x => bank.find(q => q.id === x);
const text = h => String(h || '').replace(/<[^>]+>/g, ' ').replace(/\u00a0/g, ' ').replace(/\s+/g, ' ');
const nara = (a, b) => assert.ok(Math.abs(a - b) < 1e-9, `${a} != ${b}`);

test('procent: provvarianterna av uppgift 22 och 24 frågar efter något annat än originalet', () => {
  nara(id('3.548').rättSvar, 28000 * 0.77);
  assert.equal(id('3.548').svarEnhet, 'kr');
  nara(id('3.549').rättSvar, 24000 / 0.75);
  nara(id('3.551').rättSvar, 0.3 * 20000 / 80000 * 100);
  assert.equal(id('3.551').svarEnhet, '%');
  nara(id('3.552').rättSvar, (65000 - 62000) / 0.2);
  // Originalet (variant 0) är lärarens provuppgift och står kvar.
  assert.match(text(id('3.547').t), /Hur många procent/);
  assert.match(text(id('3.550').t), /arbetskostnad/);
  for (const x of ['3.548', '3.549', '3.551', '3.552']) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(text(q.s), /Svar:/, x);
    assert.ok(text(q.ledtrad).length > 30, x);
  }
});

test('procent: enkla prisuppgifter har egna sammanhang och oförändrade svar', () => {
  const svar = {'3.79': 2040, '3.445': 460, '3.446': 220, '3.447': 15, '3.69': 15, '3.449': 25, '3.450': 25,
    '3.235': 8, '3.236': 13, '3.237': 25, '3.239': 20};
  for (const [x, v] of Object.entries(svar)) nara(Number(id(x).rättSvar), v);
  const sammanhang = {'3.79': /diskmaskin/, '3.445': /gymkort/, '3.446': /hörlurar/, '3.447': /skor/,
    '3.69': /jeans/, '3.449': /skolkör/, '3.450': /innebandylag/, '3.235': /cyklar/, '3.236': /fast telefon/,
    '3.237': /ekologiska/, '3.239': /dieselmotor/};
  for (const [x, r] of Object.entries(sammanhang)) assert.match(text(id(x).t), r, x);
  // Två jackor i rad och ”Ett antal ökar” är borta ur området.
  const omr = bank.filter(q => q.omr === 'procent');
  assert.equal(omr.filter(q => /En jacka kostar/.test(text(q.t))).length, 1);
  assert.equal(omr.some(q => /^\s*(Ett antal|En andel|Andelen) (ökar|minskar|sjunker)/.test(text(q.t))), false);
});

test('procent: den allmänna procentledtråden är ersatt av ledtrådar för just uppgiften', () => {
  for (const x of ['3.445', '3.446', '3.447', '3.449', '3.450'])
    assert.doesNotMatch(text(id(x).ledtrad), /Procent betyder hundradelar/, x);
});

test('forandringsfaktor: inga mallfacit eller mallledtrådar, och dubbletter har fått nya tal', () => {
  const omr = bank.filter(q => q.omr === 'forandringsfaktor');
  const kort = omr.flatMap(q => [q, ...(q.spelDelar || [])]);
  for (const k of kort) {
    assert.doesNotMatch(k.s || '', /vid ökning och \\\(1-p\\\) vid minskning|avvikelse från 1 är förändringen|<strong>Metod:<\/strong>|Steg 1:/, k.id || k.etikett);
    assert.doesNotMatch(k.ledtrad || '', /Förändringsfaktorn = 1 \+ ökningen i decimalform/);
  }
  // Ett delkort har mer än bara svaret i facit.
  for (const q of omr) for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, `${q.id}${d.etikett}`);
  const svar = {'3.153': 4, '3.240': 19, '3.241': 3, '3.242': 1.5, '3.473': 42, '3.474': 8, '3.475': 2.2,
    '3.243': 15.5, '3.481': 25, '3.478': 1.3, '3.479': 255, '3.480': 500};
  for (const [x, v] of Object.entries(svar)) nara(Number(id(x).rättSvar), v);
  assert.doesNotMatch(id('3.480').s, /k r/);
  assert.deepEqual(id('3.100').rättSvar, [15000, 14100]);
  assert.deepEqual(id('3.154').rättSvar, [6000, 15525]);
  // Samma tal i två uppgifter: faktorn 1,12 finns bara i 3.159 a och 150 % bara i 3.158 c.
  assert.deepEqual(omr.filter(q => /\b1,12\b/.test(text(q.t))).map(q => q.id), ['3.159']);
  assert.deepEqual(omr.filter(q => /\b150 %/.test(text(q.t))).map(q => q.id), ['3.158']);
});

test('forandringsfaktor: 3.102 löses grafiskt med pq-formeln som alternativ', () => {
  const q = id('3.102');
  assert.match(q.spelDelar[0].s, /<svg/);
  assert.match(text(q.spelDelar[0].s), /Alternativ: pq-formeln/);
  assert.match(q.s, /<svg/);
});

test('upprepade_forandringar: lösningar för varje uppgift, rätt avrundade svar och nya tal i dubbletterna', () => {
  const omr = bank.filter(q => q.omr === 'upprepade_forandringar');
  for (const k of omr.flatMap(q => [q, ...(q.spelDelar || [])])) {
    assert.doesNotMatch(k.s || '', /Samma förändring \\\(n\\\) gånger|Upprepade förändringar: multiplicera|Skriv varje procentuell förändring som en förändringsfaktor\. Vid flera steg|Steg 1:/);
    assert.doesNotMatch(k.ledtrad || '', /^<p>Använd samma förändringsfaktor en gång för varje år, alltså som en potens\.<\/p>$/);
  }
  // Ingen uppgiftstext med avrundningskrav (rena uppgifter, användarbeslut 2026-11-23).
  assert.doesNotMatch(id('3.192').t, /Avrunda/);
  assert.match(id('3.192').kgInstruktion, /Avrunda/);
  // Korrekt avrundat svar ska kunna godtas: exakta värden i stället för 8 270 och 27 260.
  nara(id('3.163').rättSvar, 15000 * 0.82 ** 3);
  nara(id('3.165').rättSvar[1], 40000 * 0.88 ** 3);
  // Nya tal: 3.107, 3.164, 3.488. 3.199 frågar hur mycket priset ska sänkas (positivt svar).
  assert.deepEqual(id('3.107').rättSvar, ['3910', '2.25']);
  nara(id('3.164').rättSvar, 40);
  nara(id('3.488').rättSvar, 4.5);
  nara(id('3.199').rättSvar, 16.7);
  assert.doesNotMatch(id('3.199').kgInstruktion, /negativ/);
  // 3.653 hade en trasig formel (saknat \]).
  assert.equal((id('3.653').s.match(/\\\[/g) || []).length, (id('3.653').s.match(/\\\]/g) || []).length);
  // ”höjs x % och sänks x %” finns inte längre i fler än fyra uppgifter.
  assert.ok(omr.filter(q => /höj\w* (först )?(med )?(\d+) %.*sänk\w* (sedan |därefter )?(med )?\3 %/.test(text(q.t))).length <= 4);
  // 3.160 har grafisk lösning med pq-formeln som alternativ.
  assert.match(id('3.160').s, /<svg/);
  assert.match(text(id('3.160').s), /Alternativ: pq-formeln/);
});

test('procent, andra omgången: fem lösningar har rubriker, korta formelrader och oförändrade svar', () => {
  for (const x of ['3.03', '3.66', '3.129', '3.187', '3.216']) {
    const s = id(x).s;
    assert.match(s, /facit-rubrik/, x);
    assert.doesNotMatch(s, /Steg \d:|\\Rightarrow|⇒/, x);
  }
  assert.deepEqual(id('3.03').rättSvar, [63.2, 22.1, 94.7]);
  assert.deepEqual(id('3.66').rättSvar, [60000, 90000, 135000]);
  nara(id('3.129').rättSvar, 22.5);
  assert.deepEqual(id('3.187').rättSvar, ['8:5', 'Lisa']);
  assert.deepEqual(id('3.216').rättSvar, [25, null, '(1/(1-p/100)-1)*100']);
  // Ledtrådarna i 3.129 och 3.187 ger inte längre den färdiga ekvationen.
  assert.doesNotMatch(id('3.129').ledtrad, /30\(1-r\)/);
  assert.doesNotMatch(id('3.187').ledtrad, /0\{,\}04A/);
});

test('index: inga mallfacit eller kloner, egna sammanhang och rätt svar', () => {
  const omr = bank.filter(q => q.omr === 'index');
  for (const k of omr.flatMap(q => [q, ...(q.spelDelar || [])])) {
    assert.doesNotMatch(k.s || '', /Index: \\\(\\frac\{\\text\{värde\}\}|Jämför två index med en kvot|Nytt basår: dela med|Steg 1:|Läs av i diagrammet Högst/);
    assert.doesNotMatch(k.ledtrad || '', /I c behöver du|I b ska den verkliga/);
  }
  // Klonserierna har egna texter och ledtrådar.
  for (const serie of [['3.455', '3.456', '3.457', '3.458'], ['3.464', '3.465', '3.466', '3.467'], ['3.468', '3.469', '3.470']]) {
    assert.equal(new Set(serie.map(x => id(x).ledtrad)).size, serie.length, serie.join());
    assert.equal(new Set(serie.map(x => text(id(x).t).replace(/\d+/g, '#'))).size, serie.length, serie.join());
  }
  assert.ok(!omr.some(q => /^\s*Basårets värde är/.test(text(q.t))));
  // Nya storheter och svar som godtar korrekt avrundning.
  nara(id('3.229').rättSvar, 1200);
  nara(id('3.231').rättSvar, 72000);
  nara(id('3.230').rättSvar, 10000 / 115);
  nara(id('3.76').rättSvar, 307.2);
  assert.match(id('3.73').spelDelar[2].t, /köpkraften minskat\?/);
  assert.match(id('3.73').t, /köpkraften förändrats\?/);
  assert.match(id('3.27').s, /facit-rubrik/);
  nara(id('3.234').rättSvar, 102);
});

test('ranta: inga mallfacit eller kloner, hela uppgifter på papper och exakta svar', () => {
  const omr = bank.filter(q => q.omr === 'ranta');
  for (const k of omr.flatMap(q => [q, ...(q.spelDelar || [])])) {
    assert.doesNotMatch(k.s || '', /Ränta: \\\(\\text\{räntan\}|Multiplicera med årets förändringsfaktor \d+ gånger|Samma förändring \\\(n\\\) gånger|Nytt värde: \\\(|Förändringsfaktor: \\\(1\+p|· 1,0\d \d/);
  }
  // Klonserierna har egna texter och ledtrådar.
  for (const serie of [['3.514', '3.515', '3.516'], ['3.518', '3.519', '3.520', '3.521'], ['3.522', '3.523', '3.524']]) {
    assert.equal(new Set(serie.map(x => id(x).ledtrad)).size, serie.length, serie.join());
    assert.equal(new Set(serie.map(x => text(id(x).t).replace(/[\d,]+/g, '#'))).size, serie.length, serie.join());
  }
  // 3.83 beskriver kontona i uppgiften och är inte längre flerval.
  assert.match(text(id('3.83').t), /2,4 %.*2,1 %/);
  assert.equal(id('3.83').alternativ, undefined);
  nara(id('3.83').rättSvar, 24);
  // 3.186: trasig formel \frac{100}{4}{,}2 rättad i uppgiften och i delkortet.
  for (const t of [id('3.186').t, id('3.186').spelDelar[2].t]) assert.match(t, /\\frac\{100\}\{4\{,\}2\}/);
  // Exakta svar så att både exakt och korrekt avrundat godtas.
  nara(id('3.522').rättSvar, 20000 * 1.04 ** 3 - 20000);
  nara(id('3.524').rättSvar, 150000 * 1.035 ** 4 - 150000);
  // 3.88: rätt decimaler i lösningen.
  assert.match(id('3.88').s, /8\\,908\{,\}27/);
  assert.doesNotMatch(id('3.88').s, /8908\{,\}2656/);
  // Delkorten i 3.40, 3.88 och 3.127 börjar med samma inledning.
  for (const x of ['3.40', '3.88', '3.127']) {
    const intro = id(x).spelDelar[0].t.split('</p>')[0];
    for (const d of id(x).spelDelar) assert.ok(d.t.startsWith(intro), x + d.etikett);
  }
});

test('amortering: inga mallfacit eller kloner, och rättningen godtar inte butikens påstående i 3.204', () => {
  const omr = bank.filter(q => q.omr === 'amortering');
  for (const k of omr.flatMap(q => [q, ...(q.spelDelar || [])])) {
    assert.doesNotMatch(k.s || '', /Rak amortering: lika stor amortering varje gång|Ränta: \\\(\\text\{räntan\}|Nyckelidé:|Steg 1:|\d k r\\\]/);
  }
  for (const par of [['3.527', '3.528'], ['3.529', '3.530'], ['3.531', '3.532'], ['3.533', '3.534'], ['3.94', '3.96']]) {
    assert.notEqual(text(id(par[0]).t).replace(/[\d\s]+/g, '#'), text(id(par[1]).t).replace(/[\d\s]+/g, '#'), par.join());
    assert.notEqual(id(par[0]).ledtrad, id(par[1]).ledtrad, par.join());
  }
  assert.ok(omr.filter(q => /^Ett lån på/.test(text(q.t).trim())).length <= 6);
  // 3.204: merkostnaden 17,4 % kan inte avrundas till butikens 10 %.
  assert.match(text(id('3.204').t), /650 kr per månad/);
  nara(id('3.204').rättSvar, 2600 / 149);
  // 3.99: inget decimalkomma utan klamrar i formlerna.
  assert.doesNotMatch(id('3.99').s, /2\\,738,55/);
});

test('genomsnittlig_forandring: inga mallfacit, egna sammanhang, exakta svar och samma inledning i 3.38', () => {
  const omr = bank.filter(q => q.omr === 'genomsnittlig_forandring');
  for (const k of omr.flatMap(q => [q, ...(q.spelDelar || [])])) {
    assert.doesNotMatch(k.s || '', /Genomsnittlig förändringsfaktor: |Steg 1:|Modell: Vid samma|Metod: Om förändringsfaktorn/);
  }
  // Inga kloner som börjar med ”Ett värde …”.
  assert.equal(omr.filter(q => /^\s*Ett värde/.test(text(q.t))).length, 0);
  // Dubbletterna har fått nya tal.
  assert.notEqual(text(id('3.106').t).match(/\d+ till \d+/)[0], text(id('3.498').t).match(/\d+ till \d+/)[0]);
  nara(id('3.498').rättSvar, 1.2);
  nara(id('3.499').rättSvar, 15);
  nara(id('3.401').rättSvar, 30);
  nara(id('3.501').rättSvar, 3);
  nara(id('3.544').rättSvar, (Math.sqrt(1.6 * 0.6) - 1) * 100);
  // Exakta svar med talformat och %, så att korrekt avrundade svar godtas.
  nara(id('3.503').rättSvar, (1.3 ** 0.2 - 1) * 100);
  nara(id('3.509').rättSvar, (1.05 ** 4 - 1) * 100);
  nara(id('3.612').rättSvar, ((31 / 26) ** (1 / 6) - 1) * 100);
  for (const x of ['3.503', '3.508', '3.511', '3.605', '3.610']) {
    assert.equal(id(x).svarFormat, 'numeriskt', x);
    assert.equal(id(x).svarEnhet, '%', x);
  }
  // 3.38: båda delkorten börjar med samma inledning, och b får priset från a bara i delkortet.
  const intro = id('3.38').spelDelar[0].t.split('</p>')[0];
  for (const d of id('3.38').spelDelar) assert.ok(d.t.startsWith(intro), '3.38' + d.etikett);
  assert.match(text(id('3.38').spelDelar[1].t), /Bostaden kostar 550 000 kr/);
  assert.doesNotMatch(text(id('3.38').t), /550 000/);
  // 3.135 b säger i Kunskapsgymmet att minskningen ska anges.
  assert.match(id('3.135').spelDelar[1].kgInstruktion, /minskar/);
});

test('potensregler: inga mallfacit eller trasiga formler, inga dubbletter och synliga val på papper', () => {
  const omr = bank.filter(q => q.omr === 'potensregler');
  for (const k of omr.flatMap(q => [q, ...(q.spelDelar || [])])) {
    assert.doesNotMatch(k.s || '', /<strong>Potenslagen|1\\le a \\\[|\d m=100/, k.id || '');
  }
  for (const x of ['3.205', '3.404']) assert.match(id(x).s, /1\\le a\\lt10/);
  // Dubbletterna har nya tal.
  assert.match(id('3.420').t, /3\^2\\cdot3\^5/);
  assert.equal(id('3.420').rättSvar, 7);
  assert.match(id('3.425').t, /4\^\{-3\}/);
  assert.equal(id('3.425').rättSvar, '1/64');
  assert.equal(id('3.10').rättSvar, 8);
  assert.match(id('3.422').t, /25\^0/);
  // Flerval som behöver listan visar den på papper; övriga är öppna frågor.
  assert.equal(id('3.117').visaAlternativ, true);
  for (const x of ['3.15', '3.45', '3.115', '3.147', '3.149', '3.196']) {
    assert.doesNotMatch(text(id(x).t), /^\s*Vilk(et|en) (uttryck|ordning|par)/, x);
  }
  // 3.142 c får mellanresultatet i delkortet men inte på papper.
  assert.match(text(id('3.142').spelDelar[2].t), /0,01 m lång/);
  const intro = id('3.142').spelDelar[0].t.split('</p>')[0];
  for (const d of id('3.142').spelDelar) assert.ok(d.t.startsWith(intro), '3.142' + d.etikett);
  // Mallledtråden är borta.
  assert.equal(omr.filter(q => /Vilken potensregel passar: samma bas/.test(q.ledtrad || '')).length, 0);
});

test('potensekvationer: inga mallfacit, nya tal i klonerna och exakta svar', () => {
  const omr = bank.filter(q => q.omr === 'potensekvationer');
  for (const k of omr.flatMap(q => [q, ...(q.spelDelar || [])])) {
    assert.doesNotMatch(k.s || '', /Potensekvation: \\\(x\^n=a|<strong>Metod:<\/strong> Isolera först/, k.id || '');
    assert.doesNotMatch(k.ledtrad || '', /Isolera potensen först\. Använd sedan roten|Isolera först potensen eller faktorisera/, k.id || '');
  }
  // Klonerna har nya tal.
  const svar = {'3.426': 17, '3.427': 6, '3.428': 4, '3.431': 5, '3.176': 10, '3.435': 2};
  for (const [x, v] of Object.entries(svar)) assert.equal(id(x).rättSvar, v, x);
  assert.match(text(id('3.415').t), /40 000 till 46 000/);
  // Irrationella svar är exakta, så att korrekt avrundade svar godtas.
  const nara = (x, v) => assert.ok(Math.abs(Number(id(x).rättSvar) - v) < 1e-9, x);
  nara('3.19', Math.sqrt(50 / Math.PI)); nara('3.436', 200 ** 0.2); nara('3.437', Math.cbrt(50));
  nara('3.415', (1.15 ** 0.125 - 1) * 100); nara('3.622', (2 ** 0.2 - 1) * 100);
  nara('3.626', (1 - 0.5 ** 0.25) * 100); nara('3.631', (1.25 ** 0.25 - 1) * 100);
  assert.ok(Math.abs(id('3.179').rättSvar[0] - Math.sqrt(180)) < 1e-9);
  assert.equal(id('3.627').visaAlternativ, true);
  assert.equal(id('3.537').geogebra, true);
  assert.match(id('3.194').spelDelar[2].s, /\(2s\)\^3/);
  // Kedjorna behåller den gemensamma inledningen.
  for (const x of ['3.17', '3.52', '3.56', '3.170', '3.172']) {
    const intro = id(x).spelDelar[0].t.split('</p>')[0];
    assert.match(intro, /^<p>Lös ekvation(en|erna)\.$/, x);
    for (const d of id(x).spelDelar) assert.ok(d.t.startsWith(intro), x + d.etikett);
  }
});

test('kvadratrotter: inga mallfacit, lagat facit i 4.552, nya tal i dubbletterna och exakta svar', () => {
  const omr = bank.filter(q => q.omr === 'kvadratrotter');
  for (const q of omr) {
    assert.doesNotMatch(q.s, /Kvadratroten: \\\(\\sqrt a\\\) är det positiva tal/, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
  }
  assert.match(id('4.552').s, /7\^2=49\\lt50\\lt64=8\^2/);
  assert.match(id('4.556').t, /x\^2=121/);
  assert.equal(id('4.556').alternativ.filter(a => a.ratt).length, 1);
  assert.match(id('4.555').t, /\\sqrt\{4\\cdot81\}/);
  assert.doesNotMatch(id('4.555').t, /räknare/);
  assert.equal(id('4.555').rättSvar, 18);
  assert.match(text(id('4.553').t), /schackbräde/);
  assert.match(text(id('4.759').t), /dansbana/);
  const nara = (x, v) => assert.ok(Math.abs(Number(id(x).rättSvar) - v) < 1e-9 && id(x).tolerans <= 1e-9, x);
  nara('4.557', Math.sqrt(20)); nara('4.558', Math.sqrt(30)); nara('4.565', Math.sqrt(1200));
  nara('4.600', Math.sqrt(19265)); nara('4.601', Math.sqrt(18.25)); nara('4.602', Math.sqrt(1.13 / Math.PI));
  nara('4.603', 8.5 / Math.SQRT2); nara('4.759', Math.sqrt(50 / Math.PI));
});

test('pythagoras: steglistor utan mallrubrik, nya trianglar i dubbletterna och exakta svar', () => {
  const omr = bank.filter(q => q.omr === 'pythagoras');
  for (const k of omr.flatMap(q => [q, ...(q.spelDelar || [])])) {
    assert.doesNotMatch(k.s || '', /Pythagoras sats för en katet: |<p class="facit-rubrik">Pythagoras sats: \\\(c\^2=a\^2\+b\^2\\\)<\/p>/, k.id || '');
  }
  for (const q of omr) assert.match(q.s, /facit-steglista/, q.id);
  // Dubbletterna har nya tal.
  const svar = {'4.73': 37, '4.197': 25, '4.79': 60, '4.120': 52, '4.408': 35, '4.203': 48, '4.403': 330, '4.404': 40, '4.406': 52};
  for (const [x, v] of Object.entries(svar)) assert.equal(id(x).rättSvar, v, x);
  assert.match(text(id('4.199').t), /16 cm, 30 cm och 34 cm/);
  assert.equal(id('4.199').alternativ.filter(a => a.ratt).length, 1);
  // Inga svar som text och inga avrundade facitvärden.
  for (const q of omr) if (typeof q.rättSvar === 'string') assert.ok(!/^\d+(\.\d+)?$/.test(q.rättSvar), q.id);
  const nara = (x, v) => assert.ok(Math.abs(Number(id(x).rättSvar) - v) < 1e-9, x);
  nara('4.76', Math.sqrt(340)); nara('4.118', Math.sqrt(3033)); nara('4.207', 7 * Math.SQRT2);
  nara('4.208', Math.sqrt(115)); nara('4.418', Math.sqrt(65)); nara('4.420', Math.sqrt(51));
  assert.ok(Math.abs(id('4.165').rättSvar[0] - Math.sqrt(57424)) < 1e-9);
  // Delkorten har egna ledtrådar.
  for (const x of ['4.77', '4.183']) assert.equal(new Set(id(x).spelDelar.map(d => d.ledtrad)).size, 3, x);
});

test('omkrets_area: steglistor utan orelaterade enhetsbyten, nya sammanhang och exakta π-svar', () => {
  const omr = bank.filter(q => q.omr === 'omkrets_area');
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.doesNotMatch(q.s, /1 kg = 1 000 g/, q.id);
    assert.ok(!(q.svarFormat === 'decimalform' && !Number.isInteger(q.rättSvar * 100)), q.id);
  }
  assert.match(text(id('4.533').t), /rund matta har diametern 1,6 m/);
  assert.match(text(id('4.534').t), /mäthjul/);
  const nara = (x, v) => assert.ok(Math.abs(Number(id(x).rättSvar) - v) < 1e-9 && id(x).tolerans <= 1e-9, x);
  nara('4.533', 0.64 * Math.PI); nara('4.534', 32 * Math.PI); nara('4.535', 12.25 * Math.PI); nara('4.536', 225 * Math.PI);
  nara('4.537', 170 + 64 * Math.PI); nara('4.586', 50 / Math.PI); nara('4.591', 46 + Math.sqrt(180));
  for (const x of ['4.721', '4.722', '4.726', '4.728', '4.730', '4.733']) assert.ok(id(x).tolerans <= 1e-9, x);
  assert.ok(Math.abs(id('4.568').rättSvar[1] - (400 / Math.PI - 100)) < 1e-9);
});

test('volym: steglistor, rimliga svarsrader, exakta π-svar och ny volym i 4.594', () => {
  const omr = bank.filter(q => q.omr === 'volym');
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.doesNotMatch(q.s, /1 kg = 1 000 g|1 d m\^\{3\}|71,995|5,5753|376,99/, q.id);
  }
  assert.match(text(id('4.594').t), /djupet 6 cm/);
  assert.doesNotMatch(id('4.594').t, /8 cm/);
  assert.equal(id('4.594').rättSvar, 44);
  const nara = (x, v) => assert.ok(Math.abs(Number(id(x).rättSvar) - v) < 1e-9 && id(x).tolerans <= 1e-9, x);
  nara('4.540', 0.54 * Math.PI); nara('4.541', Math.PI * 6.25 * 11 / 3); nara('4.542', 4 * Math.PI * 1331 / 3000);
  nara('4.547', 120 * Math.PI); nara('4.569', Math.PI * 12.25 * 12 / 100); nara('4.596', 4.04);
  for (const x of ['4.583', '4.587', '4.703', '4.706', '4.707', '4.713', '4.715']) assert.ok(id(x).tolerans <= 1e-9, x);
});

test('strackor_vinklar: steglistor, nya sammanhang, exakta trigonometriska svar och vinklar som godtar avrundning', () => {
  const rad = v => v * Math.PI / 180, deg = v => v * 180 / Math.PI;
  const omr = bank.filter(q => q.omr === 'strackor_vinklar');
  for (const q of omr) {
    if (q.id === '8.12') continue;
    assert.match(q.s, /facit-steglista/, q.id);
    assert.notEqual(q.svarFormat, 'grader', q.id);
    // Exakta svar med "Avrunda till närmaste meter/tiotal" godtog inte korrekt avrundade svar i Kunskapsgymmet.
    assert.doesNotMatch(String(q.kgInstruktion || ''), /närmaste/, q.id);
  }
  const nara = (x, v) => assert.ok(Math.abs(Number(id(x).rättSvar) - v) < 1e-9 && id(x).tolerans <= 1e-9, x);
  nara('4.04', 24 * Math.sin(rad(40)));
  nara('4.68', 2000 * Math.tan(rad(9)) / (Math.tan(rad(14)) - Math.tan(rad(9))) * Math.tan(rad(14)));
  nara('4.232', 18 / Math.sin(rad(12))); nara('4.452', 5000 * Math.sin(rad(8)));
  nara('4.34', deg(Math.acos(0.28))); assert.equal(id('4.34').svarEnhet, '°');
  nara('4.185', deg(Math.asin(0.4)));
  assert.match(text(id('4.68').t), /2,0 km rakt mot berget/);
  // Mellanresultatet 47,25 m avrundas till 47,3 m (tidigare felaktigt 47,2 m).
  assert.match(text(id('4.167').spelDelar[1].t), /47,3 m/);
  assert.doesNotMatch(id('4.167').s + id('4.167').spelDelar[1].t, /47,2/);
  assert.deepEqual(id('4.67').svarFormat, ['numeriskt', 'kort_text']);
});

test('koordinatgeometri: steglistor, inga klonade avstånd, nya sammanhang och exakta svar', () => {
  const omr = bank.filter(q => q.omr === 'koordinatgeometri');
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.doesNotMatch(q.s, /Nyckelidé|Steg 1:/, q.id);
    assert.notEqual(typeof q.rättSvar, 'string', q.id);
  }
  // 4.456 var samma uppgift som 4.39, och 4.455, 4.458 och 4.459 var fler 3-4-5- och 6-8-10-trianglar.
  const tal = x => Number(id(x).rättSvar);
  assert.deepEqual(['4.455', '4.456', '4.458', '4.459'].map(tal), [20, 26, 30, 25]);
  assert.notEqual(text(id('4.456').t), text(id('4.39').t));
  assert.deepEqual(Array.from(id('4.81').rättSvar), [-6, 4]);
  assert.match(text(id('4.81').t), /overrightarrow\{QP\}/);
  assert.match(text(id('4.470').t), /diameter/);
  assert.equal(id('4.188').svarEnhet, 'm²');
  const exakt = (x, v) => assert.ok(Math.abs(tal(x) - v) < 1e-9 && id(x).tolerans <= 1e-9, x);
  exakt('4.460', Math.sqrt(13)); exakt('4.461', Math.sqrt(45)); exakt('4.462', Math.sqrt(52)); exakt('4.816', Math.sqrt(41));
  exakt('4.87', (Math.atan(5) - Math.atan(0.5)) * 180 / Math.PI);
  assert.equal(id('4.87').svarEnhet, '°');
});

test('sinus_cosinus_tangens: steglistor, inga mallserier, nya sammanhang och exakta svar', () => {
  const rad = v => v * Math.PI / 180, deg = x => x * 180 / Math.PI;
  const omr = bank.filter(q => q.omr === 'sinus_cosinus_tangens');
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.doesNotMatch(q.s, /Steg 1:|Metod:/, q.id);
    assert.ok(!(Array.isArray(q.svarFormat) ? q.svarFormat : [q.svarFormat]).includes('grader'), q.id);
    for (const d of q.spelDelar || []) assert.doesNotMatch(d.s, /Metod:/, q.id);
  }
  // 4.423–4.427 hade exakt samma text, och 4.221–4.223 var abstrakta kloner.
  const texter = ['4.423', '4.424', '4.425', '4.426', '4.427'].map(x => text(id(x).t));
  assert.equal(new Set(texter).size, 5);
  assert.match(text(id('4.221').t), /planka/);
  assert.match(text(id('4.222').t), /väg/);
  assert.match(text(id('4.223').t), /vajer/);
  assert.equal(id('4.30').rättSvar, '3/7');
  assert.equal(id('4.162').rättSvar, '1/29');
  const nara = (x, v) => assert.ok(Math.abs(Number(id(x).rättSvar) - v) < 1e-9 && id(x).tolerans <= 1e-9, x);
  nara('4.02', 11 * Math.cos(rad(41))); nara('4.210', 10 * Math.sin(rad(45))); nara('4.427', 4 / Math.tan(rad(20)));
  nara('4.181', deg(Math.atan(4.1 / 8))); nara('4.219', deg(Math.asin(7 / 12)));
  assert.equal(id('4.219').svarEnhet, '°');
  assert.equal(id('4.216').svarEnhet, 'dm');
  assert.deepEqual(Array.from(id('4.44').svarEnhet), ['°', '°']);
  // Delkort b ger x ≈ 56,3, som ger 62,5. Toleransen godtar både 62,5 och 62,6.
  assert.ok(id('4.13').tolerans[1] >= 0.1);
});

test('arcusfunktioner: inga mallfacit med (…), varierade figurfrågor, färre 36,9° och exakta vinklar', () => {
  const deg = x => x * 180 / Math.PI;
  const omr = bank.filter(q => q.omr === 'arcusfunktioner');
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.doesNotMatch(q.s, /\\ldots|Steg 1:|Metod:/, q.id);
    for (const d of q.spelDelar || []) assert.doesNotMatch(d.s, /Metod:/, q.id);
    assert.ok(!(Array.isArray(q.svarFormat) ? q.svarFormat : [q.svarFormat]).some(f => f === 'grader' || f === 'procent'), q.id);
  }
  const fig = ['4.436', '4.437', '4.438', '4.439', '4.440', '4.441', '4.442'];
  assert.equal(new Set(fig.map(x => text(id(x).t))).size, fig.length);
  assert.equal(new Set(fig.map(x => text(id(x).ledtrad))).size, fig.length);
  const nara = (x, v) => assert.ok(Math.abs(Number(id(x).rättSvar) - v) < 1e-9 && id(x).tolerans <= 1e-9, x);
  nara('4.442', deg(Math.atan(5 / 8))); nara('4.57', 30); nara('4.178', deg(Math.acos(0.7)));
  nara('4.571', deg(Math.atan(1 / Math.sqrt(2)))); nara('4.117', deg(Math.atan(7 / 11)));
  const runt369 = omr.filter(q => !Array.isArray(q.rättSvar) && Math.abs(Number(q.rättSvar) - 36.87) < 0.05).map(q => q.id);
  assert.ok(runt369.length <= 2, runt369.join(', '));
  // 4.37 var samma skåp som 4.65 i strackor_vinklar och är nu en bokhylla.
  assert.match(text(id('4.37').t), /210 cm hög bokhylla/);
  assert.doesNotMatch(id('4.37').t, /garderob|3,2 cm/);
  assert.deepEqual(Array.from(id('4.58').svarEnhet), ['°', '%', '°']);
});

test('vektorer: steglistor, inga mallserier eller kloner, rätt vinkelbeteckning och exakt avstånd', () => {
  const omr = bank.filter(q => q.omr === 'vektorer');
  assert.equal(omr.length, 50);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.doesNotMatch(q.s, /Steg 1:|Metod:|Nyckelidé:/, q.id);
    for (const d of q.spelDelar || []) assert.doesNotMatch(d.s + d.ledtrad, /Metod:|vektorreglerna på formelbladet/, q.id);
  }
  const serie = ['4.471', '4.472', '4.473', '4.474', '4.475', '4.476', '4.477', '4.478', '4.479'];
  assert.equal(new Set(serie.map(x => text(id(x).ledtrad))).size, serie.length);
  for (const x of serie.slice(0, 6)) assert.doesNotMatch(text(id(x).t), /^Bestäm vektorn/, x);
  // 4.06 gav samma vektor som 4.190, och 4.104 hade samma startpunkt som 4.820.
  assert.deepEqual(Array.from(id('4.06').rättSvar), [4, -3]);
  assert.deepEqual(Array.from(id('4.104').rättSvar), [5, 1]);
  assert.doesNotMatch(id('4.104').t, /\(-2,\s*5\)/);
  // 4.91 c kallade vinkeln för en vektor.
  assert.doesNotMatch(id('4.91').s + id('4.91').spelDelar[2].s, /\\tan \\vec w|\\vec w=45/);
  assert.doesNotMatch(id('4.93').t, /\\vec\{BC\}/);
  assert.ok(id('4.773').alternativ.every(a => a.txt.length > 1));
  nara(id('4.823').rättSvar, Math.sqrt(97));
  assert.ok(id('4.823').tolerans <= 1e-9 && !id('4.823').kgInstruktion);
});

test('vektor_absolutbelopp: steglistor, grafisk lösning, inga mallserier, färre kloner och exakta längder', () => {
  const omr = bank.filter(q => q.omr === 'vektor_absolutbelopp');
  assert.equal(omr.length, 47);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.doesNotMatch(q.s, /Steg 1:|Metod:/, q.id);
    for (const d of q.spelDelar || []) assert.doesNotMatch(d.s + d.ledtrad, /Metod:|På formelbladet finns/, q.id);
    assert.doesNotMatch(String(q.kgInstruktion || ''), /Avrunda/, q.id);
  }
  for (const serie of [['4.493', '4.494', '4.495', '4.496', '4.497', '4.498'], ['4.499', '4.500', '4.501', '4.502'],
    ['4.503', '4.504', '4.505'], ['4.506', '4.507']]) {
    assert.equal(new Set(serie.map(x => text(id(x).t).replace(/\(.*?\)/g, ''))).size, serie.length, serie[0]);
    assert.equal(new Set(serie.map(x => text(id(x).ledtrad))).size, serie.length, serie[0]);
  }
  // Andragradsekvationer löses grafiskt (FACITMALL) med pq-formeln som alternativ.
  for (const x of ['4.138', '4.140']) {
    assert.match(id(x).s, /<svg/, x); assert.match(id(x).s, /pq-formeln/, x); assert.equal(id(x).geogebra, true, x);
  }
  for (const [x, v] of [['4.499', Math.sqrt(29)], ['4.500', Math.SQRT2], ['4.501', Math.sqrt(58)], ['4.502', Math.sqrt(97)],
    ['4.793', Math.sqrt(65)], ['4.797', Math.sqrt(45)], ['4.799', Math.sqrt(73)]]) {
    nara(id(x).rättSvar, v); assert.ok(id(x).tolerans <= 1e-9, x);
  }
  assert.equal(id('4.08').rättSvar, '41'); assert.equal(id('4.505').rättSvar, 61);
  assert.equal(id('4.195').svarEnhet, 'm'); assert.equal(id('4.504').svarEnhet, 'km');
});

test('vektor_addition_subtraktion: steglistor, grafisk lösning, varierad serie och nya svar', () => {
  const omr = bank.filter(q => q.omr === 'vektor_addition_subtraktion');
  assert.equal(omr.length, 42);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.doesNotMatch(q.s, /Steg 1:|Metod:/, q.id);
    assert.doesNotMatch(String(q.kgInstruktion || ''), /Avrunda/, q.id);
  }
  const serie = ['4.482', '4.483', '4.484', '4.485', '4.486', '4.487', '4.488', '4.489'];
  assert.equal(new Set(serie.map(x => text(id(x).t).replace(/\(.*?\)/g, ''))).size, serie.length);
  assert.equal(new Set(serie.map(x => text(id(x).ledtrad))).size, serie.length);
  // Andragradsekvationer löses grafiskt (FACITMALL) med pq-formeln som alternativ.
  for (const x of ['4.24', '4.107']) {
    assert.match(id(x).s, /<svg/, x); assert.match(id(x).s, /pq-formeln/, x); assert.equal(id(x).geogebra, true, x);
  }
  assert.deepEqual(id('4.124').rättSvar, [5, -8]);
  assert.deepEqual(id('4.130').rättSvar, [2, -3]);
  // "exakt" i texten stänger av KG:s fria avrundning; 4.129 b ska godta 20,6.
  assert.doesNotMatch(id('4.129').t, /exakt/);
  nara(id('4.129').rättSvar[1], 5 + Math.sqrt(53) + Math.sqrt(37) + Math.sqrt(5));
});

test('vektor_skalar: steglistor, varierade serier, nya kloner borta och låsta svar orörda', () => {
  const omr = bank.filter(q => q.omr === 'vektor_skalar');
  assert.equal(omr.length, 48);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.doesNotMatch(q.s, /Steg 1:|Metod:/, q.id);
    for (const d of q.spelDelar || []) assert.doesNotMatch(d.s + d.ledtrad, /Metod:|På formelbladet finns/, q.id);
  }
  for (const serie of [['4.509', '4.510', '4.511', '4.512', '4.513', '4.514'], ['4.515', '4.516', '4.517', '4.518'],
    ['4.519', '4.520', '4.521'], ['4.522', '4.523', '4.524']]) {
    assert.equal(new Set(serie.map(x => text(id(x).ledtrad))).size, serie.length, serie[0]);
  }
  for (const serie of [['4.509', '4.510', '4.511', '4.512', '4.513'], ['4.519', '4.520', '4.521']]) {
    assert.equal(new Set(serie.map(x => text(id(x).t).replace(/\(.*?\)/g, ''))).size, serie.length, serie[0]);
  }
  // 4.146 löses med delningsförhållandet, utan andragradsekvation.
  assert.doesNotMatch(id('4.146').s, /t\^2|pq-formeln/);
  assert.match(id('4.146').s, /\(13,\\ 8\)/);
  assert.notEqual(text(id('4.563').t), text(id('4.522').t));
  assert.equal(id('4.563').alternativ.filter(a => a.ratt).length, 1);
  assert.match(id('4.563').alternativ.find(a => a.ratt).txt, /\(9,-6\)/);
  assert.doesNotMatch(id('4.562').t, /\(1,2\)/);
  assert.equal(id('4.150').svarFormat[2], 'numeriskt');
  assert.equal(id('4.191').rättSvar, 28); assert.equal(id('4.191').svarEnhet, 'm');
  for (const [x, r] of [['4.780', [6, 3]], ['4.781', [4, -7]], ['4.782', [18, 6]], ['4.784', [5, 1]], ['4.785', [2, 5]],
    ['4.786', [4, -4]]]) assert.deepEqual(id(x).rättSvar, r, x);
});

test('grundlaggande_sannolikhet: rubriker i varje steg, inga mallmeningar, inga kloner och flexibla sannolikhetssvar', () => {
  const omr = bank.filter(q => q.omr === 'grundlaggande_sannolikhet');
  assert.equal(omr.length, 48);
  for (const q of omr) {
    assert.equal((q.s.match(/<li>/g) || []).length, (q.s.match(/class="facit-rubrik"/g) || []).length, q.id);
    assert.doesNotMatch(q.s + q.ledtrad, /Identifiera först de lika sannolika|Steg 1:/, q.id);
  }
  const serie = ['5.408', '5.409', '5.410', '5.411', '5.412', '5.413', '5.414'];
  assert.equal(new Set(serie.map(x => text(id(x).ledtrad))).size, serie.length);
  for (const x of serie) assert.equal(id(x).kgInstruktion, undefined, x);
  for (const [a, b] of [['5.13', '5.409'], ['5.43', '5.234'], ['5.43', '5.413'], ['5.240', '5.411'], ['5.241', '5.412'],
    ['5.51', '5.414'], ['5.153', '5.410'], ['5.153', '5.158'], ['5.164', '5.237'], ['5.164', '5.244']]) {
    assert.notEqual(String(id(a).rättSvar), String(id(b).rättSvar), `${a} ${b}`);
  }
  // Bråksvar godtar också rätt avrundade decimaltal och procent.
  for (const q of omr) if (typeof q.rättSvar === 'string' && /^\d+\/\d+$/.test(q.rättSvar)) assert.equal(q.svarFormat, 'sannolikhet', q.id);
  assert.equal(id('5.556').svarFormat, 'sannolikhet'); assert.equal(id('5.557').svarEnhet, undefined);
  assert.equal(id('5.237').rättSvar, 20); assert.equal(id('5.244').rättSvar, 24);
});

test('oberoende_handelser: rubriker i varje steg, nya sammanhang, grafisk lösning och flexibla sannolikhetssvar', () => {
  const omr = bank.filter(q => q.omr === 'oberoende_handelser');
  assert.equal(omr.length, 62);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
    }
    assert.doesNotMatch(q.s, />(Identifiera händelserna|Multiplicera)</, q.id);
    assert.doesNotMatch(q.kgInstruktion || '', /Svara i bråkform/, q.id);
    if (typeof q.rättSvar === 'string' && /^\d+\/\d+$/.test(q.rättSvar)) assert.equal(q.svarFormat, 'sannolikhet', q.id);
  }
  // Andragradsekvationerna löses grafiskt med pq-formeln som alternativ.
  for (const x of ['5.154', '5.134']) {
    assert.match(id(x).s, /<svg/, x); assert.match(id(x).s, /Alternativ: pq-formeln/, x);
    assert.equal(id(x).geogebra, true, x); assert.equal(id(x).miniräknare, true, x);
  }
  assert.equal(Number(id('5.137').rättSvar), 0.015); assert.equal(Number(id('5.131').rättSvar), 0.255);
  assert.equal(id('5.423').rättSvar, '5/32'); assert.ok(Math.abs(Number(id('5.431').rättSvar) - 0.9 ** 4) < 1e-9);
  assert.equal(id('5.418').rättSvar, '1/8'); assert.deepEqual(id('5.134').rättSvar, [0.8, 0.6]);
});

test('beroende_handelser: rubriker i varje steg, nya sammanhang i kloner och flexibla sannolikhetssvar', () => {
  const omr = bank.filter(q => q.omr === 'beroende_handelser');
  assert.equal(omr.length, 62);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Ta hänsyn till att det första utfallet|Steg 1:|räkna med det som finns kvar efter förra dragningen/, q.id);
      assert.doesNotMatch(s, /binom/, q.id);
    }
    assert.doesNotMatch(q.kgInstruktion || '', /bråkform|avrunda/i, q.id);
    if (typeof q.rättSvar === 'string' && /^\d+\/\d+$/.test(q.rättSvar)) assert.equal(q.svarFormat, 'sannolikhet', q.id);
  }
  // Serien 5.433–5.444 har egna sammanhang och ledtrådar.
  const serie = ['5.433', '5.434', '5.435', '5.436', '5.437', '5.438', '5.439', '5.440', '5.441', '5.442', '5.443', '5.444'];
  assert.equal(new Set(serie.map(x => text(id(x).ledtrad))).size, serie.length);
  for (const x of serie) assert.doesNotMatch(id(x).t, /I en påse finns \d+ röda och \d+ blå kulor/, x);
  for (const [a, b] of [['5.03', '5.252'], ['5.246', '5.124'], ['5.31', '5.126'], ['5.436', '5.446']]) {
    const ra = id(a).rättSvar, rb = id(b).rättSvar;
    assert.ok(!(Array.isArray(rb) ? rb : [rb]).map(String).includes(String(ra)), `${a} ${b}`);
  }
  assert.equal(id('5.03').rättSvar, '35/66'); assert.equal(id('5.31').rättSvar, '36/91');
  assert.equal(id('5.246').rättSvar, '3/14'); assert.equal(id('5.436').rättSvar, '1/22');
  assert.equal(id('8.09').svarFormat, 'sannolikhet');
});

test('komplementhandelse: rubriker i varje steg, inga kloner, prövning i stället för digital lösning', () => {
  const omr = bank.filter(q => q.omr === 'komplementhandelse');
  assert.equal(omr.length, 49);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Det är ofta enklast att räkna på motsatsen|Steg 1:|Digital lösning/, q.id);
    }
    assert.doesNotMatch(q.kgInstruktion || '', /bråkform|tre decimaler/i, q.id);
    if (typeof q.rättSvar === 'string' && /^\d+\/\d+$/.test(q.rättSvar)) assert.equal(q.svarFormat, 'sannolikhet', q.id);
  }
  const ledtradar = ['5.449', '5.450', '5.451', '5.454', '5.455', '5.456', '5.457', '5.458', '5.459', '5.460', '5.461', '5.462', '5.463'];
  assert.equal(new Set(ledtradar.map(x => text(id(x).ledtrad))).size, ledtradar.length);
  for (const [a, b] of [['5.452', '5.148'], ['5.454', '5.403'], ['5.460', '5.254'], ['8.08', '5.18'], ['5.168', '5.401'], ['5.19', '5.404']]) {
    assert.notEqual(text(id(a).t), text(id(b).t), `${a} ${b}`);
    assert.notEqual(Number(eval(String(id(a).rättSvar))).toFixed(4), Number(eval(String(id(b).rättSvar))).toFixed(4), `${a} ${b}`);
  }
  assert.ok(Math.abs(id('8.08').rättSvar - (1 - 0.95 ** 4) * 100) < 1e-6);
  assert.equal(id('5.457').rättSvar, '19/33'); assert.equal(id('5.454').rättSvar, '7/16');
  assert.match(id('5.162').s, /0\{,\}8\^\{21\}/); assert.match(id('5.147').spelDelar[1].s, /0\{,\}9\^\{22\}/);
});

test('sannolikhet_flera_steg: rubriker i varje steg, nya tal i kloner och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'sannolikhet_flera_steg');
  assert.equal(omr.length, 48);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Dela upp försöket i steg|Steg 1:|Metod:/, q.id);
    }
    for (const d of q.spelDelar || []) assert.doesNotMatch(d.ledtrad || '', /Dela upp försöket i steg/, q.id);
    assert.doesNotMatch(q.kgInstruktion || '', /bråkform|avrunda|decimalform/i, q.id);
    assert.ok(![].concat(q.svarFormat || []).includes('bråk'), q.id);
  }
  const serier = ['5.464', '5.465', '5.466', '5.467', '5.468', '5.470', '5.471', '5.472', '5.473', '5.474', '5.475', '5.476', '5.477', '5.478'];
  assert.equal(new Set(serier.map(x => text(id(x).ledtrad))).size, serier.length);
  assert.deepEqual(id('5.35').rättSvar, [null, 0.64, 0.32]); assert.deepEqual(id('5.53').rättSvar, [0.657, 0.343]);
  assert.equal(id('5.52').rättSvar, 38.5875); assert.equal(id('5.171').rättSvar, '54');
  assert.ok(Math.abs(id('5.169').rättSvar - 41.1161) < 1e-3);
  assert.match(id('5.05').spelDelar[0].s, /7:\\ 8,\\ 9,\\ 11,\\ 14/);
});

test('risk_sakerhet: rubriker i varje steg, nya tal i kloner, egna ledtrådar och procent med enheten %', () => {
  const omr = bank.filter(q => q.omr === 'risk_sakerhet');
  assert.equal(omr.length, 46);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Skriv risken som ett bråk och sedan i procent|Steg 1:/, q.id);
    }
    if (q.id !== '5.490' && q.id !== '5.640') assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarFormat === 'procent') assert.equal(q.svarEnhet, '%', q.id);
  }
  const serier = ['5.479', '5.480', '5.481', '5.482', '5.483', '5.487', '5.488', '5.489', '5.491'];
  assert.equal(new Set(serier.map(x => text(id(x).ledtrad))).size, serier.length);
  assert.notEqual(text(id('5.271').t), text(id('5.479').t).replace('en viss biverkning', 'en risk'));
  assert.equal(id('5.271').rättSvar, 0.8); assert.equal(id('5.67').rättSvar, '0.002');
  assert.equal(id('5.488').rättSvar, 0.7); assert.equal(id('5.488').svarEnhet, 'procentenheter');
  assert.deepEqual(id('5.40').rättSvar, [4, 18000, 'C']); assert.match(text(id('5.40').t), /solcellspark/);
  assert.equal(id('5.570').rättSvar, '19/118'); assert.equal(id('5.570').svarFormat, 'sannolikhet');
  assert.equal(id('5.640').svarFormat, 'vinst_forlust');
  assert.match(id('5.68').s, /3\\cdot\\tfrac16\\cdot\\tfrac56\\cdot\\tfrac56/);
});

test('korrelation: rubriker i varje steg, nya sammanhang i kloner och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'korrelation');
  assert.equal(omr.length, 85);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Steg 1:|Korrelation visar inte orsak; en tredje|Positiv korrelation: y ökar när x ökar\. Negativ/, q.id);
    }
  }
  const serier = ['5.194', '5.195', '5.196', '5.494', '5.495', '5.496', '5.497', '5.498', '5.499', '5.500', '5.501', '5.502',
    '5.503', '5.504', '5.505', '5.506', '5.507', '5.508', '5.509', '5.510', '5.511', '5.512', '5.513', '5.514', '5.515',
    '5.516', '5.517'];
  assert.equal(new Set(serier.map(x => text(id(x).ledtrad))).size, serier.length);
  assert.equal(omr.filter(q => /glass/i.test(text(q.t))).length, 1);
  assert.equal(omr.filter(q => /brand/i.test(text(q.t))).length, 2);
  assert.equal(omr.filter(q => /skostorlek/i.test(text(q.t))).length, 1);
  const texter = omr.map(q => text(q.t.replace(/<svg[\s\S]*?<\/svg>/g, '')).trim());
  assert.equal(new Set(texter).size, texter.length);
  assert.doesNotMatch(JSON.stringify(id('5.199').alternativ), /diagrammet ensamt/);
});

test('urvalsmetoder: rubriker i varje steg, nya sammanhang i kloner och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'urvalsmetoder');
  assert.equal(omr.length, 50);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Steg 1:/, q.id);
    }
    assert.doesNotMatch(q.kgInstruktion || '', /avrunda/i, q.id);
  }
  const serie = ['5.518', '5.519', '5.520', '5.521', '5.522', '5.523', '5.524', '5.525', '5.526', '5.527', '5.528', '5.529'];
  assert.equal(new Set(serie.map(x => text(id(x).ledtrad))).size, serie.length);
  assert.match(text(id('5.521').t), /flaska/); assert.match(text(id('5.526').t), /bibliotek/);
  assert.match(text(id('5.525').t), /opinionsinstitut/); assert.match(text(id('5.529').t), /bilägare/);
  assert.deepEqual(id('5.571').rättSvar, [32, 28, 20, 50]); assert.deepEqual(id('5.571').tolerans, [0, 0, 0, 1e-9]);
});

test('signifikans: rubriker i varje steg, nya sammanhang i kloner, egna ledtrådar och riktiga felmarginaler', () => {
  const omr = bank.filter(q => q.omr === 'signifikans');
  assert.equal(omr.length, 85);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Steg 1:/, q.id);
    }
  }
  for (const serie of [['5.530', '5.531', '5.532', '5.533', '5.534', '5.535', '5.536', '5.537', '5.538', '5.539', '5.540', '5.541', '5.542'],
    ['5.543', '5.544', '5.545', '5.546', '5.547', '5.548'], ['5.549', '5.550', '5.551', '5.552', '5.553', '5.555']])
    assert.equal(new Set(serie.map(x => text(id(x).ledtrad))).size, serie.length);
  assert.equal(omr.filter(q => /en våg/i.test(text(q.t))).length, 1);
  assert.equal(omr.filter(q => /skolmat/i.test(text(q.t))).length, 1);
  assert.equal(omr.filter(q => /kollektivtrafik/i.test(text(q.t))).length, 1);
  assert.equal(omr.filter(q => /nätomröstning/i.test(text(q.t))).length, 1);
  const texter = omr.map(q => text(q.t).trim());
  assert.equal(new Set(texter).size, texter.length);
  // Felmarginaler och kvadratrotsregeln räknas om här.
  nara(id('5.549').rättSvar, 34 - 2.5); nara(id('5.550').rättSvar, 62 + 4); nara(id('5.551').rättSvar, 2 * 3);
  nara(id('5.552').rättSvar, 13.6 - 12); nara(id('5.554').rättSvar, 3 / Math.sqrt(4000 / 1000));
  nara(id('5.282').rättSvar, 400 * (5 / 2.5) ** 2); assert.equal(id('5.282').svarEnhet, 'personer');
  for (const x of ['5.549', '5.550']) assert.equal(id(x).svarEnhet, '%');
  for (const x of ['5.551', '5.552', '5.554']) assert.equal(id(x).svarEnhet, 'procentenheter');
  assert.doesNotMatch(JSON.stringify(id('5.211').alternativ), /hur troligt det är/);
  assert.match(id('5.11').t, /<th>Studie X<\/th><th>Studie Y<\/th>/);
});

test('kalkylprogram: rubriker, egna delledtrådar, nya sammanhang och omräknade svar', () => {
  const omr = bank.filter(q => q.omr === 'kalkylprogram');
  assert.equal(omr.length, 41);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Metod: Identifiera/, q.id);
    }
    const delLedtradar = (q.spelDelar || []).map(d => text(d.ledtrad));
    assert.equal(new Set(delLedtradar).size, delLedtradar.length, q.id);
  }
  nara(id('6.04').rättSvar, 7770 / 18500 * 100); nara(id('6.20').rättSvar, 0.2 * 1250);
  nara(id('6.125').rättSvar, (5000 - 1350) / 5000 * 100); nara(id('6.127').rättSvar, (3600 + 1900) / 22000 * 100);
  nara(id('6.128').rättSvar, (10200 - (32000 * 1.03 * 0.85 - 18400 * 1.04)) / 10200 * 100);
  nara(id('6.129').rättSvar, (1400 - 1250) / 1250 * 100); nara(id('6.131').rättSvar, 4800 * 0.85);
  nara(id('6.37').rättSvar, (1 - 1.06 * 0.92) * 100);
  assert.equal(id('6.128').kgInstruktion, undefined); assert.doesNotMatch(id('6.128').t, /\\\(p\\\)/);
  assert.doesNotMatch(id('6.123').t, /övrigt: 9.600/);
  const a = id('6.50').spelDelar[0];
  assert.equal(a.alternativ.find(x => x.ratt).txt, id('6.50').rättSvar[0]);
  assert.doesNotMatch(id('6.50').t + a.t, /<br>B\. /);
});

test('samhallsliv: rubriker, nya sammanhang i stället för kloner, svarsenheter och exakta svar', () => {
  const omr = bank.filter(q => q.omr === 'samhallsliv');
  assert.equal(omr.length, 57);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Steg \d:/, q.id);
    }
    const delLedtradar = (q.spelDelar || []).map(d => text(d.ledtrad));
    assert.equal(new Set(delLedtradar).size, delLedtradar.length, q.id);
  }
  const texter = omr.map(q => text(q.t).trim());
  assert.equal(new Set(texter).size, texter.length);
  // Kloner som fått egna sammanhang.
  assert.match(text(id('6.99').t), /pizzeria/); assert.match(text(id('6.108').t), /badhus/);
  assert.match(text(id('6.109').t), /vattenförbrukning/); assert.match(text(id('6.98').t), /fond/);
  assert.match(text(id('6.117').t), /årskort på gymmet/); assert.doesNotMatch(text(id('6.35').t), /figur/);
  assert.doesNotMatch(text(id('6.24').t), /tredubbl/); assert.match(id('6.24').t, /<svg/);
  // Svaren räknas om här.
  nara(id('6.103').rättSvar, 14 / 42 * 100); nara(id('6.106').rättSvar, (1 - 0.75 ** (1 / 8) / 1.015) * 100);
  nara(id('6.108').rättSvar, (1 - 0.88 * 1.1) * 100); nara(id('6.109').rättSvar, 35 / 250 * 100);
  nara(id('6.98').rättSvar, 1.5 * 0.5 * 100); nara(id('6.117').rättSvar, 4680 / (3 * 52));
  nara(id('6.112').rättSvar[1], (0.5 * 1200 * 0.75 + 0.3 * 1200 * 0.6 + 0.2 * 1200 * 0.9 - 840) / 216 * 100);
  const forsta = (f, grans) => { let t = 0; while (!(f(t) > grans)) t++; return t; };
  assert.equal(id('6.116').rättSvar, forsta(t => 30000 * 1.025 ** t, 35000));
  assert.equal(id('6.121').rättSvar, forsta(t => { const a = 8640 * 1.035 ** t; return a / (a + 39360 * 1.005 ** t); }, 0.22));
  assert.equal(id('6.120').rättSvar, Math.floor(690 / 32) + 1);
  for (const x of ['6.22', '6.98', '6.103', '6.106', '6.108', '6.109', '6.110', '6.115', '6.119']) assert.equal(id(x).svarEnhet, '%', x);
  assert.equal(id('6.21').svarEnhet, 'Mkr'); assert.equal(id('6.111').svarEnhet, 'm³');
  assert.ok(!id('6.40').alternativ.some(a => /heltal|upp till 50/.test(a.txt)));
  assert.ok(id('6.412').alternativ.some(a => a.txt === 'Pythagoras'));
  assert.ok(id('6.414').alternativ.some(a => a.txt === 'Pascal och Fermat'));
  assert.deepEqual([id('6.38').miniräknare, id('6.38').geogebra], [true, false]);
});

test('programmering: egna rubriker i stället för mallrubriken, nya program i stället för kloner', () => {
  const omr = bank.filter(q => q.omr === 'programmering');
  assert.equal(omr.length, 34);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Följ programmet rad för rad och håll reda på variablernas värden/, q.id);
      assert.equal((s.match(/\\\[/g) || []).length, (s.match(/\\\]/g) || []).length, q.id);
    }
    const delLedtradar = (q.spelDelar || []).map(d => text(d.ledtrad));
    assert.equal(new Set(delLedtradar).size, delLedtradar.length, q.id);
  }
  const texter = omr.map(q => text(q.t).trim());
  assert.equal(new Set(texter).size, texter.length);
  assert.ok(omr.filter(q => /^vad skriver programmet ut/i.test(text(q.t).trim())).length <= 5);
  // Programmen körs här.
  const forst = (start, f, villkor) => { let x = start, n = 0; while (villkor(x)) { x = f(x); n++; } return n; };
  assert.equal(id('6.33').rättSvar, forst(500, x => x * 0.8, x => x > 100));
  let x = 80; for (let i = 0; i < 3; i++) x = x / 2 + 10; nara(id('6.418').rättSvar, x);
  let s = 0; for (let v = 1; v <= 10; v++) if (v % 2 === 0) s += v; assert.equal(id('6.423').rättSvar, s);
  let saldo = 2000; for (let i = 0; i < 3; i++) saldo = saldo * 1.04 - 300; assert.equal(id('6.427').rättSvar, Math.round(saldo));
  assert.equal(id('6.403').rättSvar, 10 + 20 + 30 + 40 + 50);
  nara(id('6.14').rättSvar[2], 1000 * 1.07 ** 4); assert.equal(id('6.14').kgInstruktion, undefined);
  assert.equal(id('6.14').spelDelar[2].kgInstruktion, undefined);
});

test('proportionalitet_yrke: inga mallfacit eller delade ledtrådar, nya sammanhang och exakta svar', () => {
  const omr = bank.filter(q => q.omr === 'proportionalitet_yrke');
  assert.equal(omr.length, 54);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Bestäm sedan den okända storheten|Räkna först ut värdet för en enhet|Antal gånger pris per styck/, q.id);
    }
    const delLedtradar = (q.spelDelar || []).map(d => text(d.ledtrad));
    assert.equal(new Set(delLedtradar).size, delLedtradar.length, q.id);
    assert.doesNotMatch(text(q.t), /Svara i (kg|gram|liter)\./, q.id);
  }
  const ledtradar = ids => new Set(ids.map(x => text(id(x).ledtrad))).size;
  assert.equal(ledtradar(['7.402', '7.403', '7.404', '7.405', '7.406', '7.407', '7.408', '7.409', '7.410']), 9);
  const texter = omr.map(q => text(q.t).trim());
  assert.equal(new Set(texter).size, texter.length);
  assert.doesNotMatch(text(id('7.153').t), /förhållandet 1:20/);
  // Svaren räknas om här.
  assert.deepEqual(id('7.144').rättSvar, [30 / 2.5, 5 * 30 / 2.5, 90 / (30 / 2.5)]);
  assert.deepEqual(id('7.158').rättSvar, [8 * 40 / 5, 12 * 40 / 5, 100 / (40 / 5)]);
  assert.deepEqual(id('7.81').rättSvar, [5, 2.25 / 0.9 * 100, 50 / 5]);
  assert.deepEqual(id('7.154').rättSvar, [0.45 * 400, 400 - 0.45 * 400]);
  nara(id('7.149').rättSvar, 2.4 / 8 * 25); nara(id('7.151').rättSvar, 0.75 / 2.5 * 8);
  nara(id('7.43').rättSvar, 0.8 / 6 * 100); nara(id('7.157').rättSvar[2], 50 / 240 * 100);
  nara(id('7.09').rättSvar[0], 31.5 * 2 / 9 / 0.95); nara(id('7.09').rättSvar[1], 31.5 * 7 / 9 / 0.9);
  nara(id('7.147').rättSvar, 5 + (3150 - 7 * 0.85 * 60 * 5) / (6 * 0.85 * 60));
  assert.equal(id('7.43').kgInstruktion, undefined); assert.equal(id('7.157').spelDelar[2].kgInstruktion, undefined);
  assert.equal(id('7.161').kgInstruktion, undefined); assert.equal(id('7.161').svarEnhet, '%');
});

test('skala_likformighet: rubriker i alla facit, inga mallrubriker, rättade fel och nya sammanhang', () => {
  const omr = bank.filter(q => q.omr === 'skala_likformighet');
  assert.equal(omr.length, 58);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /verkligheten är \\\(n\\\) gånger större|1 kg = 1 000 g, 1 h = 60 min/, q.id);
    }
    assert.doesNotMatch(text(q.t), /Svara i (m|meter|km|cm|centimeter)\./, q.id);
    // Svar utan enhet: faktorer, k och N i skalan och sidan x i en figur utan enheter.
    const utanEnhet = ['7.210', '7.211', '7.212', '7.213', '7.414', '7.416', '7.702', '7.704', '7.801'];
    if (q.svarFormat === 'numeriskt') assert.equal(q.svarEnhet === undefined, utanEnhet.includes(q.id), q.id);
  }
  const ledtradar = ['7.411', '7.412', '7.413', '7.414', '7.415', '7.416', '7.417'].map(x => text(id(x).ledtrad));
  assert.equal(new Set(ledtradar).size, 7);
  const texter = omr.map(q => text(q.t).trim());
  assert.equal(new Set(texter).size, texter.length);
  // Fel som är rättade.
  assert.equal(id('7.208').svarEnhet, 'cm');
  assert.doesNotMatch(text(id('7.212').t), /från den mindre till den större/);
  assert.ok(!id('7.703').alternativ.some(a => !a.ratt && a.txt === '1 m på ritningen motsvarar 50 m i verkligheten'));
  assert.notEqual(String(id('7.800').rättSvar), String(id('7.701').rättSvar));
  // Svaren räknas om här.
  nara(id('7.800').rättSvar, 36 * 0.5 * 0.5);
  nara(id('7.206').rättSvar, 6.5 * 200 / 100); nara(id('7.412').rättSvar, 4 * 10000 / 100);
  nara(id('7.413').rättSvar, 170 / 20); nara(id('7.416').rättSvar, 360 / 4.5);
  assert.equal(id('7.209').rättSvar, '1:' + 210 / 7);
  assert.deepEqual(id('7.546').rättSvar, [10500 / 1000, 6800 / 1000]);
  assert.deepEqual(id('7.92').rättSvar, [12.4 * 25 / 100, 200 / 25, 3.5 * 25]);
  nara(id('7.537').rättSvar, 6 * 250 * 250 / 10000); assert.equal(id('7.537').svarEnhet, 'hektar');
  nara(id('7.95').rättSvar, Math.ceil((4.2 * 3.1 - 1.2 * 0.6) * 1.08 / 2.2));
  nara(id('7.26').rättSvar[2], 36, 0.5);
});

test('matning_enheter: inga mallfacit, egna ledtrådar, olika omvandlingar och exakta svar', () => {
  const omr = bank.filter(q => q.omr === 'matning_enheter');
  assert.equal(omr.length, 40);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Metod: Gör enhetsomvandlingarna|Genomför sedan beräkningen|1 kg = 1 000 g, 1 h = 60 min/, q.id);
      assert.doesNotMatch(s, /\d c m\b|\{c\} m\^/, q.id);
    }
    assert.doesNotMatch(text(q.t), /Svara i (procent|minuter|hela minuter)|Avrunda till/, q.id);
    if (q.svarFormat === 'numeriskt') assert.ok(q.svarEnhet !== undefined || q.id === '7.524', q.id);
  }
  const ledtradar = Array.from({ length: 12 }, (_, i) => text(id(`7.${418 + i}`).ledtrad));
  assert.equal(new Set(ledtradar).size, 12);
  // Olika omvandlingar i stället för samma omvandling flera gånger.
  const lista = (x, v) => v.forEach((t, i) => nara(id(x).rättSvar[i], t));
  lista('7.126', [3.45 * 10, 620 / 100, 2.8 / 10]); lista('7.131', [4.2 * 100, 330 / 10, 0.035 * 1000]);
  lista('7.130', [2.5 * 100, 840 / 1000, 0.006 * 1000]);
  nara(id('7.62').rättSvar[2], 2500 / 100); nara(id('7.127').rättSvar[0], 0.85 * 1000);
  nara(id('7.128').rättSvar, 2.4 * 100); nara(id('7.129').rättSvar, 3.6 * 100);
  // Exakta svar.
  nara(id('7.123').rättSvar[0], 7500 / 0.85 / 13200 * 100); nara(id('7.123').rättSvar[1], 7500 / (0.72 * 13200));
  nara(id('7.69').rättSvar[0], 1450 / 18); nara(id('7.523').rättSvar, 2.4 * 1.5 * 0.8 * 1000 / 16.5);
  nara(id('7.543').rättSvar[1], 365 * 24 * 3600 / 20 / 1e6 * 45); nara(id('7.781').rättSvar, 8 * 4 * 1.4 * 1000 / 25 / 60);
  nara(id('7.27').rättSvar[1], 180 * 25e-6 * 1350 * 1.07);
  assert.equal(id('7.524').rättSvar, 42); assert.equal(id('7.524').tolerans, 0.5);
  assert.equal(id('7.534').rättSvar, Math.floor(2500 / 12));
});

test('uppskattning_overslag: inga mallrubriker eller mallledtrådar, färre överslag på 10 000 och rimliga toleranser', () => {
  const omr = bank.filter(q => q.omr === 'uppskattning_overslag');
  assert.equal(omr.length, 42);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Överslag: avrunda talen så att|Metod: |\d k r\b/, q.id);
    }
    assert.doesNotMatch(text(q.t), /Avrunda uppåt till helt antal/, q.id);
  }
  const ledtradar = ['7.430', '7.431', '7.432', '7.433', '7.434', '7.436', '7.438', '7.439', '7.440', '7.441']
    .map(x => text(id(x).ledtrad));
  assert.equal(new Set(ledtradar).size, ledtradar.length);
  assert.ok(omr.filter(q => q.rättSvar === 10000 || q.rättSvar === '10000').length <= 1);
  // Överslag godtas inom en rimlig marginal.
  const inom = (x, v) => assert.ok(Math.abs(id(x).rättSvar - v) <= id(x).tolerans, `${x}: ${v}`);
  inom('7.16', 47 * 200); inom('7.174', 28 * 150); inom('7.109', 6.9 * 51); inom('7.111', 389 + 612 + 197);
  inom('7.181', 296 * 12); inom('7.785', 4.65 * 3.25);
  assert.equal(id('7.785').kgInstruktion, undefined);
});

test('matfel_felmarginal: rubriker, egna ledtrådar, figurer utan svaret och egna sammanhang', () => {
  const omr = bank.filter(q => q.omr === 'matfel_felmarginal');
  assert.equal(omr.length, 38);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Intervall: mätvärdet minus och plus osäkerheten|Relativt fel: \\\(\\frac\{\\text\{absolut/, q.id);
    }
    assert.doesNotMatch(text(q.t), /Svara i meter/, q.id);
  }
  const ledtradar = Array.from({ length: 12 }, (_, i) => text(id(`7.${442 + i}`).ledtrad));
  assert.equal(new Set(ledtradar).size, 12);
  // Figurerna får inte visa intervallets gränser.
  assert.doesNotMatch(id('7.133').t, />47,8<|>48,2</);
  assert.doesNotMatch(id('7.141').t, />2,39<|>2,41</);
  for (const t of [id('7.139').t, ...id('7.139').spelDelar.map(d => d.t)]) assert.doesNotMatch(t, />49,7 mm<|>50,3 mm</);
  // Inte samma svar som 7.75 a och inte samma mått som 7.442.
  nara(id('7.188').rättSvar[0], 40 - 0.005 * 40); nara(id('7.188').rättSvar[1], 40 + 0.005 * 40);
  nara(id('7.443').rättSvar, 24 - 0.4);
  nara(id('7.186').rättSvar, 0.01 * 90); nara(id('7.187').rättSvar, 0.02 * 125);
  assert.deepEqual(id('7.75').tolerans, [[1e-9, 1e-9], null]);
  assert.equal(id('7.184').svarFormat, 'numeriskt'); assert.equal(id('7.184').svarEnhet, '%');
  assert.equal(id('7.533').kgInstruktion, undefined);
  assert.equal((text(id('7.17').t).match(/\bd\)/g) || []).length, 1);
  // 7.05 behåller fyra kommenterade alternativ (ma1-samband-matning-2026-11-02).
  assert.equal(id('7.05').alternativ.length, 4);
});

test('spill_svinnostnad: rubriker, egna ledtrådar, inga avrundningskrav och olika svar', () => {
  const omr = bank.filter(q => q.omr === 'spill_svinnostnad');
  assert.equal(omr.length, 45);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Spillpåslag: \\\(|Svinn: \\\(|Metod: |Antal gånger pris per styck/, q.id);
    }
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.doesNotMatch(String(d.kgInstruktion || ''), /Avrunda/, q.id);
      assert.doesNotMatch(String(d.t || ''), /<p>[^<]*<p>/, q.id);
    }
    for (const d of q.spelDelar || []) assert.doesNotMatch(text(d.ledtrad), /Dela först upp kostnaden/, q.id);
  }
  const ledtradar = Array.from({ length: 16 }, (_, i) => text(id(`7.${454 + i}`).ledtrad));
  assert.equal(new Set(ledtradar).size, 16);
  assert.doesNotMatch(text(id('7.18').t), /58,24|avrunda/i);
  // Inga dubbletter av enkla svar i området.
  const enkla = omr.filter(q => typeof q.rättSvar === 'number').map(q => Math.round(q.rättSvar * 1e6));
  assert.equal(new Set(enkla).size, enkla.length);
  nara(id('7.18').rättSvar[2], 52 * (1.12 - 1.05) * 289); nara(id('7.223').rättSvar, (7412 / 85 - 80) / 80 * 100);
  nara(id('7.227').rättSvar * 1.08, 81); nara(id('7.464').rättSvar * 0.88, 61.6); nara(id('7.540').rättSvar * 0.4, 3);
  nara(id('7.539').rättSvar[1], (5 * 4.2 - 14 * 1.3) / (5 * 4.2) * 100);
  nara(id('7.30').rättSvar[0], 25 * 1.12);
});

test('kostnadsberakningar: rubriker, egna ledtrådar, hela delkort och svar som tal', () => {
  const omr = bank.filter(q => q.omr === 'kostnadsberakningar');
  assert.equal(omr.length, 51);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Antal gånger pris per styck|Totalkostnad: summera alla|Moms: \\\(|förändringsfaktorn<\/p>|\d k r\b/, q.id);
    }
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.doesNotMatch(String(d.kgInstruktion || ''), /Avrunda/, q.id);
      assert.doesNotMatch(text(d.t), /Svara i (kr|kronor)\./, q.id);
      assert.match(text(d.t).trim(), /^[A-ZÅÄÖ]/, q.id);
    }
    const svar = Array.isArray(q.rättSvar) ? q.rättSvar.flat() : [q.rättSvar];
    for (const v of svar) if (typeof v === 'string') assert.ok(!/^\d/.test(v), `${q.id}: ${v}`);
  }
  const ledtradar = Array.from({ length: 16 }, (_, i) => text(id(`7.${470 + i}`).ledtrad));
  assert.equal(new Set(ledtradar).size, 16);
  for (const x of ['7.31', '7.84', '7.169', '7.170']) {
    const lt = id(x).spelDelar.map(d => text(d.ledtrad));
    assert.ok(new Set(lt).size > 1, x);
  }
  assert.notEqual(id('7.165').rättSvar, id('7.31').rättSvar[0]);
  nara(id('7.165').rättSvar, 5.5 * 520 + 1850); nara(id('7.478').rättSvar, 210 * 3.78);
  nara(id('7.19').rättSvar, 950 / 110); nara(id('7.532').rättSvar, 24 * 1.08 * 189 + 20 * 45);
  nara(id('7.162').rättSvar, 46 * 1.07 * 285 + 650);
});

test('sakerhetsmarginaler: rubriker, egna ledtrådar, hela delkort och exakta svar', () => {
  const omr = bank.filter(q => q.omr === 'sakerhetsmarginaler');
  assert.equal(omr.length, 43);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /andel som får användas|Säkerhetsfaktor: \\\(|Det som återstår<|Andel: \\\(|Metod: /, q.id);
    }
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.equal(d.kgInstruktion, undefined, q.id);
      assert.doesNotMatch(text(d.t), /Svara i /, q.id);
      assert.match(text(d.t).trim(), /^[A-ZÅÄÖ]/, q.id);
      assert.doesNotMatch(String(d.t || ''), /<p><p>/, q.id);
      assert.doesNotMatch(String(d.t || '').replace(/<[^>]+>/g, ' ').replace(/\\\(.*?\\\)/g, ''), /\d \d{3}(?!\d)/, q.id);
    }
    for (const d of q.spelDelar || []) assert.doesNotMatch(text(d.ledtrad), /Översätt situationen/, q.id);
    if (q.svarFormat === 'procent') assert.fail(`${q.id}: procent rättas som tal med %`);
  }
  // Alla fristående kort i 7.486–7.501 har egna ledtrådar.
  const lt = Array.from({ length: 16 }, (_, i) => text(id(`7.${486 + i}`).ledtrad));
  assert.equal(new Set(lt).size, 16);
  assert.notEqual(text(id('7.536').ledtrad), text(id('7.772').ledtrad));
  // Inga svar delas mellan korten (7.770–7.780 är låsta i ma1-omgang-f).
  const enkla = omr.filter(q => typeof q.rättSvar === 'number').map(q => Math.round(q.rättSvar * 1e6));
  assert.equal(new Set(enkla).size, enkla.length);
  nara(id('7.214').rättSvar, (1250 - 1000) / 1250 * 100); nara(id('7.221').rättSvar, 0.88 * 2500);
  nara(id('7.496').rättSvar, 0.9 * (2800 - 2050)); nara(id('7.32').rättSvar[2], 0.65 * 2500 / 9.82);
  nara(id('7.525').rättSvar, 2400 / 4 / 0.6); nara(id('7.220').rättSvar, 1120 / 0.8); assert.deepEqual(id('7.21').rättSvar, [4.8, 7.2, 12]);
  // Kostnadskorten 7.71 och 7.164 fick inte dubbla stycken.
  for (const x of ['7.71', '7.164']) assert.doesNotMatch(id(x).t, /<p><p>/);
});

test('yrkesformler: rubriker, hela formler, inga avrundningskrav och exakta svar', () => {
  const omr = bank.filter(q => q.omr === 'yrkesformler');
  assert.equal(omr.length, 49);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.match(s, /facit-svar/, q.id);
      assert.doesNotMatch(s, /Sätt in de kända värdena|Enhetsbyte: 1 km|Kontrollera ditt resonemang|m l u t|\d k r\b|2 m g/, q.id);
    }
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.doesNotMatch(String(d.kgInstruktion || ''), /Avrunda/, q.id);
      assert.doesNotMatch(text(d.t), /med (en|två) decimal|avrundad till|Svara i |full precision/, q.id);
      assert.doesNotMatch(String(d.t || ''), /<p>[^<]*<p>/, q.id);
    }
  }
  for (const x of ['7.33', '7.56']) {
    const kom = id(x).alternativ.filter(a => !a.ratt).map(a => a.kommentar);
    assert.equal(new Set(kom).size, kom.length, x);
  }
  assert.equal(new Set(id('7.73').spelDelar.map(d => text(d.ledtrad))).size, 3);
  nara(id('7.48').rättSvar, 1000 / 15); nara(id('7.49').rättSvar, 6 * 0.35 * 45 * 1.15);
  nara(id('7.59').rättSvar, Math.PI * 0.016 ** 2 * 12000); nara(id('7.61').rättSvar, Math.PI * 0.06 * 25 * 1.1 * 340);
  nara(id('7.73').rättSvar[2], 1.16 * 150 * 45 / 1000 * 2.1); nara(id('7.505').rättSvar, Math.PI * 0.05 ** 2);
  nara(id('7.793').rättSvar, 3100 / 230); nara(id('7.795').rättSvar[1], 1.875);
  assert.equal(id('7.88').alternativ.findIndex(a => a.ratt), 0);
});

test('yrkesverktyg: hela delkort, egna rubriker och ledtrådar, exakta svar', () => {
  const omr = bank.filter(q => q.omr === 'yrkesverktyg');
  assert.equal(omr.length, 38);
  for (const q of omr) {
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s || '')]) {
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Antal gånger pris per styck|Läs av instrumentet och räkna om|titta på första siffran/, q.id);
    }
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.match(text(d.t).trim(), /^[A-ZÅÄÖ]/, q.id);
      assert.doesNotMatch(text(d.t), /Svara i |med två decimaler/, q.id);
    }
    for (const d of q.spelDelar || []) assert.ok(new Set(q.spelDelar.map(x => text(x.ledtrad))).size === q.spelDelar.length, q.id);
    for (const a of q.alternativ || []) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length > 10, q.id);
  }
  const lt = ['7.519', '7.520', '7.521', '7.522'].map(x => text(id(x).ledtrad));
  assert.equal(new Set(lt).size, 4);
  assert.notEqual(text(id('7.519').t), text(id('7.197').t));
  assert.ok(id('7.519').alternativ.find(a => a.ratt).txt === 'Vinkelhake');
  for (const x of ['7.24', '7.113', '7.115']) assert.match(text(id(x).spelDelar.find(d => /A\./.test(text(d.t))).t), /A\..*B\..*C\..*D\./, x);
  assert.equal(id('7.34').tolerans, 1e-9);
  nara(id('7.518').rättSvar, 4.236 * 3.118); nara(id('7.542').rättSvar, 341); nara(id('7.201').rättSvar, 132);
  assert.deepEqual(id('7.113').spelDelar.map(d => d.miniräknare), [undefined, false, false]);
});

test('tal_rakneordning: rubriker i resonemang, egna ledtrådar och räkneordning i facit', () => {
  const omr = bank.filter(q => q.omr === 'tal_rakneordning');
  assert.equal(omr.length, 108);
  for (const x of ['0.274', '0.275', '0.277', '0.285', '0.286', '0.288', '0.289', '0.291', '0.861']) {
    assert.ok((id(x).s.match(/class="facit-rubrik"/g) || []).length >= 2, x);
  }
  for (const x of ['0.256', '0.269', '0.851']) {
    const q = id(x);
    assert.doesNotMatch(text(q.t) + (q.alternativ || []).map(a => a.txt + ' ' + (a.kommentar || '')).join(' '), /\b[Ee]leven\b/, x);
  }
  const lt = ['0.711', '0.712', '0.713', '0.714', '0.715', '0.716'].map(x => text(id(x).ledtrad));
  assert.equal(new Set(lt).size, 6);
  assert.equal(Number(id('0.711').rättSvar), 34);
  assert.equal(Number(id('0.712').rättSvar), 70);
  assert.equal(Number(id('0.713').rättSvar), 27);
  for (const x of ['0.1321', '0.1323', '0.1324', '0.1326', '0.1327', '0.1328']) {
    const r = (id(x).s.match(/<p class="facit-rubrik">.*?<\/p>/g) || []).map(text);
    assert.equal(new Set(r).size, r.length, x);
    for (const d of id(x).spelDelar || []) assert.ok(d.ledtrad, x);
  }
  const s = text(id('0.1323').s);
  assert.ok(s.indexOf('16 ÷ 4') < s.indexOf('9 + 4 − 6'), '0.1323');
});

test('negativa_tal: rubriker överallt, inga mallrubriker eller delade ledtrådar, smala rader', () => {
  const omr = bank.filter(q => q.omr === 'negativa_tal');
  assert.equal(omr.length, 120);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /facit-rubrik">(Räkna från vänster|Parentesen först|Räkna|Addera|Subtrahera|Multiplicera|Den andra potensen|Elevens fel)<\/p>/, q.id);
      assert.doesNotMatch(s, /\\qquad/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); assert.ok(k.trim(), q.id); lt.set(k, (lt.get(k) || []).concat(q.id)); }
    }
    assert.doesNotMatch(text(q.t), /Svara med|\bEleven\b/, q.id);
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  for (const x of ['0.1121', '0.1122', '0.1123']) assert.match(id(x).kgInstruktion, /Svara med/);
  assert.equal(id('0.407').rättSvar, -4); assert.equal(id('0.408').rättSvar, -3.5); assert.equal(id('0.408').svarEnhet, 'cm');
  assert.doesNotMatch(text(id('0.407').t), /hiss/); assert.doesNotMatch(text(id('0.408').t), /dykare/);
  assert.match(id('0.107').s, /Jonna/); assert.match(id('0.62').s, /Hugos fel/);
});

test('decimaltal_positionssystem: rubriker i alla steg, inga mallrubriker eller svarsinstruktioner i texten', () => {
  const omr = bank.filter(q => q.omr === 'decimaltal_positionssystem');
  assert.equal(omr.length, 100);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Positionssystemet: ental, tiondelar|Jämför siffra för siffra från vänster|flyttar kommat lika många steg|1 m³ = 1 000 l/, q.id);
      assert.doesNotMatch(text(d.t), /Svara (i|med|ja)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id)); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  for (const x of ['0.49', '0.61', '0.109']) for (const d of id(x).spelDelar) assert.match(d.kgInstruktion, /^Svara/, x);
  assert.match(id('0.103').t, /=3\{,\}7\\\)/);
  assert.match(text(id('0.896').s), /1,25/);
  assert.equal(id('0.1047').rättSvar, 0.707);
});

test('avrundning: rubriker i alla steg, inga mallrubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'avrundning');
  assert.equal(omr.length, 71);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /titta på första siffran som tas bort|>Jämför avstånden<|>Hitta närmaste|Använd nästa siffra för avrundningen|>Dividera<|>Räkna talen<|\bEleven\b/, q.id);
      assert.doesNotMatch(text(d.t), /Svara (i|med)|\bEleven\b/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id)); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  // 0.997 har en verklig avrundning: 0,125 · 67 = 8,375 ≈ 8,4 mg.
  nara(id('0.997').rättSvar, Math.round(0.125 * 67 * 10) / 10);
  assert.match(text(id('0.997').t), /67 kg/);
  assert.match(text(id('0.997').t), /avrundas till tiondels milligram/);
  // Provvarianterna behåller parallella frågor.
  for (const [x, tal] of [['0.1115', '6,4'], ['0.1116', '7,8'], ['0.1117', '2,76']]) assert.match(text(id(x).t), new RegExp(tal));
  assert.match(text(id('0.592').s), /7,45/);
});

test('overslag_grunder: rubriker i alla steg, inga mallrubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'overslag_grunder');
  assert.equal(omr.length, 65);
  const lt = new Map();
  for (const q of omr) {
    const s = q.s || '';
    assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
    assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
    assert.doesNotMatch(s, /Överslag: avrunda talen så att|Avrunda enligt instruktionen|Räkna med de avrundade talen|Beräkna ett överslag|\\qquad|Elevens svar/, q.id);
    assert.doesNotMatch(text(q.t), /Svara (i|med)/, q.id);
    const k = text(q.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id));
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  // 0.194 var en kopia av 0.732 (49 · 21).
  assert.equal(id('0.194').rättSvar, 40 * 20);
  assert.doesNotMatch(text(id('0.194').t), /49/);
  assert.match(text(id('0.919').s), /Wilmas svar/); assert.match(text(id('0.1008').s), /Jespers svar/);
});

test('enhetsbyten: rubriker i alla steg, inga mallrubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'enhetsbyten');
  assert.equal(omr.length, 149);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = (d.s || '').replace(/<ul>[\s\S]*?<\/ul>/g, '');
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Använd sambandet mellan enheterna|Omvandla talvärdet|Enhetsbyte: 1 km = 1 000 m|\\qquad|\b[Ee]levens?\b/, q.id);
      assert.doesNotMatch(text(d.t), /Svara (i|med)|\bhans\b|\bhon\b/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id)); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  // 0.746 och 0.748 var kopior av 0.1353 a (3,5 km) och 0.220 (2,4 h).
  assert.equal(id('0.746').rättSvar, 2.6 * 1000);
  assert.equal(id('0.748').rättSvar, Math.round(3.2 * 60));
  assert.match(text(id('0.568').s), /Emils/);
  assert.equal(id('0.572').rättSvar, 7.85);
});

test('tiopotenser_prefix: rubriker i alla steg, inga mallrubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'tiopotenser_prefix');
  assert.equal(omr.length, 76);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Från grundpotensform: \\\(10\^n\\\) flyttar kommat|Grundpotensform: \\\(a\\cdot10\^n\\\) med|så att det står en siffra före det|\\qquad/, q.id);
      assert.doesNotMatch(text(d.t), /Svara (i|med)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id)); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  // Felaktiga likheter: exponenten ändras åt andra hållet mot talfaktorn.
  for (const [x, svar] of [['0.653', /3\{,\}2\\cdot10\^7/], ['0.656', /8\\cdot10\^2/], ['0.659', /9\{,\}5\\cdot10\^\{-6\}/]]) {
    assert.match(id(x).alternativ.find(a => a.ratt).txt, svar, x);
    assert.match(id(x).s, svar, x);
  }
  assert.match(text(id('0.1151').t), /i minuter och sekunder, tar det/);
  assert.deepEqual(id('0.1151').rättSvar, [8, 19]);
});

test('prefix: rubriker i alla steg, inga mallrubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'prefix');
  assert.equal(omr.length, 96);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, />Använd sambandet mellan enheterna<|>Använd prefixets betydelse<|>Omvandla talvärdet<|>Omvandla det givna värdet<|>Skriv mängderna i samma enhet<|Prefix: kilo = 1 000|Alla tjocklekar i jämförelsen|Varje färdig del kräver enligt frågan|\\qquad/, q.id);
      assert.doesNotMatch(text(d.t), /Svara (i|med)|\bhan\b|\bhon\b/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id)); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  // Svaret säger vad som räknas, och felläsningarna visar kvoten mellan tiopotenserna.
  assert.match(text(id('0.663').s), /Som mest 14 lock/);
  assert.match(text(id('0.664').s), /Som mest 17 väggskivor/);
  assert.match(id('0.673').s, /\\frac\{10\^\{-3\}\}\{10\^\{-6\}\}=10\^\{3\}/);
  assert.match(text(id('0.683').s), /706/);
});

test('brakform: rubriker i alla steg, inga mallrubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'brakform');
  assert.equal(omr.length, 54);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Förläng eller förkorta: multiplicera|Skriv decimaltalet som tiondelar, hundradelar|Steg 1:|\\qquad|\bEleven\b|\\\[[^\]]*<(?!\/)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id)); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(id('0.1135').s, /\\frac\{40\}\{48\}\\lt\\frac\{41\}\{48\}/);
  assert.match(text(id('0.591').s), /Lösningen använder/);
});

test('brakrakning: rubriker i alla steg, inga mallrubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'brakrakning');
  assert.equal(omr.length, 135);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Förläng eller förkorta: multiplicera|Skriv bråken med gemensam nämnare(?: och räkna med täljarna)?<|Förkorta täljare och nämnare<|Skriv heltalet som ett bråk<|Steg \d:|\\qquad|\bEleven\b|\\\[[^\]]*<(?!\/)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id)); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.doesNotMatch(id('0.137').t, /återstår \./);
  assert.match(text(id('0.152').s), /Erik har räknat ut en produkt/);
  for (const [i, svar] of [['0.949', '\\frac14'], ['0.952', '\\frac14'], ['0.954', '\\frac9{10}']])
    assert.match(id(i).s, new RegExp('facit-svar"><strong>Svar:</strong> [^<]*' + svar.replace(/\\/g, '\\\\').replace(/[{}]/g, '\\$&')), i);
});

test('andelar: rubriker i alla steg, inga mallrubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'andelar');
  assert.equal(omr.length, 78);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Förläng eller förkorta: multiplicera|Kontrollera genom att beräkna delen igen|Steg \d:|\\qquad|\bEleven\b|\\\[[^\]]*<(?!\/)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id)); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.doesNotMatch(text(id('0.808').t), /Svara/);
  assert.equal(id('0.808').kgInstruktion, 'Svara Nora eller Sam.');
  assert.doesNotMatch(text(id('0.814').t), /Svara/);
  assert.doesNotMatch(id('0.812').t, /\bhan\b/);
});

test('forhallanden: rubriker i alla steg och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'forhallanden');
  assert.equal(omr.length, 63);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Steg \d:|\\qquad|\bEleven\b|\\\[[^\]]*<(?!\/)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id)); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(id('0.825').s, /\\tfrac\{15\}\{31\}/);
});

test('proportionalitet_grunder: rubriker i alla steg och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'proportionalitet_grunder');
  assert.equal(omr.length, 92);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Räkna först ut värdet för en enhet|Multiplicera med antalet|Enhetsbyte: 1 km|Avrunda först i slutsvaret|Steg \d:|\\qquad|\bEleven\b|\\\[[^\]]*<(?!\/)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id)); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(id('0.991').kgInstruktion, /två decimaler/);
  assert.match(text(id('0.992').t), /tom pool/);
});

test('algebraiska_uttryck: rubriker i alla steg och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'algebraiska_uttryck');
  assert.equal(omr.length, 66);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Ersätt variabeln med talet och räkna|facit-rubrik">\\\(3-2=1\\\)|Steg \d:|\\qquad|\bEleven\b|\\\[[^\]]*<(?!\/)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('multiplicera_uttryck: rubriker i alla steg och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'multiplicera_uttryck');
  assert.equal(omr.length, 108);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Multiplicera in faktorn i varje term i parentesen|Multiplicera varje term i den första parentesen med varje term i den andra|Samla variabeltermerna för sig och konstanterna för sig|Skriv kvadraten som en produkt|Kontrollera ditt resonemang|Ett minustecken framför en parentes byter tecken på alla termer i den\. Svar|Steg \d:|\\qquad|\bEleven\b|\\\[[^\]]*<(?!\/)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('faktorisering: rubriker i alla steg och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'faktorisering');
  assert.equal(omr.length, 95);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Kontroll: multiplicera in [^<]*Termerna|Kontrollera ditt resonemang|Steg \d:|\\qquad|\bEleven\b|\\\[[^\]]*<(?!\/)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('formler: rubriker i alla steg och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'formler');
  assert.equal(omr.length, 92);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Kontrollera ditt resonemang|Steg \d:|\\qquad|\bEleven\b|\\\[[^\]]*<(?!\/)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.doesNotMatch(text(id('1.446').t), /med en decimal/);
  assert.equal(id('1.446').kgInstruktion, 'Svara med en decimal.');
});

test('ekv_problemlosning: rubriker i alla steg, egna ledtrådar och könsneutral text', () => {
  const omr = bank.filter(q => q.omr === 'ekv_problemlosning');
  assert.equal(omr.length, 139);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|Hennes)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Kalla det okända talet x och ställ upp en ekvation|Gör samma sak i båda leden|class="facit-rubrik">Kontroll<|Kontrollera ditt resonemang|Steg \d:|\\qquad|\bEleven\b|\\\[[^\]]*<(?!\/)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  // Felsvaren i 1.1380 förklaras, inte bara räknas upp.
  for (const a of id('1.1380').alternativ) if (!a.ratt) assert.ok(a.kommentar.length > 25, a.txt);
});

test('intervall: inga råa olikhetstecken i formler, rubriker i alla steg och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'intervall');
  assert.equal(omr.length, 55);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      // \[1<x\le7\] tolkades som en tagg i webbläsaren, så formeln försvann.
      for (const m of s.matchAll(/\\\[(.*?)\\\]|\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1] || m[2] || '', /[<>]/, q.id);
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Olikhetstecken: < och >|Kontrollera ditt resonemang|Kontrollera att du|Steg \d:|\\qquad/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('linjara_olikheter: inga råa olikhetstecken i formler, inga mallrubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'linjara_olikheter');
  assert.equal(omr.length, 69);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      for (const m of s.matchAll(/\\\[(.*?)\\\]|\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1] || m[2] || '', /[<>]/, q.id);
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Gör samma sak i båda leden|Samla variabeltermerna för sig|Multiplicera in faktorn i varje term|Olikheter löses som ekvationer|Olikhetstecken: < och >|Kontrollera att du|Steg \d:|\\qquad/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('forenkla_uttryck: steglistor med egna rubriker, inga pronomen och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'forenkla_uttryck');
  assert.equal(omr.length, 129);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      for (const m of s.matchAll(/\\\[(.*?)\\\]|\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1] || m[2] || '', /[<>]/, q.id);
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Samla variabeltermerna för sig|Multiplicera in faktorn i varje term|Sätt ihop resultaten|Kontrollera ditt resonemang|\\qquad/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(bank.find(q => q.id === '1.1151').alternativ.map(a => a.txt).join(' '), /Moa skulle/);
});

test('ekv_brak: steglistor med egna rubriker, inga pronomen och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'ekv_brak');
  assert.equal(omr.length, 131);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      for (const m of s.matchAll(/\\\[(.*?)\\\]|\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1] || m[2] || '', /[<>]/, q.id);
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Multiplicera båda leden med nämnaren<|Gör samma sak i båda leden|Ersätt variabeln med talet|Förläng eller förkorta: multiplicera|Kalla det okända talet x och ställ upp|\\qquad/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(bank.find(q => q.id === '1.1362').alternativ.map(a => a.txt).join(' '), /Lova skulle ha multiplicerat med 4/);
});

test('linjara_ekvationer: steglistor med egna rubriker, inga pronomen och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'linjara_ekvationer');
  assert.equal(omr.length, 73);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      for (const m of s.matchAll(/\\\[(.*?)\\\]|\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1] || m[2] || '', /[<>]/, q.id);
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Gör samma sak i båda leden|Kalla det okända talet x och ställ upp|Multiplicera in faktorn i varje term|Kontrollera genom att sätta in lösningen|\\qquad|\\quad\\Rightarrow/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(bank.find(q => q.id === '1.200').alternativ.map(a => a.txt).join(' '), /Daniel har dividerat alla termer/);
});

test('ekv_parenteser: steglistor med egna rubriker, inga pronomen och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'ekv_parenteser');
  assert.equal(omr.length, 83);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      for (const m of s.matchAll(/\\\[(.*?)\\\]|\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1] || m[2] || '', /[<>]/, q.id);
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Gör samma sak i båda leden|Multiplicera in faktorn i varje term|Samla variabeltermerna för sig|Dela båda leden med talet framför parentesen|Ett minustecken framför en parentes byter tecken på alla|\\qquad/, q.id);
      if (q.id !== '1.116') assert.doesNotMatch(s, /\\quad\\Rightarrow/, q.id); // 1.116 är lärarens förebild och lämnas orörd
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('ekv_flera_variabeltermer: steglistor med egna rubriker, inga pronomen och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'ekv_flera_variabeltermer');
  assert.equal(omr.length, 60);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      for (const m of s.matchAll(/\\\[(.*?)\\\]|\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1] || m[2] || '', /[<>]/, q.id);
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Samla variabeltermerna för sig|Gör samma sak i båda leden|Multiplicera in faktorn i varje term|Kontrollera genom att sätta in lösningen|Kontrollera ditt resonemang|\\qquad|\\quad\\Rightarrow/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(bank.find(q => q.id === '1.1304').t, /Kalle ska lösa .* och börjar med att samla/);
});

test('monster_samband: steglistor med egna rubriker, hela formler och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'monster_samband');
  assert.equal(omr.length, 49);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      for (const m of s.matchAll(/\\\[(.*?)\\\]|\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1] || m[2] || '', /[<>]/, q.id);
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Se hur talen ändras från ett steg till nästa|Gör samma sak i båda leden|>Lös ekvationen<|\\qquad|\\Rightarrow|\(4\+3\(n-1\)=\)|\(2=1·2\)/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
    assert.doesNotMatch(text(q.ledtrad), /\(3n\+1\)|\(10a\+b\)/, q.id);
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('funktionsbegreppet (2.01–2.95, 8.02, 8.05): steglistor med egna rubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'funktionsbegreppet' && !(q.id.startsWith('2.') && Number(q.id.split('.')[1]) >= 226));
  assert.equal(omr.length, 32);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      for (const m of s.matchAll(/\\\[(.*?)\\\]|\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1] || m[2] || '', /[<>]/, q.id);
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Sätt in x-värdet i funktionsuttrycket|>(a\) |b\) |c\) )?Läs av i grafen<|>(a\) |b\) |c\) )?Läs av i tabellen<|\\qquad|\\quad\\Rightarrow/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(bank.find(q => q.id === '2.94').spelDelar[1].t, /Du kan använda att \\\(f\(x\)=-2x\+9\\\)/);
});

test('funktionsbegreppet (2.226–2.519): steglistor med egna rubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'funktionsbegreppet' && q.id.startsWith('2.') && Number(q.id.split('.')[1]) >= 226);
  assert.equal(omr.length, 74);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      for (const m of s.matchAll(/\\\[(.*?)\\\]|\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1] || m[2] || '', /[<>]/, q.id);
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Sätt in x-värdet i funktionsuttrycket|>Läs av i grafen<|>Läs av i tabellen<|Lös ekvationen grafiskt: läs av x|Metod:|\\qquad|\\quad\\Rightarrow/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(bank.find(q => q.id === '2.272').t, /Har Mira rätt\?/);
  assert.match(bank.find(q => q.id === '2.281').t, /Har Linnea rätt\?/);
  assert.match(bank.find(q => q.id === '2.274').spelDelar[1].t, /Du kan använda att \\\(f\(x\)=3x\+1\\\)/);
});

test('representationer (2.02–2.650, 6.10–6.82): steglistor med egna rubriker och egna ledtrådar', () => {
  const omr = bank.filter(q => q.omr === 'representationer' && (q.id.startsWith('6.') || Number(q.id.split('.')[1]) < 660));
  assert.equal(omr.length, 50);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens|[Ee]n elev)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      for (const m of s.matchAll(/\\\[(.*?)\\\]|\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1] || m[2] || '', /[<>]/, q.id);
      assert.ok((s.match(/<li>/g) || []).length > 0, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      assert.doesNotMatch(s, /Sätt in x-värdet i funktionsuttrycket|>Läs av i tabellen<|Lös ekvationen grafiskt: läs av x|<strong>Svar<\/strong>|Därför gäller<|\\qquad|\\quad\\Rightarrow/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(bank.find(q => q.id === '2.446').spelDelar[1].t, /Du kan använda att \\\(s\(t\)=40\+70t\\\)/);
});

test('representationer (2.660–2.752): rubriker och ledtrådar för just uppgiften', () => {
  const omr = bank.filter(q => q.omr === 'representationer' && q.id.startsWith('2.') && Number(q.id.split('.')[1]) >= 660 && Number(q.id.split('.')[1]) <= 752);
  assert.equal(omr.length, 79);
  const lt = new Map();
  const mall = /facit-rubrik">(Kontrollera talparen|Läs av två punkter på grafen|Läs av värdetabellen|Läs av koordinaterna|Läs av talparet|a\) Skriv formeln|b\) Beräkna värdena|c\) Rita grafen|a\) Bestäm två punkter på varje linje|b\) Läs av skärningspunkten|Tolka sambandet|Lös ekvationen|Läs av grafen|Kontrollera hela värdetabellen)</;
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.doesNotMatch(s, mall, q.id);
      assert.doesNotMatch(s, /-0[,)\\]/, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(bank.find(q => q.id === '2.719').s, /\\\(\(0,\\ 1\)\\\)/);
});

test('representationer (2.765–2.822): egna rubriker i ritningsuppgifterna och inga pronomen', () => {
  const omr = bank.filter(q => q.omr === 'representationer' && q.id.startsWith('2.') && Number(q.id.split('.')[1]) >= 765);
  assert.equal(omr.length, 58);
  assert.equal(bank.filter(q => q.omr === 'representationer').length, 187);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens|[Ee]n elev)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.doesNotMatch(s, /facit-rubrik">(Varje kolumn i tabellen är en punkt|Pricka in punkterna: först i sidled|Punkterna ligger på en rät linje, så dra|Kontrollera de andra formlerna|Pröva med talparen i tabellen|Läs av två punkter på grafen|Lös ekvationen|Kontrollera talparen)/, q.id);
      assert.doesNotMatch(s, /\\qquad|\\quad\\Rightarrow|\\ \\Rightarrow\\ /, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('definitionsmangd_vardemangd: steglistor med rubriker, egna ledtrådar och inga råa olikhetstecken', () => {
  const omr = bank.filter(q => q.omr === 'definitionsmangd_vardemangd');
  assert.equal(omr.length, 45);
  assert.ok(omr.filter(q => q.ändrad === 'kvalitetslyft fas 5 2026-12-16').length >= 44);
  const lt = new Map();
  for (const q of omr) {
    assert.doesNotMatch(JSON.stringify(q), /\b(han|hon|Han|Hon|hans|hennes|[Ee]leven|[Ee]levens|[Ee]n elev)\b/, q.id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.doesNotMatch(s, /Steg 1:|<strong>Svar<\/strong>|Definitionsmängd: de x-värden som får användas/, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, q.id);
      for (const m of s.matchAll(/\\\((.*?)\\\)|\\\[(.*?)\\\]/g)) assert.doesNotMatch((m[1] || m[2]).replace(/<[^>]*>/g, ''), /[<>]/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('grafisk_ekvationslosning (2.05–2.145): steglistor, formler som matematik och inga mallrader', () => {
  const ids = ['2.05', '2.27', '2.28', '2.52', '2.96', '2.97', '2.98', '2.99', '2.100', '2.101', '2.102', '2.103', '2.104',
    '2.105', '2.136', '2.137', '2.138', '2.139', '2.140', '2.141', '2.142', '2.143', '2.144', '2.145'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'grafisk_ekvationslosning', id);
    assert.equal(q.ändrad, 'kvalitetslyft fas 5 2026-12-16', id);
    const synlig = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/\\\(.*?\\\)/g, '');
    assert.doesNotMatch(synlig, /[a-z]\([a-z0-9 −-]+\) ?[=≥]|y = \d/, id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.doesNotMatch(s, /Kontrollera ditt resonemang|Lös ekvationen grafiskt: läs av|x-koordinaten i graferna skärningspunkt/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      for (const m of s.matchAll(/\\\((.*?)\\\)|\\\[(.*?)\\\]/g)) assert.doesNotMatch((m[1] || m[2]).replace(/<[^>]*>/g, ''), /[<>]/, id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || ''))); }
    }
    if (q.kurs.includes('1a')) assert.doesNotMatch(JSON.stringify(q), /funktionsvärde|funktionsuttryck|riktningskoefficient/, id);
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('grafisk_ekvationslosning (2.242–2.645, 6.12–6.72): egna ledtrådar i drillserien och inga dubbla kontrollrader', () => {
  const omr = bank.filter(q => q.omr === 'grafisk_ekvationslosning');
  assert.equal(omr.length, 68);
  assert.ok(omr.filter(q => q.ändrad === 'kvalitetslyft fas 5 2026-12-16').length >= 61);
  const lt = new Map();
  for (const q of omr) {
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.doesNotMatch(s, /Kontrollera ditt resonemang|Lös ekvationen grafiskt: läs av|läs av där grafen skär x-axeln|Gå längs den streckade linjen|<p>Kontroll: |\\Rightarrow|\\quad\\text\{eller\}/, q.id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, q.id);
      for (const m of s.matchAll(/\\\((.*?)\\\)|\\\[(.*?)\\\]/g)) assert.doesNotMatch((m[1] || m[2]).replace(/<[^>]*>/g, ''), /[<>]/, q.id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(q.id + (d.etikett || ''))); }
    }
    if (q.kurs.includes('1a')) assert.doesNotMatch(JSON.stringify(q), /funktionsvärde|funktionsuttryck|riktningskoefficient/, q.id);
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('linjara_funktioner (2.06–2.329): steglistor med rubriker och egna ledtrådar i delkorten', () => {
  const ids = ['2.06', '2.29', '2.30', '2.31', '2.106', '2.107', '2.108', '2.109', '2.110', '2.111', '2.112', '2.113', '2.114',
    '2.115', '2.146', '2.147', '2.148', '2.149', '2.150', '2.151', '2.152', '2.153', '2.154', '2.155', '2.236', '2.239', '2.243',
    '2.248', '2.254', '2.256', '2.259', '2.266', '2.320', '2.321', '2.322', '2.323', '2.324', '2.325', '2.326', '2.327', '2.328', '2.329'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'linjara_funktioner', id);
    assert.doesNotMatch(q.t, /\\qquad/, id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.doesNotMatch(s, /Steg 1:|Så läser du av det|\\qquad|\\quad\\Rightarrow/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || '')));
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('linjara_funktioner (2.409–2.764, 8.10): steglistor, egna ledtrådar för k och m och inget ”en elev”', () => {
  const ids = ['2.409', '2.410', '2.437', '2.438', '2.439', '2.440', '2.441', '2.442', '2.474', '2.475', '2.476', '2.477',
    '2.478', '2.479', '8.10', '2.733', '2.754', '2.759', '2.764'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'linjara_funktioner', id);
    assert.doesNotMatch(q.t, /[Ee]levens?\b|en elev\b/, id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.doesNotMatch(s, /Nyckelidé|Steg 1:|Slutsats:|<strong>Skilj|k = −|\\qquad|\\Rightarrow/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      for (const m of s.matchAll(/\\\((.*?)\\\)|\\\[(.*?)\\\]/g)) assert.doesNotMatch((m[1] || m[2]).replace(/<[^>]*>/g, ''), /[<>]/, id);
      const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || '')));
    }
    if (q.kurs.includes('1a')) assert.doesNotMatch(JSON.stringify(q), /funktionsvärde|funktionsuttryck|riktningskoefficient/, id);
  }
  assert.doesNotMatch(bank.find(x => x.id === '2.764').s, /b=-3|\+b\\\)/);
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('linjara_funktioner (2.823–2.842): inga mallrubriker och en egen ledtråd i varje uppgift', () => {
  const ids = Array.from({ length: 20 }, (_, i) => '2.' + (823 + i));
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'linjara_funktioner', id);
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /(^|[\s>])[kmxy](?=[\s-])/, id);
    assert.doesNotMatch(q.s, /facit-rubrik">(Jämför med \\\(y=kx\+m\\\)|Läs av k och m|Läs av där \\\(x=0\\\)|Hur mycket ändras y per steg åt höger\?)</, id);
    assert.equal((q.s.match(/<li>/g) || []).length, (q.s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
    const k = text(q.ledtrad); lt.set(k, (lt.get(k) || []).concat(id));
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('linjara_funktioner (2.843–2.858): egna facit och ledtrådar i varje delkort', () => {
  const ids = Array.from({ length: 16 }, (_, i) => '2.' + (843 + i));
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'linjara_funktioner', id);
    assert.equal(q.spelDelar.length, 3, id);
    for (const f of [q.t, q.spelIntro, ...q.spelDelar.map(d => d.t)]) {
      assert.doesNotMatch(f.replace(/<svg[\s\S]*?<\/svg>/g, ''), /(^|[\s>])[kmxy](?=[\s<?-])/, id);
    }
    for (const d of q.spelDelar) {
      assert.doesNotMatch(d.s, /facit-rubrik">(Talet framför \\\(x\\\) i \\\(y=kx\+m\\\)|\\\(m\\\) är \\\(y\\\) när \\\(x=0\\\)|Läs av där \\\(x=0\\\)|Hur mycket ändras y per steg åt höger\?|Lägg till \d|Dra bort \d)</, id + d.etikett);
      assert.equal((d.s.match(/<li>/g) || []).length, (d.s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + d.etikett));
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('linjara_funktioner (2.859–2.878): egna rubriker och ledtrådar i insättning, avläsning och prismodeller', () => {
  const ids = Array.from({ length: 20 }, (_, i) => '2.' + (859 + i));
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'linjara_funktioner', id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.doesNotMatch(d.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /(^|[\s>])[kmxy](?=[\s<?-])/, id);
      assert.doesNotMatch(d.s, /facit-rubrik">(Lägg till \d+|Dra bort \d+|Priset per timme|Den fasta delen av priset|Lägg till den fasta avgiften|Kostnaden för \d+ timmar|Läs av vid [^<]*|Läs av där [^<]*)</, id);
      assert.doesNotMatch(d.s, /1 timmar|\d\/\d/, id);
      assert.equal((d.s.match(/<li>/g) || []).length, (d.s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('rata_linjens_ekvation (2.07–2.165): steglistor med egna rubriker och ledtrådar', () => {
  const ids = ['2.07', '2.17', '2.32', '2.33', '2.45', '2.47', '2.49', '2.51', '2.116', '2.117', '2.118', '2.119', '2.120',
    '2.121', '2.122', '2.123', '2.124', '2.125', '2.156', '2.157', '2.158', '2.159', '2.160', '2.161', '2.162', '2.163',
    '2.164', '2.165'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'rata_linjens_ekvation', id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.match(s, /facit-svar/, id);
      assert.doesNotMatch(s, /Steg 1:|\\Rightarrow|\\quad|Räta linjens ekvation: \\\(y=kx\+m\\\), där|Sätt in x i linjens ekvation/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      for (const m of s.matchAll(/\\\((.*?)\\\)|\\\[(.*?)\\\]/g)) assert.doesNotMatch((m[1] || m[2]).replace(/<[^>]*>/g, ''), /[<>]|&[lg]t;/, id);
      assert.doesNotMatch(d.ledtrad || '', /&[lg]t;|formelbladet/, id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('rata_linjens_ekvation (2.176–2.485): steglistor, grafisk lösning i 2.212 och rättad decimal i 2.422', () => {
  const ids = ['2.176', '2.177', '2.178', '2.179', '2.180', '2.181', '2.182', '2.183', '2.184', '2.185', '2.206', '2.207',
    '2.208', '2.209', '2.210', '2.211', '2.212', '2.213', '2.214', '2.215', '2.421', '2.422', '2.423', '2.424', '2.447',
    '2.456', '2.457', '2.480', '2.481', '2.482', '2.483', '2.484', '2.485'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'rata_linjens_ekvation', id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.match(s, /facit-svar/, id);
      assert.doesNotMatch(s, /Steg 1:|Nyckelidé|Metod:|\\Rightarrow|\\quad|Räta linjens ekvation: \\\(y=kx\+m\\\), där/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      for (const m of s.matchAll(/\\\((.*?)\\\)|\\\[(.*?)\\\]/g)) assert.doesNotMatch((m[1] || m[2]).replace(/<[^>]*>/g, ''), /[<>]|&[lg]t;/, id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  const q212 = bank.find(x => x.id === '2.212');
  assert.equal(q212.geogebra, true);
  assert.match(q212.s, /<svg/);
  assert.doesNotMatch(bank.find(x => x.id === '2.422').s, /\(-0,5\)/);
});

test('bestamma_linjar_funktion (2.08–2.175): steglistor, grafisk lösning i 2.134 och 2.174, inga &lt; i 2.132', () => {
  const ids = ['2.08', '2.34', '2.35', '2.46', '2.48', '2.50', '2.55', '2.66', '2.68', '2.70', '2.126', '2.127', '2.128',
    '2.129', '2.130', '2.131', '2.132', '2.133', '2.134', '2.135', '2.166', '2.167', '2.168', '2.169', '2.170', '2.171',
    '2.172', '2.173', '2.174', '2.175'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'bestamma_linjar_funktion', id);
    if (q.kurs.includes('1a')) assert.doesNotMatch(q.t + q.s + q.ledtrad, /riktningskoefficient|funktionsvärde|funktionsuttryck/i, id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.match(s, /facit-svar/, id);
      assert.doesNotMatch(s, /Steg 1:|Nyckelidé|Metod:|\\Rightarrow|\\quad|formelbladets/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      for (const m of s.matchAll(/\\\((.*?)\\\)|\\\[(.*?)\\\]/g)) assert.doesNotMatch((m[1] || m[2]).replace(/<[^>]*>/g, ''), /[<>]|&[lg]t;/, id);
      assert.doesNotMatch(d.t || '', /\\qquad/, id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  for (const id of ['2.134', '2.174']) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.geogebra, true, id);
    assert.match(q.s, /<svg/, id);
  }
});

test('bestamma_linjar_funktion (2.216–2.491): steglistor, egna ledtrådar och förklarade flerval', () => {
  const ids = ['2.216', '2.217', '2.218', '2.219', '2.220', '2.221', '2.222', '2.223', '2.224', '2.225', '2.240', '2.251',
    '2.260', '2.265', '2.332', '2.333', '2.336', '2.338', '2.381', '2.382', '2.383', '2.384', '2.385', '2.386', '2.387',
    '2.388', '2.389', '2.390', '2.432', '2.433', '2.434', '2.435', '2.436', '2.444', '2.486', '2.487', '2.488', '2.489',
    '2.490', '2.491'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'bestamma_linjar_funktion', id);
    if (q.kurs.includes('1a')) assert.doesNotMatch(q.t + q.s + q.ledtrad, /riktningskoefficient|funktionsvärde|funktionsuttryck/i, id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.match(s, /facit-svar/, id);
      assert.doesNotMatch(s, /Steg 1:|Nyckelidé|Metod:|\\Rightarrow|\\quad|facit-metod/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      for (const m of s.matchAll(/\\\((.*?)\\\)|\\\[(.*?)\\\]/g)) assert.doesNotMatch((m[1] || m[2]).replace(/<[^>]*>/g, ''), /[<>]|&[lg]t;/, id);
      assert.doesNotMatch((d.t || '') + (d.ledtrad || ''), /\\qquad|&[lg]t;|(^|[\s>])[kmxy](?=[\s<?.,-])/, id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(bank.find(x => x.id === '2.488').s, /k=0\{,\}5\\\) och \\\(m=1\{,\}5/);
});

test('bestamma_linjar_funktion (2.549–2.763, 8.15): egna rubriker och ledtrådar, också i Ma1a-tabellerna', () => {
  const ids = ['2.549', '8.15', '2.620', '2.621', '2.622', '2.623', '2.624', '2.625', '2.626', '2.627', '2.628', '2.629',
    '2.630', '2.631', '2.651', '2.652', '2.653', '2.654', '2.655', '2.665', '2.673', '2.678', '2.684', '2.687', '2.708',
    '2.737', '2.742', '2.743', '2.744', '2.746', '2.748', '2.751', '2.753', '2.755', '2.756', '2.757', '2.758', '2.760',
    '2.761', '2.762', '2.763'];
  const lt = new Map(), rub = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'bestamma_linjar_funktion', id);
    assert.match(q.s, /facit-rubrik/, id);
    assert.match(q.s, /<strong>Svar:<\/strong>/, id);
    assert.doesNotMatch(q.s, /Steg 1:|\\Rightarrow|\\Leftrightarrow|\\quad|Räta linjens ekvation: \\\(y=kx\+m\\\), där|Jämför två kolumner|Bestäm värdet då/, id);
    assert.equal((q.s.match(/<li>/g) || []).length, (q.s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
    assert.doesNotMatch(q.t + q.ledtrad, /\bHon\b|\bhan\b/, id);
    for (const m of q.s.matchAll(/facit-rubrik">(.*?)<\/p>/g)) rub.set(m[1], (rub.get(m[1]) || []).concat(id));
    const k = text(q.ledtrad); lt.set(k, (lt.get(k) || []).concat(id));
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  const tab = ['2.665', '2.673', '2.678', '2.684', '2.687', '2.737', '2.742'];
  for (const [r, v] of rub) assert.ok(v.filter(id => tab.includes(id)).length <= 2, `${v}: ${r}`);
});

test('exponentialfunktioner (2.09–2.375): egna rubriker, egna ledtrådar i delkorten och inga råa olikhetstecken', () => {
  const ids = ['2.09', '2.36', '2.37', '2.38', '2.39', '2.186', '2.187', '2.188', '2.189', '2.190', '2.191', '2.192',
    '2.193', '2.237', '2.241', '2.249', '2.253', '2.264', '2.366', '2.367', '2.368', '2.369', '2.370', '2.371', '2.372',
    '2.373', '2.374', '2.375'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'exponentialfunktioner', id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.doesNotMatch(s, /Förändringsfaktor: \\\(a=1\+|Exponentialfunktion: \\\(y=C\\cdot a\^x\\\), där|\\Rightarrow|\\quad/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      for (const m of ((d.t || '') + s).matchAll(/\\\((.*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]|&[lg]t;/, id);
      assert.doesNotMatch(d.t || '', /Svara avrundat|\bhan\b/, id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.equal(bank.find(x => x.id === '2.193').spelDelar[2].kgInstruktion, 'Avrunda till hela tusental kronor.');
  assert.match(bank.find(x => x.id === '2.237').s, /GeoGebra/);
});

test('exponentialfunktioner (2.401–2.547): steglistor, egna ledtrådar och avrundningskrav i kgInstruktion', () => {
  const ids = ['2.401', '2.402', '2.403', '2.404', '2.405', '2.406', '2.411', '2.412', '2.417', '2.418', '2.419', '2.420',
    '2.449', '2.450', '2.451', '2.452', '2.453', '2.520', '2.521', '2.522', '2.523', '2.524', '2.525', '2.547'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'exponentialfunktioner', id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.doesNotMatch(s, /Nyckelidé|Steg 1:|\\Rightarrow|\\qquad|Exponentialfunktion: \\\(y=C\\cdot a\^x\\\), där|Förändringsfaktor: \\\(a=1\+/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      assert.doesNotMatch((d.t || '') + (d.ledtrad || ''), /I y = C · aˣ|decimaler|(^|[\s>])[txy](?=[\s<?.,=])/, id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.equal(bank.find(x => x.id === '2.453').kgInstruktion, 'Avrunda till tre decimaler.');
  const k547 = bank.find(x => x.id === '2.547');
  assert.equal(k547.kgInstruktion, 'Avrunda till en decimal.');
  assert.equal(k547.svarEnhet, 'h');
  assert.doesNotMatch(k547.s, /2\^\{1\/3\}/);
  assert.doesNotMatch(bank.find(x => x.id === '2.453').s, /sqrt\[4\]/);
});

test('potensfunktioner (2.10–2.365): rubriker för varje uppgift, svarsrad och egna ledtrådar i delkorten', () => {
  const ids = ['2.10', '2.40', '2.41', '2.42', '2.194', '2.195', '2.196', '2.197', '2.198', '2.199', '2.350', '2.351',
    '2.352', '2.353', '2.354', '2.355', '2.356', '2.357', '2.358', '2.359', '2.360', '2.361', '2.362', '2.363', '2.364',
    '2.365'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'potensfunktioner', id);
    assert.match(q.s, /<strong>Svar:<\/strong>/, id);
    assert.doesNotMatch(q.t, /(^|[\s>])[xy](?=[\s<?.,-])/, id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.doesNotMatch(s, /Nyckelidé|Steg 1:|\\Rightarrow|\\qquad|\\quad|Eleven|Sätt in x-värdet i funktionsuttrycket|Gör samma sak i båda leden|Sätt in punkten<|När \\\(x\\\) multipliceras med \\\(t\\\)/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.ok(bank.find(x => x.id === '2.199').s.indexOf('Kontroll') < bank.find(x => x.id === '2.199').s.indexOf('Svar:'));
});

test('potensfunktioner (2.407–2.611): rubriker för varje uppgift, svarsrad, egna ledtrådar och tydligare frågor', () => {
  const ids = ['2.407', '2.408', '2.413', '2.414', '2.415', '2.416', '2.454', '2.455', '2.526', '2.527', '2.528', '2.529',
    '2.530', '2.531', '2.545', '2.546', '2.601', '2.602', '2.603', '2.604', '2.605', '2.606', '2.607', '2.608', '2.609',
    '2.610', '2.611'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'potensfunktioner', id);
    assert.match(q.s, /<strong>Svar:<\/strong>/, id);
    assert.match(q.s, /facit-rubrik/, id);
    assert.doesNotMatch(q.s, /Nyckelidé|Steg 1:|\\Rightarrow|\\quad|Sätt in x-värdet i funktionsuttrycket|Gör samma sak i båda leden|När \\\(x\\\) multipliceras med \\\(t\\\)|[^{]\d,\d\d?\]/, id);
    assert.equal((q.s.match(/<li>/g) || []).length, (q.s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /(^|[\s>])[axyr](?=[\s<?.,-])|ursprungliga värdet på/, id);
    const k = text(q.ledtrad); lt.set(k, (lt.get(k) || []).concat(id));
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(bank.find(x => x.id === '2.413').t, /För ett visst \\\(x\\\)-värde är \\\(y=20\\\)/);
});

test('jamfora_modeller (2.11–2.349): rubriker, svarsrad, egna ledtrådar i delkorten och \\gt i formlerna', () => {
  const ids = ['2.11', '2.43', '2.44', '2.53', '2.200', '2.201', '2.202', '2.203', '2.204', '2.205', '2.244', '2.257',
    '2.340', '2.341', '2.342', '2.343', '2.344', '2.345', '2.346', '2.347', '2.348', '2.349'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'jamfora_modeller', id);
    assert.match(q.s, /<strong>Svar:<\/strong>/, id);
    assert.doesNotMatch(q.t + JSON.stringify(q.alternativ || []), /\\\([^)]*&[lg]t;/, id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.doesNotMatch(s, /Steg 1:|\\Rightarrow|\\qquad|\\propto|&[lg]t;/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
  assert.match(bank.find(x => x.id === '2.200').s, /<table class="data">/);
});

test('jamfora_modeller (2.532–2.544, 6.06–6.41): egna ledtrådar, inga enheter i formlerna och inget ord extrapolera', () => {
  const ids = ['2.532', '2.533', '2.534', '2.535', '2.536', '2.537', '2.538', '2.539', '2.540', '2.541', '2.542', '2.543',
    '2.544', '6.06', '6.07', '6.25', '6.26', '6.27', '6.41'];
  const lt = new Map();
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'jamfora_modeller', id);
    assert.match(q.s, /<strong>Svar:<\/strong>/, id);
    assert.doesNotMatch(JSON.stringify(q), /extrapol|interpol/i, id);
    assert.doesNotMatch(q.t, /(^|[\s>])[xy](?=[\s<?.,=-])/, id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.doesNotMatch(s, /\\Rightarrow|\\qquad|facit-metod| k r\\\]/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
      if (d !== q || !q.spelDelar) { const k = text(d.ledtrad); lt.set(k, (lt.get(k) || []).concat(id + (d.etikett || ''))); }
    }
  }
  for (const [k, v] of lt) assert.equal(v.length, 1, `${v}: ${k}`);
});

test('jamfora_modeller (6.53–6.140, 8.19): rubriker och svarsrad, grafisk lösning i 6.88 och inget ord extrapolera', () => {
  const ids = ['6.53', '6.54', '6.55', '6.56', '6.57', '6.58', '6.59', '6.60', '6.61', '6.62', '6.83', '6.84', '6.85',
    '6.86', '6.87', '6.88', '6.89', '6.90', '6.91', '6.92', '6.133', '6.140', '8.19'];
  for (const id of ids) {
    const q = bank.find(x => x.id === id);
    assert.equal(q.omr, 'jamfora_modeller', id);
    assert.match(q.s, /<strong>Svar:<\/strong>/, id);
    assert.doesNotMatch(JSON.stringify(q), /extrapol|interpol/i, id);
    if (q.kurs.includes('1a')) assert.doesNotMatch(q.t + q.s + q.ledtrad, /riktningskoefficient|funktionsvärde|funktionsuttryck/i, id);
    for (const d of [q, ...(q.spelDelar || [])]) {
      const s = d.s || '';
      assert.match(s, /facit-rubrik/, id);
      assert.doesNotMatch(s, /\\Rightarrow|\\qquad|&[lg]t;/, id);
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, id);
    }
  }
  const q88 = bank.find(x => x.id === '6.88');
  assert.match(q88.s, /<svg/);
  assert.match(q88.s, /pq-formeln/);
  assert.equal(q88.geogebra, true);
  assert.match(bank.find(x => x.id === '8.19').t, /<table class="data">/);
});

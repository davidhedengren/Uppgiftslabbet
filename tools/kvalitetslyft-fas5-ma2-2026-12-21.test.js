'use strict';
// Kvalitetslyftet fas 5 i Ma2c (2026-12-21). Logg: agent/KVALITETSLYFT_FAS5_MA2_2026-12-21.md.
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgifterma2.js'), 'utf8'), c);
const bank = JSON.parse(JSON.stringify(c.window.BANKMA2));
const id = x => bank.find(q => q.id === x);
const utanSvg = h => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, '');

// Gemensamma krav på ett granskat facit: rubrik i varje steg, svarsrad och inga ⇒-kedjor eller \[…\]. med punkt.
function granskat(q) {
  for (const d of [q, ...(q.spelDelar || [])]) {
    const s = d.s || '';
    assert.match(s, /<strong>Svar:<\/strong>/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\Leftrightarrow|\\qquad|&[lg]t;|\\\]\.<\/div>/, q.id);
    assert.equal((s.match(/<li>/g) || []).length, (s.match(/<li><p class="facit-rubrik">/g) || []).length, q.id);
  }
  for (const d of q.spelDelar || []) assert.ok(d.ledtrad && d.ledtrad.length > 10, `${q.id}${d.etikett} saknar ledtråd`);
}

test('rata_linjens_ekvation (1.10–1.349): rubriker, egna ledtrådar och delfacit som inte avslöjar nästa del', () => {
  const ids = ['1.10', '1.17', '1.18', '1.54', '1.57', '1.58', '1.66', '1.71', '1.73', '1.90', '1.102', '1.103',
    '1.113', '1.132', '1.197', '1.316', '1.317', '1.347', '1.348', '1.349'];
  const generisk = 'Utgå från vad riktningskoefficienten och skärningen med y-axeln berättar om linjen.';
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'rata_linjens_ekvation', x);
    granskat(q);
    assert.ok(!q.ledtrad.includes(generisk), x);
    assert.doesNotMatch(utanSvg(q.t), /&[lg]t;/, x);
  }
  // Delfacit a) läser inte av punkten där linjen skär y-axeln, eftersom det är svaret på b).
  assert.doesNotMatch(id('1.18').spelDelar[0].s, /\(0,4\)/);
  assert.doesNotMatch(id('1.57').spelDelar[0].s, /\(0,-2\)/);
  assert.doesNotMatch(id('1.103').spelDelar[0].s, /\(0,3\)/);
  // Linjen i 1.10 heter L, inte m.
  assert.match(id('1.10').t, />L<\/text>/);
  assert.doesNotMatch(id('1.10').t, />m<\/text>/);
  // Flervalet 1.66 har en egen kommentar till varje fel graf.
  const kom = id('1.66').alternativ.filter(a => !a.ratt).map(a => a.kommentar);
  assert.equal(new Set(kom).size, 3);
  // Svaren är oförändrade.
  assert.deepEqual(id('1.18').rättSvar, [-2, 4, 2]);
  assert.equal(id('1.17').rättSvar, '1/2');
  assert.ok(Math.abs(id('1.349').rättSvar + 2 / 3) < 1e-12);
});

test('rata_linjens_ekvation (1.708–1.1162): steglista i 1.708–1.713, inga ⇒-kedjor och ledtrådar med formler', () => {
  const ids = ['1.708', '1.709', '1.710', '1.711', '1.712', '1.713'];
  for (let n = 1076; n <= 1089; n++) ids.push(`1.${n}`);
  for (let n = 1153; n <= 1162; n++) ids.push(`1.${n}`);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'rata_linjens_ekvation', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">Lös ut [xa]</, x);
    assert.doesNotMatch(q.ledtrad, /[xy] = /, x);
  }
  assert.equal(id('1.708').rättSvar, -0.5);
  assert.deepEqual(id('1.1153').rättSvar, [3, 4]);
  assert.equal(id('1.1160').rättSvar, 12);
});

test('rata_linjens_ekvation (1.1369–1.1432): en formelrad per steg, rubriker för uppgiften och ledtrådar med formler', () => {
  const GENERISK = /^(Räkna|Lös ut.{0,12}|Kontroll|Beräkna|Förenkla|Lös ekvationen)$/;
  for (let n = 1369; n <= 1432; n++) {
    const q = id(`1.${n}`);
    assert.equal(q.omr, 'rata_linjens_ekvation', q.id);
    granskat(q);
    for (const m of q.s.matchAll(/facit-rubrik">([\s\S]*?)<\/p>/g)) assert.doesNotMatch(m[1].trim(), GENERISK, q.id);
    assert.doesNotMatch(q.ledtrad.replace(/\\\(.*?\\\)/g, ''), /\b[xy] = |\b[xy] [+−]/, q.id);
  }
  // Ma2-undantaget i FACITMALL: pq-formeln med normalform, p och q.
  for (const x of ['1.1399', '1.1400', '1.1430', '1.1432']) assert.match(id(x).s, /\\\(p=[^)]*\\\) och \\\(q=/, x);
  // De redan levererade 1.90, 1.317 och 1.349 har inte heller en ensam rubrik ”Kontroll”.
  for (const x of ['1.90', '1.317', '1.349']) assert.doesNotMatch(id(x).s, /facit-rubrik">Kontroll<\/p>/, x);
  assert.deepEqual(id('1.1430').rättSvar, [-2, 3]);
  assert.deepEqual(id('1.1432').rättSvar, [-1, -0.25]);
  assert.equal(id('1.1397').rättSvar, 132);
});

test('linjara_representationer (1.12–1.689): rubriker, egna ledtrådar och pq-formeln i 1.233', () => {
  const ids = ['1.12', '1.13', '1.15', '1.55', '1.76', '1.104', '1.112', '1.123', '1.207', '1.216', '1.232', '1.233',
    '1.234', '1.265', '1.266', '1.267', '1.340', '1.684', '1.685', '1.686', '1.687', '1.688', '1.689'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'linjara_representationer', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.ledtrad, /proportionell mot förändringen/, x);
  }
  assert.match(id('1.233').s, /pq-formeln/);
  // Delfacit a) räknar inte ut k, som är en del av svaret på b).
  assert.doesNotMatch(id('1.104').spelDelar[0].s, /k=/);
  assert.doesNotMatch(id('1.123').spelDelar[0].s, /k=/);
  assert.deepEqual(id('1.12').rättSvar, ['f(x)=-2x+5', -11]);
  assert.deepEqual(id('1.340').rättSvar, [7, 26]);
});

test('linjara_representationer (1.1048–1.1240): rubriker, inga ⇒-kedjor och matematik i ledtrådarna', () => {
  const ids = ['1.1048', '1.1049', '1.1050', '1.1051', '1.1052', '1.1053', '1.1054', '1.1055', '1.1056', '1.1057',
    '1.1058', '1.1059', '1.1060', '1.1132', '1.1134', '1.1135', '1.1136', '1.1137', '1.1138', '1.1139', '1.1140',
    '1.1141', '1.1235', '1.1236', '1.1237', '1.1238', '1.1239', '1.1240'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'linjara_representationer', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /gathered/, x);
    assert.doesNotMatch(q.ledtrad.replace(/\\\(.*?\\\)/g, ''), /\b[xy] = |\bx-värdet i stället för x\b/, x);
  }
  assert.match(id('1.1132').s, /Riktningskoefficienten: \\\(k=/);
  assert.equal(id('1.1048').rättSvar, 'y=3x+5');
  assert.equal(id('1.1235').rättSvar, 8.5);
  assert.deepEqual(id('1.1237').rättSvar, [360, 140]);
  assert.deepEqual(id('1.1238').rättSvar, [27, 9]);
  assert.equal(id('1.1240').rättSvar, 3.6);
});

test('linjara_representationer (1.1529–1.1560): inga ⇒-kedjor, specifika rubriker och namn i stället för hon', () => {
  for (let n = 1529; n <= 1560; n++) {
    const q = id(`1.${n}`);
    assert.equal(q.omr, 'linjara_representationer', q.id);
    granskat(q);
    assert.doesNotMatch(q.s, /facit-rubrik">(Kontroll|Formeln|Lös ekvationen|Sätt in värdena|Läs av två punkter)<\/p>/, q.id);
    assert.doesNotMatch(q.ledtrad.replace(/\\\(.*?\\\)/g, ''), /\b[xyt] = /, q.id);
  }
  assert.doesNotMatch(id('1.1540').t + id('1.1540').s + id('1.1554').t, /\bhon\b|\bHon\b/);
  assert.equal(id('1.1540').rättSvar, 15);
  assert.equal(id('1.1554').rättSvar, 130);
  assert.equal(id('1.1559').rättSvar, 8);
  assert.deepEqual(id('1.1560').rättSvar, [1.2, 72]);
});

test('bestamma_linjara_funktioner (1.11–1.707): rubriker, egna ledtrådar och pq-formeln i 1.11', () => {
  const ids = ['1.11', '1.14', '1.16', '1.19', '1.56', '1.72', '1.82', '1.87', '1.105', '1.114', '1.124', '1.138',
    '1.144', '1.193', '1.202', '1.261', '1.262', '1.263', '1.264', '1.702', '1.703', '1.704', '1.705', '1.706', '1.707'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'bestamma_linjara_funktioner', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\\]\.|\(\d+-\(?-?\d+\)?\)\/\(/, x);
    assert.doesNotMatch(q.ledtrad, /Skriv linjen som y=kx\+m/, x);
  }
  assert.match(id('1.11').s, /pq-formeln/);
  assert.match(id('1.11').s, /<svg/);
  assert.deepEqual(id('1.11').rättSvar, ['\\(y=-10x+30\\)', '\\(y=-2,5x+15\\)']);
  assert.equal(id('1.193').rättSvar, '\\(a=2\\)');
  assert.deepEqual(id('1.702').rättSvar, [22, 11]);
  assert.equal(id('1.707').rättSvar, 6);
});

test('bestamma_linjara_funktioner (1.1061–1.1152): rubriker, inga ⇒-kedjor och matematik i ledtrådarna', () => {
  const ids = [];
  for (let n = 1061; n <= 1075; n++) ids.push(`1.${n}`);
  for (let n = 1142; n <= 1152; n++) ids.push(`1.${n}`);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'bestamma_linjara_funktioner', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /gathered|för att få m</, x);
    assert.doesNotMatch(q.ledtrad.replace(/\\\(.*?\\\)/g, ''), /(?<![\wåäöÅÄÖ])(?<!\d )[kmxy](?![\wåäöÅÄÖ–-])/, x);
  }
  assert.equal(id('1.1067').rättSvar, 70);
  assert.equal(id('1.1148').rättSvar, 9);
  assert.equal(id('1.1150').rättSvar, 1.25);
  assert.equal(id('1.1151').rättSvar, 'f(x)=4x-1');
});

test('bestamma_linjara_funktioner (1.1497–1.1528): inga ⇒-kedjor, specifika rubriker och matematik i ledtrådarna', () => {
  for (let n = 1497; n <= 1528; n++) {
    const q = id(`1.${n}`);
    assert.equal(q.omr, 'bestamma_linjara_funktioner', q.id);
    granskat(q);
    assert.doesNotMatch(q.s, /facit-rubrik">(Kontroll|Tolkning|Skriv funktionen|Lös ut \\\([kma]\\\))<\/p>/, q.id);
    assert.doesNotMatch(q.ledtrad.replace(/\\\(.*?\\\)/g, ''), /(?<![\wåäöÅÄÖ])(?<!\d )[kmxy](?![\wåäöÅÄÖ–-])| = /, q.id);
  }
  assert.equal(id('1.1520').rättSvar, 575);
  assert.equal(id('1.1524').rättSvar, -1.5);
  assert.equal(id('1.1526').rättSvar, 3.5);
  assert.equal(id('1.1528').rättSvar, 'y=0.5x+4');
});

test('linjara_ekvationssystem (1.25–1.351): rubriker, hela lösningar och egna ledtrådar', () => {
  const ids = ['1.25', '1.29', '1.30', '1.59', '1.79', '1.92', '1.108', '1.127', '1.140', '1.198', '1.257', '1.258',
    '1.259', '1.260', '1.279', '1.281', '1.282', '1.283', '1.284', '1.306', '1.335', '1.351'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'linjara_ekvationssystem', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\iff|Eliminera en variabel och lös sedan|eleven har rätt/, x);
    assert.doesNotMatch(q.ledtrad, /Försök få bort en av variablerna|Välj en metod som gör att en obekant/, x);
  }
  for (const x of ['1.281', '1.282', '1.283', '1.284']) assert.match(id(x).s, /Kontroll i/, x);
  assert.deepEqual(id('1.306').rättSvar, ['28', '45', '7']);
  assert.deepEqual(id('1.351').rättSvar, [25 / 3, 12.5]);
  assert.deepEqual(id('1.284').rättSvar, [3, 5]);
});

test('linjara_ekvationssystem (1.696–1.1199): rubriker för just uppgiften och inga ⇒-kedjor', () => {
  const ids = ['1.696', '1.697', '1.698', '1.699', '1.700', '1.701', '1.1191', '1.1192', '1.1193', '1.1194', '1.1195',
    '1.1196', '1.1197', '1.1198', '1.1199'];
  for (let n = 936; n <= 950; n++) ids.push(`1.${n}`);
  const MALL = /facit-rubrik">(Kontroll|Sätt in värdet i en av ekvationerna|Kontrollera genom att sätta in värdena i båda ekvationerna|Ställ upp ett ekvationssystem med en obekant för varje okänd storhet)<\/p>/;
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'linjara_ekvationssystem', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, MALL, x);
    assert.doesNotMatch(q.s, /gathered/, x);
  }
  assert.doesNotMatch(id('1.698').t, /\b[Hh]on\b|kemist/);
  assert.deepEqual(id('1.698').rättSvar, [10, 10]);
  assert.deepEqual(id('1.1191').rättSvar, [3.6, 5.2]);
  assert.deepEqual(id('1.1198').rättSvar, [9, 8]);
});

test('linjara_ekvationssystem (1.1561–1.1592): kontroller med värden, inga ⇒-kedjor, ledtrådar med matematik', () => {
  for (let n = 1561; n <= 1592; n++) {
    const x = `1.${n}`;
    const q = id(x);
    assert.equal(q.omr, 'linjara_ekvationssystem', x);
    if (x === '1.1568') continue;
    granskat(q);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">(Kontroll|Slutsats|Lösningen|Kontroll: sätt in \\\(x\\\) och \\\(y\\\) i båda ekvationerna)<\/p>/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy] =|[xy]-term/, x);
  }
  assert.doesNotMatch(id('1.1581').t, /\bhon\b/);
  assert.doesNotMatch(id('1.1588').t, /(?<![\wåäöÅÄÖ])(hon|han)(?![\wåäöÅÄÖ])/);
  assert.deepEqual(id('1.1584').rättSvar, [6, 4]);
  assert.deepEqual(id('1.1590').rättSvar, [1.5, 3.5]);
  assert.deepEqual(id('1.1592').rättSvar, [70, 50]);
});

test('substitutionsmetoden (1.26–1.341): steglistor med insättningen i rubriken, ingen gammal mall', () => {
  const ids = ['1.26', '1.60', '1.109', '1.151', '1.152', '1.153', '1.154', '1.155', '1.156', '1.177', '1.178', '1.179',
    '1.180', '1.181', '1.182', '1.183', '1.184', '1.235', '1.236', '1.273', '1.274', '1.318', '1.319', '1.320', '1.327',
    '1.328', '1.341'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'substitutionsmetoden', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /Efter insättning och förenkling|Sätt in det uttrycket i den andra|\\Rightarrow|\\Leftrightarrow|\\boxed/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy]-(värde|term)/, x);
  }
  assert.match(id('1.341').s, /pq-formeln med \\\(p=-6\\\)/);
  assert.doesNotMatch(id('1.153').s, /[Ee]leven/);
  assert.deepEqual(id('1.60').rättSvar, ['1', 'nej']);
  assert.deepEqual(id('1.235').rättSvar, ['\\frac{17}{9}', '- \\frac{7}{9}']);
  assert.deepEqual(id('1.154').rättSvar, ['5', '-3']);
});

test('substitutionsmetoden (1.900–1.1214): rubriken säger vad som sätts in var, inga mallrubriker', () => {
  const ids = ['1.1208', '1.1209', '1.1210', '1.1211', '1.1212', '1.1213', '1.1214'];
  for (let n = 900; n <= 917; n++) ids.push(`1.${n}`);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'substitutionsmetoden', x);
    granskat(q);
    assert.doesNotMatch(q.s, /sätt in uttrycket för den ena variabeln|Sätt in värdet i en av ekvationerna|\\Rightarrow|aligned/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy] = |[xy]-term|\b2x från/, x);
  }
  assert.doesNotMatch(id('1.904').t, /får hon/);
  assert.ok(id('1.1213').alternativ.some((a) => a.txt === 'Lisa har räknat fel'));
  assert.deepEqual(id('1.1210').rättSvar, [2, -1]);
  assert.deepEqual(id('1.1212').rättSvar, [3, 7]);
});

test('substitutionsmetoden (1.1593–1.1624): inga mallrubriker eller ⇒-kedjor, pq med p och q, namn i stället för han/hon', () => {
  for (let n = 1593; n <= 1624; n++) {
    const x = `1.${n}`;
    const q = id(x);
    assert.equal(q.omr, 'substitutionsmetoden', x);
    granskat(q);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">(Kontroll|Tolkning|Lös ekvationen|Theos fel|Med linjer|Sätt in \\\(x=-?\d+\\\)|Kontroll: sätt in \\\(x\\\) och \\\(y\\\) i båda ekvationerna)<\/p>/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy] = |[xy]-term|(?<![\wåäöÅÄÖ\\(])[xy] är/, x);
    assert.doesNotMatch(q.t, /(?<![\wåäöÅÄÖ])(han|hon)(?![\wåäöÅÄÖ])/, x);
  }
  for (const x of ['1.1615', '1.1623', '1.1624']) assert.match(id(x).s, /pq-formeln med \\\(p=/, x);
  assert.deepEqual(id('1.1623').rättSvar, [-3, 4]);
  assert.equal(id('1.1624').rättSvar, 6);
  assert.deepEqual(id('1.1622').rättSvar, [27, 11]);
});

test('additionsmetoden (1.27–1.352): steglistor med vad som adderas, inga mallrader eller ⇒-kedjor', () => {
  const ids = ['1.27', '1.61', '1.110', '1.145', '1.146', '1.147', '1.148', '1.149', '1.150', '1.169', '1.170', '1.171',
    '1.172', '1.173', '1.174', '1.175', '1.176', '1.195', '1.237', '1.238', '1.275', '1.276', '1.308', '1.334', '1.352'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'additionsmetoden', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|Insättning ger|y-termerna tar då ut varandra|\(\d+\)x=/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy]-(term|koeff)|Låt x /, x);
  }
  assert.match(id('1.61').s, /pq-formeln med \\\(p=-1\\\)/);
  assert.deepEqual(id('1.61').rättSvar, ['-2', '3']);
  assert.deepEqual(id('1.147').rättSvar, ['53/19', '37/19']);
  assert.deepEqual(id('1.238').rättSvar, ['2', '3', 2, 1]);
  assert.equal((id('1.149').s.match(/facit-del/g) || []).length >= 3, true);
});

test('additionsmetoden (1.918–1.935): rubriken säger vilka termer som tar ut varandra, inga mallrubriker', () => {
  for (let n = 918; n <= 935; n++) {
    const x = `1.${n}`;
    const q = id(x);
    assert.equal(q.omr, 'additionsmetoden', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /addera ekvationerna så att en variabel försvinner|Sätt in värdet i en av ekvationerna|\\Rightarrow/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy]-term|med y /, x);
  }
  assert.equal(id('1.923').rättSvar, -2);
  assert.deepEqual(id('1.935').rättSvar, [3, -3]);
});

test('additionsmetoden (1.1241–1.1272): inga ⇒-kedjor eller mallrubriker, Vera i stället för hon', () => {
  for (let n = 1241; n <= 1272; n++) {
    const x = `1.${n}`;
    const q = id(x);
    assert.equal(q.omr, 'additionsmetoden', x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">(Kontroll|Ny ekvation|Ställ upp ett ekvationssystem|Lös ut \\\(a\\\))<\/p>/, x);
  }
  for (const x of ['1.1241', '1.1244', '1.1256', '1.1258', '1.1259', '1.1268', '1.1269', '1.1272']) granskat(id(x));
  assert.doesNotMatch(id('1.1268').t + id('1.1268').s, /\b[Hh]on\b/);
  assert.deepEqual(id('1.1268').rättSvar, [8, 4]);
  assert.deepEqual(id('1.1269').rättSvar, [-6, -10]);
  assert.equal(id('1.1272').rättSvar, 47);
});

test('grafisk lösning (1.28–1.342): avläsning med kontroll, inget GeoGebra-stycke utan GeoGebra', () => {
  const ids = ['1.28', '1.62', '1.107', '1.118', '1.129', '1.206', '1.217', '1.224', '1.225', '1.226', '1.227',
    '1.228', '1.229', '1.230', '1.231', '1.303', '1.304', '1.305', '1.329', '1.342'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'grafisk_losning_ekvationssystem', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|Läs av punktens x-värde/, x);
    if (!q.geogebra) assert.doesNotMatch(q.s, /GeoGebra/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy]-(koordinat|värde|skärning)/, x);
  }
  for (const x of ['1.206', '1.224', '1.226', '1.231', '1.304', '1.305']) assert.match(id(x).s, /Kontroll: /, x);
  assert.deepEqual(id('1.226').rättSvar, [-2, 1]);
  assert.deepEqual(id('1.304').rättSvar, [3, -1]);
  assert.deepEqual(id('1.329').rättSvar, [-1, 5]);
  assert.doesNotMatch(id('1.342').t, /tre decimaler/);
  assert.match(id('1.342').kgInstruktion, /tre decimaler/);
  assert.match(id('1.217').t, /mobilabonnemang/);
});

test('grafisk lösning (1.675–1.683, 1.983–1.992): inga mallrubriker, kontroll med en linje per rad', () => {
  const ids = [];
  for (let n = 675; n <= 683; n++) ids.push(`1.${n}`);
  for (let n = 983; n <= 992; n++) ids.push(`1.${n}`);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'grafisk_losning_ekvationssystem', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\quad|Lösningen är skärningspunkten mellan linjerna|Kontrollera genom att sätta in värdena/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy]-(koordinat|värde|axel)|y = kx/, x);
  }
  assert.equal(id('1.675').rättSvar, 200);
  assert.deepEqual(id('1.677').rättSvar, [2.5, 4]);
  assert.deepEqual(id('1.989').rättSvar, [-3, 2]);
  assert.doesNotMatch(JSON.stringify(id('1.992').alternativ), /Räkna igen/);
});

test('grafisk lösning (1.1174–1.1181, 1.1229–1.1234): inga ⇒-kedjor, gathered eller allmänna avläsningsrubriker', () => {
  const ids = [];
  for (let n = 1174; n <= 1181; n++) ids.push(`1.${n}`);
  for (let n = 1229; n <= 1234; n++) ids.push(`1.${n}`);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'grafisk_losning_ekvationssystem', x);
    granskat(q);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|\\quad|gathered|Läs av skärningspunkten i figuren|Läs av var linjerna skär varandra|Eleven har fel/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">[^<]*(?<![\wåäöÅÄÖ\\(])[xy] = /, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy]-(koordinat|värde|axel)|tiden t\b/, x);
  }
  assert.deepEqual(id('1.1174').rättSvar, [3, 2.5]);
  assert.equal(id('1.1179').rättSvar, '8/3');
  assert.deepEqual(id('1.1230').rättSvar, [3, -2]);
  assert.equal(id('1.1232').rättSvar, -16);
});

test('grafisk lösning (1.1625–1.1656): ingen mallrubrik, ingen \\qquad-kontroll, inga ensamma Kontroll-rubriker', () => {
  for (let n = 1625; n <= 1656; n++) {
    const x = `1.${n}`;
    const q = id(x);
    assert.equal(q.omr, 'grafisk_losning_ekvationssystem', x);
    granskat(q);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|som ligger på båda linjerna<\/p>|facit-rubrik">Kontroll<\/p>|facit-rubrik">Exakt värde<\/p>/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy]-(koordinat|värde|axel)|[xy] = |Läs av x\b|bestäm k och m/, x);
  }
  assert.deepEqual(id('1.1644').rättSvar, [-1, 2]);
  assert.deepEqual(id('1.1655').rättSvar, [4, 2, 8]);
  assert.equal(id('1.1653').rättSvar, 13);
});

test('speciella ekvationssystem (1.31–1.343): rubriker som säger vad som jämförs, inget gemensamt mallfacit', () => {
  const ids = ['1.31', '1.34', '1.35', '1.36', '1.63', '1.81', '1.89', '1.91', '1.93', '1.97', '1.115', '1.116', '1.130',
    '1.141', '1.199', '1.209', '1.218', '1.285', '1.286', '1.287', '1.288', '1.323', '1.324', '1.343'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'speciella_ekvationssystem', x);
    granskat(q);
    assert.match(q.s, /facit-rubrik/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|Skriv ekvationerna på jämförbar form|a = 6/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy]-axeln|y = kx/, x);
  }
  const facit = ['1.285', '1.286', '1.287', '1.288'].map((x) => id(x).s);
  assert.equal(new Set(facit).size, 4);
  assert.doesNotMatch(id('1.130').t, /Endast svar/);
  assert.match(id('1.115').t, /utom två värden/);
  assert.deepEqual(id('1.343').rättSvar, [4, 8]);
  assert.deepEqual(id('1.31').rättSvar, [null, -1, 3]);
});

test('speciella ekvationssystem (1.690–1.1228): steglistor, ingen upprepad rubrik i stycket, Kim i stället för han', () => {
  const ids = ['1.690', '1.691', '1.692', '1.693', '1.694', '1.695'];
  for (let n = 1163; n <= 1173; n++) ids.push(`1.${n}`);
  for (let n = 1223; n <= 1228; n++) ids.push(`1.${n}`);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'speciella_ekvationssystem', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad/, x);
    for (const m of q.s.matchAll(/facit-rubrik">([^<]+)<\/p><p>([^<]+)/g)) assert.ok(!m[2].startsWith(m[1].slice(0, 25)), `${x}: ${m[1]}`);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xy]-axeln|y = kx|samma k\b|m-värden/, x);
  }
  assert.doesNotMatch(id('1.1227').t, /\bHan\b/);
  assert.equal(id('1.1226').rättSvar, 0.5);
  assert.equal(id('1.1228').rättSvar, 8);
});

test('tre obekanta (1.32–1.345): rubriker som säger vilka ekvationer som kombineras, ingen metodbeskrivning utan räkning', () => {
  const ids = ['1.32', '1.33', '1.65', '1.74', '1.75', '1.77', '1.78', '1.131', '1.163', '1.164', '1.165', '1.166', '1.167',
    '1.168', '1.268', '1.269', '1.272', '1.289', '1.290', '1.291', '1.292', '1.293', '1.294', '1.295', '1.321', '1.322',
    '1.344', '1.345'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'ekvationssystem_tre_obekanta', x);
    granskat(q);
    assert.match(q.s, /facit-rubrik/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|\\quad|aligned|Sätt sedan in för att få/, x);
  }
  const facit = ['1.291', '1.295'].map((x) => id(x).s);
  assert.notEqual(facit[0].replace(/[\d=+-]/g, ''), '');
  assert.match(id('1.291').s, /2x\+3y=9/);
  assert.match(id('1.295').s, /-x\+2y=4/);
  assert.deepEqual(id('1.344').rättSvar, [1, -3, 4]);
  assert.equal(id('1.345').rättSvar, 682);
  assert.equal(id('1.321').rättSvar, 60);
});

test('tre obekanta (1.969–1.1190): inga mallrubriker, inga ⇒-kedjor, variablerna som matematik i ledtrådarna', () => {
  const ids = [];
  for (let n = 969; n <= 982; n++) ids.push(`1.${n}`);
  for (let n = 1182; n <= 1190; n++) ids.push(`1.${n}`);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'ekvationssystem_tre_obekanta', x);
    granskat(q);
    assert.match(q.s, /facit-rubrik/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|\\quad|börja med den som bara har en obekant|Sätt in värdet i en av ekvationerna|Substitutionsmetoden: sätt in|i båda ekvationerna|facit-rubrik">Kontroll<\/p>/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xyzab] = /, x);
  }
  assert.deepEqual(id('1.1187').rättSvar, [2, -1, 3]);
  assert.deepEqual(id('1.1190').rättSvar, [10, 7, 7]);
  assert.deepEqual(id('1.980').rättSvar, [3, 3, 4]);
});

test('tillämpningar (1.37–1.326): steglistor med kontroll, samma variabler i ledtråd och facit, inga svarsordningar i texten', () => {
  const ids = ['1.37', '1.38', '1.39', '1.64', '1.80', '1.88', '1.94', '1.117', '1.128', '1.200', '1.208', '1.223', '1.239',
    '1.240', '1.270', '1.271', '1.296', '1.297', '1.298', '1.299', '1.300', '1.301', '1.302', '1.312', '1.313', '1.314',
    '1.315', '1.325', '1.326'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'ekvationssystem_tillampningar', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|aligned|facit-rubrik">Kontroll<\/p>/, x);
    assert.doesNotMatch(q.t, /Ange först|Skriv först kombinationen/, x);
  }
  assert.doesNotMatch(id('1.313').spelDelar[0].s, /\(1;0\{,\}5\)|1;\s*0,5/);
  assert.doesNotMatch(id('1.313').s.split('facit-mark">b)')[0], /0\{,\}5\)|bok 0,5/);
  assert.match(id('1.88').s, /antalet smörgåsar och \\\(y\\\)/);
  assert.deepEqual(id('1.117').rättSvar, ['192', '72', '36']);
  assert.deepEqual(id('1.315').rättSvar, [[6, 8, 16, 1], null]);
  assert.deepEqual(id('1.271').rättSvar, [13, 120, 406]);
});

test('tillämpningar (1.951–1.968, 6.04, 1.1200–1.1207): inga mallrubriker eller gathered, namn i stället för han och hon', () => {
  const ids = ['6.04'];
  for (let n = 951; n <= 968; n++) ids.push(`1.${n}`);
  for (let n = 1200; n <= 1207; n++) ids.push(`1.${n}`);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'ekvationssystem_tillampningar', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|gathered|en obekant för varje okänd storhet|Sätt in värdet i en av ekvationerna|Substitutionsmetoden: sätt in|facit-rubrik">Kontroll<\/p>/, x);
    assert.doesNotMatch(q.ledtrad, /(?<![\wåäöÅÄÖ\\(])[xylmab] (=|\+|med)|för x km|längre repet a\b/, x);
  }
  assert.doesNotMatch(id('1.961').t, /\bHan\b/);
  assert.doesNotMatch(id('1.968').t, /\bhon\b/);
  assert.deepEqual(id('1.1206').rättSvar, [200, 100]);
  assert.deepEqual(id('6.04').rättSvar, [9, 8]);
  assert.equal(id('1.1200').rättSvar, 150);
});

test('tillämpningar (1.1657–1.1688): inga ⇒-kedjor eller \\qquad-par, kontrollen säger vad som kontrolleras', () => {
  for (let n = 1657; n <= 1688; n++) {
    const x = `1.${n}`;
    const q = id(x);
    assert.equal(q.omr, 'ekvationssystem_tillampningar', x);
    granskat(q);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|sätt in värdena i båda ekvationerna|facit-rubrik">(Kontroll|Slutsats|Rimlighet|Lös ut \\\(y\\\))<\/p>/, x);
    assert.doesNotMatch(q.ledtrad, /siffrorna a och b|10a \+ b|längd vara L\.|F och C/, x);
  }
  assert.doesNotMatch(id('1.1678').t, /\bhon\b|\bhan\b/);
  assert.doesNotMatch(id('1.1675').t, /\bHon\b/);
  assert.deepEqual(id('1.1684').rättSvar, [1.3, 0.5, 98]);
  assert.equal(id('1.1683').rättSvar, 26);
  assert.equal(id('1.1682').rättSvar, -40);
});

test('multiplicera parenteser (1.01–1.337): rubriker som säger vilka termer som multipliceras, inga Endast svar', () => {
  const ids = ['1.01', '1.02', '1.03', '1.04', '1.05', '1.06', '1.41', '1.67', '1.83', '1.119', '1.134', '1.196', '1.241',
    '1.242', '1.243', '1.244', '1.330', '1.331', '1.336', '1.337'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'multiplicera_parenteser', x);
    granskat(q);
    assert.match(q.s, /facit-rubrik/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|Använd distributiva lagen|facit-rubrik">Multiplicera parenteserna<\/p>|Svar:<\/strong> et är/, x);
    assert.doesNotMatch(q.t, /Endast svar/, x);
    assert.doesNotMatch(q.ledtrad, /\(2x\)|\(-5\)|x-termerna/, x);
  }
  assert.match(id('1.02').s, /Svar:<\/strong> a\) \\\(a=4\\\) b\)/);
  assert.deepEqual(id('1.336').rättSvar, [6, 10, 12]);
  assert.deepEqual(id('1.331').rättSvar, ['(n^2+3n+1)^2', 131]);
});

test('multiplicera parenteser (1.1000–1.1100): rubriker i alla steg, radvisa uträkningar, figur i 1.1100', () => {
  const ids = ['1.1000', '1.1001', '1.1002', '1.1003', '1.1004', '1.1005', '1.1006', '1.1007', '1.1008', '1.1009', '1.1010',
    '1.1011', '1.1012', '1.1013', '1.1014', '1.1090', '1.1091', '1.1092', '1.1093', '1.1094', '1.1095', '1.1096', '1.1097',
    '1.1098', '1.1099', '1.1100'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'multiplicera_parenteser', x);
    granskat(q);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|\\quad|gathered|aligned|Distributiva lagen|Samla termer av samma slag/, x);
    assert.doesNotMatch(q.ledtrad, / x-term| x\.| b | a>b/, x);
  }
  assert.notEqual(id('1.1000').ledtrad, id('1.1013').ledtrad);
  assert.match(id('1.1100').t, /<svg[\s\S]*20 cm[\s\S]*30 cm/);
  assert.deepEqual(id('1.1096').rättSvar, [3, -5]);
  assert.deepEqual(id('1.1099').rättSvar, [3, 2]);
});

test('multiplicera parenteser (1.1305–1.1336): ingen mallrubrik (a+b)(c+d), radvisa uträkningar, figur före frågan', () => {
  for (let n = 1305; n <= 1336; n++) {
    const x = '1.' + n, q = id(x);
    assert.equal(q.omr, 'multiplicera_parenteser', x);
    granskat(q);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /Varje term gånger varje term|ac\+ad\+bc\+bd|\\Rightarrow|\\quad|aligned|gathered|Identiska polynom/, x);
  }
  for (const x of ['1.1332', '1.1336']) assert.doesNotMatch(id(x).t, /\\\[/, x);
  for (const x of ['1.1309', '1.1333']) assert.ok(id(x).t.indexOf('<span class="fig">') < id(x).t.lastIndexOf('<p>'), x);
  assert.deepEqual(id('1.1336').rättSvar, [2, 3, 8]);
  assert.deepEqual(id('1.1332').rättSvar, [5, 3]);
});

test('konjugatregeln (1.07–1.674): rubriker i alla steg, egna ledtrådar, inga boxed eller ⇒', () => {
  const ids = ['1.07', '1.08', '1.09', '1.20', '1.21', '1.22', '1.42', '1.68', '1.84', '1.120', '1.245', '1.246', '1.247',
    '1.248', '1.277', '1.278', '2.666', '2.667', '2.670', '2.671', '2.672', '1.332', '1.333', '1.338', '1.339', '1.674'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'konjugatregeln', x);
    granskat(q);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|\\boxed|aligned|gathered|Alltså|1,000,000/, x);
    assert.doesNotMatch(q.ledtrad, /Leta efter två uttryck|Leta efter en kvadreringsregel/, x);
    assert.doesNotMatch(q.t, /Endast svar|x>3/, x);
  }
  assert.match(id('1.277').s, /\(5x\)\^2-2\^2/);
});

test('konjugatregeln (1.1112–1.1222): regeln utskriven i rubriken, inga gathered eller ⇒', () => {
  const ids = ['1.1112', '1.1113', '1.1114', '1.1115', '1.1116', '1.1117', '1.1118', '1.1119', '1.1120', '1.1121', '1.1122',
    '1.1215', '1.1216', '1.1217', '1.1218', '1.1219', '1.1220', '1.1221', '1.1222'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'konjugatregeln', x);
    granskat(q);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.match(q.s, /facit-rubrik">[^<]*\^2/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|gathered|Konjugatregeln med termerna/, x);
  }
  assert.doesNotMatch(id('1.1122').ledtrad, / som a | som b /);
  assert.deepEqual(id('1.1120').rättSvar, [7, 4]);
});

test('konjugatregeln (1.1273–1.1304): specifika rubriker, inga aligned eller ⇒, A och B när variabeln heter a', () => {
  for (let n = 1273; n <= 1304; n++) {
    const x = '1.' + n, q = id(x);
    assert.equal(q.omr, 'konjugatregeln', x);
    granskat(q);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|aligned|gathered|Förenkla parenteserna|Räkna parenteserna först|Konjugatregeln igen|Och en gång till|facit-rubrik">Talen</, x);
  }
  for (const x of ['1.1274', '1.1301']) assert.match(id(x).s, /\(A\+B\)\(A-B\)=A\^2-B\^2/, x);
  for (const x of ['1.1295', '1.1296', '1.1303']) assert.doesNotMatch(id(x).ledtrad, / a och b| a² − b²|emellan de två udda talen n\./, x);
  assert.deepEqual(id('1.1303').rättSvar, [49, 51]);
});

test('kvadreringsreglerna (1.23–1.350): regeln i rubriken, inga steg utan rubrik, egna ledtrådar', () => {
  const ids = ['1.23', '1.24', '1.40', '1.43', '1.46', '1.48', '1.49', '1.69', '1.85', '1.95', '1.135', '1.212', '1.222',
    '1.249', '1.250', '1.251', '1.252', '1.309', '2.668', '2.669', '2.673', '1.350'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'kvadreringsreglerna', x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|aligned|gathered|facit-berakning|Alltså/, x);
    assert.doesNotMatch(q.ledtrad, /Jämför uttrycket med någon av kvadreringsreglerna|Leta efter en kvadreringsregel/, x);
    assert.doesNotMatch(q.t, /Endast svar/, x);
  }
  for (const d of id('1.46').spelDelar) assert.ok(d.ledtrad && /facit-rubrik/.test(d.s), d.etikett);
  assert.match(id('1.69').s, /pq-formeln/);
});

test('kvadreringsreglerna (1.1015–1.1111): regeln med termerna i rubriken, dubbla produkten för sig, inga ⇒-kedjor', () => {
  const ids = [];
  for (let n = 1015; n <= 1030; n++) ids.push('1.' + n);
  for (let n = 1101; n <= 1111; n++) ids.push('1.' + n);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'kvadreringsreglerna', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|aligned|gathered|Utveckla den (första|andra) kvadraten|Lös ut xy/, x);
  }
  for (const x of ['1.1026', '1.1102']) assert.match(id(x).s, /\(A[+-]B\)\^2/, x);
  for (const x of ['1.1103', '1.1107', '1.1110', '1.1111']) assert.match(id(x).s, /Kontroll/, x);
});

test('kvadreringsreglerna (1.1337–1.1368): specifika rubriker, inga aligned-block, kontroll i ekvationerna', () => {
  for (let n = 1337; n <= 1368; n++) {
    const x = '1.' + n, q = id(x);
    assert.equal(q.omr, 'kvadreringsreglerna', x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|gathered|facit-rubrik">(Beräkna termerna|Ordna termerna|Lägg ihop|Räkna|Subtrahera|Sätt in|Lös ut \\\(x\\\))</, x);
    assert.doesNotMatch(q.s, /\\\((a|b)=\d*a\\\)/, x + ': a=3a');
    assert.doesNotMatch(q.ledtrad, /x²|s²|x \+ y/, x);
  }
  for (const x of ['1.1353', '1.1359', '1.1361', '1.1363', '1.1364', '1.1365', '1.1366']) assert.match(id(x).s, /Kontroll/, x);
});

test('faktorisering (1.44–6.02): regeln baklänges i rubriken, nollproduktmetoden utan ⇒, egna ledtrådar', () => {
  const ids = ['1.44', '1.45', '1.47', '1.50', '1.51', '1.52', '1.53', '1.70', '1.86', '1.96', '1.136', '1.143', '1.204', '1.221',
    '1.253', '1.254', '1.255', '1.256', '1.280', '1.307', '1.310', '1.311', '1.346', '6.02'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'faktorisering', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|aligned|gathered|facit-berakning|<p><strong>\\\(/, x);
    assert.doesNotMatch(q.ledtrad, /Leta först efter en gemensam faktor\. Kontrollera sedan/, x);
    assert.doesNotMatch(q.t, /Endast svar/, x);
  }
  assert.notEqual(id('1.280').t, id('1.310').t);
  for (const x of ['1.52', '1.136', '1.256']) for (const d of id(x).spelDelar) assert.ok(d.ledtrad && /facit-rubrik/.test(d.s), x + d.etikett);
  for (const x of ['1.51', '1.53', '1.143', '1.311', '1.346']) assert.match(id(x).s, /Kontroll/, x);
});

test('faktorisering (1.1031–1.1131): faktorn motiveras, rubrik på varje steg, nollproduktmetoden en rad per faktor', () => {
  const ids = [];
  for (let n = 1031; n <= 1047; n++) ids.push('1.' + n);
  for (let n = 1123; n <= 1131; n++) ids.push('1.' + n);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'faktorisering', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\quad|\\Rightarrow|facit-rubrik">(Bryt ut den största gemensamma faktorn|Nollproduktmetoden|Bryt ut n|Räkna ut de enkla faktorerna)</, x);
    assert.doesNotMatch(q.ledtrad, /(^|[ >])x([ .?]|$)/, x + ': x i vanlig text');
  }
  for (const x of ['1.1040', '1.1042', '1.1046', '1.1127', '1.1128', '1.1130']) assert.match(id(x).s, /Kontroll/, x);
});

test('faktorisering (1.1433–1.1464): nollproduktmetoden utan ⇒ och \\quad, specifika rubriker, matematik i ledtrådarna', () => {
  for (let n = 1433; n <= 1464; n++) {
    const x = '1.' + n, q = id(x);
    assert.equal(q.omr, 'faktorisering', x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|facit-rubrik">(Räkna|Lös varje ekvation|Lös den andra ekvationen|Tolkning)</, x);
    assert.doesNotMatch(q.ledtrad, /Bryt ut x[ .]|x²|x − |\(x \+ 1\)|a² − b²/, x);
  }
  assert.doesNotMatch(id('1.1435').s, /ab\+ac/);
  for (const x of ['1.1439', '1.1440', '1.1441', '1.1448', '1.1449', '1.1450', '1.1452', '1.1457', '1.1458', '1.1460', '1.1464'])
    assert.match(id(x).s, /Kontroll/, x);
});

test('faktorisering (1.1465–1.1496): nollproduktmetoden utan ⇒ och \\quad, inga regelkrockar, matematik i ledtrådarna', () => {
  for (let n = 1465; n <= 1496; n++) {
    const x = '1.' + n, q = id(x);
    assert.equal(q.omr, 'faktorisering', x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|facit-rubrik">(Räkna|Lös varje ekvation|Jämför koefficienterna|Kontroll)</, x);
    assert.doesNotMatch(q.ledtrad, /Bryt ut x[ .]|ut x\.|x²|x⁴|x − |x \+ \d|x = 0|x-axeln/, x);
  }
  for (const x of ['1.1467', '1.1495']) assert.doesNotMatch(id(x).s, /ab\+ac|x\^2\+px\+q/, x);
  assert.match(id('1.1494').s, /t=-\\frac\{p\}\{2\}/);
  for (const x of ['1.1471', '1.1472', '1.1473', '1.1480', '1.1481', '1.1482', '1.1489', '1.1490', '1.1492'])
    assert.match(id(x).s, /Kontroll/, x);
});

test('enkla_andragradsekvationer (2.01–6.01): metoden i rubriken, plus- och minusfallet på egna rader, delkort med ledtråd', () => {
  const ids = ['2.01', '2.04', '2.10', '2.16', '2.41', '2.49', '2.50', '2.57', '2.81', '2.128', '2.129', '2.269', '2.481', '2.482',
    '2.483', '2.484', '2.532', '2.551', '2.562', '2.563', '2.608', '2.727', '2.728', '2.741', '2.742', '2.743', '2.760', '6.01'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'enkla_andragradsekvationer', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|<strong>\\\(x|facit-rubrik">(Lös ut x|Ta kvadratroten|Kontroll)</, x);
    for (const d of q.spelDelar || []) { assert.ok(d.ledtrad, x + d.del); assert.match(d.s, /facit-rubrik/, x + d.del); }
  }
  assert.match(id('2.269').s, /\\sqrt\{9\}\\cdot\\sqrt\{2\}/);
  assert.notEqual(id('2.128').s, id('2.562').s);
  assert.notEqual(id('2.727').s, id('2.743').s);
});

test('enkla_andragradsekvationer (2.1129–2.1138, 2.1486–2.1499): förkastad rot i eget steg, inga ensamma Kontroll, eller i svarsraden', () => {
  const ids = [];
  for (let n = 1129; n <= 1138; n++) ids.push('2.' + n);
  for (let n = 1486; n <= 1499; n++) ids.push('2.' + n);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'enkla_andragradsekvationer', x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|gathered|aligned|facit-rubrik">(Kontroll|Lös ut x|Lös båda ekvationerna)</, x);
    assert.doesNotMatch(q.s, /facit-svar">.*\\\) och \\\(x=/, x);
  }
  for (const x of ['2.1130', '2.1131', '2.1132', '2.1135', '2.1137', '2.1495']) assert.match(id(x).s, /positiv|negativ/, x);
});

test('enkla_andragradsekvationer (2.1500–2.1517): inga aligned-block, egna rubriker, kontroll i varje uppgift; området klart', () => {
  for (let n = 1500; n <= 1517; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'enkla_andragradsekvationer', x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|facit-rubrik">(Kontroll|Lös båda|Två värden|Alla lösningar|pq-formeln)</, x);
    assert.doesNotMatch(q.s, /facit-svar">.*\\\) och \\\((x|k)=/, x);
    if (!['2.1501', '2.1507', '2.1510'].includes(x)) assert.match(q.s, /Kontroll/, x);
  }
  assert.match(id('2.1516').s, /Pq-formeln: \\\(k=-\\frac\{p\}\{2\}/);
});

test('nollproduktmetoden (2.122–2.762): en rad per faktor, utbrytningen i eget steg, delkort som löser ekvationen', () => {
  const ids = ['2.122', '2.123', '2.124', '2.125', '2.126', '2.127', '2.133', '2.134', '2.151', '2.160', '2.256', '2.519', '2.520',
    '2.521', '2.531', '2.533', '2.609', '2.729', '2.749', '2.750', '2.761', '2.762'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'nollproduktmetoden', x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Leftrightarrow|\\quad|<ul>|facit-rubrik">(Kontroll|Faktorisera först)</, x);
    for (const d of q.spelDelar || []) { assert.ok(d.ledtrad, x + d.del); assert.match(d.s, /Nollproduktmetoden|f\(0\)/, x + d.del); }
  }
  assert.doesNotMatch(id('2.762').t, /Endast svar/);
  assert.match(id('2.729').t, /\\\[=\(x-1\)\(x-2\)\(5-x\)\.\\\]/);
});

test('nollproduktmetoden (2.1139–2.1148, 2.1235–2.1236, 2.1326–2.1335): inga aligned-block, en rad per faktor, figuren kvar i 2.1236', () => {
  const ids = [];
  for (let n = 1139; n <= 1148; n++) ids.push('2.' + n);
  ids.push('2.1235', '2.1236');
  for (let n = 1326; n <= 1335; n++) ids.push('2.' + n);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'nollproduktmetoden', x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|facit-rubrik">(Kontroll|Nollproduktmetoden|Lös varje enkel ekvation|Tolka lösningarna)</, x);
    assert.doesNotMatch(q.s, /facit-svar">.*\\\) och \\\(x=/, x);
  }
  assert.match(id('2.1236').s, /<svg/);
  assert.match(id('2.1235').s, /pq-formeln/);
});

test('nollproduktmetoden (2.1336–2.1357): inga aligned-block, en rad per faktor, egna kontrollrubriker; området klart', () => {
  for (let n = 1336; n <= 1357; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'nollproduktmetoden', x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|A\\cdot B=0|facit-rubrik">(Kontroll|Slutsats|Läs av nollställena)</, x);
    assert.doesNotMatch(q.s, /facit-svar">.*\\\) och \\\(x=/, x);
  }
  assert.match(id('2.1356').s, /a=4/);
});

test('kvadratkomplettering (2.19–2.755): kvadreringsregeln för uppgiftens halva x-koefficient i rubriken, inga steg utan rubrik', () => {
  const ids = ['2.19', '2.44', '2.71', '2.84', '2.88', '2.190', '2.193', '2.194', '2.195', '2.237', '2.271', '2.375', '2.376', '2.377',
    '2.448', '2.449', '2.546', '2.584', '2.585', '2.718', '2.733', '2.755'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'kvadratkomplettering', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|aligned|frac b2\\right\)\^2\+c/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x + d.del);
  }
  assert.notEqual(id('2.19').s, id('2.376').s);
  assert.match(id('2.376').s, /13-9=4/);
});

test('kvadratkomplettering (2.1000–2.1011, 2.1229–2.1234): uppgiftens egen kvadreringsregel i rubriken, inga gathered-block', () => {
  const ids = [];
  for (let n = 1000; n <= 1011; n++) ids.push('2.' + n);
  for (let n = 1229; n <= 1234; n++) ids.push('2.' + n);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'kvadratkomplettering', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|\\quad|gathered|frac b2\\right\)\^2/, x);
  }
});

test('kvadratkomplettering (2.1582–2.1613): ingen allmän b-regel i rubriken, inga allmänna rubriker, eller mellan lösningar', () => {
  for (let n = 1582; n <= 1613; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'kvadratkomplettering', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|frac b2\\right\)\^2|facit-rubrik">(Jämför|Kontroll|Lös båda|Minimipunkten|Största arean|Minsta värdet)</, x);
  }
  for (const x of ['2.1589', '2.1595', '2.1598', '2.1608']) assert.match(id(x).s, /facit-svar[\s\S]*eller/, x);
});

test('losningsformel_andragrad (2.02–2.766): pq-formeln i rubriken, insättning med uppgiftens −p/2, delkort med steg och ledtråd', () => {
  const ids = ['2.02', '2.03', '2.09', '2.42', '2.43', '2.82', '2.89', '2.96', '2.99', '2.121', '2.130', '2.132', '2.136', '2.169',
    '2.170', '2.171', '2.257', '2.270', '2.522', '2.523', '2.524', '2.730', '2.701', '2.731', '2.732', '2.744', '2.745', '2.746', '2.766'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'losningsformel_andragrad', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 3, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Leftrightarrow|\\qquad|aligned|gathered/, x);
    for (const d of q.spelDelar || []) {
      assert.match(d.s, /Pq-formeln/, x + d.etikett);
      assert.ok((d.ledtrad || '').length > 25, x + d.etikett);
    }
  }
  assert.notEqual(id('2.169').s, id('2.89').spelDelar[2].s);
  assert.notEqual(id('2.170').s, id('2.744').s);
  assert.doesNotMatch(id('2.43').ledtrad, /\(p=4\)/);
});

test('losningsformel_andragrad (2.1012–2.1023, 2.1217–2.1222): rubrik på varje steg, egna ledtrådar i stället för bara formeln', () => {
  const ids = [];
  for (let n = 1012; n <= 1023; n++) ids.push('2.' + n);
  for (let n = 1217; n <= 1222; n++) ids.push('2.' + n);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'losningsformel_andragrad', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|gathered/, x);
    assert.doesNotMatch(q.ledtrad, /^<p>\\\(x=-\\dfrac p2\\pm/, x);
  }
  assert.doesNotMatch(id('2.1221').t, /\\quad/);
});

test('losningsformel_andragrad (2.1870–2.1901): p och q i eget steg, de två fallen var för sig, inga ⇒ eller aligned', () => {
  for (let n = 1870; n <= 1901; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'losningsformel_andragrad', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|aligned|facit-rubrik">(Två lösningar|Räkna klart)</, x);
    assert.doesNotMatch(q.ledtrad, /med x\.|in x |framför x²/, x);
  }
});

test('mer_om_andragradsekvationer (2.30–2.486): rubrik på varje steg, värdet räknas ut, tre vägar till exakt en lösning', () => {
  const ids = ['2.30', '2.62', '2.103', '2.131', '2.153', '2.159', '2.164', '2.168', '2.246', '2.450', '2.451', '2.485', '2.486'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'mer_om_andragradsekvationer', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 3, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|aligned|&gt;/, x);
  }
  assert.match(id('2.103').s, /a=8/);
  assert.match(id('2.159').s, /a=12\\\]/);
  assert.match(id('2.168').s, /Kvadratkomplettera/);
  assert.match(id('2.246').s, /Pq-formeln/);
});

test('mer_om_andragradsekvationer (2.487–6.20): varje del har egna steg med rubriker, delkorten i 2.630 har ledtrådar', () => {
  const ids = ['2.487', '2.620', '2.630', '2.692', '2.785', '2.786', '2.787', '2.788', '2.789', '2.790', '2.791', '6.14', '6.20'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'mer_om_andragradsekvationer', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 3, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|aligned/, x);
    for (const d of q.spelDelar || []) {
      assert.match(d.s, /facit-rubrik/, x + d.etikett);
      assert.ok((d.ledtrad || '').length > 25, x + d.etikett);
    }
  }
  assert.match(id('2.630').spelDelar[0].s, /x\^2-\(6\+k\)x\+9=0/);
});

test('mer_om_andragradsekvationer (2.1036–2.1048): rubrik på varje steg, grafavläsning kontrolleras algebraiskt', () => {
  for (let n = 1036; n <= 1048; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'mer_om_andragradsekvationer', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned/, x);
  }
  assert.match(id('2.1038').s, /2\\pm\\sqrt5/);
  assert.match(id('2.1039').s, /x\(x-4\)=0/);
});

test('mer_om_andragradsekvationer (2.1518–2.1549): en beräkning per rad, specifika rubriker, området klart', () => {
  const ALLMAN = /facit-rubrik">(Kontroll|Lös båda|Två tal|Tolka|Båda går|Alla lösningar|Lösningarna|Gränsfallen|Två lösningar)<\/p>/;
  for (let n = 1518; n <= 1549; n++) {
    const x = '2.' + n, q = id(x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Leftrightarrow|\\quad|aligned/, x);
    assert.doesNotMatch(q.s, ALLMAN, x);
  }
  const omr = bank.filter((q) => q.omr === 'mer_om_andragradsekvationer');
  assert.equal(omr.length, 71);
  for (const q of omr) assert.doesNotMatch(q.s, /\\Rightarrow|aligned/, q.id);
});

test('samband_roter_koefficienter (2.22–2.756): rubriker med summa, produkt eller faktorer, 2.756 b avslöjar inte a', () => {
  const ids = ['2.22', '2.33', '2.63', '2.75', '2.104', '2.114', '2.135', '2.154', '2.163', '2.272', '2.489', '2.490',
    '2.491', '2.492', '2.610', '2.719', '2.720', '2.756'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'samband_roter_koefficienter', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|<strong>\\\(/, x);
  }
  const b = id('2.756').s.split('facit-mark">b)')[1];
  assert.doesNotMatch(b, /19/);
  assert.match(id('2.154').s, /f\(m-h\)/);
});

test('samband_roter_koefficienter (2.792–2.1035): steglistor med specifika rubriker, inga mallrubriker', () => {
  const ids = ['2.792', '2.793', '2.794', '2.795', '2.796', '2.797'];
  for (let n = 1024; n <= 1035; n++) ids.push('2.' + n);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'samband_roter_koefficienter', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|Multiplicera varje term i den första parentesen|för \\\(x\^2\+px\+q=0\\\)<\/p>/, x);
  }
});

test('samband_roter_koefficienter (2.1358–2.1389): inga mallrubriker eller ⇒, området klart', () => {
  const MALL = /facit-rubrik">(Rötternas summa och produkt: \\\(x_1\+x_2=-p\\\) och|Kontroll<\/p>|Slutsats|Sätt in<\/p>|Tolkning|Den nya ekvationen<)/;
  for (let n = 1358; n <= 1389; n++) {
    const x = '2.' + n, q = id(x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned/, x);
    assert.doesNotMatch(q.s, MALL, x);
  }
  const omr = bank.filter((q) => q.omr === 'samband_roter_koefficienter');
  assert.equal(omr.length, 68);
  for (const q of omr) assert.doesNotMatch(q.s, /\\Rightarrow|aligned/, q.id);
});

test('andragradsekvationer_tillampningar (2.21–2.288): modell, pq och prövning av roten i egna steg', () => {
  const ids = ['2.21', '2.32', '2.34', '2.61', '2.73', '2.102', '2.113', '2.138', '2.152', '2.284', '2.285', '2.286',
    '2.287', '2.288'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'andragradsekvationer_tillampningar', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 3, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|<strong>pq/, x);
  }
  for (const x of ['2.21', '2.34', '2.287', '2.288']) assert.match(id(x).ledtrad, /^<p>[^<]*\\\(/, x);
  for (const x of ['2.21', '2.61']) assert.match(id(x).s, /Två fall/, x);
  assert.match(id('2.286').s, /x\+y=30/);
});

test('andragradsekvationer_tillampningar (2.289–6.19): egna steg, varierade metoder och delfacit utan ”ungefär”', () => {
  const ids = ['2.289', '2.290', '2.291', '2.292', '2.342', '2.488', '2.501', '2.502', '2.503', '2.570', '2.704', '6.19',
    '2.706', '2.709', '2.716', '2.717'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'andragradsekvationer_tillampningar', x);
    assert.ok((q.s.match(/facit-rubrik/g) || []).length >= 3, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|<strong>pq|ungefär|Beräkna båda rötterna/i, x);
    assert.match(q.ledtrad, /\\\(/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
  }
  assert.match(id('2.292').s, /Kvadratkomplettering/);
  assert.match(id('2.503').s, /rötterna till/);
  assert.match(id('2.717').spelDelar[0].s, /5,30 cm[^<]*2,99 cm/);
});

test('andragradsekvationer_tillampningar (2.1073–2.1084): rubriker, varierade metoder och ledtrådar i matematikläge', () => {
  for (let n = 1073; n <= 1084; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'andragradsekvationer_tillampningar', x);
    const steg = q.s.split('<li>').length - 1;
    assert.ok(steg >= 2, x);
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|förkastas/, x);
    assert.match(q.ledtrad, /\\\(/, x);
  }
  assert.match(id('2.1074').s, /Kvadratkomplettering/);
  for (const x of ['2.1080', '2.1083']) assert.match(id(x).s, /Nollproduktmetoden/, x);
});

test('andragradsekvationer_tillampningar (2.1742–2.1757): en räkning per rad och varierade metoder', () => {
  for (let n = 1742; n <= 1757; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'andragradsekvationer_tillampningar', x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|Ställ upp/, x);
  }
  assert.match(id('2.1754').s, /Nollproduktmetoden/);
  assert.match(id('2.1756').s, /Kvadratkomplettering/);
});

test('andragradsekvationer_tillampningar (2.1758–2.1773) och hela området: inga aligned, ⇒ eller fet pq-formel', () => {
  for (let n = 1758; n <= 1773; n++) {
    const x = '2.' + n, q = id(x);
    const steg = q.s.split('<li>').length - 1;
    assert.equal((q.s.match(/facit-rubrik/g) || []).length, steg, x);
    assert.doesNotMatch(q.s, /Ställ upp/, x);
  }
  assert.match(id('2.1763').s, /Kvadratkomplettering/);
  assert.match(id('2.1765').s, /rötterna till/);
  const omr = bank.filter((q) => q.omr === 'andragradsekvationer_tillampningar');
  assert.equal(omr.length, 75);
  for (const q of omr) assert.doesNotMatch(q.s, /\\Rightarrow|aligned|<strong>pq|ungefär/, q.id);
});

test('rotekvationer (2.18–2.516): villkor, kvadrering och prövning i egna steg', () => {
  const ids = ['2.18', '2.29', '2.38', '2.59', '2.70', '2.78', '2.97', '2.111', '2.118', '2.251', '2.268', '2.283',
    '2.472', '2.473', '2.474', '2.475', '2.476', '2.515', '2.516'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'rotekvationer', x);
    assert.ok((q.s.match(/facit-rubrik/g) || []).length >= 3, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|alltså|Beräkna båda rötterna|Efter förenkling/, x);
  }
  for (const x of ['2.29', '2.59', '2.111', '2.118', '2.475', '2.515', '2.516']) assert.match(id(x).ledtrad, /\\\(/, x);
  assert.match(id('2.29').s, /Rötternas summa/);
  assert.match(id('2.515').s, /PB=3x-13/);
});

test('rotekvationer (2.604–6.13, 2.1119–2.1128): isolera, kvadrera och pröva med siffror', () => {
  const ids = ['2.604', '2.624', '2.697', '2.721', '2.722', '2.767', '6.13'];
  for (let n = 1119; n <= 1128; n++) ids.push('2.' + n);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'rotekvationer', x);
    assert.ok((q.s.match(/facit-rubrik/g) || []).length >= 2, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\iff|\\quad|aligned|alltså|dvs\.|Ungefär|Idé\./, x);
    assert.match(q.ledtrad, /\\\(/, x);
  }
  assert.match(id('2.722').s, /\(x-3\)\(x\+1\)=0/);
  assert.match(id('2.1128').s, /cirka 44,2 m/);
});

test('rotekvationer (2.1207–2.1216, 2.1838–2.1849): egna rubriker och prövning, ingen mallrubrik med ⇒', () => {
  const ids = [];
  for (let n = 1207; n <= 1216; n++) ids.push('2.' + n);
  for (let n = 1838; n <= 1849; n++) ids.push('2.' + n);
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'rotekvationer', x);
    assert.ok((q.s.match(/facit-rubrik/g) || []).length >= 2, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|gathered|aligned|Ungefär|Alltid/, x);
  }
  assert.match(id('2.1215').s, /t=\\sqrt\{x\}/);
  for (const x of ['2.1207', '2.1208', '2.1209', '2.1212', '2.1213']) assert.match(id(x).s, /Pröva/, x);
});

test('rotekvationer (2.1850–2.1869) och hela området: ingen mallrubrik, aligned eller ⇒', () => {
  for (let n = 1850; n <= 1869; n++) {
    const x = '2.' + n, q = id(x);
    assert.ok((q.s.match(/facit-rubrik/g) || []).length >= 3, x);
    assert.doesNotMatch(q.s, /\\sqrt\{A\}=B/, x);
  }
  for (const x of ['2.1860', '2.1867', '2.1869']) assert.match(id(x).s, /pq-formeln/, x);
  const omr = bank.filter((q) => q.omr === 'rotekvationer');
  assert.equal(omr.length, 78);
  for (const q of omr) assert.doesNotMatch(q.s, /\\Rightarrow|\\iff|aligned|gathered|<strong>pq|ungefär/i, q.id);
});

test('funktionsskrivsatt_rep (2.20–2.209): steg med rubriker, inga ⇒-kedjor eller tomma delfacit', () => {
  for (const x of ['2.20', '2.60', '2.98', '2.175', '2.176', '2.177', '2.178', '2.179', '2.180', '2.205', '2.206', '2.207', '2.208', '2.209']) {
    const q = id(x);
    assert.equal(q.omr, 'funktionsskrivsatt_rep', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s + q.t + q.ledtrad, /\\Rightarrow|aligned|[Aa]lltså|[Dd]essutom/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x + d.etikett);
  }
  assert.equal(id('2.206').spelDelar.length, 2);
  assert.match(id('2.206').s, /facit-mark">c\)/);
  assert.match(id('2.60').t, /f\(0\)\\gt0/);
});

test('funktionsskrivsatt_rep (2.210–2.393): formler i matematikläge och steg med rubriker', () => {
  for (const x of ['2.210', '2.211', '2.212', '2.255', '2.383', '2.384', '2.385', '2.386', '2.387', '2.388', '2.389', '2.390', '2.391', '2.392', '2.393']) {
    const q = id(x);
    assert.equal(q.omr, 'funktionsskrivsatt_rep', x);
    assert.ok((q.s.match(/facit-rubrik/g) || []).length >= 2, x);
    assert.doesNotMatch(q.s + q.t + q.ledtrad, /\\Rightarrow|aligned|[Aa]lltså|[Dd]essutom|vågrät|lodrät|extra information/, x);
    assert.doesNotMatch(q.s, /[xy] = −?\d/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x + d.etikett);
  }
  assert.match(id('2.383').s, /symmetrisk/);
});

test('funktionsskrivsatt_rep (2.394–2.407): rubriker, formler i matematikläge och ledtrådar i alla delkort', () => {
  for (let n = 394; n <= 407; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'funktionsskrivsatt_rep', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s + q.t + q.ledtrad, /\\Rightarrow|aligned|[Aa]lltså|[Dd]essutom|vågrät|lodrät/, x);
    assert.doesNotMatch(q.s + q.ledtrad, /[xy] = −?\d/, x);
    for (const d of q.spelDelar || []) {
      assert.match(d.s, /facit-rubrik/, x + d.etikett);
      assert.ok(d.ledtrad && d.ledtrad.length >= 30, x + d.etikett + ': ledtråd');
      assert.doesNotMatch(d.ledtrad, /[xy] = −?\d|vågrät|lodrät/, x + d.etikett);
      assert.doesNotMatch(d.t || '', /[Dd]essutom/, x + d.etikett);
    }
  }
  assert.equal(id('2.395').spelDelar.length, 2);
  assert.match(id('2.395').s, /facit-mark">c\)/);
});

test('funktionsskrivsatt_rep (2.408–2.421): rubriker, formler i matematikläge och nya delkortsledtrådar', () => {
  for (let n = 408; n <= 421; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'funktionsskrivsatt_rep', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s + q.t + q.ledtrad, /\\Rightarrow|aligned|[Aa]lltså|[Dd]essutom|vågrät|lodrät|4\/3/, x);
    assert.doesNotMatch(q.s + q.ledtrad, /[xy] = −?\d|f\(\d\) = /, x);
    for (const d of q.spelDelar || []) {
      assert.match(d.s, /facit-rubrik/, x + d.etikett);
      assert.doesNotMatch(d.ledtrad || '', /[xy] = −?\d|vågrät|lodrät|x \+ \d/, x + d.etikett);
    }
  }
  assert.match(id('2.419').spelDelar[2].s, /\\frac\{4\}\{3\}/);
});

test('funktionsskrivsatt_rep (2.422–2.431): rubriker, formler i matematikläge och nya delkortsledtrådar', () => {
  for (let n = 422; n <= 431; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'funktionsskrivsatt_rep', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s + q.t + q.ledtrad, /\\Rightarrow|aligned|[Aa]lltså|vågrät|lodrät/, x);
    assert.doesNotMatch(q.s + q.ledtrad, /[xy] = −?\d|f\(−?\d\) = /, x);
    for (const d of q.spelDelar || []) {
      assert.match(d.s, /facit-rubrik/, x + d.etikett);
      assert.doesNotMatch(d.ledtrad || '', /[xy] = −?\d|vågrät|lodrät/, x + d.etikett);
    }
  }
});

test('funktionsskrivsatt_rep (2.432–2.593) och hela området: egna rubriker, inga ⇒ eller formler som vanlig text', () => {
  const ids = ['2.432', '2.433', '2.434', '2.435', '2.436', '2.437', '2.438', '2.439', '2.530', '2.550', '2.589', '2.590', '2.591', '2.592', '2.593'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /Sätt in x-värdet i funktionsuttrycket|Sätt funktionsuttrycket lika med/, x);
    for (const d of q.spelDelar || []) assert.ok(d.ledtrad && d.ledtrad.length >= 30, x + d.etikett);
  }
  const omr = bank.filter((q) => q.omr === 'funktionsskrivsatt_rep');
  assert.equal(omr.length, 82);
  for (const q of omr) {
    assert.match(q.s, /facit-rubrik/, q.id);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|vågrät|lodrät|[Aa]lltså|[xy] = −?\d/, q.id);
  }
});

test('andragradsfunktioner (2.05–2.296): steg med rubriker, inga aligned-block eller ⇒', () => {
  for (const x of ['2.05', '2.40', '2.48', '2.74', '2.115', '2.137', '2.147', '2.148', '2.161', '2.165', '2.245', '2.294', '2.295', '2.296']) {
    const q = id(x);
    assert.equal(q.omr, 'andragradsfunktioner', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s + q.ledtrad, /\\Rightarrow|aligned|[Aa]lltså|&gt;/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x + d.etikett);
  }
  assert.match(id('2.05').spelDelar[1].s, /frac\{b\}\{2a\}/);
  assert.match(id('2.294').s, /a\\gt4/);
});

test('andragradsfunktioner (2.297–2.724 och 6.16): steg med rubriker, inga ⇒, Dessutom eller Alltså', () => {
  for (const x of ['2.297', '2.298', '2.299', '2.300', '2.301', '2.302', '2.303', '2.564', '2.567', '2.627', '2.628', '2.629', '2.631', '2.723', '2.724', '6.16']) {
    const q = id(x);
    assert.equal(q.omr, 'andragradsfunktioner', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s + q.ledtrad, /\\Rightarrow|aligned|[Aa]lltså|[Dd]essutom|\\quad/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x + d.etikett);
  }
  const f = (a, b) => (x) => x * x + a * x + b;
  for (const [a, b] of [[4, 3], [-8, 15]]) { assert.equal(f(a, b)(1), 8); assert.equal(f(a, b)(-a / 2), -1); }
  assert.match(id('2.627').s, /a\^2\+4a-32=0/);
});

test('andragradsfunktioner (2.1159–2.1170): en räkning per rad, inga ⇒ eller axlar som vanlig text', () => {
  for (let n = 1159; n <= 1170; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'andragradsfunktioner', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\quad|aligned|[^(] [xy]-axeln| [xy]-värde/, x);
  }
  assert.match(id('2.1169').s, /c-9=2/);
});

test('andragradsfunktioner (2.1646–2.1661): en räkning per rad, inga mallrubriker', () => {
  for (let n = 1646; n <= 1661; n++) {
    const x = '2.' + n, q = id(x);
    assert.equal(q.omr, 'andragradsfunktioner', x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|aligned|>Tolka<|>Lös båda<|>Faktorn 3</, x);
  }
});

test('andragradsfunktioner (2.1662–2.1677) och hela området', () => {
  for (let n = 1662; n <= 1677; n++) {
    const q = id('2.' + n);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\qquad|aligned|>Kontroll<|>Svar<|>Utveckla<|jämn kvadrat/, q.id);
  }
  assert.match(id('2.1663').t, /<text x="296\.0" y="209\.5"[^>]*text-anchor="end"[^>]*>\(5, 0\)/);
  const omr = bank.filter((q) => q.omr === 'andragradsfunktioner');
  assert.equal(omr.length, 74);
  for (const q of omr) {
    assert.match(q.s, /facit-rubrik/, q.id);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|vågrät|lodrät|[Aa]lltså|[Dd]essutom/, q.id);
  }
});

test('andragradsfunktion_graf (2.06–2.239): avläsning i steg med rubriker', () => {
  for (const x of ['2.06', '2.45', '2.83', '2.86', '2.107', '2.139', '2.140', '2.141', '2.142', '2.143', '2.144', '2.145', '2.146', '2.239']) {
    const q = id(x);
    assert.equal(q.omr, 'andragradsfunktion_graf', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|[Aa]lltså| x-axeln| y-axeln/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x + d.etikett);
  }
  for (const x of ['2.45', '2.143']) assert.match(id(x).s, /<span class="fig smal"><svg/, x);
  assert.doesNotMatch(id('2.141').spelDelar[1].s, /x\^2-3x-4|a=1/);
});

test('andragradsfunktion_graf (2.244–2.313): avläsning i steg, inga mallmeningar', () => {
  for (const x of ['2.244', '2.258', '2.273', '2.304', '2.305', '2.306', '2.307', '2.308', '2.309', '2.310', '2.311', '2.312', '2.313']) {
    const q = id(x);
    assert.equal(q.omr, 'andragradsfunktion_graf', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|[Aa]lltså| x-axeln| y-axeln|Läs därför av/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x + d.etikett);
  }
  assert.match(id('2.308').ledtrad, /\\\(y\\\)-axeln/);
});

test('andragradsfunktion_graf (2.506–2.759 och 6.03): steg med rubriker, pq i 2.759', () => {
  for (const x of ['2.506', '2.507', '2.540', '2.568', '2.571', '2.694', '2.734', '2.740', '2.759', '6.03']) {
    const q = id(x);
    assert.equal(q.omr, 'andragradsfunktion_graf', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s + q.ledtrad, /\\Leftrightarrow|\\Rightarrow|aligned|[Aa]lltså| x-axeln| x²/, x);
    assert.doesNotMatch(q.s, /Läs först av/, x);
  }
  assert.match(id('2.759').s, /k=3\\pm2/);
  assert.match(id('2.734').s, /x\^2-2x\+2m-12=0/);
});

test('andragradsfunktion_graf (2.1390–2.1421) och hela området', () => {
  const omr = bank.filter((q) => q.omr === 'andragradsfunktion_graf');
  assert.equal(omr.length, 69);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Leftrightarrow|aligned|\\quad|[Aa]lltså|[Dd]essutom|>Kontroll</, q.id);
  }
});

test('fran_graf_till_formel (2.07–2.325): vald form och insättning i steg', () => {
  for (const x of ['2.07', '2.23', '2.47', '2.64', '2.87', '2.105', '2.149', '2.150', '2.158', '2.167', '2.259', '2.274', '2.324', '2.325']) {
    const q = id(x);
    assert.equal(q.omr, 'fran_graf_till_formel', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s + q.ledtrad, /\\Rightarrow|aligned|[Aa]lltså| x²| y-axeln/, x);
  }
  assert.match(id('2.259').t, /<circle/);
});

test('fran_graf_till_formel (2.326–2.747): vald form och insättning i steg', () => {
  for (const x of ['2.326', '2.327', '2.328', '2.329', '2.330', '2.331', '2.332', '2.333', '2.572', '2.736', '2.747']) {
    const q = id(x);
    assert.equal(q.omr, 'fran_graf_till_formel', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s + q.ledtrad, /\\Rightarrow|\\Leftrightarrow|\\quad|aligned|[Aa]lltså| x²| y-axeln|[Vv]ertex|1213203/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x + d.etikett);
  }
});

test('fran_graf_till_formel (2.1049–2.1060): avläsning och regel i steg', () => {
  for (let n = 1049; n <= 1060; n++) {
    const q = id('2.' + n);
    assert.equal(q.omr, 'fran_graf_till_formel', q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(q.s + q.ledtrad, /\\Rightarrow|\\quad|aligned| x-axeln| y-axeln/, q.id);
  }
  assert.match(id('2.1051').ledtrad, /x=r/);
});

test('fran_graf_till_formel (2.1422–2.1443): en räkning per rad och rubriker med innehåll', () => {
  for (let n = 1422; n <= 1443; n++) {
    const q = id('2.' + n);
    assert.equal(q.omr, 'fran_graf_till_formel', q.id);
    assert.doesNotMatch(q.s, /aligned|\\Rightarrow|>Kontroll<|>Läs av<|>Svaret</, q.id);
  }
});

test('fran_graf_till_formel (2.1444–2.1453) och hela området', () => {
  for (const x of ['2.1452', '2.1453']) assert.match(id(x).s, /Här är \\\(p=/, x);
  const omr = bank.filter((q) => q.omr === 'fran_graf_till_formel');
  assert.equal(omr.length, 69);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Leftrightarrow|aligned|\\quad|[Aa]lltså|[Dd]essutom|>Kontroll<|>Svaret<|>Läs av</, q.id);
  }
});

test('symmetrilinje_extrempunkt (2.08–2.323): kvadratkomplettering och symmetri i steg', () => {
  for (const x of ['2.08', '2.46', '2.85', '2.157', '2.238', '2.247', '2.314', '2.315', '2.316', '2.317', '2.318', '2.319', '2.320', '2.321', '2.322', '2.323']) {
    const q = id(x);
    assert.equal(q.omr, 'symmetrilinje_extrempunkt', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|[Aa]lltså|lodrät/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x);
  }
  assert.match(id('2.315').s, /Alternativ: kvadratkomplettera/);
  assert.match(id('2.315').s, /<svg /);
});

test('symmetrilinje_extrempunkt (2.504–2.1071): symmetrilinje och extrempunkt med motivering', () => {
  for (const x of ['2.504', '2.505', '2.547', '2.548', '2.565', '2.566', '2.612', '2.735', '2.748', '2.1061', '2.1062', '2.1064', '2.1065', '2.1068', '2.1069', '2.1070', '2.1071']) {
    const q = id(x);
    assert.equal(q.omr, 'symmetrilinje_extrempunkt', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Leftrightarrow|\\q?quad|aligned|[Aa]lltså/, x);
  }
  assert.match(id('2.1068').s, /Här är \\\(p=-4\\\) och \\\(q=-5\\\)/);
});

test('symmetrilinje_extrempunkt (2.1454–2.1485) och hela området', () => {
  const omr = bank.filter((q) => q.omr === 'symmetrilinje_extrempunkt');
  assert.equal(omr.length, 69);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Leftrightarrow|aligned|\\q?quad|[Aa]lltså|[Dd]essutom|>Kontroll<|>Svaret<|>Läs av</, q.id);
  }
  assert.match(id('2.1477').t, /Höjdaxeln har ingen skala/);
});

test('andragradsfunktioner_tillampningar (2.24–2.253): sammanhang, symmetri och pq i steg', () => {
  for (const x of ['2.24', '2.31', '2.35', '2.65', '2.80', '2.106', '2.120', '2.155', '2.156', '2.162', '2.166', '2.253']) {
    const q = id(x);
    assert.equal(q.omr, 'andragradsfunktioner_tillampningar', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|\\q?quad|[Aa]lltså|2a\)|2\(-0/, x);
  }
  for (const x of ['2.106', '2.120', '2.156', '2.166']) assert.match(id(x).s, /Här är \\\(p=/, x);
});

test('andragradsfunktioner_tillampningar (2.267–2.453): sammanhang, symmetri och pq i steg', () => {
  for (const x of ['2.267', '2.275', '2.334', '2.335', '2.336', '2.337', '2.338', '2.339', '2.340', '2.341', '2.343', '2.452', '2.453']) {
    const q = id(x);
    assert.equal(q.omr, 'andragradsfunktioner_tillampningar', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|\\q?quad|[Aa]lltså|ungefär| x²|2\\cdot-/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x);
  }
  for (const x of ['2.335', '2.343', '2.453']) assert.match(id(x).s, /Här är \\\(p=/, x);
});

test('andragradsfunktioner_tillampningar (2.517–2.1087): steg i A-uppgifter och delkort', () => {
  for (const x of ['2.517', '2.614', '2.615', '2.619', '2.623', '2.703', '2.707', '2.708', '2.710', '6.12', '2.1085', '2.1087']) {
    const q = id(x);
    assert.equal(q.omr, 'andragradsfunktioner_tillampningar', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\iff|aligned|\\q?quad|[Aa]lltså|[Uu]ngefär|2\\cdot\(-2\)\}|<strong>Idé/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x);
  }
  for (const x of ['2.517', '2.614', '2.623']) assert.match(id(x).s, /p=-/, x);
});

test('andragradsfunktioner_tillampningar (2.1088–2.1274): rubriker i sammanhanget och ledtrådar i matematikläge', () => {
  const ids = ['2.1088', '2.1089', '2.1090', '2.1091', '2.1093', '2.1094', '2.1095', '2.1096', '2.1262', '2.1264',
    '2.1266', '2.1267', '2.1268', '2.1269', '2.1270', '2.1271', '2.1272', '2.1273', '2.1274'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'andragradsfunktioner_tillampningar', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|\\q?quad|[Aa]lltså|>(Kontroll|Tolka|Tolka lösningarna|Högsta höjden)</, x);
    assert.doesNotMatch(q.ledtrad || '', /h\([tx]\) = /, x);
  }
  for (const x of ['2.1095', '2.1271', '2.1274']) assert.match(id(x).s, /Här är \\\(p=/, x);
});

test('andragradsfunktioner_tillampningar (2.1278–2.1290) och hela området: steg utan aligned, ⇒ och b/2a', () => {
  for (const x of ['2.1278', '2.1279', '2.1280', '2.1281', '2.1282', '2.1283', '2.1287', '2.1288', '2.1289', '2.1290']) {
    assert.match(id(x).s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(id(x).ledtrad || '', /[VAhT]\([xt]\) = /, x);
  }
  for (const x of ['2.1287', '2.1288', '2.1289', '2.1290']) assert.match(id(x).s, /Här är \\\(p=/, x);
  const omr = bank.filter((q) => q.omr === 'andragradsfunktioner_tillampningar');
  assert.equal(omr.length, 76);
  for (const q of omr) {
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.match(q.s, /facit-rubrik/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\iff|aligned|\\q?quad|[Aa]lltså|ungefär|2a\)/, q.id);
  }
});

test('potensregler (2.172–2.680): potenslagen i rubriken, en lag per steg och egna ledtrådar', () => {
  for (const x of ['2.172', '2.173', '2.174', '2.187', '2.189', '2.192', '2.224', '2.526', '2.674', '2.675', '2.676',
    '2.677', '2.678', '2.679', '2.680']) {
    const q = id(x);
    assert.equal(q.omr, 'potensregler', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|\\q?quad|[Aa]lltså|Svar:<\/strong> et|potenslagarna stegvis|1\/3/, x);
    assert.doesNotMatch(q.ledtrad, /Försök först skriva om/, x);
  }
});

test('potensregler (2.682–2.691): nivå 4–5 med tricket i rubriken och egna ledtrådar', () => {
  for (const x of ['2.682', '2.683', '2.684', '2.685', '2.686', '2.687', '2.688', '2.689', '2.690', '2.691']) {
    const q = id(x);
    assert.equal(q.omr, 'potensregler', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|\\q?quad|[Aa]lltså|Därmed/, x);
    assert.doesNotMatch(q.ledtrad, /Försök först skriva om/, x);
  }
  for (const x of ['2.686', '2.691']) assert.match(id(x).s, /Dela det/, x);
  assert.match(id('2.689').s, /Multiplicera de två sambanden/);
});

test('potensregler (2.1781–2.1805) och hela området: en räkning per rad, inga ⇒ och aligned', () => {
  for (const x of ['2.681', '2.1781', '2.1791', '2.1797', '2.1800', '2.1801', '2.1802', '2.1803', '2.1805']) {
    assert.match(id(x).s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
  }
  const omr = bank.filter((q) => q.omr === 'potensregler');
  assert.equal(omr.length, 75);
  for (const q of omr) {
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.match(q.s, /facit-rubrik/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\iff|aligned|\\q?quad|[Aa]lltså|ungefär|Försök först skriva om/, q.id);
    assert.doesNotMatch(q.ledtrad || '', /Försök först skriva om/, q.id);
  }
});

test('potensekvationer (2.197–2.382): metoden i rubriken och en räkning per rad', () => {
  for (const x of ['2.197', '2.198', '2.231', '2.233', '2.234', '2.235', '2.236', '2.242', '2.252', '2.265', '2.348',
    '2.349', '2.350', '2.381', '2.382']) {
    const q = id(x);
    assert.equal(q.omr, 'potensekvationer', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|\\q?quad|[Aa]lltså|Summan av rötterna/, x);
  }
  assert.match(id('2.233').s, /Här är \\\(p=-a\\\) och \\\(q=4\\\)/);
});

test('potensekvationer (2.601–2.1158): roten vid udda och jämn exponent, fallen i 2.656 och pq i 2.652', () => {
  for (const x of ['2.601', '2.625', '2.652', '2.656', '2.695', '2.700', '2.1155', '2.1156', '2.1157', '2.1158']) {
    const q = id(x);
    assert.equal(q.omr, 'potensekvationer', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\iff|aligned|\\q?quad|[Aa]lltså|[Uu]ngefär|\(u-2\)\(u-3\)/, x);
  }
  assert.equal((id('2.656').s.match(/Svar:/g) || []).length, 1);
  assert.match(id('2.652').s, /Här är \\\(p=-5\\\) och \\\(q=6\\\)/);
});

test('potensekvationer (2.1251–2.1261): kontrollrubriker som säger vad som prövas, figurerna kvar', () => {
  for (const x of ['2.1251', '2.1252', '2.1253', '2.1255', '2.1257', '2.1258', '2.1259', '2.1260', '2.1261']) {
    const q = id(x);
    assert.equal(q.omr, 'potensekvationer', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|\\q?quad|>Kontroll</, x);
  }
  for (const x of ['2.1252', '2.1253']) assert.match(id(x).s, /<svg/, x);
});

test('potensekvationer (2.1806–2.1837) och hela området: en räkning per rad och basen i rubriken', () => {
  for (const x of ['2.1816', '2.1821', '2.1825', '2.1828', '2.1834', '2.1837']) {
    assert.match(id(x).s, /Jämn exponent: \\\(\(/, x);
  }
  const omr = bank.filter((q) => q.omr === 'potensekvationer');
  assert.equal(omr.length, 77);
  for (const q of omr) {
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\iff|aligned|\\q?quad|[Aa]lltså|ungefär|>Kontroll</, q.id);
  }
});

test('potensfunktioner (2.243–2.358): x = 1 ger a, kvoten tar bort a och k^n i rubrikerna', () => {
  for (const x of ['2.243', '2.277', '2.346', '2.347', '2.351', '2.352', '2.353', '2.354', '2.355', '2.356', '2.357', '2.358']) {
    const q = id(x);
    assert.equal(q.omr, 'potensfunktioner', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|\\q?quad|[Aa]lltså|Elevens/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x);
  }
  assert.match(id('2.357').s, /125 %.*237,5 %/s);
  assert.match(id('2.358').s, /Alices påstående är fel/);
});

test('potensfunktioner (2.462–2.1182): rubriker med sambandet och delsteg i A-uppgifterna', () => {
  for (const x of ['2.462', '2.463', '2.464', '2.465', '2.518', '2.573', '2.606', '2.737', '2.758', '2.1171', '2.1173',
    '2.1175', '2.1179', '2.1180', '2.1182']) {
    const q = id(x);
    assert.equal(q.omr, 'potensfunktioner', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|\\q?quad|[Aa]lltså|Sätt in x-värdet i funktionsuttrycket/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x);
  }
  for (const x of ['2.737', '2.758']) assert.equal((id(x).s.match(/facit-svar/g) || []).length, 2, x);
});

test('potensfunktioner (2.1715–2.1740) och hela området: en räkning per rad, rubriker som säger vad som prövas', () => {
  for (const x of ['2.1715', '2.1716', '2.1723', '2.1724', '2.1727', '2.1728', '2.1729', '2.1730', '2.1732', '2.1734',
    '2.1736', '2.1737', '2.1738', '2.1740']) assert.doesNotMatch(id(x).s, />(Kontroll|Slutsats|Beräkna|Några värden)</, x);
  const omr = bank.filter((q) => q.omr === 'potensfunktioner');
  assert.equal(omr.length, 69);
  for (const q of omr) {
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\iff|aligned|\\q?quad|[Aa]lltså|ungefär/, q.id);
  }
});

test('exponentialfunktioner (2.11–2.458): startvärde och förändringsfaktor i rubrikerna, ledtråd i alla delkort', () => {
  for (const x of ['2.11', '2.25', '2.36', '2.51', '2.66', '2.76', '2.91', '2.108', '2.116', '2.278', '2.457', '2.458']) {
    const q = id(x);
    assert.equal(q.omr, 'exponentialfunktioner', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|\\q?quad|[Aa]lltså|ungefär/, x);
    for (const d of q.spelDelar || []) {
      assert.match(d.s, /facit-rubrik/, x);
      assert.ok(d.ledtrad && d.ledtrad.length > 20, x + ' ' + d.etikett);
    }
  }
});

test('exponentialfunktioner (2.459–2.1116): faktorer med tal i rubrikerna, pq-formeln i 2.618', () => {
  for (const x of ['2.459', '2.460', '2.461', '2.528', '2.549', '2.555', '2.556', '2.557', '2.599', '2.605', '2.618',
    '2.1109', '2.1111', '2.1112', '2.1113', '2.1114', '2.1115', '2.1116']) {
    const q = id(x);
    assert.equal(q.omr, 'exponentialfunktioner', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\iff|aligned|\\q?quad|[Aa]lltså|[Uu]ngefär|[Dd]essutom|Avrunda|Sätt in x-värdet/, x);
    for (const d of q.spelDelar || []) { assert.match(d.s, /facit-rubrik/, x); assert.ok(d.ledtrad, x); }
  }
  assert.match(id('2.618').s, /pq-formeln med \\\(p=-1\\\) och \\\(q=-6\\\)/);
});

test('exponentialfunktioner (2.768, 2.1550–2.1581) och hela området: rubriker som säger vad tolkningen gäller', () => {
  for (const x of ['2.768', '2.1550', '2.1551', '2.1552', '2.1556', '2.1559', '2.1560', '2.1565', '2.1567', '2.1569',
    '2.1571', '2.1572', '2.1573', '2.1574', '2.1576', '2.1577', '2.1579', '2.1580', '2.1581'])
    assert.doesNotMatch(id(x).s, />(Tolka|Kontroll|Svar|Pröva heltal|Kontroll med kronor)</, x);
  assert.match(id('2.768').s, /Pröva hela år/);
  const omr = bank.filter((q) => q.omr === 'exponentialfunktioner');
  assert.equal(omr.length, 72);
  for (const q of omr) {
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\iff|aligned|\\q?quad|[Aa]lltså|[Uu]ngefär/, q.id);
  }
});

test('cirka i stället för ungefär och dessutom i klara områden (1.345, 2.1132, 2.1137, 2.1152)', () => {
  for (const x of ['1.345', '2.1132', '2.1137', '2.1152']) {
    const q = id(x);
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.doesNotMatch(s, /[Uu]ngefär|[Dd]essutom/, x);
  }
  assert.match(id('2.1152').s, /Cirka 6,2 cm/);
});

test('exponentialgraf (2.12–2.366): rubriker som säger vad som läses av, ledtråd i alla delkort', () => {
  for (const x of ['2.12', '2.52', '2.90', '2.101', '2.248', '2.260', '2.359', '2.360', '2.361', '2.362', '2.363',
    '2.364', '2.365', '2.366']) {
    const q = id(x);
    assert.equal(q.omr, 'exponentialgraf', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|aligned|\\q?quad|[Aa]lltså|[Dd]essutom|Elevens/, x);
    for (const d of q.spelDelar || []) { assert.match(d.s, /facit-rubrik/, x); assert.ok(d.ledtrad, x + d.etikett); }
  }
  assert.match(id('2.366').s, /<svg/);
});

test('exponentialgraf (2.493–2.784): avläsning och samband i rubrikerna, lg i 2.751 utan ⇔', () => {
  for (const x of ['2.493', '2.494', '2.495', '2.496', '2.579', '2.751', '2.778', '2.779', '2.780', '2.781', '2.782',
    '2.783', '2.784']) {
    const q = id(x);
    assert.equal(q.omr, 'exponentialgraf', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Leftrightarrow|aligned|\\q?quad|[Aa]lltså|[Uu]ngefär|Beräkna potensen vid x = 0/, x);
  }
  assert.match(id('2.751').s, /Lös \\\(6\^x=12\\\) med lg/);
});

test('exponentialgraf (2.1195–2.1228): en räkning per rad i stället för gathered, rubriker som säger vad som prövas', () => {
  for (const x of ['2.1195', '2.1197', '2.1201', '2.1202', '2.1203', '2.1204', '2.1205', '2.1206', '2.1223', '2.1224',
    '2.1225', '2.1226', '2.1227', '2.1228']) {
    const q = id(x);
    assert.equal(q.omr, 'exponentialgraf', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s + q.ledtrad, /\\Rightarrow|gathered|aligned|\\q?quad|[Aa]lltså|[Uu]ngefär|>Kontrollera ett värde till</, x);
  }
});

test('exponentialgraf (2.1914–2.1932) och hela området: avläsning och prövning i rubrikerna', () => {
  for (const x of ['2.1914', '2.1917', '2.1924', '2.1925', '2.1926', '2.1927', '2.1928', '2.1929', '2.1930', '2.1932'])
    assert.doesNotMatch(id(x).s, />(Läs av|Formeln|Jämför|Kontroll)</, x);
  const omr = bank.filter((q) => q.omr === 'exponentialgraf');
  assert.equal(omr.length, 81);
  for (const q of omr) {
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\Leftrightarrow|\\iff|aligned|gathered|\\q?quad|[Aa]lltså|[Uu]ngefär|[Dd]essutom/, q.id);
  }
});

test('jamfora_exponential_potens (2.27–2.380): rubriker som säger vad som prövas, delkort med eget facit', () => {
  for (const x of ['2.27', '2.68', '2.110', '2.199', '2.200', '2.201', '2.202', '2.203', '2.204', '2.230', '2.232', '2.380']) {
    const q = id(x);
    assert.equal(q.omr, 'jamfora_exponential_potens', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    const s = q.s + q.ledtrad + (q.spelDelar || []).map((d) => d.s + d.ledtrad).join('');
    assert.doesNotMatch(s, /\\Rightarrow|aligned|gathered|\\q?quad|[Aa]lltså|[Uu]ngefär|eleven/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x);
  }
  assert.doesNotMatch(id('2.201').t, /\\qquad/);
});

test('jamfora_exponential_potens (2.444–2.803): numrerade steg utan ⇒ och \\quad, rubriker som säger vad som prövas', () => {
  for (const x of ['2.444', '2.445', '2.446', '2.447', '2.456', '2.511', '2.512', '2.757', '2.798', '2.799', '2.800', '2.801',
    '2.802', '2.803']) {
    const q = id(x);
    assert.equal(q.omr, 'jamfora_exponential_potens', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    const s = q.s + q.ledtrad + (q.spelDelar || []).map((d) => d.s + d.ledtrad).join('');
    assert.doesNotMatch(s, /\\Rightarrow|aligned|gathered|\\q?quad|[Aa]lltså|[Uu]ngefär|Avrunda|[x3]³|3ˣ/, x);
  }
});

test('jamfora_exponential_potens (2.1183–2.1193): kännetecknet i rubriken med matematik, inga upprepade rubriker', () => {
  for (const x of ['2.1183', '2.1184', '2.1186', '2.1187', '2.1188', '2.1189', '2.1190', '2.1192', '2.1193']) {
    const q = id(x);
    assert.equal(q.omr, 'jamfora_exponential_potens', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.match(q.ledtrad, /\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|[Aa]lltså|[Uu]ngefär/, x);
  }
  assert.match(id('2.1188').s, /1\{,\}9\\cdot10\^8/);
});

test('jamfora_exponential_potens (2.1619–2.1645) och hela området: lodräta tabeller, inga allmänna rubriker', () => {
  for (const x of ['2.1619', '2.1623', '2.1630', '2.1632', '2.1633', '2.1634', '2.1635', '2.1636', '2.1637', '2.1638', '2.1639',
    '2.1640', '2.1641', '2.1642', '2.1643', '2.1645'])
    assert.doesNotMatch(id(x).s, />(Slutsats|Tolka|Svar|Differensen|Läs av i figuren|Kontroll[^<]*)</, x);
  for (const x of ['2.1635', '2.1636', '2.1641', '2.1645']) {
    const rad = id(x).s.match(/<thead><tr>[\s\S]*?<\/tr>/)[0];
    assert.equal((rad.match(/<th /g) || []).length, 3, x);
  }
  const omr = bank.filter((q) => q.omr === 'jamfora_exponential_potens');
  assert.equal(omr.length, 73);
  for (const q of omr) {
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\Leftrightarrow|\\iff|aligned|gathered|\\q?quad|[Aa]lltså|[Uu]ngefär|[Dd]essutom/, q.id);
  }
});

test('logaritmbegreppet (2.13–2.500): rubriker för just det talet, ingen gemensam mallrubrik, en räkning per rad', () => {
  const ids = ['2.13', '2.53', '2.181', '2.182', '2.183', '2.184', '2.185', '2.186', '2.213', '2.214', '2.215', '2.216', '2.262',
    '2.498', '2.499', '2.500'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'logaritmbegreppet', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    const s = q.s + q.ledtrad + (q.spelDelar || []).map((d) => d.s + d.ledtrad).join('');
    assert.doesNotMatch(s, /\\Rightarrow|\\Leftrightarrow|\\iff|\\q?quad|[Aa]lltså|[Uu]ngefär|Tiologaritmen: \\\(\\lg a=b\\\) betyder/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-rubrik/, x);
  }
});

test('logaritmbegreppet (2.534–2.764): numrerade steg, pq-formeln i 2.739, inga mallrubriker', () => {
  for (const x of ['2.534', '2.535', '2.559', '2.603', '2.714', '2.738', '2.739', '2.752', '2.753', '2.754', '2.764']) {
    const q = id(x);
    assert.equal(q.omr, 'logaritmbegreppet', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    const s = q.s + (q.spelDelar || []).map((d) => d.s).join('');
    assert.doesNotMatch(s, /\\Rightarrow|\\Leftrightarrow|\\q?quad|[Aa]lltså|[Uu]ngefär|Tiologaritmen: \\\(\\lg a=b\\\) betyder/, x);
  }
  assert.match(id('2.739').s, /pq-formeln/);
  assert.doesNotMatch(id('2.739').s, /\(u-2\)\(u-5\)/);
});

test('logaritmbegreppet (2.1097–2.1107): formeln eller talet i rubriken, en räkning per rad', () => {
  for (const x of ['2.1097', '2.1098', '2.1101', '2.1103', '2.1104', '2.1105', '2.1106', '2.1107']) {
    const q = id(x);
    assert.equal(q.omr, 'logaritmbegreppet', x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Leftrightarrow|\\q?quad|[Aa]lltså|[Uu]ngefär|[Aa]vrunda/, x);
  }
});

test('logaritmbegreppet (2.1681–2.1708) och hela området: ingen upprepad definitionsrubrik, en räkning per rad', () => {
  for (const x of ['2.1681', '2.1682', '2.1683', '2.1685', '2.1689', '2.1690', '2.1692', '2.1693', '2.1695', '2.1697', '2.1698',
    '2.1703', '2.1704', '2.1705', '2.1707', '2.1708'])
    assert.doesNotMatch(id(x).s, /Definitionen: \\\(\\lg a=x\\\)|>(Tolka|Kvoten|Rimlighet|Beräkna med räknaren)</, x);
  assert.match(id('2.1708').s, /x=0\\\) eller \\\(x=1/);
  const omr = bank.filter((q) => q.omr === 'logaritmbegreppet');
  assert.equal(omr.length, 74);
  for (const q of omr) {
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\Leftrightarrow|\\iff|aligned|gathered|\\q?quad|[Aa]lltså|[Uu]ngefär|[Dd]essutom/, q.id);
  }
});

test('logaritmlagar (2.26–2.529): lagen namngiven i rubriken, pq-formeln i 2.218, hela svarsrader', () => {
  for (const x of ['2.26', '2.54', '2.67', '2.109', '2.217', '2.218', '2.220', '2.241', '2.250', '2.263', '2.281', '2.467', '2.468',
    '2.469', '2.470', '2.529']) {
    const q = id(x);
    assert.equal(q.omr, 'logaritmlagar', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s + q.ledtrad, /\\Rightarrow|\\q?quad|[Aa]lltså|[Uu]ngefär|lg a − lg b|lg\(\(x−1\)/, x);
  }
  assert.match(id('2.218').s, /pq-formeln/);
  assert.doesNotMatch(id('2.218').s, /\(x-10\)\(x\+4\)/);
  assert.doesNotMatch(id('2.67').s, />et är 2/);
  assert.doesNotMatch(id('2.468').t, /Endast svar/);
});

test('logaritmlagar (2.616–2.641): definitionsvillkor och lag i rubrikerna, pq-formeln för alla andragradsekvationer', () => {
  for (const x of ['2.616', '2.617', '2.621', '2.626', '2.632', '2.633', '2.634', '2.635', '2.636', '2.637', '2.638', '2.639',
    '2.640', '2.641']) {
    const q = id(x);
    assert.equal(q.omr, 'logaritmlagar', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\iff|\\q?quad|[Aa]lltså|[Uu]ngefär|<strong>Idé/, x);
  }
  for (const x of ['2.634', '2.637', '2.638', '2.639', '2.640']) assert.match(id(x).s, /pq-formeln/, x);
  assert.doesNotMatch(id('2.640').s, /\(x-4\)\(x\+3\)/);
  for (const x of ['2.638', '2.639']) assert.doesNotMatch(id(x).t, /\\\[/, x);
});

test('logaritmlagar (2.642–2.698, 6.06): definitionsvillkor först, pq-formeln i 2.643 och 2.646', () => {
  for (const x of ['2.642', '2.643', '2.644', '2.645', '2.646', '2.647', '2.648', '2.649', '2.693', '2.698', '6.06']) {
    const q = id(x);
    assert.equal(q.omr, 'logaritmlagar', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\iff|\\Rightarrow|\\q?quad|[Aa]lltså|[Uu]ngefär|Det dolda steget/, x);
  }
  for (const x of ['2.643', '2.646']) assert.match(id(x).s, /pq-formeln/, x);
  for (const x of ['2.642', '2.643', '2.646', '2.647', '2.649']) assert.match(id(x).s, /facit-rubrik[^>]*>Definitionsvillkor/, x);
});

test('logaritmlagar (2.1302–2.1325) och hela området: en räkning per rad, lag eller likhet i rubriken', () => {
  for (const x of ['2.1302', '2.1303', '2.1304', '2.1305', '2.1306', '2.1307', '2.1308', '2.1310', '2.1311', '2.1312', '2.1320',
    '2.1321', '2.1322', '2.1323', '2.1325'])
    assert.doesNotMatch(id(x).s, />Talen innanför (är|måste vara) lika</, x);
  const omr = bank.filter((q) => q.omr === 'logaritmlagar');
  assert.equal(omr.length, 85);
  for (const q of omr) {
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\Leftrightarrow|\\iff|aligned|gathered|\\q?quad|[Aa]lltså|[Uu]ngefär|[Dd]essutom/, q.id);
  }
});

test('exponentialekvationer (2.14–2.279): potensen isoleras och logaritmeras, inga svarsinstruktioner i texten', () => {
  for (const x of ['2.14', '2.15', '2.55', '2.56', '2.77', '2.95', '2.117', '2.196', '2.221', '2.222', '2.223', '2.229', '2.249',
    '2.261', '2.279']) {
    const q = id(x);
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.equal(q.omr, 'exponentialekvationer', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(s, /\\Rightarrow|\\iff|\\q?quad|aligned|[Aa]lltså|[Uu]ngefär|Avrunda/, x);
  }
  for (const x of ['2.77', '2.117']) assert.doesNotMatch(id(x).t, /Endast svar/, x);
  for (const x of ['2.221', '2.223']) assert.doesNotMatch(id(x).ledtrad, /digital/, x);
  for (const x of ['2.56', '2.221', '2.223', '2.229']) assert.doesNotMatch(id(x).s, /GeoGebra/, x);
});

test('exponentialekvationer (2.378–2.622): potenser i båda leden samlas till en kvot, nivå 1 utan ⇒-kedja', () => {
  for (const x of ['2.378', '2.379', '2.440', '2.441', '2.442', '2.443', '2.508', '2.509', '2.510', '2.542', '2.552', '2.576',
    '2.586', '2.588', '2.611', '2.622']) {
    const q = id(x);
    assert.equal(q.omr, 'exponentialekvationer', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\iff|\\q?quad|aligned|[Aa]lltså|[Uu]ngefär|Idé/, x);
  }
  for (const x of ['2.440', '2.508', '2.510', '2.622']) assert.match(id(x).s, /blir en kvot/, x);
  assert.doesNotMatch(id('2.622').t, /\\qquad/);
  for (const x of ['2.379', '2.441']) assert.doesNotMatch(id(x).ledtrad, /digital|[Aa]vrunda|NLös/, x);
});

test('exponentialekvationer (2.650–2.665): pq-formeln för andragradsekvationerna i u, ingen faktorisering', () => {
  for (const x of ['2.650', '2.651', '2.653', '2.654', '2.655', '2.657', '2.658', '2.659', '2.660', '2.661', '2.662', '2.663',
    '2.664', '2.665']) {
    const q = id(x);
    assert.equal(q.omr, 'exponentialekvationer', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\iff|\\q?quad|aligned|[Aa]lltså|[Uu]ngefär|[Ff]aktorisera/, x);
  }
  for (const x of ['2.650', '2.653', '2.654', '2.655', '2.657']) assert.match(id(x).s, /pq-formeln/, x);
  for (const x of ['2.650', '2.654', '2.655', '2.657']) assert.doesNotMatch(id(x).s, /\(u[-+]\d+\)\(u[-+]\d+\)|\(\du-1\)/, x);
});

test('exponentialekvationer (2.699–2.715, 6.05, 2.1238–2.1249) och hela området: en räkning per rad och specifika rubriker', () => {
  assert.match(id('2.713').s, /pq-formeln/);
  assert.doesNotMatch(id('2.712').s, /[Ee]leven/);
  assert.match(id('2.712').s, /olikhetstecknet vänds/);
  for (const x of ['2.1238', '2.1239', '2.1242', '2.1243', '2.1248', '2.1249']) assert.match(id(x).s, /facit-rubrik">Pröva/, x);
  const omr = bank.filter((q) => q.omr === 'exponentialekvationer');
  assert.equal(omr.length, 67);
  for (const q of omr) {
    const s = q.s + (q.spelDelar || []).map((d) => d.s || '').join('');
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(s, /\\Rightarrow|\\Leftrightarrow|\\iff|aligned|gathered|\\q?quad|[Aa]lltså|[Uu]ngefär|[Dd]essutom|facit-rubrik">(Kontroll|Svar|Slutsats)</, q.id);
  }
});

test('regressionsanalys_olika_modeller (2.17–2.119): stegfacit för resonemangen, inget ord extrapolation', () => {
  for (const x of ['2.17', '2.28', '2.37', '2.39', '2.58', '2.69', '2.72', '2.79', '2.92', '2.100', '2.112', '2.119']) {
    const q = id(x);
    assert.equal(q.omr, 'regressionsanalys_olika_modeller', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    const text = JSON.stringify([q.t, q.s, q.ledtrad, q.kgInstruktion, q.alternativ, q.spelDelar]);
    assert.doesNotMatch(text, /[Ee]xtrapol|[Ii]nterpol|[Aa]lltså|[Uu]ngefär|[Dd]essutom|\\Rightarrow|\\q?quad/, x);
  }
  for (const x of ['2.39', '2.100']) assert.match(id(x).s, /max-width:380px/, x);
});

test('regressionsanalys_olika_modeller (2.240–2.374): stegfacit, flervalen förklarar det rätta alternativet, 2.372 riktat', () => {
  for (const x of ['2.240', '2.254', '2.266', '2.282', '2.367', '2.368', '2.369', '2.370', '2.371', '2.372', '2.373', '2.374']) {
    const q = id(x);
    assert.equal(q.omr, 'regressionsanalys_olika_modeller', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    const text = JSON.stringify([q.t, q.s, q.ledtrad, q.kgInstruktion, q.alternativ, q.spelDelar]);
    assert.doesNotMatch(text, /[Ee]xtrapol|[Aa]lltså|[Uu]ngefär|[Dd]essutom|\\\\q?quad|[Ee]levens|intervalleten/, x);
  }
  assert.match(id('2.372').s, /geogebra-kalkylblad-perspektiv\.png/);
  assert.match(id('2.369').s, /Liams påstående/);
});

test('regressionsanalys_olika_modeller (2.454–2.711): stegfacit, delade facit, ingen ungefär i uppgiftstexterna', () => {
  for (const x of ['2.454', '2.455', '2.477', '2.478', '2.479', '2.480', '2.513', '2.514', '2.582', '2.583', '2.600', '2.613',
    '2.711']) {
    const q = id(x);
    assert.equal(q.omr, 'regressionsanalys_olika_modeller', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    const text = JSON.stringify([q.t, q.s, q.ledtrad, q.kgInstruktion, q.alternativ, q.spelDelar]);
    assert.doesNotMatch(text, /[Ee]xtrapol|[Aa]lltså|[Uu]ngefär|[Dd]essutom|\\\\q?quad|facit-metod/, x);
  }
  assert.doesNotMatch(id('2.711').ledtrad, /x = 0/);
  assert.match(id('2.480').t, /vid vilken tidpunkt/);
});

test('regressionsanalys_olika_modeller (2.769–2.907): stegfacit, inget extrapolera, GeoGebra i 2.769', () => {
  for (const x of ['2.769', '2.770', '2.771', '2.772', '2.773', '2.774', '2.775', '2.776', '2.777', '2.900', '2.901', '2.902',
    '2.904', '2.905', '2.907']) {
    const q = id(x);
    assert.equal(q.omr, 'regressionsanalys_olika_modeller', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    const text = JSON.stringify([q.t, q.s, q.ledtrad, q.kgInstruktion, q.alternativ, q.spelDelar]);
    assert.doesNotMatch(text, /[Ee]xtrapol|[Aa]lltså|[Uu]ngefär|[Dd]essutom|\\\\q?quad|QuadReg|på räknaren/, x);
  }
  assert.equal(id('2.769').geogebra, true);
  assert.match(id('2.773').s, /geogebra-kalkylblad-perspektiv\.png/);
});

test('regressionsanalys_olika_modeller (2.1934–2.1965): en räkning per rad, ingen -b/(2a), området klart', () => {
  for (const x of ['2.1934', '2.1935', '2.1940', '2.1950', '2.1951', '2.1954', '2.1955', '2.1957', '2.1958', '2.1960', '2.1961',
    '2.1962', '2.1965']) {
    const q = id(x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /aligned|\\q?quad|\\Rightarrow|facit-rubrik">(Kontroll|Tolkning|Rimlighet)</, x);
  }
  for (const x of ['2.769', '2.1965']) assert.doesNotMatch(id(x).s, /frac\{b\}\{2a\}|2a\)/, x);
  assert.match(id('2.1965').s, /x\^2-4\{,\}4x-7\{,\}2=0/);
  const omr = bank.filter((q) => q.omr === 'regressionsanalys_olika_modeller');
  assert.equal(omr.length, 87);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.doesNotMatch(q.s, /aligned|\\Rightarrow|\\Leftrightarrow|[Ee]xtrapol/, q.id);
  }
});

test('geometriska_begrepp_definitioner (3.01–3.224): stegfacit med figur, ledtrådar som inte ger svaret', () => {
  const ids = ['3.01', '3.31', '3.93', '3.94', '3.96', '3.189', '3.190', '3.191', '3.192', '3.210', '3.211', '3.212', '3.213',
    '3.214', '3.215', '3.216', '3.217', '3.218', '3.219', '3.220', '3.221', '3.222', '3.223', '3.224'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'geometriska_begrepp_definitioner', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(JSON.stringify([q.t, q.s, q.ledtrad, q.spelDelar]), /[Aa]lltså|[Uu]ngefär|Rätt svar:|Identifiera först/, x);
  }
  for (const x of ['3.01', '3.31', '3.93', '3.94', '3.189', '3.190', '3.191', '3.210', '3.211', '3.215', '3.216', '3.217',
    '3.218', '3.219', '3.221', '3.224']) assert.match(id(x).s, /<svg/, x);
  assert.doesNotMatch(id('3.93').ledtrad, /motsvarande position/);
  assert.doesNotMatch(id('3.210').ledtrad, /begränsad i båda ändar/);
  assert.match(id('3.189').spelDelar[0].s, /Korda\./);
});

test('geometriska_begrepp_definitioner (3.291–3.2081, 6.07): stegfacit, nya figurer, inga ⇒', () => {
  const ids = ['3.291', '3.303', '3.321', '3.327', '3.347', '3.351', '3.494', '3.495', '3.496', '3.505', '6.07', '3.2068',
    '3.2069', '3.2070', '3.2071', '3.2072', '3.2073', '3.2074', '3.2075', '3.2076', '3.2077', '3.2078', '3.2079', '3.2080',
    '3.2081'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'geometriska_begrepp_definitioner', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Leftrightarrow|\\q?quad|facit-rubrik">(Definition|Lös|Kontroll|Slutsats)</, x);
  }
  for (const x of ['3.321', '3.327', '3.351', '3.494', '3.505', '3.2069', '3.2070', '3.2071', '3.2073']) {
    assert.match(id(x).s, /<svg/, x);
  }
  assert.match(id('3.496').s, /p=3/);
  assert.doesNotMatch(id('3.494').s, /<p>Kl\.<\/p>/);
});

test('geometriska_begrepp_definitioner (3.2191–3.2209): en räkning per rad, området klart', () => {
  for (const x of ['3.2191', '3.2192', '3.2196', '3.2197', '3.2200', '3.2202', '3.2203', '3.2205', '3.2206', '3.2207', '3.2208',
    '3.2209']) {
    const q = id(x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /aligned|\\q?quad|\\Rightarrow|facit-rubrik">Kontroll</, x);
    assert.doesNotMatch(q.ledtrad, /(^|[ (])[vnxk]( |\.|\?|$)/, x);
  }
  const omr = bank.filter((q) => q.omr === 'geometriska_begrepp_definitioner');
  assert.equal(omr.length, 81);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.doesNotMatch(q.s, /aligned|\\Rightarrow|\\Leftrightarrow/, q.id);
  }
});

test('sats_bevis (3.11–3.207): stegfacit som prövar riktningarna, ingen mallmening, motexempelfigurer', () => {
  const ids = ['3.11', '3.21', '3.40', '3.51', '3.71', '3.72', '3.83', '3.104', '3.105', '3.106', '3.107', '3.117', '3.118',
    '3.124', '3.125', '3.136', '3.137', '3.194', '3.196', '3.207'];
  for (const x of ids) {
    const q = id(x);
    assert.equal(q.omr, 'sats_bevis', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(JSON.stringify([q.t, q.s, q.ledtrad]), /Kontrollera riktningen i påståendet|[Aa]lltså|\\\\q?quad/, x);
  }
  for (const x of ['3.11', '3.71', '3.136']) assert.match(id(x).s, /<svg/, x);
  assert.match(id('3.11').s, /Svar:<\/strong> Nej/);
  assert.doesNotMatch(id('3.107').ledtrad, /är alltid delbart med 3/);
});

test('sats_bevis (3.225–3.239): vinkelbevis med sambandet i rubriken och en räkning per rad', () => {
  for (let n = 225; n <= 239; n++) {
    const q = id(`3.${n}`);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|[Aa]lltså/, q.id);
  }
  assert.match(id('3.238').s, /Sidovinklar: \\\(u\+z=180\^\\circ\\\)/);
  assert.match(id('3.237').s, /y=192\^\\circ-2x/);
  assert.equal(id('3.237').ledtrad.includes('\\(y\\)'), true);
});

test('sats_bevis (3.248–3.356): riktning eller motexempel i rubriken, inga räknepilar', () => {
  for (const x of ['3.248', '3.249', '3.250', '3.251', '3.252', '3.277', '3.278', '3.279', '3.280', '3.281', '3.300', '3.304',
    '3.324', '3.328', '3.329', '3.348', '3.352', '3.356']) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Leftrightarrow x|[Aa]lltså/, x);
  }
  assert.match(id('3.281').s, /x\(x-4\)=0/);
  assert.match(id('3.348').s, /Motexempel: \\\(n=3\\\)/);
});

test('sats_bevis (3.426–3.506): stegfacit, delfacit per del och området klart', () => {
  for (const x of ['3.426', '3.427', '3.428', '3.429', '3.430', '3.431', '3.432', '3.433', '3.434', '3.435', '3.436', '3.437',
    '3.506']) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Longrightarrow|\\q?quad|\\text\{summan|[Aa]lltså|Kontroll:/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-steglista/, `${x} ${d.etikett}`);
  }
  assert.doesNotMatch(id('3.429').s, /[Ee]leven/);
  assert.doesNotMatch(id('3.432').spelDelar[0].s, /70\^\\circ/);
  const omr = bank.filter((q) => q.omr === 'sats_bevis');
  assert.equal(omr.length, 79);
  for (const q of omr) assert.match(q.s, /facit-steglista/, q.id);
});

test('sats_bevis (3.2122–3.2168): rubriker med matematik, området klart', () => {
  for (const x of ['3.2122', '3.2123', '3.2124', '3.2125', '3.2126', '3.2127', '3.2128', '3.2129', '3.2130', '3.2166', '3.2167',
    '3.2168']) {
    const q = id(x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(JSON.stringify([q.s, q.alternativ || []]), /[Aa]lltså|\\\\Leftrightarrow x|\\\\ \\\\Rightarrow/, x);
  }
  assert.doesNotMatch(id('3.2130').t, /Rightarrow/);
  assert.match(id('3.2130').t, /\(a\+b\)\(a-b\)=b\(a-b\)/);
  const omr = bank.filter((q) => q.omr === 'sats_bevis');
  assert.equal(omr.length, 79);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(q.s, /aligned|\\q?quad|\\Longrightarrow/, q.id);
  }
});

test('yttervinkelsatsen (3.02–3.173): satsen i rubriken, figur i facit och yttervinkeln i 3.02 uträknad', () => {
  for (const x of ['3.02', '3.16', '3.32', '3.46', '3.68', '3.120', '3.127', '3.154', '3.155', '3.156', '3.172', '3.173']) {
    const q = id(x);
    assert.equal(q.omr, 'yttervinkelsatsen', x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|[Aa]lltså/, x);
  }
  for (const x of ['3.02', '3.16', '3.32', '3.46', '3.68', '3.120', '3.155', '3.172', '3.173']) assert.match(id(x).s, /<svg/, x);
  assert.match(id('3.02').s, /3\\cdot23\^\\circ=69\^\\circ/);
  assert.match(id('3.68').s, /Sidovinklar: \\\(v=180\^\\circ-72\^\\circ\\\)/);
});

test('yttervinkelsatsen (3.181–3.355): satsen med uppgiftens vinklar i rubriken, en räkning per rad', () => {
  const ids = ['3.181', '3.182', '3.197', '3.198', '3.270', '3.271', '3.272', '3.273', '3.274', '3.275', '3.276', '3.292', '3.306',
    '3.322', '3.330', '3.346', '3.355'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /aligned|gathered|\\Rightarrow|\\q?quad|[Aa]lltså|facit-rubrik">Kontroll/, x);
    for (const d of q.spelDelar || []) assert.doesNotMatch(d.s, /\\Rightarrow|\\q?quad/, `${x} ${d.etikett}`);
  }
  for (const x of ['3.270', '3.272', '3.273', '3.276', '3.292', '3.346', '3.355']) assert.match(id(x).s, /<svg/, x);
  assert.match(id('3.182').s, /x_1=8\\text\{ eller \}x_2=-5/);
});

test('yttervinkelsatsen (3.383–3.392): egna ledtrådar i stället för mallen, en räkning per rad', () => {
  for (let n = 383; n <= 392; n++) {
    const q = id(`3.${n}`);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(q.s, /gathered|\\Rightarrow|\\q?quad|facit-rubrik">Kontroll/, q.id);
    assert.doesNotMatch(q.ledtrad, /I vissa uppgifter/, q.id);
  }
  assert.match(id('3.389').s, /angle B=90\^\\circ\\\): triangeln är rätvinklig/);
});

test('yttervinkelsatsen (3.490–3.562): stegfacit, figurer med hjälplinje och stjärnans trianglar', () => {
  for (const x of ['3.490', '3.491', '3.499', '3.509', '3.555', '3.556', '3.557', '3.558', '3.559', '3.560', '3.561', '3.562']) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|[Aa]lltså|Kontroll/, x);
  }
  for (const x of ['3.490', '3.556', '3.560']) assert.match(id(x).s, /<svg/, x);
  assert.match(id('3.556').s, /hjälplinjen från \\\(A\\\) genom \\\(D\\\)/i);
});

test('yttervinkelsatsen (3.2053–3.2165): matematik i rubrikerna, området klart', () => {
  for (const x of ['3.2053', '3.2054', '3.2055', '3.2056', '3.2057', '3.2058', '3.2059', '3.2060', '3.2061', '3.2062', '3.2063',
    '3.2064', '3.2065', '3.2066', '3.2067', '3.2165']) {
    const q = id(x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|facit-rubrik">(Kontroll|Lös|Allmänt|Yttervinkelsatsen)</, x);
  }
  const omr = bank.filter((q) => q.omr === 'yttervinkelsatsen');
  assert.equal(omr.length, 67);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(q.s, /aligned|gathered|\\q?quad|\\Rightarrow/, q.id);
  }
});

test('randvinkel_medelpunkt (3.03–3.87): satsen i rubriken, figurer vid diameter och inskriven fyrhörning', () => {
  for (const x of ['3.03', '3.17', '3.27', '3.33', '3.41', '3.42', '3.47', '3.56', '3.61', '3.67', '3.78', '3.87']) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|[Aa]lltså|Rätt svar:/, x);
  }
  for (const x of ['3.27', '3.33', '3.41', '3.56', '3.61', '3.78', '3.87']) assert.match(id(x).s, /<svg/, x);
  assert.match(id('3.27').s, /Thales sats/);
  assert.match(id('3.41').s, /360\^\\circ-b/);
  for (const x of ['3.03', '3.42', '3.78']) assert.match(id(x).spelDelar[1].ledtrad, /\\\(/, x);
});

test('randvinkel_medelpunkt (3.91–3.208): stegfacit, begreppsfigurer och Thales-figurer', () => {
  for (const x of ['3.91', '3.92', '3.95', '3.113', '3.114', '3.132', '3.157', '3.158', '3.159', '3.180', '3.208']) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|[Aa]lltså/, x);
  }
  for (const x of ['3.91', '3.92', '3.95', '3.113', '3.114', '3.158', '3.159', '3.180', '3.208']) assert.match(id(x).s, /<svg/, x);
  assert.match(id('3.158').ledtrad, /Thales/);
  for (const x of ['3.132', '3.180']) assert.match(id(x).spelDelar[1].ledtrad, /\\\(/, x);
});

test('randvinkel_medelpunkt (3.293–3.382): vinklar och båge i rubrikerna, ekvationer rad för rad', () => {
  const ids = ['3.293', '3.307', '3.308', '3.331', '3.332', '3.345', '3.361'];
  for (let n = 363; n <= 382; n++) ids.push(`3.${n}`);
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|gathered|aligned|facit-rubrik">(Lös ekvationen|Kontrollera)/, x);
  }
  for (const x of ['3.307', '3.332', '3.345']) assert.match(id(x).s, /<svg/, x);
  assert.match(id('3.374').s, /behövs inte/);
});

test('randvinkel_medelpunkt (3.414–3.425): stegfacit på nivå 3–5, delfacit och figurer i 3.419 och 3.423', () => {
  for (let n = 414; n <= 425; n++) {
    const x = `3.${n}`;
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Longrightarrow|\\q?quad|[Aa]lltså|<p>Kontroll/, x);
    for (const d of q.spelDelar || []) assert.match(d.s, /facit-steglista/, `${x}${d.etikett}`);
  }
  assert.match(id('3.419').spelDelar[1].s, /<svg/);
  assert.doesNotMatch(id('3.419').spelDelar[0].s, /<svg/);
  assert.match(id('3.423').s, /<svg/);
  assert.doesNotMatch(id('3.422').spelDelar[0].s, /85\^\\circ/);
});

test('randvinkel_medelpunkt (3.500–3.2163): sista delen, området klart', () => {
  const ids = ['3.500', '3.501', '3.507', '3.511', '3.516', '3.2029', '3.2030', '3.2031', '3.2032', '3.2033', '3.2034',
    '3.2131', '3.2132', '3.2133', '3.2134', '3.2135', '3.2136', '3.2137', '3.2138', '3.2139', '3.2163'];
  for (const x of ids) assert.doesNotMatch(id(x).s, /facit-rubrik">(Lös|Kontroll|Kommentar|Randvinkelsatsen|Vinkelsumman)</, x);
  assert.doesNotMatch(id('3.500').t, /\\q?quad/);
  for (const x of ['3.501', '3.2032', '3.2034', '3.2135']) assert.match(id(x).s, /<svg/, x);
  const omr = bank.filter((q) => q.omr === 'randvinkel_medelpunkt');
  assert.equal(omr.length, 83);
  for (const q of omr) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id);
    assert.doesNotMatch(q.s, /aligned|gathered|\\q?quad|\\Rightarrow|\\Leftrightarrow|\\Longrightarrow/, q.id);
  }
});

test('pythagoras (3.04–3.145): sambandet i rubriken, figurer med den sökta sidan och pq rad för rad', () => {
  const ids = ['3.04', '3.34', '3.76', '3.90', '3.103', '3.123', '3.129', '3.138', '3.139', '3.140', '3.141', '3.142',
    '3.143', '3.144', '3.145'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|aligned|[Aa]lltså|ungefär/, x);
  }
  for (const x of ['3.04', '3.34', '3.76', '3.90', '3.103', '3.129', '3.138', '3.139', '3.144']) assert.match(id(x).s, /<svg/, x);
  for (const x of ['3.123', '3.141', '3.143']) assert.match(id(x).s, /Pq-formeln: \\\(x=-\\frac p2/, x);
  assert.match(id('3.145').spelDelar[0].s, /h=6/);
  assert.doesNotMatch(id('3.145').spelDelar[0].s, /48/);
});

test('pythagoras (3.187–3.353): roten utskriven i rubriken och figurer där de saknades', () => {
  const ids = ['3.187', '3.193', '3.199', '3.200', '3.240', '3.241', '3.242', '3.243', '3.302', '3.310', '3.333', '3.353'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|aligned|facit-rubrik">(Dra roten ur|Lös ut x²|Pythagoras sats)</, x);
  }
  for (const x of ['3.193', '3.199', '3.241', '3.242', '3.243', '3.302']) assert.match(id(x).s, /<svg/, x);
  assert.match(id('3.187').s, /Sätt in p och q/);
});

test('pythagoras (3.455–3.503): problemlösning i steg, utvikta ytor som figur och egna delfacit', () => {
  const ids = ['3.455', '3.456', '3.457', '3.458', '3.459', '3.460', '3.461', '3.462', '3.463', '3.465', '3.503'];
  for (const x of ids) {
    const q = id(x);
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.match(d.s, /facit-steglista/, x);
      assert.doesNotMatch(d.s, /\\Rightarrow|\\Longrightarrow|\\q?quad|aligned|[Aa]lltså|ungefär/, x);
    }
  }
  for (const x of ['3.456', '3.503', '3.465']) assert.match(id(x).s, /<svg/, x);
  assert.doesNotMatch(id('3.462').spelDelar[0].s, /15 cm|54/);
  assert.match(id('3.465').s, /Svar:<\/strong> Nej, med räta hörn skulle diagonalen vara 100 cm\./);
});

test('pythagoras (3.624–3.634, 3.2000–3.2008, 3.2148–3.2155): sambandet i rubriken och flervalens svar motiveras', () => {
  const ids = ['3.624', '3.625', '3.626', '3.627', '3.628', '3.629', '3.630', '3.631', '3.632', '3.633', '3.634',
    '3.2000', '3.2001', '3.2002', '3.2003', '3.2004', '3.2005', '3.2006', '3.2007', '3.2008',
    '3.2148', '3.2149', '3.2150', '3.2151', '3.2152', '3.2153', '3.2154', '3.2155'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|aligned|gathered|[Aa]lltså|[Uu]ngefär/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">(Pythagoras sats|Dra roten ur|Arean|Skillnad|Tolka|Rimlighet)</, x);
  }
  assert.match(id('3.633').s, /Svar:<\/strong> Ja, eftersom/);
  assert.match(id('3.634').s, /Svar:<\/strong> Nej, eftersom/);
  assert.match(id('3.2154').s, /2Rh\+h\^2/);
  assert.match(id('3.2007').s, /<svg/);
});

test('likformighet (3.07–3.161): proportionen i rubriken, skuggfigurer och 3.161 utan höjdsatsen', () => {
  const ids = ['3.07', '3.14', '3.29', '3.35', '3.43', '3.48', '3.57', '3.73', '3.77', '3.86', '3.121', '3.130', '3.160',
    '3.161'];
  for (const x of ids) {
    const q = id(x);
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.match(d.s, /facit-steglista/, x);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
      assert.doesNotMatch(d.s, /\\Rightarrow|\\q?quad|aligned|[Aa]lltså|ungefär/, x);
    }
  }
  for (const x of ['3.57', '3.86', '3.160']) assert.match(id(x).s, /<svg[\s\S]*person/, x);
  assert.doesNotMatch(id('3.161').s + id('3.161').ledtrad, /höjdsats|h\^2=pq/);
  assert.match(id('3.161').s, /\\frac\{h\}\{4\}=\\frac\{9\}\{h\}/);
});

test('likformighet (3.209–3.404): proportionen i rubriken och delfacit som står på egna ben', () => {
  const ids = ['3.209', '3.246', '3.247', '3.297', '3.311', '3.335', '3.398', '3.399', '3.400', '3.401', '3.402', '3.403',
    '3.404'];
  for (const x of ids) {
    const q = id(x);
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.match(d.s, /facit-steglista/, x);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
      assert.doesNotMatch(d.s, /facit-metod|\\Rightarrow|\\q?quad|[Aa]lltså/, x);
    }
  }
  for (const x of ['3.399', '3.400']) assert.doesNotMatch(id(x).ledtrad, /^<p>a\)/, x);
  assert.match(id('3.402').spelDelar[1].s, /x=2\{,\}0/);
  assert.match(id('3.404').spelDelar[1].s, /24\\cdot\\frac94/);
});

test('likformighet (3.409–3.517): stegfacit, pq-formeln i 3.412 och 3.411 a avslöjar inte formeln i b', () => {
  const ids = ['3.409', '3.411', '3.412', '3.466', '3.467', '3.468', '3.469', '3.470', '3.475', '3.476', '3.477', '3.481',
    '3.504', '3.512', '3.517'];
  for (const x of ids) {
    const q = id(x);
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.match(d.s, /facit-steglista/, x);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
      assert.doesNotMatch(d.s, /facit-metod|\\Rightarrow|\\q?quad|[Aa]lltså|[Uu]ngefär|facit-rubrik">Räkna x/, x);
    }
  }
  assert.match(id('3.412').spelDelar[1].s, /Pq-formeln/);
  assert.doesNotMatch(id('3.412').s, /\(y-3\)/);
  assert.doesNotMatch(id('3.411').spelDelar[0].s, /\\frac\{8\\cdot 4/);
  assert.match(id('3.411').spelDelar[0].s, /25h=72/);
});

test('likformighet (3.636–3.2170, 6.08): skalan i rubriken och svar som stämmer med frågan', () => {
  const ids = ['3.636', '3.637', '3.638', '3.639', '3.640', '3.641', '3.642', '3.643', '3.644', '3.645', '3.647', '6.08',
    '3.2009', '3.2010', '3.2011', '3.2012', '3.2013', '3.2014', '3.2015', '3.2016', '3.2169', '3.2170'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\Leftarrow|\\q?quad|[Aa]lltså|facit-rubrik">(Lös|Multiplicera|Sidan|Priset|Proportionen)</, x);
  }
  assert.match(id('3.645').s, /Svar:<\/strong> Ja, eftersom vinklarna är lika stora/);
  assert.match(id('3.2014').s, /Svar:<\/strong> 202,5 kr/);
});

test('topptriangel_transversal (3.08–3.186): satsen utskriven i rubriken och ledtrådar i matematikläge', () => {
  const ids = ['3.08', '3.36', '3.69', '3.97', '3.98', '3.99', '3.100', '3.101', '3.102', '3.110', '3.131', '3.162', '3.163',
    '3.164', '3.165', '3.176', '3.185', '3.186'];
  for (const x of ids) {
    const q = id(x);
    assert.doesNotMatch(q.t, /Dessutom/, x);
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.match(d.s, /facit-steglista/, x);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
      assert.doesNotMatch(d.s, /\\Rightarrow|\\q?quad|[Aa]lltså|facit-rubrik">(Topptriangelsatsen|Räkna AB|Areaskalan)</, x);
      assert.doesNotMatch(d.ledtrad || '', /(^|[ >])(AB|AD|DB|AC|AE|EC|CD|CA)([=/ .,]|$)/, x);
    }
  }
  assert.match(id('3.98').s, /Topptriangelsatsen: \\\(\\frac\{DE\}\{BC\}=\\frac\{AD\}\{AB\}\\\)/);
  assert.match(id('3.186').s, /Transversalsatsen: \\\(\\frac\{AD\}\{DB\}=\\frac\{AE\}\{EC\}\\\)/);
});

test('topptriangel_transversal (3.259–3.513): satsen i rubriken, pq i 3.489 och delfacit som står på egna ben', () => {
  const ids = ['3.259', '3.260', '3.261', '3.262', '3.298', '3.313', '3.323', '3.359', '3.393', '3.394', '3.395', '3.396',
    '3.397', '3.405', '3.407', '3.408', '3.482', '3.488', '3.489', '3.497', '3.498', '3.513'];
  for (const x of ids) {
    const q = id(x);
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.match(d.s, /facit-steglista/, x);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
      assert.doesNotMatch(d.s, /facit-metod|\\Rightarrow|\\Leftrightarrow|\\q?quad|[Aa]lltså/, x);
      assert.doesNotMatch(d.ledtrad || '', /^<p>a\)|(^|[ >])(AB|AC|CA|CF|CD|EB|BC|AD|AE)([=/ .,?]|$)/, x);
    }
  }
  assert.match(id('3.489').s, /Pq-formeln/);
  assert.match(id('3.408').spelDelar[1].s, /x=4/);
  assert.match(id('3.498').s, /H=4\{,\}8/);
  assert.doesNotMatch(id('3.407').t, /alltså/);
});

test('topptriangel_transversal (3.600–3.2175): satsen i rubriken, en räkning per rad och pq i 3.2175', () => {
  const ids = ['3.600', '3.601', '3.602', '3.603', '3.604', '3.605', '3.606', '3.607', '3.608', '3.609', '3.610', '3.611',
    '3.2017', '3.2018', '3.2019', '3.2020', '3.2021', '3.2022', '3.2140', '3.2141', '3.2142', '3.2143', '3.2144', '3.2145',
    '3.2146', '3.2147', '3.2172', '3.2174', '3.2175'];
  for (const x of ids) {
    const q = id(x);
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.match(d.s, /facit-steglista/, x);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
      assert.doesNotMatch(d.s, /facit-metod|\\Rightarrow|\\q?quad|aligned|facit-rubrik">(Lös|Längdskala|Kontroll|Tolka)</, x);
    }
  }
  assert.match(id('3.2175').s, /Pq-formeln/); assert.match(id('3.2175').s, /Sätt in p och q/);
  assert.match(id('3.2174').spelDelar[1].ledtrad, /höjd \\\(h\\\)/);
  assert.match(id('3.2174').s, /<svg/);
  assert.doesNotMatch(id('3.611').s, /alltså/);
});

test('bevis_likformighet (3.22–3.206): bevis som steglista, egna ledtrådar och figurer i 3.109 och 3.146', () => {
  const ids = ['3.22', '3.26', '3.52', '3.60', '3.81', '3.109', '3.146', '3.147', '3.148', '3.149', '3.150', '3.151',
    '3.152', '3.153', '3.177', '3.206'];
  for (const x of ids) {
    const q = id(x);
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.match(d.s, /facit-steglista/, x);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
      assert.doesNotMatch(d.s, /\\Rightarrow|\\q?quad|gathered|[Aa]lltså|[Dd]essutom|cdot15(?<!\\cdot15)/, x);
    }
    assert.doesNotMatch(q.ledtrad, /Utgå från lika vinklar eller proportionella/, x);
  }
  assert.match(id('3.109').t, /<svg/); assert.match(id('3.146').t, /<svg/);
  assert.match(id('3.177').spelDelar[1].s, /0\{,\}4\\cdot15/);
  assert.match(id('3.149').s, /\\frac hp=\\frac qh/);
  assert.equal(16 / 10, 1.6);
});

test('bevis_likformighet (3.253–3.410): steglistor, svar som alternativtexten och delkort som räknar själva', () => {
  const ids = ['3.253', '3.254', '3.255', '3.256', '3.257', '3.258', '3.282', '3.283', '3.284', '3.286', '3.314', '3.406', '3.410'];
  for (const x of ids) {
    const q = id(x);
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.match(d.s, /facit-steglista/, x);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
      assert.doesNotMatch(d.s, /facit-metod|\\Rightarrow|[Aa]lltså|[Dd]essutom/, x);
    }
    const ratt = (q.alternativ || []).find(a => a.ratt);
    if (ratt) assert.ok(q.s.includes(ratt.txt), x);
  }
  assert.doesNotMatch(id('3.286').t, /dessutom/);
  assert.match(id('3.410').spelDelar[2].s, /16\\text\{ cm\}\^2/);
  assert.equal((18 + 8) * 13 / 2, 169);
});

test('bevis_likformighet (3.438–3.487): A-bevisen som steglistor med slutsatsen som svar', () => {
  const ids = ['3.438', '3.439', '3.440', '3.441', '3.442', '3.443', '3.444', '3.445', '3.446', '3.471', '3.472', '3.473',
    '3.474', '3.480', '3.483', '3.487'];
  for (const x of ids) {
    const q = id(x);
    for (const d of [q, ...(q.spelDelar || [])]) {
      assert.match(d.s, /facit-steglista/, x);
      assert.match(d.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
      assert.doesNotMatch(d.s, /facit-metod|\\Rightarrow|\\Longrightarrow|\\q?quad|[Aa]lltså|[Dd]essutom|<ul>|Steg \d/, x);
    }
  }
  assert.match(id('3.438').s, /Kommunikation \(1 A-poäng\)/);
  assert.doesNotMatch(id('3.446').s, /Kommunikation/);
  assert.match(id('3.438').s, /facit-svar"><strong>Svar:<\/strong> \\\(\\dfrac\{BD\}\{DC\}=\\dfrac\{AB\}\{AC\}\\\)/);
  assert.doesNotMatch(id('3.445').t, /Alltså/);
  assert.equal(60 / 16, 3.75);
});

test('bevis_likformighet (3.686–3.2173): steglistor, svar som alternativtexten och inga ⇒-kedjor', () => {
  const ids = ['3.686', '3.687', '3.688', '3.689', '3.690', '3.691', '3.692', '3.693', '3.695', '3.696', '3.697', '3.2082',
    '3.2083', '3.2084', '3.2085', '3.2086', '3.2087', '3.2088', '3.2089', '3.2090', '3.2091', '3.2092', '3.2093', '3.2094',
    '3.2095', '3.2171', '3.2173'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|[Aa]lltså|facit-rubrik">(Lös|Längdskala|Motsvarande sidor|Kommentar)</, x);
    const ratt = (q.alternativ || []).filter(a => a.ratt);
    if (ratt.length === 1) assert.ok(q.s.includes(ratt[0].txt), x);
  }
  assert.doesNotMatch(JSON.stringify(id('3.2088')), /[Aa]lltså/);
  assert.equal(12 * 25 / 4 - 12, 63);
});

test('kordasatsen (3.09–3.204): satsen i rubriken, pq i egna steg och figurer där de saknades', () => {
  const ids = ['3.09', '3.10', '3.20', '3.30', '3.37', '3.44', '3.49', '3.59', '3.70', '3.79', '3.89', '3.111', '3.119', '3.122',
    '3.133', '3.166', '3.168', '3.169', '3.170', '3.178', '3.179', '3.204'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|aligned|[Aa]lltså|Utveckla och samla termer|Beräkna båda rötterna/, x);
    assert.match(q.t, /<svg/, x);
  }
  for (const x of ['3.09', '3.37', '3.49', '3.59', '3.119', '3.122', '3.133', '3.168', '3.179', '3.204']) {
    assert.match(id(x).s, /Pq-formeln/, x); assert.match(id(x).s, /Sätt in p och q/, x);
  }
  assert.doesNotMatch(id('3.89').ledtrad, /8x/);
  const x = -3 + 2 * Math.sqrt(13);
  assert.ok(Math.abs((x + 1) * (x + 5) - 48) < 1e-9);
});

test('kordasatsen och bisektrissatsen (3.299–3.529): satsen i rubriken, pq i egna steg och bevis i steg', () => {
  const ids = ['3.299', '3.315', '3.340', '3.447', '3.448', '3.449', '3.450', '3.451', '3.452', '3.453', '3.454', '3.510',
    '3.514', '3.519', '3.520', '3.521', '3.522', '3.523', '3.524', '3.525', '3.526', '3.527', '3.528', '3.529'];
  for (const x of ids) {
    const q = id(x);
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s)]) {
      assert.match(s, /facit-steglista/, x);
      assert.match(s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
      assert.doesNotMatch(s, /\\Rightarrow|\\Longrightarrow|\\q?quad|aligned|[Aa]lltså|[Uu]ngefär|<ul>/, x);
    }
  }
  for (const x of ['3.451', '3.453', '3.510', '3.527']) {
    assert.match(id(x).s, /Pq-formeln/, x); assert.match(id(x).s, /Sätt in p och q/, x);
  }
  for (const x of ['3.514', '3.519', '3.520', '3.521', '3.526', '3.527', '3.529']) assert.match(id(x).s, /Bisektrissatsen: \\\(\\dfrac\{BD\}\{DC\}=\\dfrac\{AB\}\{AC\}\\\)/, x);
  assert.match(id('3.299').t, /<svg/);
  assert.match(id('3.447').s, /Kommunikation \(1 C-poäng\)/);
  assert.match(id('3.454').spelDelar[0].s, /5 cm/);
});

test('kordasatsen och bisektrissatsen (3.612–3.2121): satsen i rubriken och figurer där de saknades', () => {
  const ids = ['3.612', '3.613', '3.614', '3.617', '3.619', '3.620', '3.621', '3.2023', '3.2024', '3.2025', '3.2026', '3.2027',
    '3.2028', '3.2115', '3.2116', '3.2117', '3.2118', '3.2119', '3.2120', '3.2121'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /\\Rightarrow|\\q?quad|aligned|[Aa]lltså|<strong>(Lös|Radien|Kordasatsen|Bisektrissatsen|Satsen)<\/strong>/, x);
    assert.match(q.t, /<svg/, x);
  }
  for (const x of ['3.614', '3.619', '3.2116']) {
    const ratt = id(x).alternativ.find(a => a.ratt).txt;
    assert.ok(id(x).s.includes('<strong>Svar:</strong> ' + ratt), x);
  }
  assert.match(id('3.2026').s, /Pq-formeln/); assert.match(id('3.2026').s, /Sätt in p och q/);
  assert.ok(Math.abs(2 * Math.sqrt(13 ** 2 - 8 ** 2) - 2 * Math.sqrt(105)) < 1e-12);
});

test('avstånds- och mittpunktsformeln (3.05–3.358): formeln i rubriken och en räkning per rad', () => {
  const ids = ['3.05', '3.06', '3.19', '3.24', '3.38', '3.50', '3.64', '3.75', '3.84', '3.85', '3.128', '3.134', '3.174', '3.175',
    '3.183', '3.201', '3.263', '3.264', '3.265', '3.266', '3.296', '3.317', '3.326', '3.341', '3.342', '3.343', '3.358'];
  for (const x of ids) {
    const q = id(x);
    for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s)]) {
      assert.match(s, /facit-steglista/, x);
      assert.match(s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
      assert.doesNotMatch(s, /\\Rightarrow|\\q?quad|aligned|[Aa]lltså/, x);
    }
  }
  for (const x of ['3.05', '3.38', '3.128', '3.264', '3.342']) assert.match(id(x).s, /Avståndsformeln: \\\(d=\\sqrt\{\(x_2-x_1\)\^2\+\(y_2-y_1\)\^2\}\\\)/, x);
  for (const x of ['3.19', '3.50', '3.84', '3.134', '3.265', '3.263']) assert.match(id(x).s, /Mittpunktsformeln: /, x);
  assert.match(id('3.201').spelDelar[1].s, /MB=/);
  assert.doesNotMatch(id('3.128').ledtrad, /6 och 8/);
});

test('avstånds- och mittpunktsformeln (3.492–3.2040): formeln i rubriken och rättade alternativ i 3.2036', () => {
  const ids = ['3.492', '3.493', '3.502', '3.508', '3.518', '3.681', '3.682', '3.684', '3.685', '6.15', '3.2035', '3.2036',
    '3.2037', '3.2038', '3.2039', '3.2040'];
  for (const x of ids) {
    const s = id(x).s;
    assert.match(s, /facit-steglista/, x);
    assert.match(s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(s, /\\Rightarrow|\\Leftrightarrow|\\q?quad|aligned|[Aa]lltså|l\.e\./, x);
  }
  assert.match(id('3.493').s, /Pq-formeln/); assert.match(id('3.493').s, /Sätt in p och q/);
  const alt = id('3.2036').alternativ;
  assert.deepEqual(alt.filter(a => a.ratt).map(a => a.txt), ['Rätvinklig']);
  assert.ok(alt.some(a => a.txt === 'Trubbvinklig') && !alt.some(a => a.txt === 'Alla sidor är olika långa'));
  assert.ok(alt.every(a => !/√40|√32|Ingen kombination/.test(a.kommentar || '')));
  for (const x of ['3.681', '3.682']) assert.ok(id(x).s.includes('<strong>Svar:</strong> ' + id(x).alternativ.find(a => a.ratt).txt), x);
});

test('avstånds- och mittpunktsformeln (3.2176–3.2241): en räkning per rad och inga allmänna rubriker', () => {
  const ids = ['3.2176', '3.2177', '3.2210', '3.2215', '3.2219', '3.2221', '3.2222', '3.2223', '3.2224', '3.2229', '3.2230',
    '3.2231', '3.2232', '3.2233', '3.2234', '3.2235', '3.2236', '3.2237', '3.2238', '3.2239', '3.2240', '3.2241'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\q?quad|aligned|\\Rightarrow|<p class="facit-rubrik">(Kontroll|Utveckla|Två punkter|Kvadrera och lös)<\/p>/, x);
    assert.doesNotMatch(q.s + q.ledtrad, /Bara y = |\(0, p\)|PA² = |MB = √/, x);
  }
  assert.equal((id('3.2176').s.match(/<svg/g) || []).length, 1);
  assert.equal((id('3.2177').s.match(/<svg/g) || []).length, 1);
});

test('koordinatgeometri, problemlösning (3.12–3.205): steglista, formler i rubrikerna och pq-formeln', () => {
  const ids = ['3.12', '3.13', '3.15', '3.23', '3.25', '3.28', '3.39', '3.45', '3.53', '3.55', '3.58', '3.63', '3.66',
    '3.74', '3.80', '3.82', '3.88', '3.112', '3.116', '3.126', '3.135', '3.188', '3.195', '3.202', '3.203', '3.205'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\q?quad|aligned|\\Rightarrow|alltså/i, x);
    assert.doesNotMatch(q.ledtrad, /Översätt den geometriska|längden 8/, x);
    for (const a of q.alternativ || []) assert.doesNotMatch(a.kommentar || '', /alltså|²/, x);
  }
  for (const x of ['3.12', '3.53']) assert.match(id(x).s, /Pq-formeln/, x);
  assert.match(id('3.53').s, /p=2\\\) och \\\(q=-40/);
  assert.equal((id('3.112').s.match(/<svg/g) || []).length, 1);
  assert.match(id('3.66').s, /Svar:<\/strong> Ja, vinkeln vid B är rät</);
});

test('koordinatgeometri, problemlösning (3.268–3.2164): steglista, rättad ledtråd i 3.362 och nya figurer', () => {
  const ids = ['3.268', '3.269', '3.287', '3.288', '3.289', '3.290', '3.319', '3.320', '3.344', '3.362', '3.413', '3.515',
    '3.663', '3.664', '3.665', '3.666', '3.667', '3.668', '3.669', '3.670', '3.671', '3.673', '3.2041', '3.2042', '3.2043',
    '3.2044', '3.2045', '3.2046', '3.2107', '3.2108', '3.2109', '3.2110', '3.2111', '3.2112', '3.2113', '3.2114', '3.2164'];
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\q?quad|aligned|gathered|\\Rightarrow|alltså|ungefär|a\.e\.|\bca\b/i, x);
    assert.doesNotMatch(q.s, /<p class="facit-rubrik">(Arean|Lös|Kontroll|Förenkla|Sidornas längder|Omkretsen)<\/p>/, x);
  }
  assert.doesNotMatch(id('3.362').ledtrad, /x-axeln/);
  for (const x of ['3.2042', '3.2114']) assert.match(id(x).t, /<svg[^>]*max-width:\d+px/, x);
  assert.doesNotMatch(id('3.2046').t, /<svg/);
  assert.doesNotMatch(id('3.515').s, /B\\'/);
});

test('geometri, problemlösning (3.478–3.554): steglista med satserna utskrivna', () => {
  const ids = ['3.530', '3.478', '3.479', '3.484', '3.485', '3.486'].concat(Array.from({ length: 24 }, (_, i) => `3.${531 + i}`));
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\q?quad|aligned|\\Rightarrow|alltså/, x);
  }
  for (const x of ['3.530', '3.535', '3.542', '3.554']) assert.match(id(x).s, /Bisektrissatsen: \\\(\\dfrac\{BD\}\{DC\}/, x);
  assert.match(id('3.541').s, /Kordasatsen: \\\(AP\\cdot PB=CP\\cdot PD/);
  assert.match(id('3.538').s, /mitt mellan nollställena/);
  assert.doesNotMatch(id('3.538').s, /\(h-4\)\^2/);
});

test('geometri, problemlösning (3.650–3.2162): steglista, formler i rubrikerna och cirka i 3.2101', () => {
  const ids = Array.from({ length: 12 }, (_, i) => `3.${650 + i}`)
    .concat(['3.2047', '3.2048', '3.2049', '3.2050', '3.2051', '3.2052'])
    .concat(Array.from({ length: 11 }, (_, i) => `3.${2096 + i}`))
    .concat(Array.from({ length: 7 }, (_, i) => `3.${2156 + i}`));
  for (const x of ids) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /\\q?quad|gathered|\\Rightarrow|alltså|ungefär/, x);
  }
  assert.ok(id('3.2101').alternativ.every(a => !/ungefär/.test(a.txt)));
  assert.match(id('3.2102').s, /50 m/);
});

test('lägesmått (4.01–4.206): en räkning per rad, formel i en rubrik och GeoGebrarader med symboler', () => {
  const ids = ['4.01', '4.10', '4.11', '4.16', '4.17', '4.23', '4.25', '4.30', '4.31', '4.32', '4.41', '4.46', '4.47', '4.54',
    '4.55', '4.60', '4.61', '4.62', '4.74', '4.76', '4.77', '4.85', '4.91', '4.96', '4.101', '4.111', '4.112', '4.119',
    '4.191', '4.192', '4.200', '4.203', '4.204', '4.205', '4.206'];
  for (const x of ids) {
    const q = id(x);
    assert.doesNotMatch(q.s, /\\q?quad|aligned|gathered|\\Rightarrow|alltså/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
  }
  assert.match(id('4.11').s, /Läs av medelvärdet \\\(\\bar x\\\)/);
  assert.match(id('4.54').ledtrad, /\\\(a\+b\\\)/);
});

test('lägesmått (4.239–4.2022): en räkning per rad, formel i rubriken och inga ord som ungefär och alltså', () => {
  const ids = ['4.239', '4.240', '4.242', '4.243', '4.244', '4.279', '4.280', '4.310', '4.311', '4.317', '4.319', '4.321',
    '4.322', '4.323', '4.324', '4.325', '4.326', '4.327', '4.367', '4.368', '4.369', '4.370', '4.373', '4.375', '6.18',
    '4.2012', '4.2013', '4.2014', '4.2015', '4.2016', '4.2017', '4.2018', '4.2019', '4.2020', '4.2021', '4.2022'];
  const utanFormel = ['4.310', '4.317', '4.2015'];
  for (const x of ids) {
    const q = id(x);
    const allt = JSON.stringify([q.t, q.s, q.alternativ, q.spelDelar]);
    assert.doesNotMatch(allt, /\\\\q?quad|aligned|gathered|\\\\Rightarrow|alltså|ungefär/, x);
    if (!utanFormel.includes(x)) assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
  }
  assert.match(id('4.279').t, /\\\(12\\\) och \\\(x\\\)/);
});

test('kvartiler och percentiler (4.02–4.363): beteckningar i rubrikerna och cirka i facit och alternativ', () => {
  const ids = ['4.02', '4.09', '4.22', '4.29', '4.33', '4.40', '4.48', '4.59', '4.63', '4.71', '4.78', '4.92', '4.98', '4.113',
    '4.120', '4.163', '4.164', '4.171', '4.183', '4.193', '4.202', '4.207', '4.208', '4.233', '4.234', '4.281', '4.293',
    '4.315', '4.352', '4.353', '4.354', '4.355', '4.358', '4.363'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|alltså|[Uu]ngefär|dessutom/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">[^<]*\b[QP]\d/, x);
  }
  const ratt = id('4.78').alternativ.find(a => a.ratt).txt;
  assert.match(ratt, /^Cirka/);
  assert.ok(id('4.78').s.replace(/\u00a0/g, ' ').includes(ratt.replace(/\u00a0/g, ' ')));
});

test('kvartiler och percentiler (4.512–4.2165): beteckningar i rubrikerna och cirka i facit', () => {
  const ids = ['4.512', '4.513', '4.514', '4.515', '4.516', '4.517', '4.518', '4.519', '4.520', '4.521', '4.2023', '4.2024',
    '4.2025', '4.2026', '4.2027', '4.2028', '4.2029', '4.2030', '4.2031', '4.2074', '4.2075', '4.2076', '4.2077', '4.2078',
    '4.2079', '4.2156', '4.2157', '4.2158', '4.2159', '4.2165'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|alltså|[Uu]ngefär|dessutom/, x);
    if (x !== '4.521') assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">[^<]*\b[QP]\d/, x);
  }
  assert.match(id('4.2079').ledtrad, /\\\(x\\\)/);
});

test('lådagram (4.03–4.278): beteckningar i rubrikerna, cirka och en räkning per rad', () => {
  const ids = ['4.03', '4.12', '4.18', '4.34', '4.42', '4.52', '4.64', '4.67', '4.79', '4.82', '4.88', '4.103', '4.108', '4.118',
    '4.125', '4.165', '4.166', '4.172', '4.194', '4.209', '4.210', '4.246', '4.247', '4.265', '4.266', '4.267', '4.268',
    '4.269', '4.270', '4.271', '4.272', '4.273', '4.274', '4.275', '4.276', '4.277', '4.278'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|alltså|[Uu]ngefär|dessutom/, x);
    if (!['4.194', '4.209'].includes(x)) assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">[^<]*\bQ[13]\b/, x);
  }
  assert.doesNotMatch(id('4.274').s, /<p>Q1/);
});

test('lådagram (4.282–4.2147): beteckningar i rubrikerna, cirka och en räkning per rad', () => {
  const ids = ['4.282', '4.294', '4.296', '4.297', '4.305', '4.316', '4.356', '4.357', '4.359', '4.360', '4.361', '4.362', '6.11',
    '4.2032', '4.2033', '4.2034', '4.2035', '4.2036', '4.2037', '4.2038', '4.2039', '4.2040', '4.2041', '4.2080', '4.2081',
    '4.2082', '4.2083', '4.2085', '4.2139', '4.2140', '4.2141', '4.2142', '4.2143', '4.2144', '4.2145', '4.2146', '4.2147'];
  const utanFormel = ['4.297', '4.2032', '4.2085', '4.2144', '4.2147'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom/, x);
    if (!utanFormel.includes(x)) assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
  }
});

test('standardavvikelse (4.04–4.241): s och x̄ i rubrikerna, ingen formel för s, cirka och en räkning per rad', () => {
  const ids = ['4.04', '4.05', '4.14', '4.21', '4.28', '4.35', '4.36', '4.43', '4.49', '4.56', '4.65', '4.68', '4.75', '4.84', '4.86',
    '4.90', '4.93', '4.97', '4.102', '4.109', '4.114', '4.121', '4.156', '4.157', '4.173', '4.174', '4.175', '4.195', '4.201',
    '4.211', '4.212', '4.213', '4.235', '4.236', '4.241'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\\\\sqrt/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
  }
  assert.match(id('4.109').spelDelar[0].s, /2\\bar x\+7=47/);
  assert.doesNotMatch(JSON.stringify(id('4.109')), /S_x|\\\\mu/);
});

test('standardavvikelse (4.283–4.392): s och x̄ i GeoGebra-rubrikerna, ingen formel för s', () => {
  const ids = ['4.283', '4.284', '4.299', '4.302', '4.328', '4.330', '4.332', '4.339', '4.341', '4.343', '4.344', '4.345', '4.346',
    '4.347', '4.348', '4.349', '4.350', '4.365', '4.366', '4.371', '4.372', '4.374', '4.384', '4.385', '4.386', '4.387', '4.388',
    '4.389', '4.390', '4.391', '4.392'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\\\\sqrt/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
  }
  assert.match(id('4.372').s, /s_y=\\dfrac\{s_x\}\{3\}/);
});

test('standardavvikelse (4.393–4.2164): s och x̄ i rubrikerna, ingen formel för s', () => {
  const ids = ['4.393', '4.394', '4.395', '4.450', '4.451', '4.452', '4.453', '4.454', '4.455', '4.456', '4.457', '4.458', '4.459',
    '4.460', '4.461', '4.462', '4.463', '4.464', '4.480', '6.09', '4.2152', '4.2153', '4.2154', '4.2155', '4.2163', '4.2164'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\\\\sqrt/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
  }
  assert.match(id('4.2154').s, /s=\\dfrac\{1\{,\}2\}\{2\}=0\{,\}6/);
});

test('normalfördelat material (4.06–4.253): μ och σ i rubrikerna, cirka och rubriker i alla steg', () => {
  const ids = ['4.06', '4.07', '4.08', '4.19', '4.20', '4.37', '4.38', '4.39', '4.44', '4.51', '4.66', '4.69', '4.72', '4.80', '4.94',
    '4.99', '4.105', '4.106', '4.107', '4.115', '4.122', '4.155', '4.176', '4.177', '4.181', '4.184', '4.197', '4.215', '4.216',
    '4.226', '4.231', '4.232', '4.248', '4.249', '4.250', '4.251', '4.252', '4.253'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /<li><p>/, x);
  }
  assert.match(id('4.80').s, /sannolikhetskalkylator: \\\(\\mu=500\\\), \\\(\\sigma=12\\\)/);
});

test('normalfördelat material (4.254–4.2151): μ och σ i rubrikerna, rubriker i alla steg', () => {
  const ids = ['4.254', '4.255', '4.256', '4.257', '4.258', '4.259', '4.260', '4.261', '4.262', '4.263', '4.264', '4.285', '4.286',
    '4.298', '4.301', '4.304', '4.306', '4.475', '4.476', '4.477', '4.478', '4.479', '6.10', '4.2042', '4.2043', '4.2044', '4.2045',
    '4.2046', '4.2047', '4.2048', '4.2049', '4.2050', '4.2051', '4.2148', '4.2149', '4.2150', '4.2151'];
  const utanFormel = ['4.475', '4.476', '4.2048'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b/, x);
    if (!utanFormel.includes(x)) assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /<li><p>/, x);
  }
  assert.match(id('6.10').s, /facit-steglista/);
  assert.match(id('4.285').s, /80\\,920/);
});

test('normalfördelning med digitala verktyg (4.13–4.528): μ och σ i rubrikerna, GeoGebra i stället för z-värden', () => {
  const ids = ['4.13', '4.26', '4.27', '4.45', '4.53', '4.57', '4.58', '4.70', '4.81', '4.87', '4.89', '4.95', '4.100', '4.104',
    '4.110', '4.116', '4.117', '4.123', '4.124', '4.151', '4.152', '4.153', '4.178', '4.217', '4.218', '4.237', '4.287', '4.288',
    '4.295', '4.522', '4.523', '4.524', '4.525', '4.526', '4.527', '4.528'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /<li><p>/, x);
  }
  for (const x of ['4.288', '4.295']) {
    const q = id(x);
    assert.equal(q.geogebra, true, x);
    assert.doesNotMatch(q.s + q.ledtrad, /\bz\b|standardnormal|inversen/, x);
  }
  assert.deepEqual(id('4.288').rättSvar, [2.41, 0.194]);
  assert.deepEqual(id('4.295').rättSvar, [7.8, 25]);
});

test('normalfördelning med digitala verktyg (4.529–4.2324): μ, σ och P(...) i rubrikerna, en räkning per rad', () => {
  const ids = ['4.529', '4.530', '4.2086', '4.2087', '4.2088', '4.2089', '4.2090', '4.2091', '4.2092', '4.2093', '4.2094', '4.2095',
    '4.2120', '4.2121', '4.2122', '4.2123', '4.2124', '4.2125', '4.2126', '4.2127', '4.2199', '4.2201', '4.2206', '4.2213', '4.2214',
    '4.2220', '4.2221', '4.2224', '4.2225', '4.2227', '4.2228', '4.2229', '4.2312', '4.2322', '4.2323', '4.2324'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /<li><p>/, x);
  }
  assert.match(id('4.2322').s, /P\(50\\le X\\le60\)\\approx23\{,\}56/);
});

test('linjär regression (4.15–4.182): rubriker med modellen, en räkning per rad, inget ”extrapolation”', () => {
  const ids = ['4.15', '4.24', '4.136', '4.137', '4.138', '4.139', '4.140', '4.141', '4.143', '4.144', '4.145', '4.146',
    '4.147', '4.148', '4.158', '4.159', '4.160', '4.182'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b|[Ee]xtrapol/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /<li><p>/, x);
  }
  assert.match(id('4.138').s, /Välj Linjär och läs av modellen för tabellens värden: \\\(y=2\{,\}5x\+4\{,\}7\\\)/);
  assert.doesNotMatch(id('4.136').spelDelar[0].s, /5\{,\}09/);
});

test('linjär regression (4.198–4.2261): rubriker med modellen, flervalens svar är alternativets text', () => {
  const ids = ['4.198', '4.230', '4.290', '4.291', '4.396', '4.397', '4.398', '4.399', '4.400', '4.401', '6.17', '4.2056',
    '4.2057', '4.2058', '4.2059', '4.2060', '4.2096', '4.2097', '4.2098', '4.2099', '4.2100', '4.2101', '4.2102', '4.2103',
    '4.2104', '4.2105', '4.2112', '4.2113', '4.2114', '4.2115', '4.2116', '4.2117', '4.2118', '4.2119', '4.2162', '4.2245',
    '4.2246', '4.2248', '4.2250', '4.2252', '4.2253', '4.2255', '4.2256', '4.2260', '4.2261'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b|[Ee]xtrapol/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /<li><p>/, x);
    if (q.alternativ) {
      const ratt = q.alternativ.filter(a => a.ratt).map(a => a.txt);
      assert.ok(ratt.some(t => q.s.includes('<strong>Svar:</strong> ' + t)), x);
    }
  }
  assert.deepEqual(id('4.396').alternativ.map(a => a.txt), ['Diagram A', 'Diagram B', 'Diagram C']);
  assert.doesNotMatch(id('4.2100').t, /qquad/);
});

test('korrelationskoefficient (4.126–4.190): rubriker om r, flervalens svar börjar med alternativets text', () => {
  const ids = ['4.126', '4.127', '4.128', '4.129', '4.130', '4.131', '4.132', '4.133', '4.134', '4.135', '4.149', '4.150',
    '4.161', '4.162', '4.167', '4.168', '4.169', '4.170', '4.179', '4.180', '4.185', '4.186', '4.187', '4.188', '4.189', '4.190'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /<li><p>/, x);
    if (q.alternativ) {
      const ratt = q.alternativ.filter(a => a.ratt).map(a => a.txt);
      assert.ok(ratt.some(t => q.s.includes('<strong>Svar:</strong> ' + t)), x);
    }
  }
  assert.ok(id('4.128').alternativ.some(a => a.ratt && a.txt === 'Sambanden är lika starka men har motsatt riktning'));
});

test('korrelationskoefficient (4.221–4.2290): rubriker om r, inga summatecken eller formel för r', () => {
  const ids = ['4.221', '4.238', '4.289', '4.292', '4.300', '4.2052', '4.2053', '4.2054', '4.2055', '4.2106', '4.2107',
    '4.2108', '4.2109', '4.2110', '4.2111', '4.2128', '4.2129', '4.2130', '4.2131', '4.2132', '4.2290'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b|\\\\sum|\\\\sqrt|LinReg/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /<li><p>/, x);
    if (q.alternativ) {
      const ratt = q.alternativ.filter(a => a.ratt).map(a => a.txt);
      assert.ok(ratt.some(t => q.s.includes('<strong>Svar:</strong> ' + t)), x);
    }
  }
  assert.equal(id('4.300').geogebra, true);
  assert.equal(id('4.289').geogebra, true);
  assert.match(id('4.292').s, /0\.1612/);
});

test('korrelationskoefficient (4.376–4.383): steglista per del, GeoGebras r och figurerna kvar', () => {
  const ids = ['4.376', '4.377', '4.378', '4.379', '4.380', '4.381', '4.382', '4.383'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b|\\\\sum|\\\\sqrt/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(q.s, /<svg/, x);
    for (const d of q.spelDelar || []) {
      if (!d.alternativ) continue;
      const ratt = d.alternativ.find(a => a.ratt).txt;
      assert.ok(d.s.includes('<strong>Svar:</strong> ' + ratt), x + d.etikett);
    }
  }
  assert.match(id('4.376').spelDelar[2].s, /−0\.2514/);
  assert.match(id('4.379').spelDelar[1].s, /−0\.6411/);
});

test('tabeller och diagram (4.307–4.2011): rubriker som säger vad som läses av eller räknas', () => {
  const ids = ['4.307', '4.308', '4.309', '4.312', '4.314', '4.318', '4.320', '4.500', '4.501', '4.502', '4.503', '4.505',
    '4.506', '4.507', '4.508', '4.509', '4.510', '4.2000', '4.2001', '4.2002', '4.2003', '4.2004', '4.2005', '4.2006',
    '4.2007', '4.2008', '4.2009', '4.2010', '4.2011'];
  const ord = ['4.307', '4.308', '4.309', '4.500', '4.502', '4.503', '4.505', '4.510', '4.2007'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad, d.alternativ])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b/, x);
    assert.match(q.s, /facit-steglista/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">(Läs av i (diagrammet|tabellen)|Addera|Andel|Skillnad)</, x);
    if (!ord.includes(x)) assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    if (q.alternativ) {
      const ratt = q.alternativ.filter(a => a.ratt).map(a => a.txt);
      assert.ok(ratt.some(t => q.s.includes('<strong>Svar:</strong> ' + t)), x);
    }
  }
  assert.equal(id('4.320').rättSvar, 'Nej, B har cirka 79 % klara totalt, medan A har 70 %.');
});

test('tabeller och diagram (4.2061–4.2196): rubriker som säger vad som räknas, en räkning per rad', () => {
  const ids = ['4.2061', '4.2062', '4.2063', '4.2064', '4.2065', '4.2066', '4.2067', '4.2068', '4.2069', '4.2070', '4.2071',
    '4.2072', '4.2073', '4.2133', '4.2134', '4.2135', '4.2136', '4.2137', '4.2138', '4.2160', '4.2161', '4.2168', '4.2183',
    '4.2185', '4.2186', '4.2187', '4.2188', '4.2189', '4.2190', '4.2191', '4.2193', '4.2195', '4.2196'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b/, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">(Läs av|Subtrahera|Addera|Andel|Skillnad|Jämför|Kontroll|Lös|Antal)</, x);
    if (q.alternativ) {
      const ratt = q.alternativ.filter(a => a.ratt).map(a => a.txt);
      assert.ok(ratt.some(t => q.s.includes('<strong>Svar:</strong> ' + t)), x);
    }
  }
});

test('ekonomiprogrammet (5.01–5.20): steglistor med rubriker i stället för tomma rubriker och mallledtrådar', () => {
  const ids = ['5.01', '5.02', '5.03', '5.04', '5.05', '5.06', '5.07', '5.08', '5.09', '5.10', '5.11', '5.12', '5.13',
    '5.14', '5.15', '5.16', '5.17', '5.18', '5.19', '5.20'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">—</, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.ledtrad, /Identifiera startvärde och förändringsfaktor|Skilj på riktning, styrka och orsak/, x);
  }
  assert.match(id('5.08').s, /156\s600 kr/);
  assert.match(id('5.15').s, /1\{,\}129\^x/);
  assert.equal(id('5.14').alternativ.find(a => a.ratt).txt, 'Butik B');
});

test('ekonomiprogrammet (5.21–5.177): steglistor, pq-formeln och grafisk lösning i GeoGebra', () => {
  const ids = ['5.21', '5.22', '5.23', '5.24', '5.25', '5.26', '5.27', '5.28', '5.29', '5.30', '5.61', '5.62', '5.63',
    '5.67', '5.138', '5.139', '5.140', '5.142', '5.150', '5.151', '5.152', '5.173', '5.177'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, (q.spelDelar || []).map(d => [d.s, d.ledtrad])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">—</, x);
    if (x !== '5.27') assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.ledtrad, /Identifiera startvärde och förändringsfaktor|Skilj på riktning, styrka och orsak|Identifiera \\\(\\mu/, x);
  }
  for (const x of ['5.23', '5.26', '5.61']) assert.doesNotMatch(id(x).t, /qquad/, x);
  assert.match(id('5.23').s, /c\)<\/span>/);
  assert.match(id('5.62').spelDelar[3].s, /p\\le100/);
  assert.match(id('5.22').s, /50\\pm5/);
});

test('samhällsvetenskapsprogrammet (5.103–5.128): steglistor, inga förbjudna begrepp i ledtrådarna', () => {
  const ids = ['5.103', '5.104', '5.105', '5.106', '5.107', '5.108', '5.109', '5.110', '5.111', '5.113', '5.115', '5.116',
    '5.117', '5.118', '5.119', '5.120', '5.121', '5.122', '5.123', '5.124', '5.125', '5.126', '5.127', '5.128'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, (q.spelDelar || []).map(d => [d.s, d.ledtrad])]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b|extrapol|interpol/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">—</, x);
    if (x !== '5.128') assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    if (q.alternativ) assert.ok(q.alternativ.filter(a => a.ratt).some(a => q.s.includes('<strong>Svar:</strong> ' + a.txt)), x);
  }
  assert.doesNotMatch(id('5.126').ledtrad, /2a/);
  assert.doesNotMatch(id('5.122').t, /qquad/);
  assert.match(id('5.117').s, /6\\pm\\sqrt6/);
});

test('samhällsvetenskapsprogrammet (5.129–5.188): steglistor med formel i rubriken', () => {
  const ids = ['5.129', '5.130', '5.131', '5.132', '5.133', '5.134', '5.135', '5.136', '5.168', '5.169', '5.174', '5.178',
    '5.183', '5.184', '5.185', '5.186', '5.187', '5.188'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b|extrapol|[Ee]levens/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">—</, x);
    if (x !== '5.168') assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    if (q.alternativ) assert.ok(q.alternativ.filter(a => a.ratt).some(a => q.s.includes('<strong>Svar:</strong> ' + a.txt)), x);
  }
  assert.doesNotMatch(id('5.131').t, /qquad/);
  assert.match(id('5.174').s, /1\{,\}0137/);
});

test('vård och omsorg (5.31–5.52): steglistor, egna ledtrådar och eget huvudfacit', () => {
  const ids = ['5.31', '5.32', '5.34', '5.35', '5.36', '5.37', '5.39', '5.40', '5.42', '5.43', '5.46', '5.47', '5.49',
    '5.50', '5.51', '5.52'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, q.spelDelar]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b|extrapol/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">—</, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
  }
  for (const x of ['5.31', '5.43']) {
    const d = id(x).spelDelar;
    assert.equal(new Set(d.map(k => k.ledtrad)).size, 3, x);
  }
  assert.match(id('5.43').s, /17\s520/);
  assert.match(id('5.51').s, /x_T=10/);
});

test('vård och omsorg (5.53–5.180): steglistor, grafisk lösning och eget huvudfacit', () => {
  const ids = ['5.54', '5.55', '5.56', '5.57', '5.58', '5.59', '5.60', '5.64', '5.68', '5.146', '5.147', '5.157', '5.158',
    '5.175', '5.179'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, q.spelDelar]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b|extrapol/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">—</, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
  }
  for (const x of ['5.56', '5.57', '5.60']) {
    const d = id(x).spelDelar;
    assert.equal(new Set(d.map(k => k.ledtrad)).size, 3, x);
  }
  assert.match(id('5.56').s, /pq-formeln/);
  assert.match(id('5.179').s, /221\{,\}7/);
  assert.match(id('5.160').alternativ.find(a => a.ratt).txt, /^Cirka 90 %/);
});

test('VVS och fastighet (5.69–5.89): steglistor, sammanhängande facit och inga extrapolationer', () => {
  const ids = ['5.69', '5.72', '5.73', '5.75', '5.76', '5.77', '5.78', '5.79', '5.80', '5.81', '5.82', '5.83', '5.84',
    '5.85', '5.86', '5.87', '5.88', '5.89'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, q.spelDelar]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|aligned|gathered|alltså|[Uu]ngefär|dessutom|\bCa\b|[Ee]xtrapol/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">—</, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.t, /qquad/, x);
    if (!/<p>a\)/.test(q.t)) assert.doesNotMatch(q.s, /facit-mark/, x);
  }
  assert.match(id('5.82').s, /pq-formeln/);
  assert.match(id('5.79').s, /7\{,\}04/);
});

test('VVS och fastighet (5.90–5.182): steglistor, pq-formeln och regression utan summor', () => {
  const ids = ['5.90', '5.91', '5.92', '5.95', '5.96', '5.97', '5.98', '5.99', '5.100', '5.101', '5.102', '5.161', '5.162',
    '5.164', '5.181', '5.182'];
  for (const x of ids) {
    const q = id(x);
    const facit = JSON.stringify([q.s, q.ledtrad, q.alternativ, q.spelDelar]);
    assert.doesNotMatch(facit, /\\\\q?quad|\\\\Rightarrow|\\\\sum|\\\\boxed|aligned|gathered|alltså|[Uu]ngefär|[Dd]essutom|\bCa\b|[Ee]xtrapol/, x);
    assert.doesNotMatch(q.s, /facit-rubrik">—</, x);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, x);
    assert.doesNotMatch(q.t, /qquad/, x);
    if (!/<p>(?:<strong>)?a\)/.test(q.t)) assert.doesNotMatch(q.s, /facit-mark/, x);
  }
  assert.match(id('5.181').s, /RegLin/);
  assert.match(id('5.101').s, /pq-formeln/);
  assert.doesNotMatch(id('5.95').s, /nivå 2a/);
});

test('hela Ma2 efter fas 5: inget ”alltså” i facit och kommentar till varje felval', () => {
  const s = require('fs').readFileSync(require('path').join(__dirname, '..', 'uppgifterma2.js'), 'utf8');
  const bank = JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1)).filter(q => !q.historisk);
  for (const q of bank) {
    const facit = JSON.stringify([q.s, (q.spelDelar || []).map(d => d.s)]);
    assert.doesNotMatch(facit, /[Aa]lltså/, q.id);
    for (const k of [q, ...(q.spelDelar || [])]) {
      for (const a of k.alternativ || []) {
        if (!a.ratt) assert.ok((a.kommentar || '').trim(), `${q.id}: ${a.txt}`);
      }
    }
  }
  assert.match(id('5.188').alternativ.find(a => a.txt === 'Hälften.').kommentar, /21 minuter/);
});

test('potensfunktioner: den sista mallserien har olika representationer', () => {
  assert.match(id('2.1182').t, /<table>/);
  assert.match(id('2.1732').t, /<svg/);
  assert.doesNotMatch(id('2.1732').t, /#d7e0e7/i);
  assert.match(id('2.1738').t, /f\(4\)=10/);
  assert.match(id('2.1729').t, /går genom punkterna/);
  for (const x of ['2.1182', '2.1732', '2.1738']) assert.doesNotMatch(id(x).t, /går genom punkterna/, x);
  assert.deepEqual(id('2.1732').rättSvar, [2.5, 2]);
  assert.match(id('2.1732').s, /Läs av punkterna/);
});

test('fas 4: korrelation och regression har egna ledtrådar', () => {
  const ids = '4.126 4.131 4.132 4.133 4.130 4.134 4.135 4.161 4.162 4.167 4.168 4.169 4.170 4.179 4.180 4.185 4.186 4.187 4.188 4.189 4.190 4.2272 4.2276 4.2277 4.2282 4.136 4.138 4.141 4.145 4.147 4.159 4.146 4.158 4.160 4.182 4.222 4.229 2.903 4.2057 4.2113 2.1943 4.2244'.split(' ');
  const led = ids.map((x) => id(x).ledtrad);
  assert.equal(new Set(led).size, ids.length);
  for (const l of led) assert.doesNotMatch(l, /Tecknet på \\\(r\\\) ger riktningen|visa statistiken med Σx|Utgå från modellens lutning|Skilj mellan vad modellen säger/);
  for (const x of ['4.131', '4.136', '4.138']) for (const d of id(x).spelDelar) assert.match(d.ledtrad || '', /<p>.+<\/p>/, x);
});

test('fas 4: normalfördelning, areor och mittpunkter har egna ledtrådar', () => {
  const ids = '5.44 4.19 4.37 4.69 4.2045 4.38 4.176 4.216 4.45 4.53 4.57 4.58 4.95 4.116 4.66 4.80 4.94 4.99 4.105 4.115 4.122 4.70 4.81 4.110 4.117 4.124 4.89 4.100 4.123 4.151 4.152 4.154 4.155 4.178 4.181 4.184 5.17 5.38 5.48 5.53 5.33 5.34 5.45 5.50 5.116 5.148 5.166'.split(' ');
  const led = ids.map((x) => id(x).ledtrad);
  assert.equal(new Set(led).size, ids.length);
  for (const l of led) assert.doesNotMatch(l, /Markera först gränserna|Kontrollera om frågan gäl|I Sannolikhetskalkylatorn: välj Normal|formelbladets normalfördelningsfigur/);
  for (const x of ['4.45', '4.57', '4.95', '4.116', '4.66', '4.117', '4.151', '5.17', '5.53']) for (const d of id(x).spelDelar) assert.match(d.ledtrad || '', /<p>.+<\/p>/, x);
});

test('fas 4: ingen ledtråd i Ma2 delas av fler än två uppgifter', () => {
  const m = new Map();
  for (const q of bank) {
    if (q.historisk) continue;
    const l = (q.ledtrad || '').replace(/<[^>]+>/g, '').trim();
    m.set(l, (m.get(l) || []).concat(q.id));
  }
  const fler = [...m.values()].filter((v) => v.length > 2);
  assert.deepEqual(fler, []);
});

test('fas 4: varje uppgift i Ma2 har en egen ledtråd (utom dubbletten 2.38/2.251)', () => {
  const m = new Map();
  for (const q of bank) {
    if (q.historisk) continue;
    const l = (q.ledtrad || '').replace(/<[^>]+>/g, '').trim();
    m.set(l, (m.get(l) || []).concat(q.id));
  }
  assert.deepEqual([...m.values()].filter((v) => v.length > 1), [['2.38', '2.251']]);
});

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');

const src = fs.readFileSync(require.resolve('../uppgifter2.js'), 'utf8');
const bank = JSON.parse(src.slice(src.indexOf('['), src.lastIndexOf(']') + 1));
// Facit före språkgranskningen. Ordningen på alternativen ska inte spela någon roll.
const facit = {
  "2.90": "Förstärkt (maximum)",
  "2.116": "Amplituden fördubblas",
  "2.117": "Konstruktiv",
  "2.118": "Destruktiv",
  "2.121": "Minimum",
  "2.151": "Vägskillnaden är 0. I fas hörs ett maximum, i motfas ett minimum.",
  "2.152": "Interferensmaximum",
  "2.156": "Försvagat, P ligger i ett minimum",
  "2.164": "Minimum",
  "2.165": "Starkt, P ligger i ett maximum",
  "2.166": "Minimum",
  "3.161": "nedåt",
  "3.162": "uppåt",
  "3.163": "höger",
  "3.164": "vänster",
  "3.165": "uppåt",
  "3.166": "vänster",
  "3.167": "uppåt",
  "3.168": "uppåt",
  "3.169": "ut ur pappret",
  "3.170": "ut ur pappret",
  "3.171": "ut ur pappret",
  "3.172": "ut ur pappret",
  "5.24a": "A",
  "5.24b": "Närmare än 10 pc",
  "5.24c": "Apparent magnitud är hur ljus stjärnan ser ut härifrån, absolut magnitud hur ljus den skulle se ut på 10 pc",
  "2.539": "Minimum i P och maximum i Q",
  "3.464": "uppåt",
  "3.465": "Noll",
  "3.467": "åt vänster",
  "3.568": "A uppåt, B snett nedåt åt höger",
  "3.569": "A åt höger, B nedåt",
  "3.570": "Lodrätt uppåt",
  "3.572": "59 mN åt väster",
  "3.573": "0,10 mN uppåt",
  "3.574": "Kraften på PQ går ut ur papperet och kraften på RS in i papperet. Nettokraften är noll.",
  "3.579": "6,0 mN uppåt",
  "3.580": "Den ökar med 2,0 g",
  "3.581": "140°",
  "4.544": "Fyrdubbla accelerationsspänningen.",
  "4.546": "Bara ljuset med frekvensen 500 THz."
};

function kort(id) {
  const huvud = bank.find(q => q.id === id.replace(/[abc]$/, ''));
  assert.ok(huvud, id);
  const del = huvud.id === id ? huvud : huvud.spelDelar.find(d => huvud.id + d.etikett === id);
  assert.ok(del, id);
  return del;
}

test('Fy2: oförändrat facit och egna förklaringar i 41 kort', () => {
  const texter = new Set();
  for (const [id, svar] of Object.entries(facit)) {
    const q = kort(id);
    assert.deepEqual(q.alternativ.filter(a => a.ratt).map(a => a.txt), [svar], id);
    assert.equal(q.miniräknare, true, id);
    assert.equal(q.geogebra, false, id);
    for (const a of q.alternativ) {
      const text = a.kommentar?.trim();
      assert.ok(text && !texter.has(text), id + ' ' + a.txt);
      assert.doesNotMatch(text, /^(Rätt\.?|Det är tvärtom\.?|Kontrollera högerhandsregeln igen\.?)$/i);
      texter.add(text);
    }
  }
  assert.equal(Object.keys(facit).length, 41);
  assert.equal(texter.size, 171);
});

test('3.464: olika hjälp för omvänt fält och förväxling av ström och kraft', () => {
  const kommentar = val => kort('3.464').alternativ.find(a => a.txt === val).kommentar;
  assert.match(kommentar('nedåt'), /kryssen/i);
  assert.match(kommentar('åt höger'), /strömmen/i);
  for (let nr = 161; nr <= 172; nr++) {
    const ledtrad = kort('3.' + nr).ledtrad;
    assert.ok(ledtrad);
    assert.doesNotMatch(ledtrad, /BI[ℓl]|kraftens storlek/i);
  }
});

test('5.24: skilda ledtrådar och korrekt olikhet i del b', () => {
  const tips = ['a', 'b', 'c'].map(b => kort('5.24' + b).ledtrad);
  assert.ok(tips.every(Boolean));
  assert.equal(new Set(tips).size, 3);
  assert.match(kort('5.24b').s, /m_A\\lt M_A/);
});

test('Vägskillnaden räknad i våglängder ger minimum, maximum, minimum', () => {
  for (const [id, x, y1, y2, lambda] of [
    ['2.164', 2, 2, 1, 1.18],
    ['2.165', 3, 1.75, 0.25, 340 / 735],
    ['2.166', 6, 3.5, 1.5, 340 / 223],
  ]) {
    const n = (Math.hypot(x, y1) - Math.hypot(x, y2)) / lambda;
    assert.ok(Math.abs(n - (facit[id].toLowerCase().includes('minimum') ? 0.5 : 1)) < 0.005);
  }
});

test('Kontrollräkning av krafterna, vågen, diffraktionsringen och filtret', () => {
  const tal = id => Number(facit[id].match(/\d+(?:,\d+)?/)[0].replace(',', '.'));
  assert.equal(Math.round(52e-3 * 12 * 100 * Math.sin(71 * Math.PI / 180)), tal('3.572'));
  assert.ok(Math.abs((30 * 0.12 - 20 * 0.08) * 3 - tal('3.579')) < 1e-10);
  assert.equal(Number((19.6 / 9.82).toFixed(1)), tal('3.580'));
  assert.equal(180 - 40, tal('3.581'));
  assert.equal((18 / 9) ** 2, 4);
  assert.match(facit['4.544'], /^Fyrdubbla/);
  const passerar = [500, 600].filter(f => {
    const nm = 3e8 / (f * 1e12) * 1e9;
    return nm >= 550 && nm <= 650;
  });
  assert.deepEqual(passerar, [tal('4.546')]);
});

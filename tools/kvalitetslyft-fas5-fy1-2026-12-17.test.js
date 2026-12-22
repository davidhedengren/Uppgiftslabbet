const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const s = fs.readFileSync(require.resolve('../uppgifter.js'), 'utf8');
const bank = JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1));
const q = id => bank.find(t => t.id === id);
const tal = '9.122 9.132 9.255 9.144 9.147 9.149 9.160 9.172 9.177 9.169 9.171 9.175 9.165 9.179 9.259 8.193 8.183 8.184 9.224 9.228 9.388'.split(' ').map(q);
const krafter = Array.from({length:32}, (_,k) => q('4.' + (927 + k)));

test('53 uppgifter ger 150 spelkort med fråga, ledtråd, steg och svar', () => {
  const kort = [...tal,...krafter].flatMap(t => t.spelDelar || [t]);
  assert.equal(kort.length, 150);
  for (const t of [...tal,...krafter,...kort]) {
    assert.ok(t.t && t.ledtrad);
    assert.match(t.s, /facit-steglista/);
    assert.match(t.s, /facit-svar/);
    assert.equal(t.miniräknare,true);
    assert.equal(t.geogebra,false);
  }
  assert.equal(new Set(tal.map(t => t.t.replace(/[\d, ]+/g,' '))).size,tal.length);
});

test('Ändrad fråga styr enhet och godtagna svar i de tidigare mallserierna', () => {
  for (const [id,ord,enhet,nu,tidigare] of [
    ['9.255',/sönderfallit/,'%',75,25],
    ['9.147',/kommer från B/,'%',76.5,187.78],
    ['9.149',/minskar/,'Bq',567,432.84],
    ['9.171',/Hur långt/,'m',3.5,8.16],
    ['9.179',/Hur många timmar/,'h',2.5,87.5],
    ['9.259',/genomsnittliga dosraten/,'µSv/h',15,30]
  ]) {
    const t=q(id);
    assert.match(t.t,ord);
    assert.equal(t.svarEnhet,enhet);
    assert.ok(Math.abs(t.rättSvar-nu)<=t.tolerans,id);
    assert.ok(Math.abs(t.rättSvar-tidigare)>t.tolerans,id);
  }
  assert.equal(q('8.184').rättSvar,12*(6-1.5));
  assert.equal(q('9.132').rättSvar,100 * 2 ** (-24 / 6));
  assert.match(q('9.388').spelDelar[0].t,/grupp atomkärnor/);
});

test('Flerval och tryckt lösning avser samma riktning, även vid jämvikt', () => {
  const kommentarer = new Set();
  for (const t of krafter) {
    const [a,b,c,d]=t.spelDelar;
    for (const del of [a,b,c,d]) assert.ok(del.t.startsWith(t.spelIntro),t.id);
    assert.ok(t.t.includes(c.fraga) && t.t.includes(d.fraga), t.id);
    assert.doesNotMatch(c.s,/<svg/);
    if (!d.alternativ) continue;
    const valt=d.alternativ.filter(o=>o.ratt);
    assert.equal(valt.length,1);
    const svar=valt[0].txt;
    for (const facit of [t.s,d.s]) assert.ok(facit.includes('<strong>Svar:</strong> '+(t.rättSvar[2]===0?'Resultanten är noll och har ingen riktning.':svar)+'</p>'), t.id);
    if (t.rättSvar[2]===0) assert.doesNotMatch(t.t,/Rita resultanten/);
    for (const a of d.alternativ) {
      assert.ok(a.kommentar.length>20);
      assert.doesNotMatch(a.kommentar,/^Rätt\.|^Kontrollera [xy]-komposanten/);
      kommentarer.add(a.kommentar);
    }
  }
  assert.equal(kommentarer.size,124);
  assert.equal(new Set(krafter.map(t=>t.spelDelar[2].ledtrad)).size,32);
});

test('Tio jämviktsbilder har lika långa motriktade pilar som stämmer med svaren', () => {
  const balans = krafter.filter(t=>t.s.includes('De givna krafternas summa'));
  assert.equal(balans.length,10);
  for (const t of balans) {
    const d = t.spelDelar[3];
    const svg = d.s.slice(d.s.lastIndexOf('<svg'),d.s.lastIndexOf('</svg>')+6);
    assert.ok(t.s.includes(svg),t.id);
    assert.match(svg,/stroke-dasharray/);
    const tips = [...svg.matchAll(/<polygon stroke="none" points="([\d.]+),([\d.]+)/g)];
    assert.equal(tips.length,2);
    const [[,a,b],[,x,y]]=tips;
    assert.ok(Math.abs(+a + +x - 288)<.01 && Math.abs(+b + +y - 166)<.01,t.id);
    assert.ok(d.rättSvar.includes(+x>144?'höger':'vänster'),t.id);
    assert.ok(d.rättSvar.includes(+y>83?'nedåt':'uppåt'),t.id);
    const [fx,fy] = [...d.s.matchAll(/F_\{R[xy]\}=[^\\]+?=(-?\d+)\\ /g)].slice(0,2).map(m => Number(m[1]));
    assert.ok(Math.abs((a-144)*fy+(b-83)*fx)<1,t.id);
    assert.ok((a-144)*fx-(b-83)*fy>0,t.id);
  }
});

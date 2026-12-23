'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];
test('5.10 har samma relativa förskjutning för alla tre linjer',()=>{
  const svg=fig('5.10');
  const wavelengths=y=>Array.from(svg.matchAll(/<line x1="([\d.]+)" y1="(\d+)"[^>]+stroke-width="4"/g))
    .filter(m=>Number(m[2])===y).map(m=>350+(Number(m[1])-30)/0.9);
  const lab=wavelengths(44), galaxy=wavelengths(122);
  assert.deepEqual(lab,[400,500,600]);
  assert.deepEqual(galaxy,[440,550,660]);
  assert.ok(lab.every((v,i)=>galaxy[i]/v===1.1));
});

test('5.11 b använder avståndet utan att upprepa stegen i a',()=>{
  const t=q('5.11'),[a,b]=t.spelDelar;
  for(const item of [t,a,b,q('5.12')]) assert.doesNotMatch(item.t,/<div class="fig"><\/div>/);
  assert.match(a.s,/8(?:\\,)?400/);
  assert.match(b.t,/120 Mpc/);
  assert.doesNotMatch(b.t+b.s,/8 ?400|Hubbles lag/);
  assert.deepEqual(t.rättSvar,[8400/70,120*3.26]);
});

test('5.14 har gemensamt utgångsläge och samma initiala lutning',()=>{
  const curves=Array.from(fig('5.14').matchAll(/d="M51 161 C156 139 263 (\d+) 360 (\d+)"/g));
  assert.equal(curves.length,2);
  assert.ok(+curves[0][2]<+curves[0][1]);
  assert.ok(+curves[1][2]>+curves[1][1]);
});

test('Fart från rödförskjutning anges som närmevärde',()=>{
  const [a,b,c]=q('5.52').spelDelar;
  assert.match(a.t,/grovt överslag/);
  assert.match(a.s,/grovt överslag/);
  assert.match(b.t,/Bortse från expansionen/);
  assert.doesNotMatch(c.t,/H_0|Mpc/);
  for(const id of ['5.318','5.465','5.466']) assert.ok(q(id).s.includes('v\\approx zc'));
});

test('Hubblekonstantens enhet stämmer med diagrammets axlar',()=>{
  assert.equal(q('5.464').svarEnhet,'km/(s·Mpc)');
  assert.equal(q('5.464').rättSvar,21000/280);
});

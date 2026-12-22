'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];

test('Månens båda siktlinjer tangerar månranden',()=>{
  const svg=fig('5.17');
  assert.match(svg,/cx="319" cy="101" r="61"/);
  const rays=[...svg.matchAll(/x1="40" y1="101" x2="([\d.]+)" y2="([\d.]+)" stroke="#263748" stroke-width="2"/g)];
  assert.equal(rays.length,2);
  for(const [,x,y] of rays){
    assert.ok(Math.abs(Math.hypot(x-319,y-101)-61)<0.001);
    assert.ok(Math.abs((x-40)*(x-319)+(y-101)**2)<0.2);
  }
});

test('Parallaxen mäts vid stjärnan och baslinjen är vinkelrät mot solens siktlinje',()=>{
  for(const n of [21,22,23,25,26,27,40,42,431,433]){
    const id='5.'+n, svg=fig(id);
    assert.match(svg,/x1="70" y1="43" x2="70" y2="163"/);
    assert.match(svg,/x1="70" y1="163" x2="350" y2="163"/);
    assert.match(svg,/x1="70" y1="43" x2="350" y2="163"/);
    assert.match(svg,/M274.000 163.000 A76 76 0 0 1 280.145 133.062/);
    assert.ok(svg.includes(n===433?'>A</text>':'>p</text>'));
    const cards=q(id).spelDelar;
    if(cards) assert.deepEqual(cards.map(d=>d.t.includes(svg)),cards.map((_,i)=>n!==42||i===0),id);
  }
  assert.deepEqual(q('5.433').alternativ.filter(a=>a.ratt).map(a=>a.txt),['A']);
});

test('Två ytterlägen ger dubbla parallaxen',()=>{
  const svg=fig('5.20');
  for(const x of [75,210,345]) assert.ok(svg.includes('x1="'+x+'" y1="201" x2="210" y2="29"'));
  const t=q('5.436');
  assert.match(t.t,/ytterlägen.*egenrörelse.*0,40″/s);
  assert.equal(t.rättSvar,1/(0.40/2));
});

test('Magnituden i 5.447 avser hela strålningen från en exempelstjärna',()=>{
  const t=q('5.447');
  assert.doesNotMatch(JSON.stringify(t),/Arcturus|<svg/i);
  assert.match(t.t,/all strålning/);
  const [d,M,L]=t.rättSvar;
  assert.ok(Math.abs(d-1/0.0889)<1e-6);
  assert.ok(Math.abs(M-(-0.05-5*Math.log10(d/10)))<1e-6);
  assert.ok(Math.abs(L-10**((4.74-M)/2.5))<1e-6);
});

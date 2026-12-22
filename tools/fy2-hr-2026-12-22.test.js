'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];

test('5.47 låter eleven namnge bandet och visar S i både blad och spel',()=>{
  const svg=fig('5.47');
  assert.match(svg,/>S<\/text>/);
  for (const t of [q('5.47'),...q('5.47').spelDelar]){
    assert.ok(t.t.includes(svg));
    assert.doesNotMatch(t.t,/huvudseri/i);
    assert.equal(t.t.match(/<svg/g).length,1);
  }
});

test('5.49 b anger massan men avslöjar inte livslängden från a',()=>{
  const [a,b]=q('5.49').spelDelar;
  assert.match(a.t,/15 gånger solens massa/);
  assert.match(b.t,/15 gånger solens massa/);
  assert.doesNotMatch(b.t,/miljoner|miljarder|propto/);
  assert.ok(Math.abs(q('5.49').rättSvar[0]-10000*15**(-2.5))<1e-6);
});

test('5.386 har fyra pilar från S, med A mot högre luminositet och lägre temperatur',()=>{
  const svg=fig('5.386');
  assert.equal(svg.match(/<line x1="210" y1="150"/g).length,4);
  for (const x of [150,270]) for (const y of [95,205])
    assert.ok(svg.includes('<polygon points="'+x+','+y+' '));
  assert.match(svg,/<polygon points="270,95 [^>]+\/><text [^>]+>A<\/text>/);
  assert.deepEqual(q('5.386').alternativ.filter(a=>a.ratt).map(a=>a.txt),['A']);
});

test('5.364 b frågar efter solens luminositet dividerad med dvärgens',()=>{
  const b=q('5.364').spelDelar[1];
  assert.match(b.t,/har solen som den vita dvärgen/);
  assert.equal(q('5.364').rättSvar[1],100**2);
  assert.match(b.s,/Solen har 10 000 gånger/);
});

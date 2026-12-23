'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];
test('Gamma går att läsa av vid de efterfrågade värdena',()=>{
  for(const id of ['6.303','6.327']){
    const coords=fig(id).match(/<polyline points="([^"]+)"/)[1].split(' ');
    const data=coords.map(pair=>{
      const [x,y]=pair.split(',').map(Number);
      const beta=0.7+(x-54)*0.28/340, gamma=1+(234-y)/48;
      assert.ok(Math.abs(gamma-1/Math.sqrt(1-beta**2))<0.0001);
      return {beta,gamma};
    });
    const target=id==='6.303'?data.find(p=>p.gamma>=2).beta:data.find(p=>p.beta>=0.8999).gamma;
    assert.ok(Math.abs(target-q(id).rättSvar)<q(id).tolerans);
  }
});

test('Vilosystemet visar rätt föremål och riktning',()=>{
  assert.match(fig('6.331'),/Mätstav med vilolängden 2,0 m/);
  assert.match(fig('6.333'),/width="120" height="120"/);
  assert.match(fig('6.334'),/Station/);
  assert.match(fig('6.325'),/Lampa/);
});

test('Egentiden avser utsändningarna i sondens system',()=>{
  const t=q('6.366');
  assert.match(t.t,/sänder ut två pulser i följd/);
  assert.match(t.ledtrad,/utsändningarna på samma plats/);
  assert.ok(Math.abs(t.rättSvar-4/Math.sqrt(1-0.5**2))<1e-8);
});

test('GPS och tvillingar har rätt underlag till b',()=>{
  const gps=q('6.55'), twins=q('6.57');
  assert.doesNotMatch(gps.spelIntro,/gamma|gammafaktorn/);
  assert.match(gps.spelDelar[1].t,/7,2 µs/);
  assert.match(twins.spelDelar[1].t,/utresan och hemresan var för sig/);
  assert.doesNotMatch(twins.spelDelar[1].t,/12(?:,0)? år/);
});

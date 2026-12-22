'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];
test('Bilens rörelseenergi ändrar inte dess vilomassa',()=>{
  const t=q('6.36');
  assert.doesNotMatch(t.t,/massökning/);
  assert.match(t.s,/vilomassa ändras inte/);
  assert.ok(Math.abs(t.rättSvar/(500*(150/3.6)**2/299800000**2)-1)<1e-5);
});

test('Vågarna visar den massa som används för viloenergin',()=>{
  for(const [id,m,value] of [['6.340',0.001,'1,0 g'],['6.341',2,'2,0 kg']]){
    assert.ok(fig(id).includes('>'+value+'</text>'));
    assert.doesNotMatch(fig(id),/mc²/);
    assert.ok(Math.abs(q(id).rättSvar/(m*299792458**2)-1)<1e-6);
  }
});

test('Diagrammen visar rätt energi vid varje fart',()=>{
  for(const [id,max,total,count] of [['6.345',6,false,1],['6.363',3,false,2],['6.364',4,true,1]]){
    const curves=[...fig(id).matchAll(/<polyline points="([^"]+)"/g)];
    assert.equal(curves.length,count);
    curves.forEach((curve,i)=>{
      for(const point of curve[1].split(' ')){
        const [x,y]=point.split(',').map(Number);
        const beta=(x-54)/340;
        const expected=i===1?beta**2/2:1/Math.sqrt(1-beta**2)-(total?0:1);
        assert.ok(Math.abs((232-y)*max/192-expected)<0.001,id);
      }
    });
  }
});

test('Omkrets och solmassa används i c och den givna förbrukningen räcker för soluppgiften',()=>{
  for(const [id,value] of [['6.54','1{,}989'],['6.56','27 km']]){
    const [a,b,c]=q(id).spelDelar;
    assert.ok(!a.t.includes(value)&&!b.t.includes(value)&&c.t.includes(value));
  }
  assert.match(q('6.54').spelDelar[2].t,/6\{,\}0.*11.*kg väte per sekund/);
  assert.match(q('6.58').spelDelar[0].t,/rekylenergi/);
  assert.match(q('6.58').spelDelar[1].t,/rekylenergi/);
});

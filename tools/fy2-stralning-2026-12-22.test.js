'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];
const curves=id=>[...fig(id).matchAll(/<polyline points="([^"]+)"/g)]
  .map(m=>m[1].split(' ').map(p=>p.split(',').map(Number)));
const near=(x,y,tol)=>assert.ok(Math.abs(x-y)<tol,x+' ≈ '+y);

test('Strålningskurvorna följer Wien och har en gemensam intensitetsskala',()=>{
  for(const [id,temps] of [['4.8',[11600,5800]],['4.59',[9990]],['4.71',[6000,4000]]]){
    const lines=curves(id);
    assert.equal(lines.length,temps.length);
    assert.match(fig(id),/x="135" y="34" width="69"/);
    const peaks=lines.map(points=>points.reduce((best,p)=>p[1]<best[1]?p:best));
    for(const [i,[x,y]] of peaks.entries()){
      near((x-43)/.23,2898000/temps[i],4);
      near((231-y)/(231-peaks[0][1]),(temps[i]/temps[0])**5,.0002);
    }
  }
  near(q('4.71').rättSvar,(6000/4000)**4,1e-8);
});

test('4.59 har samma figur i varje del och en beräkning per fråga i det samlade facit',()=>{
  const t=q('4.59');
  assert.equal(t.spelDelar.length,3);
  for(const part of t.spelDelar)assert.ok(part.t.includes(fig(t.id)));
  assert.equal(t.s.match(/Wiens förskjutningslag/g).length,1);
  assert.equal(t.s.match(/approx52/g).length,1);
  assert.match(t.spelDelar[2].s,/synligt ljus.*avstånd/i);
  assert.doesNotMatch(t.spelDelar[2].s,/approx52/);
});

test('Våglängden mäts mellan vågberg och smältfläckarna ligger vid bukarna',()=>{
  for(const n of [1,314,315,334,335,336,337,338]){
    const id='4.'+n, [wave]=curves(id);
    const peaks=wave.filter(([,y])=>y===59).map(([x])=>x);
    assert.deepEqual(peaks,[69,257]);
    assert.match(fig(id),/x1="69" y1="32" x2="257"/);
  }
  for(const [id,cm] of [['4.22','6,1'],['4.354','6,0']]){
    const [a,b]=curves(id);
    const xs=[...fig(id).matchAll(/ellipse cx="(\d+)"/g)].map(m=>+m[1]);
    assert.equal(xs.length,6);
    for(const x of xs){
      const i=a.findIndex(p=>p[0]===x);
      assert.equal(Math.abs(a[i][1]-b[i][1]),84);
    }
    assert.ok(fig(id).includes('>'+cm+' cm<'));
  }
  assert.equal(q('4.354').rättSvar,2*.06*2.45e9);
});

test('Marsavståndet är ett exempel och 28 µm avser en kall svartkropp',()=>{
  assert.doesNotMatch(q('4.497').t,/närmast/);
  assert.equal(q('4.497').rättSvar,2.28e11/3e8);
  assert.doesNotMatch(q('4.477').t+q('4.477').s,/stjärn/);
  near(q('4.477').rättSvar,28e-6/16**.25,1e-12);
  for(const id of ['4.315','4.539'])assert.match(q(id).t,/Orange ljus.*600 nm/);
});

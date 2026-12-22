'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];
const arrows=id=>[...fig(id).matchAll(/<line x1="([^"]+)" y1="([^"]+)"[^>]*\/><polygon points="([^,]+),([^ ]+)/g)].map(m=>m.slice(1).map(Number));

test('Kraftpilarna börjar i mitten och är lika långa vid jämvikt',()=>{
  for(const id of ['3.434','3.640']){
    assert.match(fig(id),/cx="210" cy="110" r="11"/);
    assert.deepEqual(arrows(id),[[210,110,210,46],[210,110,210,174]]);
    assert.match(q(id).s,/\|[qQ]\|E=mg/);
    assert.match(q(id).s,/negativ laddning/);
  }
  assert.deepEqual(arrows('3.8').slice(-2),[[210,110,210,32],[210,110,210,188]]);
  assert.deepEqual(arrows('3.67'),[[210,110,210,30]]);
  assert.equal(q('3.640').rättSvar,Math.round(4.9e-15*9.82/(1.5e5*1.602e-19)));
});
test('Vågrätt inträde på halva plattavståndet och rätt riktning på avböjningen',()=>{
  for(const id of ['3.26','3.82']){
    const s=fig(id);
    const [top,bottom]=[...s.matchAll(/<line x1="91" y1="(\d+)" x2="391"/g)].map(m=>+m[1]);
    const [x,y,X,Y]=arrows(id).at(-1);
    assert.ok(x<X && y===Y && Y===(top+bottom)/2);
    const path=s.match(/M91 (\d+) Q241 (\d+) 391 ([\d.]+)/);
    assert.equal(+path[1],Y);
    assert.equal(+path[2],Y);
    assert.ok(+path[3]>top && +path[3]<Y);
  }
  assert.match(q('3.82').t,/parallellt med plattorna/);
});
test('Hastighetsväljaren har både magnetfält och elektriskt fält mellan plattorna',()=>{
  const s=fig('3.12');
  assert.match(s,/x1="60" y1="134" x2="70" y2="144"/);
  assert.match(s,/x1="60" y1="144" x2="70" y2="134"/);
  assert.deepEqual(arrows('3.12').slice(0,2),[[95,130,95,215],[155,130,155,215]]);
  assert.match(s,/M232 172 A64 64 0 0 0 232 44/);
});
test('Isotopernas banradier är proportionella mot massan vid samma fart och mot roten ur massan vid samma spänning',()=>{
  for(const [id,ratio] of [['3.51',6/7],['3.55',Math.sqrt(20/22)]]){
    const paths=[...fig(id).matchAll(/M155 40 A([\d.]+) [\d.]+ 0 0 1 155 ([\d.]+)/g)];
    assert.equal(paths.length,2);
    assert.ok(Math.abs(paths[1][1]/paths[0][1]-ratio)<1e-10);
    for(const [,r,end] of paths)assert.ok(Math.abs(40+2*r-end)<1e-10);
  }
});

'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];

test('Örsted – strömsymbol och P ger rätt riktning med högerhandsregeln',()=>{
  for(let n=145;n<=152;n++){ // 3.153–3.160 prövas i riktning-serier-2026-12-23.test.js
    const id='3.'+n, s=fig(id);
    const [,x,y]=s.match(/cx="(\d+)" cy="(\d+)" r="5"/).map(Number);
    const ut=s.includes('r="4"');
    assert.ok(q(id).t.split('<svg')[0].includes(ut?'ut ur':'in i'),id);
    const dx=(y-100)*(ut?1:-1), dy=(210-x)*(ut?1:-1);
    assert.ok((dx===0)!==(dy===0),id);
    const riktning=dx>0?'höger':dx<0?'vänster':dy>0?'nedåt':'uppåt';
    assert.deepEqual(q(id).alternativ.filter(a=>a.ratt).map(a=>a.txt),[riktning],id);
  }
  assert.doesNotMatch(fig('3.474'),/ellipse|cirkl|fältlinj|<circle[^>]*fill="none"/);
});

test('Lenz lag – kryss och punkter stämmer med frågan och strömriktningen',()=>{
  for(const n of [193,194,195,208]){ // 3.196 och 3.203–3.207 prövas i slingor-i-nya-situationer-2026-12-25.test.js
    const id='3.'+n, intro=q(id).t.split('<svg')[0], ut=intro.includes('ut ur');
    assert.equal((fig(id).match(/r="4"/g)||[]).length,ut?5:0,id);
    assert.equal((fig(id).match(/<line /g)||[]).length,ut?0:10,id);
    assert.equal(q(id).rättSvar,ut===intro.includes('ökar')?'medurs':'moturs',id);
    assert.doesNotMatch(fig(id),/polygon|medurs|moturs/);
  }
  const punkter=[...fig('3.197').matchAll(/cx="(\d+)" cy="(\d+)" r="4"/g)].map(m=>[+m[1],+m[2]]);
  assert.equal(punkter.length,18);
  assert.deepEqual(punkter.slice(0,9).map(([x,y])=>[x+232,y]),punkter.slice(9));
});

test('Stillastående magnet täcks av främre varven och ligger framför de bakre',()=>{
  const s=fig('3.497');
  assert.match(s,/stroke="#d6996b".*<rect x="148".*<rect x="210".*stroke="#923e14"/);
  assert.doesNotMatch(s,/polygon/);
  for(const id of ['3.496','3.497','3.498','3.507']){
    assert.equal(fig(id).match(/stroke="#923e14"/g).length,8);
    assert.equal(fig(id).match(/stroke="#d6996b"/g).length,8);
  }
});

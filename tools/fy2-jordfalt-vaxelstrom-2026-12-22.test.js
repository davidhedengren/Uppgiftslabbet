'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const q=id=>w.BANK2.find(t=>t.id===id);
const fig=id=>q(id).t.match(/<svg\b.*?<\/svg>/s)[0];

test('Ström norrut ovanför kompassen ger fält västerut och rätt ström ur nålens utslag',()=>{
  for(const [id,v,B] of [['3.29',30,17],['3.539',25,15]]){
    const s=fig(id);
    assert.match(q(id).t,/strömmen går mot norr/);
    assert.match(s,/<line x1="210" y1="54" x2="210.0" y2="18/);
    const [,x,y]=s.match(/<polygon points="([\d.]+),([\d.]+) [^"]+" fill="#b63424"/).map(Number);
    const angle=Math.atan2(210-x,146-y);
    assert.ok(Math.abs(angle*180/Math.PI-v)<0.001,id);
    assert.ok(Math.abs(q(id).rättSvar-B*1e-6*Math.tan(angle)*0.05/2e-7)<0.0001,id);
  }
});

test('Inklinationen mäts från horisontalplanet och kompassen saknar bildtext',()=>{
  for(const [id,angle] of [['3.14',68],['3.443',70]]){
    const [,x,y]=fig(id).match(/<polygon points="([\d.]+),([\d.]+) [^"]+" fill="#b63424"/).map(Number);
    assert.ok(Math.abs(Math.atan2(y-41,x-148)*180/Math.PI-angle)<0.001,id);
  }
  for(let n=230;n<=240;n++)assert.doesNotMatch(fig('3.'+n),/>Kompassen visas utan nål/);
  assert.match(q('3.513').t,/magnetiska ekvatorn/);
  assert.doesNotMatch(q('3.514').t,/Bₕ|Bᵥ/);
  for(let n=230;n<=240;n++)assert.equal(q("3."+n).kgInstruktion,undefined);
  assert.equal((fig('3.35').match(/>[NS]<\/text>/g)||[]).length,2);
});

test('Transformatorns lindningar är anslutna och lasten i 3.77 är en resistor',()=>{
  for(const id of ['3.77','3.608','3.609']){
    const s=fig(id);
    for(const x of [167,253]){
      const path=s.match(new RegExp('<path d="M'+x+' 64([^"]+)"'))[1];
      assert.equal([...path.matchAll(/q-?24 \d+ 0 (\d+)/g)].reduce((y,m)=>y+Number(m[1]),64),144);
    }
  }
  assert.match(fig('3.77'),/M253 64 H358 V144 H253/);
  assert.match(fig('3.77'),/<rect x="348" y="82" width="20" height="44"/);
  assert.equal(q('3.608').rättSvar,2300*5/230);
  assert.equal(q('3.609').rättSvar,230*4/20);
  assert.match(q('3.605').t,/i fas/);
  assert.match(q('3.612').t,/resistansen är konstant/);
});

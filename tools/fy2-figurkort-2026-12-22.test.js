const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const w={};
new Function('window',fs.readFileSync(require.resolve('../uppgifter2.js'),'utf8'))(w);
const bank=new Map(Object.values(w).find(Array.isArray).map(t=>[t.id,t]));
const fig=t=>t.t.match(/<svg\b.*?<\/svg>/gs);
test('Samma figur och rätt verktyg på blad och kort',()=>{
  for(const id of '1.4 1.8 1.58 1.59 1.61 1.65 3.11 3.17 4.11 4.32 4.43 6.52 1.80'.split(' ')){
    const t=bank.get(id);
    assert.equal(fig(t).length,1,id);
    for(const d of t.spelDelar){
      assert.deepEqual(fig(d),fig(t),id+d.etikett);
      assert.equal(d.miniräknare??t.miniräknare,true);
      assert.ok(!(d.geogebra??t.geogebra));
    }
  }
});
test('Lösningen visas först i facit',()=>{
  const garage=bank.get('6.52');
  for(const d of [garage,...garage.spelDelar])assert.doesNotMatch(d.t,/7,20 m|4,80 m/);
  assert.match(garage.spelDelar[1].t,/öppnas direkt igen.*Vilken port/);
  assert.match(garage.spelDelar[0].s,/7,20.*4,80/);
  assert.doesNotMatch(fig(bank.get('4.11'))[0],/reflekter|går längs|50°/i);
  assert.match(bank.get('4.11').spelDelar[1].s,/totalreflektion/);
  assert.doesNotMatch(fig(bank.get('1.65'))[0],/polyline|nedåt/);
  assert.match(bank.get('3.17').spelDelar[1].s,/nedre ände/);
});
test('Hastigheten i högsta punkten är vågrät och magnetfältets symboler står fria',()=>{
  assert.match(fig(bank.get('1.80'))[0],/x1="200" y1="37" x2="301.0" y2="37.0"/);
  for(const id of ['3.11','4.32','4.43']){
    const s=fig(bank.get(id))[0];
    assert.match(s,/x1="90" y1="(100|148)" x2="251.0" y2="\1.0"/);
    assert.match(s,/in i papperet/);
  }
});

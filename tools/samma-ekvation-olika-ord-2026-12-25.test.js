// Omgång 334: grafkorten i Ma1 har olika frågor, och svaret stämmer med punkterna som figurens beskrivning anger.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return new Map(Object.values(w).find(Array.isArray).map(q=>[q.id,q]));};
const A=las('uppgifterma1'),F=las('uppgiftermatf1');
test('lösningarna stämmer med figurens punkter',()=>{
  for(const id of ['2.458','2.459','2.460','2.461','2.462','2.471','2.472','2.473']){
    const q=A.get(id),b=q.t.match(/aria-label="([^"]*)"/)[1].replace(/−/g,'-'),c=+q.t.match(/f\(x\)=(-?\d+)/)[1];
    const p=[...b.matchAll(/\((-?\d+), (-?\d+)\)/g)].map(m=>[+m[1],+m[2]]);
    const svar=/rät linje/.test(b)?[p[0][0]+(c-p[0][1])*(p[1][0]-p[0][0])/(p[1][1]-p[0][1])]:p.filter(x=>x[1]===c).map(x=>x[0]);
    assert.deepEqual([].concat(q.rättSvar),svar,id);
  }
});
test('högst fyra av korten har samma formulering',()=>{
  const n=['2.05','2.458','2.459','2.460','2.461','2.462','2.471','2.472','2.473'].filter(id=>/Lös ekvationen .* med hjälp av grafen/.test(A.get(id).t)).length;
  assert.equal(n,4);
});
test('Matf1 2.713: bara 18 är möjlig',()=>{
  const m=[...Array(10).keys()].map(x=>13+x).filter(s=>s%9===0);assert.deepEqual(m,[18]);assert.equal(F.get('2.713').rättSvar,18-13);assert.match(F.get('2.713').s,/den enda multipeln av 9/);
});

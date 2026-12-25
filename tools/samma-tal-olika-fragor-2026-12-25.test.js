// Omgång 329: korten övar samma sak med olika frågor. Svaren räknas om ur texten eller figuren.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return new Map(Object.values(w).find(Array.isArray).map(q=>[q.id,q]));};
const M1=las('uppgifterma1'),M3=las('uppgiftermato1');
const tal=s=>+s.replace(/\\,/g,'').replace('{,}','.').replace(',','.');
const potens=s=>{const m=s.match(/([\d{},\\]+)\\cdot10\^(?:\{(-?\d+)\}|(\d))/);return tal(m[1])*10**+(m[2]??m[3]);};
test('rätt alternativ i Ma1 är samma tal som i frågan, och de andra är det inte',()=>{
  const texter=new Set();
  for(const id of ['0.330','0.653','0.654','0.655','0.656','0.657','0.658','0.659','0.660','0.661','0.662']){
    const q=M1.get(id),x=potens(q.t);
    for(const a of q.alternativ) assert.equal(Math.abs(potens(a.txt)/x-1)<1e-9,!!a.ratt,`${id} ${a.txt}`);
    texter.add(q.t.replace(/\\\([\s\S]*?\\\)/g,'').replace(/[A-ZÅÄÖ][a-zåäö]+ skriver/,'X skriver'));
  }
  assert.ok(texter.size>=9,'olika frågor: '+texter.size);
});
test('trianglarna har rätt svar',()=>{
  for(const [id,a,b,v] of [['4.311',9,12,35],['4.450',8,7,120],['4.462',8,3,40],['4.778',4.5,6,52]]){const q=M3.get(id);
    assert.ok(Math.abs(q.rättSvar-a*b*Math.sin(v*Math.PI/180)/2)<=0.05,id);assert.match(q.t,new RegExp(v+'(?:°|\\^\\\\circ)'),id);}
  for(const [id,c] of [['4.447',5],['4.461',17],['4.464',13]]) assert.equal(M3.get(id).rättSvar,c,id);
});

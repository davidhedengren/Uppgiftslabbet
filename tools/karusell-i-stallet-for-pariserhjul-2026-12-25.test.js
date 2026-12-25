// Omgång 335: ett pariserhjul går inte runt på några sekunder, och inget kort talar om "ett annat" föremål i första meningen.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return new Map(Object.values(w).find(Array.isArray).map(q=>[q.id,q]));};
const F=las('uppgifter2'),C=las('uppgiftermato1'),D=las('uppgiftermato2');
test('Fy2 1.110 och Ma4 1.692 handlar om en karusell',()=>{
  for(const q of [F.get('1.110'),D.get('1.692')])assert.doesNotMatch(JSON.stringify([q.t,q.s,q.ledtrad,q.spelIntro,q.spelDelar]),/pariserhjul|hjulet|gondol/i,q.id);
  const [T,b,c]=F.get('1.110').rättSvar,m=80,g=9.82,v=6.1,r=10;
  assert.ok(Math.abs(T-2*Math.PI*r/v)<1e-9);assert.ok(Math.abs(b-(m*g-m*v*v/r))<1e-9);assert.ok(Math.abs(c-(m*g+m*v*v/r)/1000)<1e-9);
  assert.ok(F.get('1.110').spelDelar.every(d=>d.t.startsWith(F.get('1.110').spelIntro)));
});
test('Ma3c 4.688 syftar inte på ett annat kort',()=>assert.doesNotMatch(C.get('4.688').t,/ett annat/));

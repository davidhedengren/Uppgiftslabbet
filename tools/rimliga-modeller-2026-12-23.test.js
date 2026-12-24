// Omgång 187: ugnen i Matf1 4.552 är 220 °C och 4.556 handlar om en surdeg.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgiftermatf1.js'),'utf8'))(w);
const q=id=>Object.values(w).find(Array.isArray).find(x=>x.id===id);
test('Matf1 4.552: mätvärdena ger en vanlig ugnstemperatur',()=>{
  const [a,b,c]=[...q('4.552').t.matchAll(/(\d+) °C/g)].map(m=>+m[1]),U=(b*b-a*c)/(2*b-a-c);
  assert.equal(U,220); assert.equal(q('4.552').rättSvar,U); assert.match(q('4.552').s,/Ugnen är 220 °C\./);
});
test('Matf1 4.556: volymen, inte en temperatur i °C, växer exponentiellt',()=>{
  assert.match(q('4.556').t,/surdeg/); assert.doesNotMatch(q('4.556').t+q('4.556').s,/°C|elda/);
  assert.ok(Math.abs(q('4.556').rättSvar-2*Math.log(20/14)/Math.log(17/14))<1e-9);
});

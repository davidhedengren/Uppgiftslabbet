// Omgång 205: gaslagskorten börjar inte alla med samma instängda gas.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgifter.js'),'utf8'))(w);
const B=Object.values(w).find(Array.isArray).filter(q=>!q.historisk),K=id=>B.find(q=>q.id===id);
test('högst en sjättedel av gaslagskorten börjar "En instängd gas"',()=>{
  const g=B.filter(q=>q.omr==='gaslagen'),n=g.filter(q=>/^(<p>)?En instängd (ideal )?gas/.test(q.t)).length; assert.ok(n<=g.length/6,n+' av '+g.length);
});
test('tal och svar är oförändrade',()=>{
  for(const [id,v] of [['6.332',200],['6.333',4],['6.334',1.8],['6.336',2],['6.344',3],['6.345',25],['6.363',1],['6.364',3]]) assert.ok(Math.abs(K(id).rättSvar-v)<1e-9,id);
  for(const [id,re] of [['6.332',/2,40 liter.*150 kPa.*1,80 liter/],['6.363',/2,0 liter.*100 kPa.*200 kPa/],['6.216',/47,0 cm³.*100 °C.*22,0 °C/]]) assert.match(K(id).t.replace(/\u00a0/g,' '),re);
});

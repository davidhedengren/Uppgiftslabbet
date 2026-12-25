// Omgång 336: fem Fy1-kort har egna föremål, och svaren stämmer med talen i frågan.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgifter.js'),'utf8'))(w);
const B=new Map(Object.values(w).find(Array.isArray).map(q=>[q.id,q]));
const tal=id=>[...B.get(id).t.matchAll(/(?<![\d-])\d[\d ]*(?:,\d+)?/g)].map(m=>+m[0].replace(/ /g,'').replace(',','.'));
const nara=(a,b)=>assert.ok(Math.abs(a-b)<1e-6*Math.abs(b),`${a} ${b}`);
test('Föremålen är egna',()=>{for(const [id,re] of Object.entries({'5.325':/borrmaskin/,'5.331':/varuhiss/,'7.169':/kastrull/,'9.133':/paddel/,'9.421':/mammut/}))assert.match(B.get(id).t,re,id);});
test('Svaren följer talen i frågan',()=>{
  const [P,n]=tal('5.325');nara(B.get('5.325').rättSvar,P*n);
  const [kW,proc]=tal('5.331');nara(B.get('5.331').rättSvar,kW*1000*proc/100);
  const [m,M,T0,T]=tal('7.169');nara(B.get('7.169').rättSvar,T+4180*M*(T-T0)/(900*m));
  for(const id of ['9.133','9.421']){const p=+B.get(id).t.match(/([\d,]+) %/)[1].replace(',','.');nara(B.get(id).rättSvar,-5730*Math.log2(p/100));}
});

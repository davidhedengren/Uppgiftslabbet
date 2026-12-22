// Facit och ledtrådar använder samma ord som frågan (kvalitetslyftet omgång 25).
const test=require('node:test'),assert=require('node:assert'),fs=require('fs'),path=require('path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const text=h=>String(h??'').replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ');
const fy1=las('uppgifter.js'),ma3c=las('uppgiftermato1.js');
test('en fråga om en backe eller ramp får inget ”planet” i facit och ledtråd',()=>{
  const fel=fy1.filter(u=>!u.historisk).filter(u=>{const fraga=text(u.t)+(u.spelDelar||[]).map(d=>text(d.t)+text(d.fraga)).join(' ');
    return /\b(backe|ramp)/i.test(fraga)&&!/\bplan(et|)\b/i.test(fraga)&&/längs planet|lutande planet|Friktionsfritt plan|från planet/.test([u.s,u.ledtrad,...(u.spelDelar||[]).flatMap(d=>[d.s,d.ledtrad])].map(text).join(' '))}).map(u=>u.id);
  assert.deepEqual(fel,[]);
});
test('svarets enhet är den som frågan ber om',()=>{
  assert.equal(ma3c.find(u=>u.id==='3.1036').svarEnhet,'min');
  const u=fy1.find(u=>u.id==='8.115');
  assert.deepEqual(u.spelDelar.filter(d=>/N\/C/.test(d.s)).map(d=>d.etikett),[]);
  assert.doesNotMatch(u.s,/N\/C/);
});

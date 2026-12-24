// Omgång 194: en del som visas ensam jämför inte med ett fall som bara stod i en annan del.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const BANK={fy1:las('uppgifter'),fy2:las('uppgifter2'),ma1:las('uppgifterma1'),mato2:las('uppgiftermato2')};
const platt=t=>(t||'').replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ').replace(/[\s\u00a0]+/g,' ').trim();
const rader=[];let kurs='';
for(const r of fs.readFileSync(path.join(__dirname,'delfraga-utan-forsta-fallet-2026-12-24.txt'),'utf8').split(/\r?\n/)){
  if(r.startsWith('# ')){kurs=r.slice(2).trim();continue} if(r.trim()) rader.push([kurs,...r.split(' | ')]); }
test('delarna har den nya frågan i både t och fraga',()=>{
  assert.equal(rader.length,31);
  for(const [k,u,a,b] of rader){const d=BANK[k].find(q=>q.id===u.slice(0,-1)).spelDelar.find(x=>x.etikett===u.at(-1));
    for(const f of ['t','fraga']) if(d[f]) assert.ok(platt(d[f]).includes(platt(b))&&!platt(d[f]).includes(platt(a)),`${k} ${u} ${f}`);}
});
test('ingen rättad del säger "i stället" eller "nu"',()=>{
  for(const [k,u] of rader){const d=BANK[k].find(q=>q.id===u.slice(0,-1)).spelDelar.find(x=>x.etikett===u.at(-1));
    assert.doesNotMatch(platt(d.t),/(?<!\p{L})(i stället|nu)(?!\p{L})/u,`${k} ${u}`);}
});
test('Fy2 2.449 c räknar energin precis innan senan går av',()=>{
  const k=.25*9.82/.0123; assert.ok(Math.abs(138**2/(2*k)-47.7)<.05);
});

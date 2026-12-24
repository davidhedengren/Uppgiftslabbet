// Omgång 188: inget svar i Fy2 är bara ett tal med enhet.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgifter2.js'),'utf8'))(w);
const bank=Object.values(w).find(Array.isArray);
const ren=x=>(x||'').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const svar=s=>[...(s||'').matchAll(/<strong>Svar:<\/strong> ?([\s\S]*?)<\/p>/g)].map(m=>ren(m[1]));
test('svaren i Fy2 står i en mening',()=>{
  const fel=[];
  for(const q of bank){ if(q.historisk||q.alternativ) continue;
    for(const s of [q.s,...(q.spelDelar||[]).map(d=>d.s)].flatMap(svar))
      if(/^(cirka )?(\\\()?[-−+]?\d/i.test(s)&&s.length<40&&!/(?:frigörs|omvandlas|lagras i batteriet|är i fältet)\.$/.test(s)) fel.push(q.id+': '+s); }
  assert.deepEqual(fel,[]);
});
test('varje rad i listan ligger i banken',()=>{
  let n=0;
  for(const rad of fs.readFileSync(path.join(__dirname,'svar-i-mening-fy2-2026-12-24.txt'),'utf8').split(/\r?\n/)){
    if(!rad.includes(' | ')) continue;
    const [id,ny]=rad.split(' | '),m=id.match(/^([\d.]+)([a-z]?)$/),q=bank.find(x=>x.id===m[1]);
    assert.equal(svar(q.s)[m[2]?m[2].charCodeAt(0)-97:0],ny,id); n++;
  }
  assert.ok(n>165);
});

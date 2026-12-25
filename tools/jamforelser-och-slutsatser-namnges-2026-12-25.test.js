// Omgång 325: ingen facitrubrik är bara "Jämför", "Jämförelse", "Slutsats" eller "Läs av".
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
test('rubriken säger vad som jämförs eller vad slutsatsen bygger på',()=>{
  const fel=[];
  for(const f of ['uppgifter','uppgifter2','uppgifterma1','uppgiftermatf1','uppgiftermato1','uppgiftermato2']){
    const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);
    for(const q of Object.values(w).find(Array.isArray)){ if(q.historisk) continue;
      for(const s of [q.s||'',...(q.spelDelar||[]).map(d=>d.s||'')])
        for(const m of s.matchAll(/<p class="facit-rubrik">([\s\S]*?)<\/p>/g))
          if(/^(Jämför|Jämförelse|Slutsats|Läs av)[:.]?$/.test(m[1].trim())) fel.push(f+' '+q.id+': '+m[1]); }
  }
  assert.deepEqual(fel,[]);
});

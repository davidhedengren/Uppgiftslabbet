// Omgång 337: bilen, bubblan och laddningen införs i obestämd form innan de nämns i bestämd form, även på delkorten.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgifter.js'),'utf8'))(w);
const B=new Map(Object.values(w).find(Array.isArray).map(q=>[q.id,q]));
const ren=t=>t.replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ');
for(const [id,ob,best] of [['3.387',/en bil(?!\p{L})/iu,/bilen(?!\p{L})/iu],['6.539',/en bubbla(?!\p{L})/iu,/bubblan(?!\p{L})/iu],['8.152',/en laddning(?!\p{L})/iu,/laddningen(?!\p{L})/iu]])
  test(id,()=>{const q=B.get(id);for(const t of [q.t,...q.spelDelar.map(d=>d.t||q.spelIntro+' '+d.fraga)].map(ren)){
    const o=t.search(ob),b=t.search(best);assert.ok(o>=0,t);assert.ok(b<0||o<b,t);}});

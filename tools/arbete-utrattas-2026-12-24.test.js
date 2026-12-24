// Omgång 211: krafter och maskiner uträttar (eller gör) arbete i fysiken, och enheten för rörelsemängd skrivs kg·m/s.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const text=q=>JSON.stringify([q.t,q.s,q.ledtrad,q.alternativ||[],(q.spelDelar||[]).map(d=>[d.t,d.fraga,d.s,d.ledtrad,d.alternativ||[]])]).replace(/<svg.*?<\/svg>|<img[^>]*>/g,' ').replace(/<[^>]+>/g,' ');
test('arbete uträttas i fysiken',()=>{for(const f of ['uppgifter','uppgifter2'])for(const q of las(f)){assert.doesNotMatch(text(q),/(?<!\p{L})utfört?(?!\p{L})[^.?!]*arbet/iu,q.id);assert.doesNotMatch(text(q),/kgm\/s/,q.id)}});
test('ingen bank skriver "huruvida", och svarsrader har inget löst ≈ mellan bokstav och tal',()=>{for(const f of ['uppgifter','uppgifter2','uppgifterma1','uppgiftermatf1','uppgiftermato1','uppgiftermato2'])for(const q of las(f)){
  assert.doesNotMatch(text(q),/huruvida/i,q.id);for(const [,r] of q.s.matchAll(/Svar:<\/strong>([\s\S]*?)<\/p>/g))assert.doesNotMatch(r.replace(/<[^>]+>/g,''),/(?:\\\)|\p{L}) ≈ /u,q.id)}});

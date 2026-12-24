// Omgång 207: lådor i hissen och på rampen har blivit bestämda föremål.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgifter.js'),'utf8'))(w);
const B=Object.values(w).find(Array.isArray),ren=s=>s.replace(/<svg[\s\S]*?<\/svg>/g,'').replace(/<[^>]+>/g,' ').trim();
test('högst var sjätte normalkraft och högst var åttonde lutande plan börjar "En låda"',()=>{
  for(const [omr,andel] of [['normalkraft',1/6],['lutande_plan',1/8]]){const A=B.filter(q=>q.omr===omr);assert.ok(A.filter(q=>ren(q.t).startsWith('En låda')).length<=A.length*andel,omr);}
});
test('ett kort byter inte föremål på vägen',()=>{
  for(const id of ['4.36','4.480','4.1110','4.1117','4.636','4.809','4.1111','4.589','4.604','4.610','4.1196','4.488']){
    const q=B.find(x=>x.id===id); assert.doesNotMatch(JSON.stringify([q.t,q.s,q.ledtrad,q.alternativ||[],q.spelDelar||[]]),/låda/i,id);}
});

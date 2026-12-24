// Omgång 201: vikter och lådor i svängnings- och friktionskorten har blivit bestämda föremål.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const F2=las('uppgifter2'),F1=las('uppgifter'),ren=s=>s.replace(/<svg[\s\S]*?<\/svg>/g,'').replace(/<[^>]+>/g,' ').trim();
test('högst var sjätte svängning är "En vikt" och högst var femte friktion "En låda"',()=>{
  for(const [B,omr,ord,andel] of [[F2,'svangningar','En vikt',1/6],[F1,'friktion','En låda',1/5]]){
    const A=B.filter(q=>q.omr===omr); assert.ok(A.filter(q=>ren(q.t).startsWith(ord)).length<=A.length*andel,omr);}
});
test('ett kort byter inte föremål på vägen',()=>{
  for(const id of ['2.24','2.304','2.305','2.306','2.307','2.313','2.314','2.317','2.466','2.471','2.508','2.509','2.511','2.521']){
    const q=F2.find(x=>x.id===id); assert.doesNotMatch(JSON.stringify([q.t,q.s,q.spelIntro,(q.spelDelar||[]).map(d=>[d.t,d.fraga,d.s])]),/\bvikt(en)?s?\b/i,id);}
  for(const id of ['4.28','4.30','4.119','4.519','4.541','4.551','4.552']){
    const q=F1.find(x=>x.id===id); assert.doesNotMatch(JSON.stringify([q.t,q.s,q.ledtrad,q.spelDelar||[]]),/låda/i,id);}
});

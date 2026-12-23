// Omgång 90: kommentaren till rätt alternativ upprepar inte alternativet (2026-12-23).
const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');
const {execFileSync}=require('node:child_process');
const las=(f,n)=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f),'utf8'))(w);return w[n]};
const BANKER=[['uppgifter.js','BANK'],['uppgifter2.js','BANK2'],['uppgifterma1.js','BANKMA1'],['uppgiftermatf1.js','BANKMATF1'],['uppgiftermato1.js','BANKMATO1'],['uppgiftermato2.js','BANKMATO2']];
const ord=x=>String(x||'').replace(/<[^>]+>/g,' ').toLowerCase().replace(/[^a-zåäö0-9]+/g,' ').split(' ').filter(o=>o.length>3);

test('kommentaren till rätt alternativ säger mer än alternativet',()=>{
  const fel=[];
  for(const [f,n] of BANKER)for(const q of las(f,n))for(const A of [q.alternativ,...(q.spelDelar||[]).map(d=>d.alternativ)])for(const a of A||[]){
    if(!a.ratt||!a.kommentar||/\\\(|\\\[/.test(a.kommentar))continue;
    const alt=new Set(ord(a.txt)),k=ord(a.kommentar);
    if(k.length>=4&&k.every(o=>alt.has(o)))fel.push(n+' '+q.id);
  }
  assert.deepEqual(fel,[]);
});
test('kommentaren till ett felaktigt alternativ säger inte bara att det är fel',()=>{
  const fel=[];
  for(const [f,n] of BANKER)for(const q of las(f,n))for(const A of [q.alternativ,...(q.spelDelar||[]).map(d=>d.alternativ)])for(const a of A||[]){
    const k=String(a.kommentar||'').replace(/<[^>]+>/g,'').trim();
    if(!a.ratt&&/^(Det (gör den( inte)?|stämmer inte|är fel|blir för många|är en annan kraft|ger inte vinkeln|gäller inte i allmänhet)|Ingen av beskrivningarna stämmer|Fel)\.?$/.test(k))fel.push(n+' '+q.id+': '+k);
  }
  assert.deepEqual(fel,[]);
});
test('skriptet är inkört',()=>{
  const ut=execFileSync('python',['-X','utf8',path.join(__dirname,'kommentar-som-forklarar-2026-12-23.py')],{encoding:'utf8'});assert.doesNotMatch(ut,/objekt ändrade/);
});

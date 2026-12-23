const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=(f,b)=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return (w[b].uppgifter||w[b]).filter(q=>!q.historisk)};
const B={ma1:las('uppgifterma1','BANKMA1'),matf1:las('uppgiftermatf1','BANKMATF1'),mato1:las('uppgiftermato1','BANKMATO1'),mato2:las('uppgiftermato2','BANKMATO2'),fy1:las('uppgifter','BANK'),fy2:las('uppgifter2','BANK2')};
const bar=s=>String(s||'').replace(/Integral\([^<]*|<svg[\s\S]*?<\/svg>|<table[\s\S]*?<\/table>|<code[\s\S]*?<\/code>|<pre[\s\S]*?<\/pre>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]|<[^>]+>/g,' ¤ ');
// Omgång 47 (2026-12-22): 5/8 = 0,625 i löpande text är matematik med bråkstreck. Undantag: takter (4/4-takt) och 0/0.
test('Inga bråk med snedstreck i löpande text',()=>{
  const fel=[];
  for(const [k,b] of Object.entries(B))for(const q of b)for(const s of [q.t,q.s,q.ledtrad,...(q.alternativ||[]).flatMap(a=>[a.txt,a.kommentar]),...(q.spelDelar||[]).flatMap(d=>[d.t,d.fraga,d.s,d.ledtrad])]){
    const m=bar(s).match(/(?<![\wåäö/.,:])\d[\d,]*\)? ?\/ ?\(?\d[\d,]*(?![\w/]|-takt)/);if(m&&m[0]!=='0/0')fel.push(k+' '+q.id+' '+m[0]);
  }
  assert.deepEqual([...new Set(fel)],[]);
});
test('Ma4 1.132 och 1.289 har egna vinklar och ledtrådens hjälpvariabel är facits',()=>{
  const q=B.mato2.find(q=>q.id==='1.132');assert.deepEqual(q.rättSvar,[['240','300'],['30','330'],['150','330']]);
  const ratt=[x=>Math.sin(x)+Math.sqrt(3)/2,x=>Math.cos(x)-Math.sqrt(3)/2,x=>Math.tan(x)+1/Math.sqrt(3)];
  q.rättSvar.forEach((v,i)=>v.forEach(g=>assert.ok(Math.abs(ratt[i](g*Math.PI/180))<1e-9,i+' '+g)));
  const p=B.mato2.find(q=>q.id==='1.289'),P=[[x=>Math.sin(x)+.5,-180,180],[x=>Math.cos(x)+Math.SQRT1_2,180,540],[x=>Math.tan(x)-1,-180,180],[x=>2*Math.cos(x)-1,360,720]];
  P.forEach(([f,a,b],i)=>{const alla=[];for(let g=a;g<=b;g++)if(Math.abs(f(g*Math.PI/180))<1e-9)alla.push(String(g));assert.deepEqual([...p.rättSvar[i]].sort((x,y)=>x-y),alla)});
  for(const id of ['1.143','1.245']){const c=B.mato1.find(q=>q.id===id);assert.match(c.ledtrad,/\\\(u\\\)/);assert.match(c.s,/u=x\^2/)}
});

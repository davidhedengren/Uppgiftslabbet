'use strict';
// Kvalitetslyftet omgång 85: Kunskapsgymmet visar en del i taget, så inledningen ska tala om ett fall.
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};for(const f of ['uppgifter','uppgifter2','uppgifterma1','uppgiftermatf1','uppgiftermato1','uppgiftermato2'])new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);
const B={fy1:w.BANK,fy2:w.BANK2,ma1:w.BANKMA1,matf1:w.BANKMATF1,mato1:w.BANKMATO1,mato2:w.BANKMATO2};
const ren=s=>String(s||'').replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<img[^>]*>/g,' ').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
test('inledningen till en flerdelsuppgift talar inte om flera fall',()=>{
  const fel=[];
  for(const [k,b] of Object.entries(B))for(const q of b){if(!q.spelDelar?.length)continue;
    if(/varje (fall|par)\b|var och en av följande|följande (sönderfall|reaktionsformler|nuklider)|(Lös|Förenkla|Faktorisera|Beräkna) (ekvationerna|uttrycken|gränsvärdena)(?= ?[.]| exakt| för \\| genom)/.test(ren(q.spelIntro)))fel.push(k+' '+q.id+' '+ren(q.spelIntro).slice(0,80));}
  assert.deepEqual(fel,[]);
});
test('hela uppgiften och varje del börjar med samma inledning som förut',()=>{
  for(const [k,id] of [['fy1','4.751'],['fy1','9.6'],['fy1','6.513'],['mato1','4.891'],['mato1','1.1007']]){
    const q=B[k].find(q=>q.id===id);assert.ok(ren(q.t).startsWith(ren(q.spelIntro)),k+id);
    for(const d of q.spelDelar)if(d.t)assert.ok(d.t.startsWith(q.spelIntro),k+id+d.etikett);}
});
test('Fy1 3.209: delarna handlar om vagnen i inledningen',()=>{
  const q=B.fy1.find(q=>q.id==='3.209');assert.match(q.spelIntro,/^(<p>)?En vagn rör sig/);for(const d of q.spelDelar)assert.match(ren(d.fraga),/^Vagnen /);
});
test('Ma3c 1.283 har egna tal och rätt svar',()=>{
  const q=B.mato1.find(q=>q.id==='1.283');assert.match(q.t,/x\^3-100x=0/);assert.deepEqual([...q.rättSvar],[-10,0,10]);
  for(const x of q.rättSvar)assert.equal(x**3-100*x+0,0);assert.doesNotMatch(q.s+q.ledtrad,/x\^2-9|x[-+]3\)|=-?3\b/);assert.match(q.s,/Svar:<\/strong> \\\(x=-10,\\ 0,\\ 10\\\)/);
});

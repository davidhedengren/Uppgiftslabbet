// Omgång 199: modellerna säger vad de beskriver och svaren har enhet.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const B={ma1:las('uppgifterma1'),mato1:las('uppgiftermato1'),mato2:las('uppgiftermato2')},K=(k,id)=>B[k].find(q=>q.id===id);
const rad=q=>[...q.s.matchAll(/<strong>Svar:<\/strong>([\s\S]*?)<\/p>/g)].map(m=>m[1].replace(/\u00a0/g,' ').trim());
test('ingen fråga handlar om "en periodisk storhet" eller tidsenheter utan namn',()=>{
  for(const k in B) for(const q of B[k]) if(!q.historisk){ assert.doesNotMatch(q.t,/periodisk storhet modelleras|samma tidsenheter|höjdenheter över/,k+q.id); }
});
test('svaren stämmer när de räknas om',()=>{
  const nara=(a,b,e)=>assert.ok(Math.abs(a-b)<=e,`${a} ${b}`);
  nara(80*1.05**15.6,140+2*15.6,.5); assert.equal(K('ma1','6.32').svarEnhet,'veckor'); assert.match(rad(K('ma1','6.32'))[0],/15,6 veckor/);
  nara(1.8*16.96+6,.12*16.96**2+2,.02); nara(40+3*18.23,12*1.12**18.23,.05); nara(.5*7.84+2,.08*7.84**2+1,.01);
  nara(60*1.08**10.776,100*1.03**10.776,.02); assert.equal(K('mato1','2.322').svarEnhet,'år');
  assert.equal(K('mato1','3.382').rättSvar,-25+50+58); assert.equal(K('mato1','3.382').svarEnhet,'dB');
  const k=x=>x**3-12*x*x+36*x+90; assert.deepEqual([k(2),k(8),k(0),k(6)],[122,122,90,90]);
  assert.equal(K('mato2','1.483').svarEnhet,'s'); nara(Math.sin(2*Math.PI*1.5/6),1,1e-12);
});
test('Ma3c 3.1341: läkemedlet ökar inte igen när det är slut',()=>{
  const q=K('mato1','3.1341'),c=t=>t**3-12*t*t+36*t; assert.match(q.t,/0\\le t\\le6/); assert.doesNotMatch(q.s,/C\(7\)/); assert.equal(c(6),0); assert.equal(q.rättSvar,c(2));
});
test('Ma4 1.76: tidvattnet står också på delkorten',()=>{
  const q=K('mato2','1.76'); assert.match(q.spelIntro,/tidvattnet/); assert.doesNotMatch(JSON.stringify(q),/sensor/); assert.match(q.spelDelar[1].fraga,/9 m djupt/);
});

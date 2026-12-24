// Omgång 203: ekonomikorten säger vilken vara det gäller.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray).filter(q=>!q.historisk)};
const B={ma1:las('uppgifterma1'),mato1:las('uppgiftermato1'),mato2:las('uppgiftermato2'),matf1:las('uppgiftermatf1')},K=(k,id)=>B[k].find(q=>q.id===id);
test('ingen tillverkar eller säljer "enheter"',()=>{
  for(const k in B) for(const q of B[k]) assert.doesNotMatch(q.t+q.s,/\\\) enheter (av|är|kostar|har|modelleras|tillverkas|med)|(kr|kostnaden) per enhet|kr\/enhet|producerade enheter|(tillverkade|producerade) tiotal enheter/i,k+q.id);
});
test('enheten vid svarsrutan är varan i frågan',()=>{
  assert.deepEqual([K('mato1','3.651').svarEnhet,K('mato1','3.654').svarEnhet,K('ma1','2.405').svarEnhet,K('matf1','4.673').svarEnhet],['kr/tröja','kr/ljuslykta','kr','cd']);
});
test('svaren är oförändrade',()=>{
  const V=x=>-2*x*x+48*x-100; assert.equal(V(12),188); assert.match(K('mato1','3.98').s,/120 tårtor per dag\. Den största vinsten är 18 800 kr/);
  assert.equal(K('mato1','3.400').rättSvar,Math.sqrt(1800/.02)); assert.equal(K('mato1','4.269').rättSvar,70*15+50*15); assert.equal(K('matf1','4.673').rättSvar,Math.sqrt(81*36));
});

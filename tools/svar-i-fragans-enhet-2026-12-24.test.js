// Omgång 197: svar i samma storleksenhet som frågan, rimlig fjädervåg och exakta vinklar.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const F=las('uppgifter2'),M=las('uppgiftermato2'),q=id=>F.find(x=>x.id===id),nara=(a,b,e)=>assert.ok(Math.abs(a-b)<=(e??Math.abs(b)*1e-4),`${a} ${b}`);
test('Fy2: svaret, enheten och facits svarsrad hör ihop',()=>{
  const h=6.626e-34,c=2.998e8,e=1.602e-19,B=4e-7*Math.PI*30*2.8/.03;
  nara(q('3.352').rättSvar,2.4-1.6); assert.equal(q('3.352').svarEnhet,'µN'); assert.match(q('3.352').s,/0,80 µN, riktad mot den negativa/);
  q('3.387').rättSvar.forEach((x,i)=>nara(x,[B*1e3,.028/B,28*30/75,28][i],[.001,.01,.1,.2][i])); assert.deepEqual([...q('3.387').svarEnhet],['mT',null,'mT','mT']);
  nara(q('4.359').rättSvar[1],h*c/(4.2*e)*1e9); assert.equal(q('4.359').svarEnhet[1],'nm');
  nara(q('4.366').rättSvar,1/(1/410-1/520)); nara(q('4.477').rättSvar,14);
  for(const id of ['3.387','4.359']) for(const d of q(id).spelDelar) assert.ok(q(id).s.includes(d.s.match(/<p class="facit-svar">[\s\S]*?<\/p>/)[0]),id+d.etikett);
});
test('Fy2 2.526: fjädern i vågen är utdragen någon decimeter',()=>{
  const x=q('2.526'); nara(x.rättSvar,250/(40/4)**2); assert.ok(x.rättSvar*9.82/250<.15); assert.ok(.04<x.rättSvar*9.82/250);
});
test('Ma4 1.81: exakta vinklar avrundas inte',()=>{
  const u=M.find(x=>x.id==='1.81'); assert.deepEqual(u.rättSvar.slice(0,3).map(r=>r[1]),[45,30,-60]);
  assert.doesNotMatch(JSON.stringify(u),/(45|30|60)\{,\}0/); assert.match(u.spelDelar[3].kgInstruktion,/en decimal/);
});
test('Ma4: derivator i löpande text är formler',()=>{
  for(const x of M) assert.doesNotMatch((x.t||'').replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g,''),/(?<!\p{L})d[a-z]\/d[a-z](?!\p{L})/u,x.id);
});

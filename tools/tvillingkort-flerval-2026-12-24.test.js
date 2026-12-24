// Omgång 208: flervalskort som frågade samma sak som grannkortet. Svaren räknas ur frågan.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return id=>Object.values(w).find(Array.isArray).find(q=>q.id===id)};
const F2=las('uppgifter2'),M1=las('uppgifterma1'),C=las('uppgiftermato1'),ratt=q=>q.alternativ.find(a=>a.ratt).txt;
test('nordpolen följer av kompassnålen',()=>{
  // vid sidan av magneten går fältet från nordpol till sydpol, vid B:s ände går det in i en sydpol
  const svar=q=>/mitt nedanför/.test(q.t)?(/pekar åt höger\./.test(q.t)?'A':'B'):(/nedanför änden B/.test(q.t)&&/pekar uppåt/.test(q.t)?'A':'B');
  const s=['3.232','3.236','3.238'].map(id=>{const q=F2(id);assert.ok(ratt(q).startsWith(svar(q)==='A'?'A är nordpol':'A är sydpol'),id);assert.doesNotMatch(q.t,/>[NS]<\/text>/,id);
    assert.match(q.t,/aria-label="[^"]*röda ände pekar (åt höger|åt vänster|uppåt)/);return svar(q)});
  assert.deepEqual(s,['A','B','A']);
});
test('bensin per mil',()=>{const t=M1('0.835').t,[a,,b]=[...t.matchAll(/(\d+,\d+) liter/g)].flatMap(m=>[Number(m[1].replace(',','.')),0]),[s1,s2]=[...t.matchAll(/(\d+) km/g)].map(m=>Number(m[1])/10);
  assert.ok(b/s2<a/s1);assert.equal(ratt(M1('0.835')),'Bil B')});
test('linjära derivator: tecknet på lutningen avgör sorten',()=>{const f1=x=>4*x-12,f2=x=>18-3*x;
  assert.ok(f1(3)===0&&f1(2)<0&&f1(4)>0&&/4x-12/.test(C('3.974').t));assert.equal(ratt(C('3.974')),'Ett lokalt minimum');
  assert.ok(f2(6)===0&&f2(5)>0&&f2(7)<0&&/18-3x/.test(C('3.1086').t));assert.equal(ratt(C('3.1086')),'Ett lokalt maximum')});

// Omgång 332: urvalskorten har egna sammanhang, och svaren räknas ut från talen i texten.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return new Map(Object.values(w).find(Array.isArray).map(q=>[q.id,q]));};
const M=las('uppgiftermatf1'),F1=las('uppgifter'),F2=las('uppgifter2'),M4=las('uppgiftermato2');
const ORD={två:2,fyra:4,fem:5,sju:7,åtta:8,nio:9,tio:10,elva:11};
const tal=q=>(q.t.toLowerCase().match(/(?<!\p{L})(två|fyra|fem|sju|åtta|nio|tio|elva)(?!\p{L})/gu)||[]).map(o=>ORD[o]);
const over=(n,k)=>k===0?1:over(n-1,k-1)*n/k;
test('kombinationerna stämmer med texten',()=>{
  for(const [id,k] of [['1.525'],['1.526'],['1.527'],['1.528',2],['1.531',2],['1.532']]){
    const q=M.get(id),t=tal(q),n=Math.max(...t),kk=k??Math.min(...t);
    assert.equal(q.rättSvar,Math.round(over(n,kk)),id);
    assert.doesNotMatch(q.t,/ordningen/i,id);
  }
});
test('bokstavsorden ger rätt antal och används bara en gång',()=>{
  const fak=n=>n<2?1:n*fak(n-1),sett={};
  for(const id of ['1.121','1.515','1.516','1.517','1.592','1.593','1.594']){
    const o=M.get(id).t.match(/(?<!\p{L})\p{Lu}{5}(?!\p{L})/u)[0];
    let v=fak(o.length);for(const b of new Set(o))v/=fak([...o].filter(x=>x===b).length);
    assert.equal(M.get(id).rättSvar,v,id);assert.ok(!sett[o],`${id} och ${sett[o]} har samma ord`);sett[o]=id;
  }
});
test('Fy1 8.914 syftar inte på ett annat kort, och pulskorten har egna situationer',()=>{
  assert.doesNotMatch(F1.get('8.914').t,/den här gången/i);
  assert.match(F2.get('2.187').t,/boj/);assert.match(F2.get('2.188').t,/brygga/);
});
test('Ma4 4.151–4.155 namnger vinkeln som intervallet gäller',()=>{
  for(let i=1;i<6;i++){const t=M4.get('4.15'+i).t;assert.ok(t.includes('som en vinkel \\(v\\) med \\(-\\pi\\lt v\\le\\pi\\)'),'4.15'+i);assert.ok(!t.includes('\\arg z\\le'));}
});

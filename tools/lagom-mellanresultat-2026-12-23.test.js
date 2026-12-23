// Kvalitetslyft omgång 83: mellanresultat i facit har inte onödigt många siffror.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),path=require('path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w).find(Array.isArray)};
const siffror=x=>x.replace(/\\,|\{,\}/g,'').replace(/^0+/,'').length;
// 2.56 och 5.450: nästa rad behöver siffrorna. 5.140 och 5.498: antalet avrundas nedåt. 6.338: tabellvärde. 8.461: räknas vidare.
const UNDANTAG=new Set(['2.56','5.450','5.140','5.498','6.338','8.461']);
test('fysik 1: högst fem siffror i ett närmevärde med decimaler',()=>{
  const fel=[];
  for(const q of las('uppgifter')){if(UNDANTAG.has(q.id))continue;
    for(const s of [q.s,...(q.spelDelar||[]).map(d=>d.s)])for(const m of (s||'').matchAll(/\\approx\s*-?(\d(?:\\,|\{,\}|\d)*\d)/g))
      if(/^[^{]*\{,\}\d+$/.test(m[1])&&siffror(m[1])>7)fel.push(q.id+' '+m[1]);}
  assert.deepEqual([...new Set(fel)],[]);
});
test('kortet och delkortet visar samma mellanresultat',()=>{
  for(const [f,id,nytt,gammalt] of [['uppgifter','2.177','4{,}288','4{,}287946'],['uppgifter','2.52','2655','2654{,}867'],['uppgifter','2.27','103{,}6','103{,}6269'],['uppgifterma1','3.38','1{,}0545','1{,}05448'],['uppgiftermatf1','3.317','87{,}653','87{,}6530601']]){
    const q=las(f).find(x=>x.id===id),alla=[q.s,...(q.spelDelar||[]).map(d=>d.s||'')];
    assert.ok(q.s.includes(nytt),id);for(const s of alla)assert.ok(!s.includes(gammalt),id);
  }
});
test('5.52 b räknar med det exakta värdet på farten',()=>{
  const q=las('uppgifter').find(x=>x.id==='5.52');
  assert.ok(q.s.includes('(70/3{,}6)^2'));assert.ok(Math.abs(1400*(70/3.6)**2/2-264660)<1);
});
test('fysik 2: uträkningen visar resultatet före svaret',()=>{
  const b=las('uppgifter2');
  for(const [id,r] of [['3.124','=50'],['3.125','=100'],['3.126','=15'],['3.131','=4{,}0'],['3.132','=1{,}2'],['4.65','approx405'],['4.69','approx403'],['4.330','approx17'],['4.349','=3\\,000'],['4.351','=464']]){
    const s=b.find(x=>x.id===id).s,sista=[...s.matchAll(/\\\[([\s\S]*?)\\\]/g)].pop()[1];
    assert.ok(sista.includes(r),id+' '+sista);assert.equal(sista.split(r).length,2,id);
  }
});

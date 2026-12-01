// Uppföljning av Carolin Brinks rapporter (Uppgiftslabbet 2026-11-25 och 2026-12-01): samma fel i fler uppgifter.
// Logg: agent/FELRAPPORTER_2026-12-01_UPPFOLJNING.md
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm');
const bank=(fil,glob)=>{const c={window:{}};vm.runInNewContext(fs.readFileSync(fil,'utf8'),c);return c.window[glob];};
const MA2=bank('uppgifterma2.js','BANKMA2'),FY1=bank('uppgifter.js','BANK');
const q=id=>MA2.find(u=>u.id===id);
const strangar=v=>typeof v==='string'?[v]:Array.isArray(v)?v.flatMap(strangar):v&&typeof v==='object'?Object.values(v).flatMap(strangar):[];
const ljus=c=>{c=c.toUpperCase();if(c.length===4)c='#'+[...c.slice(1)].map(x=>x+x).join('');return Math.min(...[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)))>=0xD0;};

test('Inget ljust rutnät kvar i Ma2 och Fy1 (minst 8 ljusa streck i samma färg)',()=>{
  for(const [namn,B] of [['Ma2',MA2],['Fy1',FY1]]) for(const u of B) for(const s of strangar(u)) for(const sv of s.match(/<svg[\s\S]*?<\/svg>/g)||[]){
    const n={};for(const e of sv.match(/<(line|path)\b[^>]*>/g)||[]){const m=e.match(/\bstroke="(#[0-9A-Fa-f]{3}|#[0-9A-Fa-f]{6})"/);
      if(!m||!ljus(m[1]))continue;if(e.startsWith('<path')&&!/\bd="\s*M[^"]*?[VHL][^"MCQAZ]*"/.test(e))continue;n[m[1].toUpperCase()]=(n[m[1].toUpperCase()]||0)+1;}
    for(const [c,k] of Object.entries(n)) assert.ok(k<8,`${namn} ${u.id}: ${k} streck i ${c}`);
  }
});

test('Avläsningsgraferna har inga prickar eller punktetiketter',()=>{
  for(const id of ['2.140','2.141','2.142','2.144','2.146','2.273','2.305','2.306','2.307','2.308','2.309','2.310','2.311','2.312','2.313','2.507','2.12','2.248','2.361','2.363']){
    for(const sv of strangar(q(id)).flatMap(s=>s.match(/<svg[\s\S]*?<\/svg>/g)||[])){
      assert.doesNotMatch(sv,/<circle/,id);assert.doesNotMatch(sv,/<text\b[^>]*>\s*(?:[TVABC]|\([^<]*\))\s*<\/text>/,id);
    }
  }
  // 2.259 har punkterna i texten och behåller prickarna; 2.308 har fått tal på axlarna i stället för svarsetiketterna
  assert.match(q('2.259').t,/<circle/);
  assert.match(q('2.308').t,/>−3<\/text>/);assert.match(q('2.308').t,/>8<\/text>/);
  assert.doesNotMatch(q('2.308').s,/markerade punkten/);
});

test('Ren grafavläsning utan miniräknare, flerstegsproblem behåller den',()=>{
  for(const id of ['2.140','2.146','2.305','2.313','1.206','1.303','1.983','2.248','2.541','6.03','1.28','1.226'])
    {assert.equal(q(id).miniräknare,false,id);assert.equal(q(id).geogebra,false,id);}
  for(const id of ['2.734','2.740','2.747','2.751','2.1223','2.1226','2.1227','2.327']) assert.equal(q(id).miniräknare,true,id);
});

test('pq utan rötter i 2.1066 och 2.1067, lådagramsvalet 4.272 är E',()=>{
  assert.match(q('2.1066').t,/x\^2-6x\+5/);assert.equal(q('2.1066').rättSvar,3);
  for(const x of [1,5]) assert.equal(x*x-6*x+5,0);
  assert.match(q('2.1067').t,/x\^2\+8x\+12/);assert.equal(q('2.1067').rättSvar,-4);
  for(const x of [-2,-6]) assert.equal(x*x+8*x+12,0);assert.equal(16-32+12,-4);
  assert.equal(q('4.272').niva,'E');assert.equal(q('4.272').poang,'1/0/0');assert.equal(q('4.272').traningsniva,2);
});

// Felrapporter Uppgiftslabbet 2026-12-01 08:48 (Ma2 2.315, 2.06, 2.83, 2.107 och grafer från samma generator).
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterma2.js','utf8'),c);
const q=id=>c.window.BANKMA2.find(u=>u.id===id);

test('2.315 har heltalsnollställen och löses med pq-formeln utan miniräknare',()=>{
  const u=q('2.315');
  assert.match(u.t,/x\^2-8x\+12/);
  assert.equal(u.miniräknare,false);
  const f=x=>x*x-8*x+12;
  assert.equal(f(2),0);assert.equal(f(6),0);assert.equal((2+6)/2,4);assert.equal(f(4),-4);
  assert.deepEqual(Array.from(u.rättSvar),['x=4',-4]);
  assert.match(u.s,/facit-rubrik">Nollställena med pq-formeln: /);
  assert.match(u.s,/Alternativ: kvadratkomplettera/);
  assert.match(u.s,/<svg /);
  assert.doesNotMatch(u.s+u.ledtrad,/sqrt3|\\sqrt\{3\}|x\^2-8x\+13/);
  assert.doesNotMatch(u.ledtrad,/-4|x=4/);
});

test('Grafavläsningarna 2.06, 2.83 och 2.107 kräver inte miniräknare',()=>{
  for(const id of ['2.06','2.83','2.107']){assert.equal(q(id).miniräknare,false,id);assert.equal(q(id).geogebra,false,id);}
});

const GRAFER=['2.06','2.47','2.83','2.86','2.105','2.107','2.145','2.244','2.325','2.331','2.332','2.506'];
test('Graferna har mörkt rutnät, inga prickar eller punktetiketter och klippt kurva',()=>{
  for(const id of GRAFER){
    const u=q(id);const svg=u.t.match(/<svg[\s\S]*?<\/svg>/)[0];
    assert.doesNotMatch(svg,/<line [^>]*stroke="#E[47]E[36]E[6A]"/,id+': ljust rutnät');
    assert.ok((svg.match(/stroke="#A29EA8" stroke-width="1.2"/g)||[]).length>=8,id);
    assert.doesNotMatch(svg,/<circle/,id+': prick');
    assert.doesNotMatch(svg,/>T<\/text>|>\(\d,-?\d\)<\/text>/,id+': punktetikett');
    assert.match(svg,/<clipPath id="ma2-[\d-]+-klipp">/,id);
    assert.match(svg,/stroke="#B43123" stroke-width="2.8" clip-path="url\(#ma2-[\d-]+-klipp\)"/,id);
    const kort=[u.spelIntro||'',...(u.spelDelar||[]).map(d=>d.t||'')].join('');
    for(const s of kort.match(/<svg[\s\S]*?<\/svg>/g)||[])assert.equal(s,svg,id+': kortets figur skiljer sig');
  }
});

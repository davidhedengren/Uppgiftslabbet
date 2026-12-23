// Omgång 81: förutsättningarna står före frågorna, och varje kort säger vad eleven ska göra.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),path=require('path');
const las=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);return Object.values(w)[0]};
const FY1=las('uppgifter'),hitta=(b,id)=>b.find(q=>q.id===id);
const ren=s=>s.replace(/<svg[\s\S]*?<\/svg>/g,'').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();

test('inga villkor efter delfrågorna i Fysik 1',()=>{
  for(const q of FY1){
    if(q.id==='2.303')continue; // villkoret gäller tre skilda situationer
    const i=q.t.lastIndexOf('</ol>');if(i<0)continue;
    assert.doesNotMatch(ren(q.t.slice(i)),/^(Bortse|Anta|Flaket|Lådan|Löparen|Bilen|Vägen)\b/,q.id);
  }
});
test('villkoren finns kvar i kortet',()=>{
  for(const [id,villkor] of [['4.123','Bortse från luftmotstånd och tippning.'],['3.45','Bortse från luftmotståndet.'],['3.161','Bortse från luftmotståndet'],['2.106','järn 7,87 g/cm³'],
    ['4.79','Skylten kan inte glida.'],['4.248','Stegens massa är jämnt fördelad'],['4.293','Anta att repkraften är större än glidfriktionen'],['3.237','bortse från tidmätningens fel'],['4.300','Anta att båda axlarna fortfarande har kontakt med marken.']])
    assert.ok(ren(hitta(FY1,id).t).includes(villkor),id);
});
test('flervalskort har en fråga eller en uppmaning',()=>{
  assert.match(ren(hitta(FY1,'6.289').t),/Vilken beräkning är rätt\?$/);
  assert.match(ren(hitta(FY1,'4.815').t),/\?$/);
});
test('räknekorten säger att eleven ska räkna',()=>{
  const ma1=las('uppgifterma1');
  for(let n=1079;n<=1081;n++)assert.match(ren(hitta(ma1,'0.'+n).t),/^Beräkna\./);
  for(let n=1094;n<=1099;n++)assert.match(ren(hitta(ma1,'0.'+n).t),/^Vilka tal saknas\?/);
  for(const d of hitta(ma1,'3.159').spelDelar)assert.match(ren(d.t),/^Vilken procentuell förändring motsvarar faktorn [\d,]+\?$/);
  assert.match(hitta(las('uppgiftermato2'),'2.264').spelDelar[0].fraga,/Bestäm funktionens asymptoter/);
});

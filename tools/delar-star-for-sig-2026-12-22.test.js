'use strict';
// Omgång 30: ett delkort visas ensamt i Kunskapsgymmet och får inte hänvisa till "a)" eller "b)".
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const bank=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f),'utf8'))(w);return Object.values(w).find(Array.isArray).filter(u=>!u.historisk)};
const FILER=['uppgifter.js','uppgifter2.js','uppgifterma1.js','uppgiftermatf1.js','uppgiftermato1.js','uppgiftermato2.js'];
const text=h=>String(h??'').replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g,'¤').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ');
const HANV=/(?:från|med|i|svaret i|uppgift|del|enligt) \(?[a-e]\)|\((?:från )?[a-e]\)|från [a-e](?=[ .,)])|(?:uppgift|svaret i|värdena i|som i|[Dd]el) [a-e](?=[ .,?])/;

test('Delkortens frågor, facit och ledtrådar hänvisar inte till andra delar',()=>{
  const fel=[];
  for(const f of FILER)for(const u of bank(f))for(const d of u.spelDelar||[])for(const k of ['t','fraga','s','ledtrad']){
    const m=text(d[k]).match(HANV);if(m)fel.push(`${f} ${u.id} ${d.etikett} ${k}: ${m[0]}`);
  }
  assert.deepEqual(fel,[]);
});
test('Delfrågor har kvar sina förutsättningar',()=>{
  const B=bank('uppgifter.js'),d=(id,e)=>{const q=B.find(u=>u.id===id),x=q.spelDelar.find(y=>y.etikett===e);return text(x.t||q.spelIntro+' '+x.fraga)};
  assert.match(d('7.144','b'),/20 g vatten/);
  assert.match(d('5.138','d'),/Lika stor andel/);
  assert.match(d('6.74','a'),/helt nedsänkt/);
  assert.match(d('6.76','e'),/Den tätare linan/);
  assert.match(d('5.480','a'),/från stillastående/);
  assert.match(d('6.508','b'),/under vattenytan/);
});
test('Lagrade svar i kapitel 9 är samma tal som på svarsraden',()=>{
  const B=bank('uppgifter.js');
  for(const [id,e] of [['9.5','c'],['9.19','b'],['9.46','c'],['9.395','b'],['9.407','b'],['9.408','b'],['9.408','c'],['9.410','c'],['9.345','d'],['9.360','b'],['9.360','c'],['9.418','b']]){
    const d=B.find(u=>u.id===id).spelDelar.find(x=>x.etikett===e);
    const rad=d.s.match(/<p class="facit-svar">([\s\S]*?)<\/p>/)[1].replace(/<[^>]+>|Svar:/g,'').replace(/\{,\}/g,',').replace(/(\d)[ \u00a0](?=\d{3})/g,'$1').replace(/\\,/g,'');
    const m=rad.match(/(\d+(?:,\d+)?)(?:\s*\\cdot\s*10\^\{?(-?\d+)\}?)?/),v=Number(m[1].replace(',','.'))*10**Number(m[2]||0);
    assert.ok(Math.abs(d.rättSvar/v-1)<0.004,`${id} ${e}: ${d.rättSvar} mot ${v}`);
  }
});

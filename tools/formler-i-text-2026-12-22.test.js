'use strict';
// Omgång 29: formler i löpande text är satta som matematik, och inget uttryck är halvt omvandlat.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const bank=f=>{const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',f),'utf8'))(w);return Object.values(w).find(Array.isArray).filter(u=>!u.historisk)};
const FILER=['uppgifterma1.js','uppgiftermatf1.js','uppgiftermato1.js','uppgiftermato2.js'];
const text=h=>String(h??'').replace(/<(svg|table|pre|code|kbd)[\s\S]*?<\/\1>/g,'¤').replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g,'¤').replace(/<[^>]+>/g,'¦').replace(/&lt;/g,'<').replace(/&gt;/g,'>');

test('x = 3, y = 5 och t = 2 står inte som vanlig text i facit och ledtrådar',()=>{
  let n=0;const ex=[];
  for(const f of FILER)for(const u of bank(f)){
    if(/program|kalkyl/.test(u.omr)||u.alternativ)continue;
    for(const h of [u.s,u.ledtrad])for(const m of text(h).matchAll(/(?:^|[¦ (])[xyt] ?= ?[−-]?\d+(?:,\d+)?(?=[ .,¦?]|$)(?! ?[·+−/=])/g)){n++;ex.push(f+' '+u.id+m[0])}
  }
  assert.ok(n<=40,n+' kvar: '+ex.slice(0,12).join(' | '));
});
test('inget upphöjt tecken står direkt efter en formel',()=>{
  const fel=[];
  for(const f of FILER)for(const u of bank(f))for(const h of [u.t,u.s,u.ledtrad,...(u.spelDelar||[]).flatMap(d=>[d.t,d.fraga,d.s,d.ledtrad])])
    if(/\\\)[²³⁴ˣᵗᐟ^]/.test(String(h??'')))fel.push(f+' '+u.id);
  assert.deepEqual(fel,[]);
});
test('enheter är inte satta som variabler',()=>{
  const fel=[];
  for(const f of FILER)for(const u of bank(f))for(const h of [u.t,u.s,u.ledtrad])
    if(/\d[ \u00a0]\\\((?:m|s|g|h|l)(?:\^[23])?\\\)/.test(String(h??'').replace(/\\\[[\s\S]*?\\\]/g,'')))fel.push(f+' '+u.id);
  assert.deepEqual(fel,[]);
});

test('Fy1 och Fy2: v = 12, v₀ = 7 och M = 4,0 · 10²⁴ står som matematik utanför svarsraden',()=>{
  let n=0;const ex=[];
  for(const f of ['uppgifter.js','uppgifter2.js'])for(const u of bank(f)){
    if(u.alternativ)continue;
    for(const h of [u.t,String(u.s??'').replace(/<p class="facit-svar">[\s\S]*?<\/p>/g,''),u.ledtrad])
      for(const m of text(h).matchAll(/(?<![\d⁰¹²³⁴⁵⁶⁷⁸⁹)][ \u00a0])(?:^|(?<=[¦ (]))[a-zA-Z][₀-₉]? = [−-]?\d+(?:,\d+)?(?=[ .,¦?]|$)(?! ?[·+−/=])/g)){n++;ex.push(f+' '+u.id+m[0])}
  }
  assert.ok(n<=25,n+' kvar: '+ex.slice(0,25).join(' | '));
});
test('ångbildningsvärmet skrivs med rakt index å',()=>{
  for(const u of bank('uppgifter.js'))for(const h of [u.t,u.s,u.ledtrad])assert.doesNotMatch(String(h??''),/l_å|l_\{å\}/,u.id);
});
test('Tangentbordstexten i svarsrutans instruktion är inte omvandlad till formler',()=>{
  const u=bank('uppgiftermato2.js').find(u=>u.id==='2.164');
  assert.equal(u.kgInstruktion,'Skriv potenser med ^ och multiplikation med *.'); // stod i introtexten före omgång 248
});

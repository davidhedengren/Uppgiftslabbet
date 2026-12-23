// Omgång 79: inga semikolon mellan satser i löptext, inga enheter som kursiva variabler, inga dubblerade rader.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),path=require('path');
const BANKER=['uppgifter','uppgifter2','uppgifterma1','uppgiftermatf1','uppgiftermato1','uppgiftermato2'];
const FALT=new Set(['t','s','ledtrad','fraga','txt','kommentar','spelIntro']);
const OM=new Set(['6.459','7.530']); // semikolon i kalkylbladets OM-formel
const falt=o=>!o||typeof o!=='object'?[]:Object.entries(o).flatMap(([k,v])=>typeof v==='string'?(FALT.has(k)?[v]:[]):falt(v));
const text=s=>s.replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ').replace(/\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)/g,'¤').replace(/&\w+;/g,' ');
for(const fil of BANKER){
  const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',fil+'.js'),'utf8'))(w);const bank=Object.values(w)[0];
  test(fil+': två satser skrivs som två meningar, inte med semikolon',()=>{
    for(const q of bank){if(fil==='uppgifterma1'&&OM.has(q.id))continue;for(const s of falt(q))assert.doesNotMatch(text(s),/; [a-zåäö¤]/,q.id);}
  });
  test(fil+': en enhet efter ett tal står inte som variabel i nästa formel',()=>{
    for(const q of bank)for(const s of falt(q))assert.doesNotMatch(s,/\d\}*\\\)\s+\\\([NJCVAW](\^2)?=/,q.id);
  });
  test(fil+': samma formelrad står inte två gånger direkt efter varandra',()=>{
    for(const q of bank)assert.doesNotMatch(q.s||'',/<div class="facit-matte">(\\\[(?:(?!\\\])[\s\S])*\\\])<\/div><div class="facit-matte">\1<\/div>/,q.id);
  });
}
test('delfrågor i frågan har bokstäver när facit har bokstäver',()=>{
  for(const fil of BANKER){const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..',fil+'.js'),'utf8'))(w);
    for(const q of Object.values(w)[0])if((q.s||'').includes('facit-mark">a)'))assert.doesNotMatch(q.t,/<ol(?![^>]*type="a")[^>]*>/,fil+' '+q.id);}
});

'use strict';
// Felrapporter 2026-12-02 16:09: ”Ange för vilka x uttrycket inte är definierat.” och AI 0.01 b.
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const bank=f=>{const c={window:{}};vm.runInNewContext(fs.readFileSync(f,'utf8'),c);return Object.values(c.window).find(Array.isArray);};
const GAMMAL=/måste (?:uteslutas|undantas)|originaluttrycket|förbjud(?:et|na) (?:x-)?värden?|(?:x-värden?|värden?(?: på \\\(x\\\))?) som inte är tillåt(?:et|na)/i;
const FOR='Ange för vilka \\(x\\) uttrycket inte är definierat.';

test('inga gamla formuleringar i frågor och svarsetiketter',()=>{
 for(const f of ['uppgiftermato1.js','uppgiftermato2.js','uppgifterma1.js'])for(const u of bank(f)){
  const synligt=[u.t,u.spelIntro,u.kgInstruktion,JSON.stringify(u.svarEtiketter||''),
   ...(u.spelDelar||[]).flatMap(d=>[d.fraga,d.kgInstruktion,JSON.stringify(d.svarEtiketter||'')])].join('\n');
  a.doesNotMatch(synligt,GAMMAL,f+' '+u.id);
 }
});

test('mallen i Ma3: standardmeningen står efter uttrycket och svaren är oförändrade',()=>{
 const b=bank('uppgiftermato1.js'),q=id=>b.find(u=>u.id===id);
 for(const id of '1.23 1.28 1.33 1.38 1.102 1.105 1.108 1.111 1.114 1.117 1.439 1.440 1.442 1.465 1.467 1.965 1.966 1.969'.split(' ')){
  const t=q(id).t;a.ok(t.includes(FOR),id);a.ok(t.indexOf('\\[')>=0&&t.indexOf('\\[')<t.indexOf(FOR),id);
 }
 // 1.28: (x² − 4x)/x = x − 4, inte definierat för x = 0
 a.match(q('1.28').t,/\\frac\{x\^\{2\} - 4 x\}\{x\}/);a.match(JSON.stringify(q('1.28').rättSvar),/x ?[-−] ?4/);
});

test('AI 0.01 b frågar med hänvisning till alternativen i Kunskapsgymmet, öppet på papper',()=>{
 const u=bank('uppgifterai.js').find(u=>u.id==='0.01');
 a.equal(u.spelDelar[1].fraga,'<p>Vilken av beskrivningarna är en algoritm?</p>');
 a.match(u.t,/b\) Ge ett exempel på en algoritm\./);
});

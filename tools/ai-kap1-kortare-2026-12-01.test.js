'use strict';
// AI kapitel 1: kortare uppgiftstexter (användarbeslut 2026-12-01, tools/ai-kap1-kortare-2026-12-01.py).
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const K1=require('./ai-kap1-kortare-2026-12-01.cjs');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterai.js','utf8'),c);
const bank=c.window.BANKAI,kap1=bank.filter(u=>u.id.startsWith('1.')),q=id=>bank.find(u=>u.id===id);
const utanFigur=h=>h.replace(/<svg[\s\S]*?<\/svg>/g,'').replace(/<table[\s\S]*?<\/table>/g,'');
const labyrint=u=>u.spelIntro.includes('Labyrint med');

test('ingen ”Att fundera på” i uppgiften, men jämförelsen finns kvar i facit',()=>{
 for(const u of kap1){a.doesNotMatch(u.t+u.spelIntro,/labyrintfokus|Att fundera på/,u.id);
  // 1.28 har samma tabell på papper och skärm. Papperet har en instruktion före tabellen.
  const text=u.id==='1.28'?u.t.replace('<p>a) Fyll i tabellen.</p>',''):u.t;
  if(u.id==='1.28')a.match(u.t,/<p>a\) Fyll i tabellen\.<\/p><table/);
  a.ok(text.includes(u.spelIntro),u.id);}
 for(const u of kap1.filter(labyrint))if(!['1.105','1.106'].includes(u.id))a.match(u.s,/labyrintvagar|labyrintjamforelse/,u.id);
});

test('grannordningen står i Kunskapsgymmets instruktion och i facit, inte i labyrintuppgiften',()=>{
 let n=0;
 for(const u of kap1.filter(labyrint)){
  if(['1.16','1.18','1.99'].includes(u.id)){a.match(utanFigur(u.t),/↑ → ↓ ←|grannordning/,u.id);continue;}
  a.doesNotMatch(utanFigur(u.t),/↑ → ↓ ←|upp, höger, ned/,u.id);
  if(['1.105','1.106'].includes(u.id))continue;
  n++;a.match(u.s,/class="facit-forutsattning"><strong>Grannordning:<\/strong>.*programmerad/,u.id);
  for(const d of u.spelDelar)a.ok((d.kgInstruktion||'').startsWith(K1.KG_ORDNING),u.id+d.etikett);
 }
 a.ok(n>=40,n);
});

test('öppna frågor på papper, flerval kvar i Kunskapsgymmet',()=>{
 for(const u of kap1)for(const d of u.spelDelar){
  if(!d.alternativ||!d.alternativ.length)continue;
  const pa=d.alternativ.some(x=>u.t.includes('</strong> '+x.txt+'</p>'));
  a.equal(pa,K1.PAPPERSFLERVAL.has(u.id+d.etikett),u.id+d.etikett);
  a.ok(d.alternativ.filter(x=>x.ratt).length>=1,u.id+d.etikett);
 }
 for(const u of kap1){
  // facit på papper: inga kommentarer till bokstäver som inte finns, och inget svar som bara är en bokstav
  if(!u.t.includes('ul-alt'))a.doesNotMatch(u.s,/<li><strong>[A-D]:<\/strong>/,u.id);
  for(const s of [u.s,...u.spelDelar.map(d=>d.s)])a.doesNotMatch(s,/Svar:<\/strong> [A-D]\.<\/p>/,u.id);
  for(const d of u.spelDelar)a.doesNotMatch(d.s,/Svar:<\/strong> [A-D] och [A-D]\.<\/p>/,u.id+d.etikett);
 }
 a.match(q('1.13').s,/Svar:<\/strong> B3 tas ut före C2/);
});

test('texterna är korta: förebilden 1.92 och inga överflödiga förklaringar',()=>{
 const text=u=>utanFigur(u.t).replace(/<p class="ul-alt">[\s\S]*?<\/p>/g,'').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
 a.equal(text(q('1.92')),'Trädet visar hur mapparna på ett USB-minne ligger i varandra. Trädet söks igenom med BFS (vänster gren först), och sökningen stoppar när H hittas. a) I vilken ordning tas noderna ut ur kön, fram till och med målet? b) Hur många noder tas aldrig ut? c) Vilken väg till målet hittar sökningen?');
 for(const u of kap1){
  a.doesNotMatch(u.t,/Pröva upp, höger, ned och vänster|Följ kön från den gröna|Följ en gren i taget|Spåra DFS från start|barnen läggs in så att det vänstra barnet hamnar överst|Välj alla som stämmer|Räkna med start och mål/,u.id);
  a.ok(text(u).length<=540,u.id+' '+text(u).length);
 }
 a.match(q('1.14').spelDelar[1].fraga,/S och A är redan uttagna/); // felrapport 1.14 b (2026-11-12)
});

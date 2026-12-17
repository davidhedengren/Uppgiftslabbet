'use strict';
const {elevkort}=require('./ai-elevkort.cjs');
// AI-banken: åtgärderna efter språkgranskningen 2026-12-02 (tools/ai-sprak-hela-banken-2026-12-02.py).
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const K1=require('./ai-kap1-kortare-2026-12-01.cjs');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterai.js','utf8'),c);
const bank=c.window.BANKAI,q=id=>bank.find(u=>u.id===id);
const ren=h=>String(h||'').replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const allt=u=>[u.t,u.s,...elevkort(u).flatMap(d=>[d.fraga??d.t,d.s,d.ledtrad,...(d.alternativ||[]).flatMap(x=>[x.txt,x.kommentar])])].map(ren).join(' ¦ ');

test('pappersfrågor hänvisar inte till alternativ som bara finns i Kunskapsgymmet',()=>{
 for(const u of bank)for(const m of u.t.matchAll(/<p>([a-f])\) ([^<]*)/g)){const d=u.spelDelar.find(x=>x.etikett===m[1]);
  if(!d||!(d.alternativ||[]).length||u.t.includes('</strong> '+d.alternativ[0].txt+'</p>'))continue;
  a.doesNotMatch(m[2],/av följande|av exemplen|av påståendena|av tillstånden|Vilken beskrivning|Vilket är ett bra/,u.id+m[1]);}
});

test('maskininlärningen: öppna frågor på papper och inga upprepade metodförklaringar',()=>{
 for(const u of bank.filter(u=>u.id.startsWith('4.'))){a.doesNotMatch(u.t,/ul-alt/,u.id);a.doesNotMatch(u.s,/<li><strong>[A-E]:<\/strong>/,u.id);
  a.doesNotMatch(ren(u.t),/Utgå från materialet|Jämför uppgifterna nedan|Undersök hur träningen|Raderna är den verkliga|Algoritmen k-means gör så här|alltså andelen av|α \(alfa\) kallas/,u.id);
  for(const d of elevkort(u))if((d.alternativ||[]).length){a.ok(d.alternativ.length>=2&&K1.kgFlerval(u.id,d.etikett),u.id);}}
 const L=bank.filter(u=>u.id.startsWith('4.')).map(u=>ren(u.t).length),s=L.reduce((x,y)=>x+y,0)/L.length;a.ok(s<360,'snitt '+s);
});

test('enhetligt språk i hela banken',()=>{
 for(const u of bank){const t=allt(u);
  a.doesNotMatch(t,/returner|[Gg]irig sökning|\bAntag\b|[Åå]ttapuss|rotnoden R\?|roten bästa|energiförening|Här beskrivs sex/,u.id);
  a.doesNotMatch(t,/\b([Ff]alskt|[Ss]ant) (positiv|negativ)\b/,u.id);
  a.doesNotMatch(t,/[fgh]\(n\)=|\)=\d|[ (]-\d/,u.id);
  a.ok((ren(u.t).match(/Motivera\./g)||[]).length<=2||!u.id.startsWith('0.'),u.id+' Motivera en gång');}
 const R=bank.filter(u=>/^3\.(8[1-9]|9\d|1[0-3]\d|140|21[6-9]|22\d|23[01])$/.test(u.id));
 for(const u of R)a.match(ren(u.t),/Vilket värde får roten\?$/,u.id);
 a.equal(new Set(R.map(u=>ren(u.t))).size,R.length,'varje spelträd har en egen text');
});

test('senare delfrågor på papper avslöjar inte tidigare svar, men delkorten är självbärande',()=>{
 for(const[id,rx]of[['2.16',/8 steg från P/],['2.19',/16 rutor/],['3.75',/A har värdet/],['3.77',/A har värdet/],['3.80',/A ger 3/],['4.23',/0,986/],['4.64',/svaret ätlig/]]){
  a.doesNotMatch(ren(q(id).t),rx,id);a.match(q(id).spelDelar.map(d=>ren(d.fraga)).join(' '),rx,id);}
});

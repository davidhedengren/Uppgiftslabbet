'use strict';
// Kvalitetslyftet omgång 86: uppmaningen står en gång, villkoren före frågan och ledtråden räknar inte.
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};for(const f of ['uppgifter','uppgifterma1','uppgiftermatf1','uppgiftermato1','uppgiftermato2'])new Function('window',fs.readFileSync(path.join(__dirname,'..',f+'.js'),'utf8'))(w);
const Q=(b,id)=>w[b].find(q=>q.id===id);
const ren=s=>String(s||'').replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
test('omvandlingskorten har ingen inledning som upprepar uppmaningen',()=>{
  for(const [b,ids] of [['BANK',['5.503','7.31']],['BANKMATF1',['2.689','2.690']],['BANKMATO2',['1.27','1.171','1.286','2.588']]])for(const id of ids){
    const q=Q(b,id);assert.equal(ren(q.spelIntro),'',b+id);assert.doesNotMatch(ren(q.t),/^(Omvandla (mellan|temperaturen)|Beräkna rörelseenergin)/);
    for(const d of q.spelDelar){assert.match(ren(d.fraga),/[?.]$/,b+id+d.etikett);assert.ok(ren(d.fraga).length>12);if(d.t)assert.equal(ren(d.t),ren(d.fraga));}
  }
});
test('Matf1 2.684: varje del är en egen fråga',()=>{for(const d of Q('BANKMATF1','2.684').spelDelar){assert.match(ren(d.fraga),/^Vilken .*\?$/);if(d.t)assert.match(ren(d.t),/^Använd inte räknare\. Vilken/);}});
test('Fy1: frågan står sist när förutsättningarna är givna',()=>{for(const id of ['4.410','4.411','4.412'])assert.match(ren(Q('BANK',id).t),/tar de ut varandra\?$/,id);assert.match(ren(Q('BANK','3.75').t),/Bestäm kastpunktens höjd över marken\.$/);});
test('Ma1: ledtråden frågar efter vägen och ger inte uträkningen',()=>{for(const id of ['0.199','0.923','3.527','4.525','7.109','7.415','7.435','7.536'])assert.doesNotMatch(ren(Q('BANKMA1',id).ledtrad),/\d (delat med|gånger|delas på) \d|gånger \d/,id);});
test('kortets svarsinstruktion säger vilken del den gäller',()=>{
  for(const b of ['BANKMATO1','BANKMATO2'])for(const q of w[b]){
    const d=(q.spelDelar||[]).map(d=>d.kgInstruktion).filter(Boolean);
    if(q.kgInstruktion&&new Set(d).size>1&&(q.kgInstruktion.match(/Avrunda|Svara/g)||[]).length>2)assert.match(q.kgInstruktion,/\b[abc]\)/,q.id);
  }
});

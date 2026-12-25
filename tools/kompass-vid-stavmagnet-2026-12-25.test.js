// Omgång 328: kompasskorten i Fy2 frågar olika saker, och svaren stämmer med fältet från en tvåpolig magnet.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w={};new Function('window',fs.readFileSync(path.join(__dirname,'..','uppgifter2.js'),'utf8'))(w);
const Q=id=>Object.values(w).find(Array.isArray).find(q=>q.id===id);
const ratt=q=>{const r=q.alternativ.filter(a=>a.ratt);assert.equal(r.length,1,q.id);return r[0].txt;};
// Polernas lägen läses ur figuren (y nedåt). Fältet är summan av en källa i N och en sänka i S.
const figur=q=>{const s=q.t.match(/<svg[\s\S]*?<\/svg>/)[0],P={};
  for(const m of s.matchAll(/<text x="([\d.]+)" y="([\d.]+)"[^>]*text-anchor="middle"[^>]*>([NS])<\/text>/g)) P[m[3]]=[+m[1],+m[2]-6];
  const K=[...s.matchAll(/<circle cx="([\d.]+)" cy="([\d.]+)" r="23"/g)].map(m=>[+m[1],+m[2]]);
  return {P,K};};
const riktning=({N,S},[x,y])=>{const f=[0,0];for(const [p,t] of [[N,1],[S,-1]]){const d=[x-p[0],y-p[1]],r=Math.hypot(...d)**3;f[0]+=t*d[0]/r;f[1]+=t*d[1]/r;}
  return Math.abs(f[0])>Math.abs(f[1])?(f[0]>0?'höger':'vänster'):(f[1]>0?'nedåt':'uppåt');};
test('de direkta korten har rätt riktning',()=>{
  for(const id of ['3.230','3.231','3.237','3.240']){const {P,K}=figur(Q(id));assert.equal(K.length,1,id);assert.equal(ratt(Q(id)),riktning(P,K[0]),id);}
});
test('de fyra nya frågorna har rätt svar',()=>{
  let f=figur(Q('3.233'));assert.equal(riktning(f.P,f.K[0]),'höger');assert.match(ratt(Q('3.233')),/^Nej, den pekar åt höger$/);
  f=figur(Q('3.234'));assert.equal(riktning(f.P,f.K[0]),'höger');assert.equal(ratt(Q('3.234')),riktning({N:f.P.S,S:f.P.N},f.K[0]));
  f=figur(Q('3.235'));assert.equal(ratt(Q('3.235')),`${riktning(f.P,f.K[0])} i P och ${riktning(f.P,f.K[1])} i Q`);
  f=figur(Q('3.239'));const upp=['A','B','C','D'].filter((_,i)=>riktning(f.P,f.K[i])==='uppåt');assert.equal(ratt(Q('3.239')),upp.join(' och '));
});
test('texterna är olika och figurbeskrivningen säger var polerna ligger',()=>{
  const ids=['3.230','3.231','3.233','3.234','3.235','3.237','3.239','3.240'],fr=ids.map(id=>Q(id).t.replace(/<svg[\s\S]*?<\/svg>/g,'').replace(/<[^>]+>/g,' '));
  assert.equal(new Set(fr).size,ids.length);
  for(const id of ids) assert.match(Q(id).t,/aria-label="Stavmagnet med [NS] [^"]*och [NS] /,id);
});

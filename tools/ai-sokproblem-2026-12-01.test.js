'use strict';
// AI-banken 2026-12-01 (tools/bygg-ai-sokproblem-2026-12-01.py): området Sökproblem och val av algoritm (0.45–0.67),
// efter Agenter och miljöer i kapitel 2. Svaren räknas om här: vattenhinkarna och bron med egna sökningar ur texten.
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterai.js','utf8')+fs.readFileSync('strukturai.js','utf8'),c);
const bank=c.window.BANKAI,q=id=>bank.find(u=>u.id===id),sp=bank.filter(u=>u.omr==='sokproblem');
const ren=h=>String(h).replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const same=(x,y,m)=>a.equal(JSON.stringify(x),JSON.stringify(y),m);
const del=(id,et)=>q(id).spelDelar.find(d=>d.etikett===et),rätt=d=>d.svarstyp==='alternativ'?d.alternativ.filter(x=>x.ratt).map(x=>x.txt):d.rättSvar;

test('struktur: 23 uppgifter i två delmoment, efter Agenter och miljöer',()=>{
 same(sp.map(u=>u.id),Array.from({length:23},(_,i)=>'0.'+(45+i)));
 same(Object.keys(c.window.OMRAI[2]).slice(0,4),['agenter_miljoer','sokproblem','grafer_trad','ko_stack']);
 a.equal(c.window.OMRAI[2].sokproblem,'Sökproblem och val av algoritm');
 const fam={};for(const u of sp){a.equal(u.kap,2);(fam[u.familj]??=[]).push(u.id);}
 same(Object.keys(fam),['Formulera ett sökproblem','Välj och jämför sökalgoritmer']);a.equal(fam['Formulera ett sökproblem'].length,12);
 // Inte med (användaren 2026-12-01): agenttyper, spelträd i praktiken och att konstruera heuristiker.
 a.ok(!bank.some(u=>/(konstruera|hitta på|föreslå|skapa) (en )?(egen |bättre )?heuristik/i.test(ren(u.t))),'ingen uppgift om att konstruera en heuristik');a.doesNotMatch(JSON.stringify(sp),/reflexagent|nyttobaserad|utvärderingsfunktion|felplacerade/);
 for(const u of sp){same(u.rättSvar,u.spelDelar.map(d=>d.rättSvar),u.id);a.doesNotMatch(u.t,/ul-alt|Välj alla/,u.id);a.equal(u.visaSomDelkort===true,u.spelDelar.length===1,u.id);
  for(const d of u.spelDelar){a.match(d.s,/facit-svar/);if(d.svarstyp==='alternativ'){a.equal(d.alternativ.filter(x=>x.ratt).length,1,u.id);a.ok(d.alternativ.every(x=>x.kommentar.length>15),u.id);}
   else if(d.svarFormat==='numeriskt'){a.ok(Number.isInteger(d.rättSvar));a.equal(d.tolerans,0);}}}
});

function hinkar(A,B){return([x,y])=>{const h1=Math.min(x,B-y),h2=Math.min(y,A-x);
 return [[A,y],[x,B],[0,y],[x,0],[x-h1,y+h1],[x+h2,y-h2]].filter(([u,v])=>u!==x||v!==y).filter((s,i,l)=>l.findIndex(t=>t[0]===s[0]&&t[1]===s[1])===i);};}
function bfsHinkar(A,B,mål){const drag=hinkar(A,B),avst=new Map([['0,0',0]]),kö=[[0,0]];
 for(const s of kö){if(mål(s))return avst.get(s.join());for(const t of drag(s))if(!avst.has(t.join())){avst.set(t.join(),avst.get(s.join())+1);kö.push(t);}}}
test('vattenhinkarna räknas om med BFS över tillstånden',()=>{
 let n=0;
 for(const u of sp.filter(u=>/hink som rymmer/.test(u.spelIntro))){n++;
  const m=ren(u.spelIntro).match(/rymmer (\d+) liter och en som rymmer (\d+) liter.*Målet är (\d+) liter i (\d+)-litershinken/);a.ok(m,u.id);
  const [A,B,M,H]=[+m[1],+m[2],+m[3],+m[4]],mål=H===A?s=>s[0]===M:s=>s[1]===M;
  for(const d of u.spelDelar){const f=ren(d.fraga);
   if(/en kortaste lösning/.test(f))a.equal(d.rättSvar,bfsHinkar(A,B,mål),u.id);
   else if(/med ett drag från starttillståndet/.test(f))a.equal(d.rättSvar,hinkar(A,B)([0,0]).length,u.id);
   else if(/med ett drag från \((\d+), (\d+)\)/.test(f)){const[,x,y]=f.match(/från \((\d+), (\d+)\)/);a.equal(d.rättSvar,hinkar(A,B)([+x,+y]).length,u.id);}
   else if(/tillstånd finns det/.test(f))a.equal(d.rättSvar,(A+1)*(B+1),u.id);
   else if(/starttillståndet\?$/.test(f))same(rätt(d),['(0, 0)'],u.id);
   else if(/måltillstånd/.test(f)){const r=rätt(d)[0].match(/\((\d+), (\d+)\)/);a.ok(mål([+r[1],+r[2]]),u.id);
    for(const x of d.alternativ.filter(x=>!x.ratt)){const s=x.txt.match(/\((\d+), (\d+)\)/);a.ok(!mål([+s[1],+s[2]]),u.id+' '+x.txt);}}
   else a.fail(u.id+' okänd fråga '+f);}}
 a.equal(n,4);
});

function bro(t){const N=t.length,alla=(1<<N)-1,best=new Map([[alla*2,0]]),öppna=[[0,alla,0]];
 while(öppna.length){öppna.sort((x,y)=>x[0]-y[0]);const[k,kvar,sida]=öppna.shift();if(k>best.get(kvar*2+sida))continue;if(!kvar)return k;
  const här=sida===0?kvar:alla&~kvar,folk=[...Array(N).keys()].filter(i=>här>>i&1);
  const grupper=[...folk.map(i=>[i]),...folk.flatMap((i,j)=>folk.slice(j+1).map(k2=>[i,k2]))];
  for(const g of grupper){let m=0;for(const i of g)m|=1<<i;const ny=sida===0?kvar&~m:kvar|m,nk=k+Math.max(...g.map(i=>t[i])),nyckel=ny*2+(1-sida);
   if(nk<(best.get(nyckel)??1e9)){best.set(nyckel,nk);öppna.push([nk,ny,1-sida]);}}}}
test('bron och ficklampan räknas om med billigaste-väg-sökning',()=>{
 for(const id of ['0.50','0.51']){const u=q(id),t=[...ren(u.spelIntro).matchAll(/(\d+) minut/g)].map(m=>+m[1]);a.equal(t.length,4,id);
  const d=u.spelDelar.find(x=>/snabbaste lösningen\?$/.test(ren(x.fraga)));a.equal(d.rättSvar,bro(t),id+' '+t);}
 a.equal(bro([1,2,5,10]),17);a.equal(bro([1,3,4,6]),15);
 // 1, 3, 4, 6: den snabbaste följer med varje gång (15 min) slår att de två långsammaste går tillsammans (16 min).
 a.match(rätt(del('0.51','b'))[0],/den snabbaste, varje gång/);
});

test('8-pusslet har en figur med ett läge och målläget',()=>{
 for(const id of ['0.52','0.53','0.56']){const u=q(id),svg=u.spelIntro.match(/<svg[\s\S]*?<\/svg>/);a.ok(svg,id+' figur');
  a.ok(u.t.includes(svg[0]),id);a.match(svg[0],/Målläget/);a.equal((svg[0].match(/<rect /g)||[]).length,18,id+' två rutnät');
  const tal=[...svg[0].matchAll(/font-size="22"[^>]*>(\d)<\/text>/g)].map(m=>m[1]);a.equal(tal.slice(8).join(''),'12345678',id+' målläget i ordning');}
 a.match(q('0.52').spelIntro,/marker-end/,'pilen visar ett drag');a.doesNotMatch(q('0.53').spelIntro,/marker-end/,'0.53: eleven räknar dragen själv');
 same([4,2,3],q('0.52').spelDelar.map(d=>d.rättSvar));same([2,4],q('0.53').spelDelar.map(d=>d.rättSvar));
});

test('val av algoritm, egenskaper och pseudokod',()=>{
 const val=sp.filter(u=>u.spelDelar.every(d=>/Vilken sökmetod passar bäst\?$/.test(ren(d.fraga))));a.equal(val.length,4);
 const svar=val.flatMap(u=>u.spelDelar.map(d=>d.rättSvar));a.equal(svar.length,12);
 for(const x of ['BFS','DFS','A*','Minimax'])a.equal(svar.filter(s=>s===x).length,3,x);
 for(const u of val)for(const d of u.spelDelar)same(d.alternativ.map(x=>x.txt),['BFS','DFS','A*','Minimax']);
 same(q('0.62').spelDelar.map(d=>d.rättSvar),[3**4,2**10,1+2+4+8]);
 // Raderna i rätt ordning: lägg in start, ta ut, måltest, lägg in grannar, upprepa.
 for(const id of ['0.65','0.66']){const u=q(id),rader=Object.fromEntries([...u.spelIntro.matchAll(/<strong>([A-E])\.<\/strong> (.*?)<\/p>/g)].map(m=>[m[1],m[2]]));
  const ord=u.spelDelar[0].rättSvar.split(', ').map(k=>rader[k]);
  [/^Lägg startnoden/,/^Ta ut/,/^Om noden är målet/,/grannar/,/^Upprepa/].forEach((r,i)=>a.match(ord[i],r,id));}
 same(['DFS','DFS'],[del('0.67','a').rättSvar,del('0.67','b').rättSvar]);
 a.match(del('0.61','a').rättSvar,/planera om/);a.equal(del('0.61','a').niva,'A');
});

'use strict';
// AI-banken 2026-12-01 (tools/bygg-ai-gangar-2026-12-01.py): labyrinterna i kapitel 1 är gångar med några
// avstickare, utan öppna 2 × 2-block av vita rutor (1.105 och 1.106 är öppna rutnät med flit). 30 labyrinter är
// omritade, och tio uppgifter har fått en jämförelse mellan BFS och DFS i samma labyrint. Alla svar räknas om här
// ur figuren som eleven ser, oberoende av byggskriptet: rättSvar, alternativ, facit och ”Pröva på kartan”.
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterai.js','utf8'),c);
const bank=c.window.BANKAI,q=id=>bank.find(u=>u.id===id);
const {OMRITADE,JAMFOR,FORE}=require('./ai-gangar-2026-12-01.cjs');
const VAL=JSON.parse(fs.readFileSync(path.join(__dirname,'ai-labyrintval.json'),'utf8'));
const ÖPPNA_RUTNÄT=['1.105','1.106'];
const ORD=['första','andra','tredje','fjärde','femte','sjätte','sjunde','åttonde','nionde','tionde'];
const STD=[[-1,0],[0,1],[1,0],[0,-1]],NED=[[1,0],[0,1],[-1,0],[0,-1]];
const ORDNING={'↑ → ↓ ←':STD,'↓ → ↑ ←':NED};
const KG='Grannarna prövas i ordningen ↑ → ↓ ←.';
const ren=h=>String(h).replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const rätt=d=>d.svarstyp==='alternativ'?(Array.isArray(d.rättSvar)?d.rättSvar:d.alternativ.filter(x=>x.ratt).map(x=>x.txt)[0]):d.rättSvar;
const L=xs=>xs.join(', ');
// Banken lever i en egen vm-kontext; jämför därför via JSON (deepEqual kräver samma prototyper).
const same=(x,y,msg)=>a.equal(JSON.stringify(x),JSON.stringify(y),msg);
const kap1=bank.filter(u=>u.id.startsWith('1.')&&u.spelIntro.includes('Labyrint med'));

function labyrint(u){const svg=u.spelIntro.match(/<svg[\s\S]*?<\/svg>/)[0],celler=[...svg.matchAll(/<rect data-cell="([A-Z])(\d+)" x="(\d+)" y="(\d+)"[^>]*fill="([^"]+)"/g)];
 a.ok(celler.length,u.id+' rutor med data-cell');
 const R=Math.max(...celler.map(m=>m[1].charCodeAt(0)-64)),C=Math.max(...celler.map(m=>+m[2]));const rows=Array.from({length:R},()=>Array(C).fill('.'));let s,g;
 const färg={'#334155':'#','#d6b98c':'3','#c4d7ef':'4','#f4ba88':'5'};
 for(const m of celler){const r=m[1].charCodeAt(0)-65,k=+m[2]-1;if(m[5]==='#22a05a'){s=[r,k];rows[r][k]='S';}else if(m[5]==='#d94343'){g=[r,k];rows[r][k]='G';}
  else if(färg[m[5]])rows[r][k]=färg[m[5]];else a.ok(['#fff','#bfdbfe'].includes(m[5]),u.id+' okänd färg '+m[5]);}
 a.ok(s&&g,u.id);return{rows:rows.map(r=>r.join('')),s,g};}
// Kapitel 1 i äldre format (utan data-cell): läs plattorna ur koordinaterna.
function rutnät(u){const svg=u.spelIntro.match(/<svg[\s\S]*?<\/svg>/)[0];if(svg.includes('data-cell='))return labyrint(u).rows;
 const p=[...svg.matchAll(/<rect x="(\d+)" y="(\d+)" width="(\d+)" height="\3" fill="(#[a-f0-9]+)"[^>]* rx="4"/g)];
 const x0=Math.min(...p.map(m=>+m[1])),y0=Math.min(...p.map(m=>+m[2])),w=+p[0][3],rows=[];
 for(const m of p){const r=(+m[2]-y0)/w,k=(+m[1]-x0)/w;(rows[r]??=[])[k]=m[4]==='#334155'?'#':'.';}return rows.map(r=>r.join(''));}
const nm=([r,k])=>String.fromCharCode(65+r)+(k+1),cell=t=>[t.charCodeAt(0)-65,+t.slice(1)-1],eqc=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const öppen=(Lb,[r,k])=>Lb.rows[r]?.[k]!==undefined&&Lb.rows[r][k]!=='#';
const nb=(Lb,n,o=STD)=>o.map(([x,y])=>[n[0]+x,n[1]+y]).filter(v=>öppen(Lb,v));
const kost=(Lb,v)=>/[345]/.test(Lb.rows[v[0]][v[1]])?+Lb.rows[v[0]][v[1]]:1;
function bfs(Lb){const kö=[Lb.s],sett=new Set([nm(Lb.s)]),far={},ut=[];let kvar=[];while(kö.length){const n=kö.shift();ut.push(nm(n));if(eqc(n,Lb.g)){kvar=kö.map(nm);break;}
  for(const v of nb(Lb,n))if(!sett.has(nm(v))){sett.add(nm(v));far[nm(v)]=nm(n);kö.push(v);}}
 const väg=[nm(Lb.g)];while(far[väg[0]])väg.unshift(far[väg[0]]);return{ut,väg,kvar};}
function dfs(Lb,o=STD){const sett=new Set(),ut=[],st=[];let stopp=0;const gå=n=>{sett.add(nm(n));ut.push(nm(n));st.push(nm(n));if(eqc(n,Lb.g))return true;
  for(const v of nb(Lb,n,o))if(!sett.has(nm(v))&&gå(v))return true;st.pop();stopp++;return false;};gå(Lb.s);return{ut,väg:st};}
function avstånd(Lb){const d={[nm(Lb.s)]:0},kö=[Lb.s];while(kö.length){const n=kö.shift();for(const v of nb(Lb,n))if(!(nm(v) in d)){d[nm(v)]=d[nm(n)]+1;kö.push(v);}}return d;}
function billigast(Lb){const best={[nm(Lb.s)]:0},klar=new Set();for(;;){const n=Object.keys(best).filter(x=>!klar.has(x)).sort((x,y)=>best[x]-best[y])[0];if(!n)break;klar.add(n);
  for(const v of nb(Lb,cell(n))){const k=nm(v),alt=best[n]+kost(Lb,v);if(alt<(best[k]??1e9))best[k]=alt;}}return best[nm(Lb.g)];}
const vägkost=(Lb,väg)=>väg.slice(1).reduce((s,v)=>s+kost(Lb,cell(v)),0);
const block=rows=>{let n=0;for(let r=1;r<rows.length;r++)for(let k=1;k<rows[r].length;k++)if([rows[r][k],rows[r-1][k],rows[r][k-1],rows[r-1][k-1]].every(x=>x!=='#'))n++;return n;};

function förväntat(u,d,Lb){const F=ren(d.fraga),intro=ren(u.spelIntro),alg=/DFS/.test(intro)&&!/BFS/.test(intro)?'DFS':'BFS';
 const B=bfs(Lb),D=dfs(Lb),A=alg==='DFS'?D:B,lb=B.väg.length-1,ld=D.väg.length-1,dist=avstånd(Lb);let m;
 const tal=n=>d.svarstyp==='alternativ'?String(n):n;
 if(F==='Ange i vilken ordning rutorna tas ut ur kön.')return L(B.ut);
 if(F==='Ange besöksordningen.')return L(D.ut);
 if(F==='Ange vägen till målet.')return L(A.väg);
 if(F==='Ange vägen DFS hittar till målet.')return L(D.väg);
 if(F==='Ange vägen DFS hittar och antalet steg.')return[L(D.väg),ld];
 if((m=F.match(/^Ange vägen DFS hittar med ordningen (.+)\. Hur många steg har vägen\?$/))){const X=dfs(Lb,ORDNING[m[1]]);return[L(X.väg),X.väg.length-1];}
 if((m=F.match(/^Hur många steg har vägen som DFS hittar med grannordningen (.+)\?$/)))return dfs(Lb,ORDNING[m[1]]).väg.length-1;
 if(F==='Hur många steg har vägen?')return tal(A.väg.length-1);
 if((m=F.match(/^Hur många steg har vägen som (BFS|DFS) (?:hittar|returnerar)\?$/)))return(m[1]==='DFS'?ld:lb);
 if(/^Hur många steg (har den kortaste vägen till målet|från start ligger målet)\?$/.test(F))return lb;
 if(F==='Hur många rutor tas ut ur kön, inklusive start och mål?')return B.ut.length;
 if(/^Hur många rutor (besöks|besöker DFS), inklusive start och mål\?$/.test(F))return D.ut.length;
 if((m=F.match(/^Vilken ruta tas ut ur kön som (\S+) ruta\?$/)))return B.ut[ORD.indexOf(m[1])];
 if((m=F.match(/^Vilken ruta besöks som (\S+) ruta, räknat med start\?$/)))return D.ut[ORD.indexOf(m[1])];
 if((m=F.match(/^Hur många rutor ligger exakt (\d+) steg från start\?$/)))return Object.values(dist).filter(v=>v===+m[1]).length;
 if((m=F.match(/^Vilka rutor ligger exakt (\d+) steg från start\?$/)))return L(Object.keys(dist).filter(k=>dist[k]===+m[1]).sort());
 if(/^Vilken vit ruta tas aldrig ut ur kön innan BFS tar ut målet\?/.test(F)){const aldrig=Object.keys(dist).filter(k=>Lb.rows[cell(k)[0]][cell(k)[1]]==='.'&&!B.ut.includes(k));
  a.equal(aldrig.length,1,u.id+' exakt en vit ruta tas aldrig ut');return aldrig[0];}
 if(F==='Vilka besökta rutor ingår inte i vägen?')return L(D.ut.filter(x=>!D.väg.includes(x)));
 if(F==='Ange de sex första rutorna som tas ut ur kön.')return L(B.ut.slice(0,6));
 if(F==='I vilken ordning läggs rutorna in i kön när start tas ut?')return L(nb(Lb,Lb.s).map(nm));
 if(F==='Vilken ruta tas ut efter start?')return B.ut[1];
 if(F==='Vilken ruta tas ut direkt före målet?')return B.ut.at(-2);
 if(F==='Hittade DFS den kortaste vägen?'){a.ok(ld>lb,u.id);return`Nej, det finns en väg med ${lb} steg.`;}
 if(F==='Är vägen som DFS hittar en av de kortaste vägarna?')return ld===lb?'Ja':'Nej';
 if(F==='Hittar BFS en kortare väg i samma labyrint?'){a.equal(ld,lb,u.id);return`Nej, båda vägarna har ${lb} steg.`;}
 if((m=F.match(/^Med ordningen ↑ → ↓ ← hittar DFS en väg med (\d+) steg, och med ordningen ↓ → ↑ ← en väg med (\d+) steg\. Vilka påståenden stämmer\?/))){
  const X=dfs(Lb,STD),Y=dfs(Lb,NED);a.equal(+m[1],X.väg.length-1,u.id);a.equal(+m[2],Y.väg.length-1,u.id);
  const sant={'DFS hittar alltid den kortaste vägen.':false,'Grannordningen kan ändra vilken väg DFS hittar.':L(X.väg)!==L(Y.väg),
   [`BFS hade hittat en väg med ${lb} steg.`]:true,'Med ordningen ↓ → ↑ ← besöker DFS fler rutor.':Y.ut.length>X.ut.length};
  for(const x of d.alternativ)a.ok(x.txt in sant,u.id+' påstående '+x.txt);
  a.ok(X.väg.length-1>lb,u.id+' DFS med ↑ → ↓ ← hittar inte en kortaste väg');
  return Object.keys(sant).filter(k=>sant[k]);}
 if(/^Vilket påstående stämmer för alla labyrinter/.test(F)){const X=dfs(Lb,STD);a.equal(X.väg.length-1,lb,u.id);
  a.ok(d.alternativ.find(x=>x.txt==='DFS hittar alltid en längre väg än BFS').kommentar.includes(`en lika kort väg, ${lb} steg`),u.id);return null;}
 if(F==='Hur många öppna grannar har startrutan?')return nb(Lb,Lb.s).length;
 if(F==='Vilken ruta besöker DFS direkt efter start?')return'Rutan '+D.ut[1];
 if((m=F.match(/^DFS har just kommit till rutan ([A-Z]\d+)\. Vilken ruta besöks härnäst\?$/))){const i=D.ut.indexOf(m[1]);a.ok(i>0,u.id);
  const fria=nb(Lb,cell(m[1])).map(nm).filter(x=>!D.ut.slice(0,i+1).includes(x));a.ok(fria.length>=2,u.id+' ett verkligt vägval');
  a.equal(D.ut[i+1],fria[0],u.id);return'Rutan '+D.ut[i+1];}
 if(F==='Vad kostar vägen som BFS hittar?')return vägkost(Lb,B.väg);
 if(F==='Vad kostar den billigaste vägen?')return billigast(Lb);
 if(/^Vilket påstående om BFS stämmer i alla labyrinter/.test(F)){const cb=vägkost(Lb,B.väg),cm=billigast(Lb);a.ok(cb>cm,u.id);
  a.ok(d.alternativ.find(x=>x.ratt).kommentar.includes(`${cb}, men den billigaste vägen bara ${cm}`),u.id);return null;}
 if(/^Hur stor är skillnaden mellan antalet rutor som BFS och DFS undersöker/.test(F))return Math.abs(B.ut.length-D.ut.length);
 if(/Hur många fler steg har vägen som DFS hittar än vägen som BFS hittar\?$/.test(F)){a.ok(ld>lb,u.id);return ld-lb;}
 if(/Vilken av sökningarna undersöker flest rutor fram till målet\?$/.test(F)){a.notEqual(B.ut.length,D.ut.length,u.id);return B.ut.length>D.ut.length?'BFS':'DFS';}
 a.fail(u.id+d.etikett+' okänd fråga: '+F);}

test('inga öppna 2 × 2-block i kapitel 1, utom i de öppna rutnäten 1.105 och 1.106',()=>{
 a.equal(kap1.length,47);
 for(const u of kap1){const rows=rutnät(u),n=block(rows);
  if(ÖPPNA_RUTNÄT.includes(u.id))a.ok(n>0,u.id+' är ett öppet rutnät med flit');else a.equal(n,0,u.id+' öppet block');}
});

test('de 30 omritade labyrinterna: gångar med avstickare, kartan i ai-labyrintval.json och oförändrad metadata',()=>{
 a.equal(OMRITADE.length,30);const sett=new Set();
 for(const id of OMRITADE){const u=q(id),Lb=labyrint(u),f=FORE[id];
  a.deepEqual(Lb.rows,VAL[id].rows,id+' figuren är kartan i ai-labyrintval.json');
  a.equal(u.omr,f.omr,id);a.equal(u.familj,f.familj,id);a.equal(u.niva,f.niva,id);
  const nya=id in JAMFOR?1:0;a.equal(u.spelDelar.length,f.delar.length+nya,id+' antal delkort');
  a.equal(u.spelDelar.slice(0,f.delar.length).map(d=>d.niva).join(''),f.delar,id+' delkortens nivåer');
  a.equal(u.spelDelar.slice(0,f.delar.length).map(d=>d.svarstyp).join(','),f.typer,id+' svarstyper');
  // Alla gångrutor nås från start, och större kartor har minst en återvändsgränd (avstickare).
  const dist=avstånd(Lb),öppna=Lb.rows.join('').split('').filter(x=>x!=='#').length;a.equal(Object.keys(dist).length,öppna,id+' avskild ruta');
  const R=Lb.rows.length,C=Lb.rows[0].length,ände=Object.keys(dist).filter(k=>nb(Lb,cell(k)).length===1&&k!==nm(Lb.s)&&k!==nm(Lb.g));
  if(R*C>=16)a.ok(ände.length>=1,id+' saknar avstickare');
  a.ok(!sett.has(Lb.rows.join('/'))||['1.02'].includes(id),id+' samma karta som en annan uppgift');sett.add(Lb.rows.join('/'));}
 a.deepEqual(VAL['1.01'].rows,VAL['1.02'].rows,'1.01 och 1.02 är ett par: samma labyrint med BFS och DFS');
});

test('alla svar räknas om ur figuren',()=>{
 for(const id of OMRITADE){const u=q(id),Lb=labyrint(u);
  a.equal(u.svarstyp,'flera_delar');a.equal(u.rättSvar.length,u.spelDelar.length,id);a.equal(u.svarEtiketter.length,u.spelDelar.length,id);
  u.spelDelar.forEach((d,i)=>{a.equal(d.etikett,String.fromCharCode(97+i),id);same(u.rättSvar[i],d.rättSvar,id+d.etikett);
   const v=förväntat(u,d,Lb);if(v!==null)same(rätt(d),v,id+d.etikett+' '+ren(d.fraga));
   a.match(d.s,/<p class="facit-svar"><strong>Svar:<\/strong>/,id+d.etikett);
   if(d.svarstyp==='alternativ'){a.equal(new Set(d.alternativ.map(x=>x.txt)).size,d.alternativ.length,id+d.etikett);
    a.equal(d.alternativ.filter(x=>x.ratt).length,Array.isArray(d.rättSvar)?d.rättSvar.length:1,id+d.etikett);
    for(const x of d.alternativ){a.ok(x.kommentar.length>15,id+d.etikett+' '+x.txt);a.ok(d.s.includes('<strong>'+x.txt.replace(/\.$/,'')+':</strong> '+x.kommentar),id+d.etikett+' kommentaren i delkortets facit');}}
   else if(d.svarFormat==='numeriskt'){a.ok(Number.isInteger(d.rättSvar),id+d.etikett);a.equal(d.tolerans,0);}});}
});

test('facit: delkortens svar står i huvudfacit, och flervalen finns bara i Kunskapsgymmet',()=>{
 for(const id of OMRITADE){const u=q(id),ordningsfråga=['1.18','1.99'].includes(id);
  const huvud=[...u.s.matchAll(/<div class="facit-del"><span class="facit-mark">([a-z])\)<\/span>/g)].map(m=>m[1]);
  same(huvud,u.spelDelar.map(d=>d.etikett),id+' en facitdel per delkort');
  for(const d of u.spelDelar){const svar=d.s.match(/<p class="facit-svar"><strong>Svar:<\/strong> (.*?)<\/p>/)[1];
   if(!(id==='1.18'&&d.etikett==='c'))a.ok(u.s.includes('<strong>Svar:</strong> '+svar+'</p>'),id+d.etikett+' svaret i huvudfacit');
   a.ok(u.t.includes(`<p>${d.etikett}) `),id+d.etikett);
   if(!ordningsfråga)a.ok(d.kgInstruktion.startsWith(KG),id+d.etikett+' grannordningen i kgInstruktion');}
  a.equal(/<p class="facit-forutsattning"><strong>Grannordning:<\/strong>/.test(u.s),!ordningsfråga,id+' grannordningen först i huvudfacit');
  if(!ordningsfråga)a.doesNotMatch(u.t,/↑ → ↓ ←|ordning ↑/,id+' grannordningen står inte i uppgiften');
  a.equal(u.t.includes('ul-alt'),['1.15','1.18'].includes(id),id+' A–D på papper bara i 1.15 c och 1.18 c');
  a.doesNotMatch(u.t,/labyrintfokus|Att fundera på/,id);}
 // 1.18 c: på papper står bokstäverna för de sanna påståendena.
 const u=q('1.18'),d=u.spelDelar[2],bokst=d.alternativ.map((x,i)=>x.ratt?String.fromCharCode(65+i):null).filter(Boolean).join(' och ');
 a.ok(u.s.includes('<strong>Svar:</strong> '+bokst+'.</p>'));
 d.alternativ.forEach((x,i)=>a.ok(u.t.includes(`<p class="ul-alt"><strong>${String.fromCharCode(65+i)}.</strong> ${x.txt}</p>`),'1.18 '+x.txt));
});

test('”Pröva på kartan” och jämförelsebilden i facit stämmer med kartan',()=>{
 for(const id of OMRITADE){const u=q(id),Lb=labyrint(u),B=bfs(Lb),D=dfs(Lb),viktad=/[345]/.test(Lb.rows.join(''));
  const förkl=u.s.match(/<p class="labyrintforklaring">(.*?)<\/p>/);a.ok(förkl,id);
  if(!viktad&&!['1.18','1.99'].includes(id)){a.ok(förkl[1].includes(`BFS tar ut ${B.ut.length} rutor och hittar en väg på ${B.väg.length-1} steg`),id);
   a.ok(förkl[1].includes(`DFS besöker ${D.ut.length} rutor och hittar en väg på ${D.väg.length-1} steg`),id);}
  a.doesNotMatch(förkl[1],/\b1 rutor\b/,id);
  for(const d of u.spelDelar)a.match(d.s,/<details class="labyrintforklaring">/,id+d.etikett);
  const bild=u.s.match(/<figure class="labyrintvagar".*?<\/figure>/);a.ok(bild,id+' jämförelsebild');
  const titlar=[...bild[0].matchAll(/<title>([^<]+)<\/title>/g)].map(m=>m[1]);
  if(viktad)a.deepEqual(titlar.map(t=>t.split(' · ')[0]),['Girig bäst först','A*'],id);
  else{a.deepEqual(titlar,[`BFS · ${B.väg.length-1} steg · ${B.ut.length} undersökta rutor`,`DFS · ${D.väg.length-1} steg · ${D.ut.length} undersökta rutor`],id);
   const linjer=[...bild[0].matchAll(/<polyline points="([^"]+)"/g)].map(m=>m[1].split(' ').map(p=>{const[x,y]=p.split(',').map(Number);return nm([(y-28)/22,(x-28)/22]);}));
   a.deepEqual(linjer,[B.väg,D.väg],id+' vägarna i bilden');}
  a.ok(u.spelDelar.at(-1).s.includes(bild[0]),id+' samma bild på sista delkortet');}
});

test('tio nya jämförelser mellan BFS och DFS: korta, självrättande och C',()=>{
 a.equal(Object.keys(JAMFOR).length,10);const svar={BFS:0,DFS:0};
 for(const [id,[sort,et]] of Object.entries(JAMFOR)){const u=q(id),d=u.spelDelar.at(-1),Lb=labyrint(u),B=bfs(Lb),D=dfs(Lb);
  a.equal(d.etikett,et,id);a.equal(d.niva,'C',id);a.equal(d.traningsniva,3,id);a.equal(d.poang,'0/1/0',id);a.equal(d['självrättning'],true);a.equal(d.spel,true);
  a.ok(d.kgInstruktion.startsWith(KG),id);a.ok(ren(d.fraga).length<=120,id+' kort fråga');
  const annan=/BFS/.test(ren(u.spelIntro))?'DFS':'BFS';
  if(!ren(u.spelIntro).includes(annan))a.ok(ren(d.fraga).startsWith(`Labyrinten söks också igenom med ${annan}.`),id+' delkortet säger vilken sökning som jämförs');
  if(sort==='flest'){a.equal(d.svarstyp,'alternativ');same(d.alternativ.map(x=>x.txt),['BFS','DFS','Lika många'],id);svar[d.rättSvar]++;
   a.equal(d.rättSvar,B.ut.length>D.ut.length?'BFS':'DFS',id);}
  else{a.equal(d.svarstyp,'numeriskt');a.equal(d.rättSvar,D.väg.length-B.väg.length,id);a.ok(d.rättSvar>0,id);}}
 // Ibland undersöker BFS flest rutor, ibland DFS: det beror på labyrinten.
 a.ok(svar.BFS>=3&&svar.DFS>=3,JSON.stringify(svar));
});

test('1.15 c, 1.27 b och 1.100–1.103 c: ledtrådar och frågor nämner rutor i den nya kartan',()=>{
 a.equal(ren(q('1.15').spelDelar[2].ledtrad),`Hur många steg från start ligger ${q('1.15').spelDelar[2].rättSvar}?`);
 a.equal(ren(q('1.27').spelDelar[1].ledtrad),`Fortsätt från ${q('1.27').spelDelar[0].rättSvar} i ordningen ↑ → ↓ ←.`);
 for(const id of OMRITADE)for(const d of q(id).spelDelar){const Lb=labyrint(q(id));
  for(const m of (ren(d.fraga)+' '+ren(d.ledtrad)).matchAll(/\b([A-G])([1-7])\b/g))a.ok(öppen(Lb,cell(m[0])),id+d.etikett+' '+m[0]+' är en vägg eller saknas');}
});

'use strict';
// AI-banken 2026-12-02: gånglabyrinter och korta texter i prioritetsköer, heuristik, girig/A* och viktade vägar
// (tools/bygg-ai-gangar-astar-2026-12-02.py och tools/ai-informerad-kortare-2026-12-02.py).
// Svaren räknas om här ur figuren som eleven ser, med egna sökningar och utan byggskriptens kod.
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const K1=require('./ai-kap1-kortare-2026-12-01.cjs');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterai.js','utf8'),c);
const bank=c.window.BANKAI,OMR=['prioritetsko','astar_varden','astar_sokning','viktade_vagar'];
const U=bank.filter(u=>OMR.includes(u.omr)),LAB=U.filter(u=>u.spelIntro.includes('data-cell'));
const KARTOR=JSON.parse(fs.readFileSync(path.join(__dirname,'ai-gangar-astar.json'),'utf8'));
const PROV=/<svg[\s\S]*?<\/svg>|<figure class="labyrintvagar"[\s\S]*?<\/figure>|<p class="labyrintprov">[\s\S]*?<\/p>(?:<details class="labyrintforklaring">[\s\S]*?<\/details>|<p class="labyrintforklaring">[\s\S]*?<\/p>)/g;
const ren=h=>String(h).replace(PROV,' ').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
const nm=([r,k])=>String.fromCharCode(65+r)+(k+1),cell=t=>[t.charCodeAt(0)-65,+t.slice(1)-1],man=(x,y)=>Math.abs(x[0]-y[0])+Math.abs(x[1]-y[1]);

function karta(u){
 const svg=u.spelIntro.match(/<svg[\s\S]*?<\/svg>/)[0],rutor=new Map(),F={'#334155':'#','#d6b98c':'3','#c4d7ef':'4','#f4ba88':'5','#fff':'.','#bfdbfe':'.','#22a05a':'S','#d94343':'G'};
 const M={};let sist=null,s,g;
 for(const m of svg.matchAll(/<rect data-cell="([A-Z]\d+)" x="(\d+)" y="(\d+)" width="(\d+)"[^>]*?fill="([^"]+)"|<text x="(\d+)" y="(\d+)"[^>]*>([^<]*)<\/text>/g)){
  if(m[1]){sist={n:m[1],x:+m[2],y:+m[3],w:+m[4],f:F[m[5]]};a.ok(sist.f,u.id+' '+m[5]);rutor.set(m[1],sist.f);if(sist.f==='S')s=cell(m[1]);if(sist.f==='G')g=cell(m[1]);}
  else if(sist&&+m[6]>=sist.x&&+m[6]<=sist.x+sist.w&&+m[7]>=sist.y&&+m[7]<=sist.y+sist.w){
   if(/^\d$/.test(m[8])){a.ok(sist.f==='.'||sist.f===m[8],u.id+' terrängtal');rutor.set(sist.n,m[8]);}else if(/^[A-Z]$/.test(m[8]))M[m[8]]=cell(sist.n);}}
 const ch=v=>rutor.get(nm(v))??'#',L={s,g,M,rutor,ch,nb:n=>[[-1,0],[0,1],[1,0],[0,-1]].map(([x,y])=>[n[0]+x,n[1]+y]).filter(v=>ch(v)!=='#'),k:v=>/\d/.test(ch(v))?+ch(v):1};
 L.h=v=>man(v,g);return L;}
function dijkstra(L,från){const b={[nm(från)]:0},klar=new Set();for(;;){const n=Object.keys(b).filter(x=>!klar.has(x)).sort((x,y)=>b[x]-b[y])[0];if(!n)return b;klar.add(n);
 for(const v of L.nb(cell(n))){const t=b[n]+L.k(v);if(t<(b[nm(v)]??1e9))b[nm(v)]=t;}}}
function sök(L,typ){const g={[nm(L.s)]:0},far={},öppna=[nm(L.s)],stängd=new Set(),ut=[],efter=[];const h=k=>L.h(cell(k));
 const nyckel=k=>typ==='astar'?[g[k]+h(k),h(k)]:[h(k),0];
 while(öppna.length){if(typ!=='bfs')öppna.sort((x,y)=>nyckel(x)[0]-nyckel(y)[0]||nyckel(x)[1]-nyckel(y)[1]||(x<y?-1:1));
  const n=öppna.shift();stängd.add(n);ut.push(n);if(n===nm(L.g)){efter.push([...öppna]);break;}
  for(const v of L.nb(cell(n))){const k=nm(v),t=g[n]+L.k(v);if(stängd.has(k))continue;
   if(!(k in g)||(typ==='astar'&&t<g[k])){if(!öppna.includes(k))öppna.push(k);g[k]=t;far[k]=n;}}
  efter.push([...öppna]);}
 const p=[nm(L.g)];while(far[p[0]])p.unshift(far[p[0]]);return{ut,g,p,efter,kost:p.slice(1).reduce((s,k)=>s+L.k(cell(k)),0)};}
const vägkost=(L,p)=>p.slice(1).reduce((s,k)=>s+L.k(cell(k)),0);
const ORD={tredje:3,fjärde:4,femte:5,sjätte:6};
const rätt=d=>d.svarstyp==='alternativ'?[].concat(d.rättSvar).map(x=>x.replace(/^Rutan /,'')).join(', '):[].concat(d.rättSvar).join(', ');

function väntat(u,d,L){const F=ren(d.fraga).replace(/ ?\(h\(n\) är Manhattanavståndet till målet\)/,''),A=sök(L,'astar'),G=sök(L,'girig'),D=dijkstra(L,L.s),R=dijkstra(L,L.g);let m;
 const X=t=>L.M[t]??cell(t),gh=(k,v)=>({g:D[nm(v)],h:L.h(v),f:D[nm(v)]+L.h(v)})[k],grannar=L.nb(L.s).map(nm);
 const givet=ren(u.spelIntro).match(/g\(n\) = \d|Ruta g\(n\)|Öppna listan g/);
 if((m=F.match(/^Bestäm ([ghf])\(([A-Z]\d?)\)\.$/))&&!(givet&&m[1]!=='h'))return gh(m[1],X(m[2]));
 if((m=F.match(/^Bestäm h\(n\) för (?:startrutan|rutan|den markerade rutan) ([A-Z]\d?)\.$/)))return L.h(X(m[1]));
 if((m=F.match(/^Bestäm f\(n\) för rutan ([A-Z]\d), som ligger bredvid start\.$/)))return gh('f',X(m[1]));
 if((m=F.match(/^(?:Vilket|Hur stort är) h\((?:n|([A-Z]))\)(?:-värde har ([A-Z]\d))?\?$/)))return L.h(X(m[1]??m[2]));
 if((m=F.match(/^Vilket f\(n\)-värde har ([A-Z]\d)\?$/)))return gh('f',X(m[1]));
 if((m=F.match(/^Bestäm h\(n\) för P, Q och R\.$/)))return ['P','Q','R'].map(x=>L.h(X(x))).join(', ');
 if((m=F.match(/Bestäm f\(n\) = g\(n\) \+ h\(n\) för var och en av grannarna (.*)\.$/))){const g=m[1].match(/[A-Z]\d/g);a.deepEqual([...g].sort(),[...grannar].sort(),u.id);return g.map(x=>gh('f',X(x))).join(', ');}
 if((m=F.match(/ut ur öppna listan som (\S+) ruta\?$/)))return A.ut[ORD[m[1]]-1];
 if(/^Hur många rutor tas ut ur öppna listan/.test(F)||/^Hur många rutor tar A\* ut/.test(F))return A.ut.length;
 if(/^Hur många rutor tar BFS ut/.test(F))return sök(L,'bfs').ut.length;
 if(/^Ange i vilken ordning (A\* tar ut rutorna|rutorna tas ut) ur öppna listan\.$/.test(F))return A.ut.join(', ');
 if(/^Ange vägen till målet\.$/.test(F))return A.p.join(', ');
 if(/^Vilka uttagna rutor ingår inte i den väg/.test(F)||/^Vilken uttagen ruta ingår inte/.test(F))return A.ut.filter(x=>!A.p.includes(x)).join(', ');
 if(/^Vilka rutor ligger kvar i öppna listan när målet tas ut\?$/.test(F))return A.efter.at(-1).sort().join(', ');
 if(/^Vad kostar (vägen som A\* (returnerar|hittar)|den billigaste vägen från start till mål)\?$/.test(F)){a.equal(A.kost,D[nm(L.g)],u.id);return A.kost;}
 if(/^Vad kostar vägen som girig bäst först hittar\?$/.test(F))return G.kost;
 if(/^Hur många steg har (vägen som A\* hittar|vägen|den billigaste vägen|den kortaste vägen till varan)\?$/.test(F))return A.p.length-1;
 if(/^Hur många steg är det i verkligheten från P till målet\?$/.test(F))return R[nm(L.M.P)]-L.k(L.M.P)+1;
 if(/^Hur många steg längre är den verkliga vägen från P/.test(F))return R[nm(L.M.P)]-L.h(L.M.P);
 if(/^Hur många öppna rutor \(inte väggar\) har h\(n\) = 1\?$/.test(F))return L.nb(L.g).length;
 if(/^Hur många grannar har start\?$/.test(F))return grannar.length;
 if(/^Hur mycket lägre blir vägkostnaden med A\*/.test(F))return G.kost-A.kost;
 if(/^Vilken (av grannarna till start (har lägst f\(n\)|tas ut först)|ruta tar A\* ut( ur öppna listan)? efter start|granne till start tar A\* ut först)\?$/.test(F))return A.ut[1];
 if(/^Vilken ruta tar A\* ut härnäst\?$/.test(F)&&u.id==='2.47')return A.ut[1];
 if(/^Vilken (ruta tar girig bäst först ut efter start|granne till start tar girig bäst först ut först)\?$/.test(F))return G.ut[1];
 if(/^Vilka två rutor tar girig bäst först ut efter start/.test(F))return G.ut[1]+' och '+G.ut[2];
 if((m=F.match(/^Vad kostar (?:den raka )?vägen ([A-Z]\d(?: → [A-Z]\d)+)\?$/)))return vägkost(L,m[1].split(' → '));
 if((m=F.match(/^Hur mycket billigare är den billigaste vägen än vägen (.*)\?$/)))return vägkost(L,m[1].split(' → '))-A.kost;
 if((m=F.match(/^Hur många lerrutor går vägen (.*) genom\?$/)))return m[1].split(' → ').slice(1).filter(x=>L.k(cell(x))===3).length;
 if((m=F.match(/^Vägen (.*) har lika många steg som den billigaste vägen\. Vad kostar den\?$/))){const p=m[1].split(' → ');a.equal(p.length,u.spelDelar[1].rättSvar.split(', ').length);return vägkost(L,p);}
 if(/^Ange den billigaste vägen\.$/.test(F)){const p=d.rättSvar.split(', ');a.equal(vägkost(L,p),A.kost,u.id);kontrolleraVäg(L,p,u.id);return d.rättSvar;}
 if((m=F.match(/^Vad kostar väg (\d)\?$/))||(m=F.match(/^(Vilken väg är billigast)\?$/))){
  const V=[...ren(u.spelIntro).matchAll(/Väg (\d):? ([A-Z]\d(?: → [A-Z]\d)+)/g)].map(x=>x[2].split(' → '));V.forEach(p=>kontrolleraVäg(L,p,u.id));const k=V.map(p=>vägkost(L,p));
  return m[1].length===1?k[+m[1]-1]:'Väg '+(k.indexOf(Math.min(...k))+1);}
 if((m=F.match(/^De kortaste vägarna i antal steg har (\d+) steg\. Kostar någon av dem lika lite/))){
  a.equal(sök(L,'bfs').p.length-1,+m[1],u.id);const b=A.p.length-1===+m[1];a.ok(b,u.id+' A*-vägen är en av de kortaste');return 'Ja, en av de kortaste vägarna är också billigast';}
 if((m=F.match(/^Vilken av (?:rutorna|de markerade rutorna) ?(?:([A-Z]) och ([A-Z]) )?har (lägst|högst) (f|h)\(n\)\?$/))){const x=(m[1]?[m[1],m[2]]:Object.keys(L.M)).sort((p,q)=>gh(m[4],X(p))-gh(m[4],X(q)));return m[3]==='lägst'?x[0]:x.at(-1);}
 if(/^Vilken av rutorna tar girig bäst först ut (härnäst|först)\?$/.test(F)||/ligger närmast målet enligt h\(n\)\?$/.test(F))return Object.keys(L.M).sort((p,q)=>L.h(X(p))-L.h(X(q)))[0];
 if(/^Vilken av rutorna tar A\* ut först\?$/.test(F)&&!givet)return Object.keys(L.M).sort((p,q)=>gh('f',X(p))-gh('f',X(q)))[0];
 // Givna g-värden i en tabell eller mening ska vara de verkliga (2.58, 2.76, 2.50 och 2.59)
 for(const m of ren(u.spelIntro).matchAll(/([P-R]) har g\(n\) = (\d+)/g))a.equal(+m[2],D[nm(L.M[m[1]])],u.id+m[1]);
 if(u.id==='2.76')for(const[b,g]of[['P',7],['Q',9],['R',5]])a.equal(D[nm(L.M[b])],g);
 if((m=F.match(/^(?:Bestäm|Hur stort är) f\(([A-Z])\)[.?]$/)))return gh('f',L.M[m[1]]);
 if(F==='Vilket f(n)-värde har Q?')return gh('f',L.M.Q);
 if(/^Vilken av (P och Q|rutorna) tar A\* ut först\?$/.test(F))return Object.keys(L.M).sort((p,q)=>gh('f',X(p))-gh('f',X(q)))[0];
 return undefined;}
function kontrolleraVäg(L,p,id){for(let i=0;i<p.length;i++){a.notEqual(L.ch(cell(p[i])),'#',`${id}: ${p.join('→')} går in i en vägg`);if(i)a.equal(man(cell(p[i-1]),cell(p[i])),1,`${id}: ${p.join('→')}`);}}

test('inga öppna 2 × 2-block av gångrutor, och allt hänger ihop',()=>{
 a.equal(LAB.length,137);a.equal(Object.keys(KARTOR).length,72);
 for(const u of LAB){const L=karta(u);for(const[n,f]of L.rutor){if(f==='#')continue;const[r,k]=cell(n);
   a.ok([[r+1,k],[r,k+1],[r+1,k+1]].some(v=>L.ch(v)==='#'),`${u.id}: öppet block vid ${n}`);}
  const D=dijkstra(L,L.s);for(const[n,f]of L.rutor)if(f!=='#')a.ok(n in D,`${u.id}: ${n} går inte att nå`);
  a.equal(u.t.match(/<svg[\s\S]*?<\/svg>/)[0],u.spelIntro.match(/<svg[\s\S]*?<\/svg>/)[0],u.id);}
});

test('svaren i labyrinterna räknas om ur figuren',()=>{
 let n=0;const övriga=[];
 for(const u of LAB){const L=karta(u);u.spelDelar.forEach((d,i)=>{const v=väntat(u,d,L);
  a.equal(JSON.stringify(u.rättSvar[i]),JSON.stringify(d.rättSvar),u.id+d.etikett);
  if(v===undefined){övriga.push(u.id+d.etikett+' '+ren(d.fraga));return;}n++;a.equal(rätt(d),String(v),u.id+d.etikett+' '+ren(d.fraga));});}
 if(process.env.VISA)console.log(övriga.join('\n'));
 a.ok(n>=370,`${n} omräknade, ${övriga.length} övriga`);
});

test('vägar och summor i facit stämmer med figuren',()=>{
 let vägar=0,summor=0;
 for(const u of LAB){const L=karta(u),D=dijkstra(L,L.s);for(const h of[u.s,...u.spelDelar.map(d=>d.s)]){const t=ren(h);
  for(const m of t.matchAll(/([A-Z]\d(?: → [A-Z]\d)+)\.?(?: Den har (\d+) steg)?(?: Den kostar ([\d +]+)= (\d+))?(?: (\d+) steg, kostnad (\d+))?/g)){
   const p=m[1].split(' → ');kontrolleraVäg(L,p,u.id);vägar++;
   if(m[2])a.equal(p.length-1,+m[2],u.id+' '+m[0]);if(m[4]){a.equal(vägkost(L,p),+m[4],u.id+' '+m[0]);a.equal(m[3].trim(),p.slice(1).map(x=>L.k(cell(x))).join(' + '),u.id);a.equal(+m[4],D[p.at(-1)],u.id);}
   if(m[6]){a.equal(p.length-1,+m[5],u.id);a.equal(vägkost(L,p),+m[6],u.id);}}
  for(const m of t.matchAll(/(?<!· )(?<!\d)(\d+(?: \+ \d+)+) = (\d+)/g)){summor++;a.equal(m[1].split(' + ').reduce((s,x)=>s+ +x,0),+m[2],u.id+' '+m[0]);}
  for(const m of t.matchAll(/([A-Z]\d: \d+(?:, [A-Z]\d: \d+){3,})/g)){if(/[A-Z]\d: (?:[6-9]|\d\d)/.test(m[1]))continue;for(const x of m[1].split(', ')){const[n,k]=x.split(': ');a.equal(L.k(cell(n)),+k,u.id+' '+m[0]);}}
 }}
 a.ok(vägar>=300&&summor>=300,`${vägar} vägar, ${summor} summor`);
});

test('korta texter: ingen malltext, flervalen bara i Kunskapsgymmet',()=>{
 for(const u of bank)a.doesNotMatch(u.t+u.spelIntro,/Att fundera på|labyrintfokus/,u.id);
 for(const u of U){const t=ren(u.t.replace(/<table[\s\S]*?<\/table>/g,' ').replace(/<p class="ul-alt">[\s\S]*?<\/p>/g,' '));
  a.doesNotMatch(t,/Startrutan kostar inget|[Ss]tart kostar 0|lägsta vägkostnaden från start|kostnaden för den billigaste vägen från start|\(ordning ↑|Välj alla som stämmer|A\*-logg/,u.id);
  a.ok(t.length<=560,u.id+' '+t.length);
  for(const d of u.spelDelar){if(!(d.alternativ||[]).length)continue;a.equal(d.alternativ.some(x=>u.t.includes('</strong> '+x.txt+'</p>')),!K1.kgFlerval(u.id,d.etikett),u.id+d.etikett);}
  if(!u.t.includes('ul-alt'))a.doesNotMatch(u.s,/<li><strong>[A-E]:<\/strong>/,u.id);
  for(const d of u.spelDelar)if((d.alternativ||[]).length)a.doesNotMatch(d.s,/Svar:<\/strong> [A-E](?: och [A-E])?\.<\/p>/,u.id+d.etikett);}
 const snitt=LAB.reduce((s,u)=>s+ren(u.t).length,0)/LAB.length;a.ok(snitt<230,'snitt '+snitt);
});

test('regeln vid lika värden står i Kunskapsgymmets instruktion och först i pappersfacit',()=>{
 const R=LAB.filter(u=>u.s.includes('<strong>Lika värden:</strong>'));a.ok(R.length>=18,R.length);
 for(const u of R){a.doesNotMatch(ren(u.t),/Vid lika /,u.id);for(const d of u.spelDelar)a.match(d.kgInstruktion||'',/^Vid lika /,u.id+d.etikett);}
 for(const id of['2.17','2.28'])a.match(ren(bank.find(u=>u.id===id).t),/Vid lika f\(n\) väljs lägst h\(n\)/);
});

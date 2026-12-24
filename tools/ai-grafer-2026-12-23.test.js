'use strict';
// AI-banken 2026-12-23 (tools/bygg-ai-grafer-2026-12-23.py): BFS och DFS i grafer med slingor (1.109–1.119) och A* i
// grafer med fågelvägen som h(n) (2.189–2.198), att värdera en heuristik (2.199–2.202) och när metoderna hittar den
// kortaste vägen (2.203–2.205). Graferna läses ur figurernas <title>, och sökningarna räknas om här.
const {test}=require('node:test'),a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const c={window:{}};vm.runInNewContext(fs.readFileSync('uppgifterai.js','utf8'),c);
const bank=c.window.BANKAI,q=id=>bank.find(u=>u.id===id),del=(id,et)=>q(id).spelDelar.find(d=>d.etikett===et);
const BFS=['1.109','1.110','1.111','1.112','1.113','1.114'],DFS=['1.115','1.116','1.117','1.118','1.119'];
const ASTAR=['2.189','2.190','2.191','2.192','2.193','2.194','2.195','2.196','2.197','2.198'];
const alt=d=>d.alternativ.filter(x=>x.ratt).map(x=>x.txt)[0];

function graf(id,nr=0){
  const t=[...q(id).spelIntro.matchAll(/<title>([^<]*)<\/title>/g)][nr][1];
  const gr={},h={};
  for(const k of t.match(/Kanter: ([^.]*)\./)[1].split(', ')){
    const m=k.match(/^(\w)–(\w)(?: (\d+))?$/);a.ok(m,k);const c=+(m[3]||1);
    (gr[m[1]]??={})[m[2]]=c;(gr[m[2]]??={})[m[1]]=c;}
  const hm=t.match(/ h: ([^.]*)\./);if(hm)for(const x of hm[1].split(', ')){const [n,v]=x.split(' ');h[n]=+v;}
  return {gr,h,gr_:n=>Object.keys(gr[n]).sort(),kost:v=>v.slice(1).reduce((s,n,i)=>s+gr[v[i]][n],0)};
}
function bfs(g,mål){const kö=['S'],far={S:null},ut=[];while(kö.length){const n=kö.shift();ut.push(n);if(n===mål)break;
  for(const m of g.gr_(n))if(!(m in far)){far[m]=n;kö.push(m);}}const v=[mål];while(far[v[0]])v.unshift(far[v[0]]);return {ut,v};}
function dfs(g,mål){const bes=new Set,ord=[];const rek=n=>{bes.add(n);ord.push(n);if(n===mål)return true;
  for(const m of g.gr_(n))if(!bes.has(m)&&rek(m))return true;return false;};rek('S');return ord;}
function astar(g,girig){const gv={S:0},far={S:null},öppen=new Set(['S']),stängd=new Set,ut=[];
  const pri=x=>girig?g.h[x]:gv[x]+g.h[x];
  while(öppen.size){const l=[...öppen].sort((x,y)=>pri(x)-pri(y));a.ok(l.length<2||pri(l[0])<pri(l[1]),'lika värden');
    const n=l[0];öppen.delete(n);stängd.add(n);ut.push(n);if(n==='M')break;
    for(const m of g.gr_(n)){if(stängd.has(m))continue;const ny=gv[n]+g.gr[n][m];
      if(!öppen.has(m)){gv[m]=ny;far[m]=n;öppen.add(m);}else if(!girig&&ny<gv[m]){gv[m]=ny;far[m]=n;}}}
  const v=['M'];while(far[v[0]])v.unshift(far[v[0]]);return {ut,v,kost:gv.M,kvar:[...öppen].sort()};}
function dijkstra(g){const d={M:0},klar=new Set;while(klar.size<Object.keys(d).length){
  const n=Object.keys(d).filter(x=>!klar.has(x)).sort((x,y)=>d[x]-d[y])[0];klar.add(n);
  for(const [m,c] of Object.entries(g.gr[n]))if(d[n]+c<(d[m]??Infinity))d[m]=d[n]+c;}return d;}

test('struktur: 21 uppgifter i rätt område och delmoment',()=>{
  for(const id of BFS)a.equal(q(id).familj,'BFS i träd och grafer',id);
  for(const id of DFS)a.equal(q(id).familj,'DFS i träd och grafer',id);
  for(const id of ASTAR){a.equal(q(id).omr,'astar_sokning',id);
    a.equal(q(id).familj,['2.192','2.196'].includes(id)?'Girig bäst först jämfört med A*':'A* steg för steg',id);}
  const alla=[...BFS,...DFS,...ASTAR].map(q);
  a.equal(alla.reduce((s,u)=>s+u.spelDelar.length,0),70);
  for(const u of alla)for(const d of u.spelDelar){
    a.ok(['E','C'].includes(d.niva),u.id+d.etikett);a.equal(d.traningsniva<=2,d.niva==='E',u.id+d.etikett);
    a.match(d.s,/facit-svar/);a.doesNotMatch(d.s,/Svar:<\/strong> [A-Z](?: och [A-Z])?\.<\/p>/,u.id+d.etikett);
    if(d.svarstyp==='alternativ')a.ok(d.alternativ.every(x=>x.txt.length>1&&x.kommentar.length>15),u.id+d.etikett);}
});

test('BFS och DFS räknas om ur figurerna',()=>{
  a.equal(del('1.109','c').rättSvar,bfs(graf('1.109'),'M').ut.join(', '));
  a.equal(del('1.109','d').rättSvar,bfs(graf('1.109'),'M').v.length-1);
  a.equal(del('1.111','a').rättSvar,bfs(graf('1.111'),'M').ut.join(', '));
  a.equal(del('1.111','b').rättSvar,bfs(graf('1.111'),'M').v.join(', '));
  a.equal(del('1.112','c').rättSvar,bfs(graf('1.112'),'M').v.length-1);
  a.equal(del('1.114','b').rättSvar,bfs(graf('1.114'),'M').v.join(', '));
  a.equal(del('1.115','b').rättSvar,dfs(graf('1.115'),'M').join(', '));
  a.equal(del('1.116','c').rättSvar,dfs(graf('1.116'),'M').join(', '));
  a.equal(del('1.117','a').rättSvar,dfs(graf('1.117'),null).join(', '));
  a.equal(del('1.118','a').rättSvar,dfs(graf('1.118'),'M').join(', '));
  a.equal(del('1.119','c').rättSvar,dfs(graf('1.119'),'M').join(', '));
  // BFS utan kontroll: kön efter tre uttag (1.113 b)
  const g=graf('1.113');let kö=['S'];for(let i=0;i<3;i++){const n=kö.shift();kö.push(...g.gr_(n));}
  a.equal(del('1.113','b').rättSvar,kö.length);
  // DFS som bara minns noden den kom ifrån går runt slingan (1.116 b)
  const g6=graf('1.116'),v=['S'];while(v.length<9){const n=v.at(-1),f=v.at(-2);v.push(g6.gr_(n).filter(m=>m!==f)[0]);}
  a.equal(del('1.116','b').rättSvar,v.join(', '));
});

test('A* och girig bäst först räknas om, och h(n) överskattar aldrig',()=>{
  for(const id of ASTAR){const g=graf(id),d=dijkstra(g);
    for(const n in g.h){a.ok(g.h[n]<=d[n],id+' '+n);for(const m in g.gr[n])a.ok(g.h[n]<=g.gr[n][m]+g.h[m],id+n+m);}
    astar(g);}
  const väg=(id,et)=>{const r=del(id,et).rättSvar,x=astar(graf(id));a.deepEqual([...r],[x.v.join(', '),x.kost],id+et);};
  väg('2.189','c');väg('2.190','c');väg('2.193','b');väg('2.195','a');väg('2.198','a');
  a.equal(del('2.189','d').rättSvar,astar(graf('2.189')).ut.join(', '));
  a.equal(del('2.191','d').rättSvar,astar(graf('2.191')).ut.join(', '));
  a.equal(del('2.191','c').rättSvar,astar(graf('2.191')).kost);
  a.equal(del('2.192','a').rättSvar,astar(graf('2.192'),true).v.join(', '));
  a.equal(del('2.192','c').rättSvar,astar(graf('2.192')).v.join(', '));
  a.equal(del('2.196','a').rättSvar,astar(graf('2.196'),true).v.join(', '));
  a.equal(del('2.197','b').rättSvar,astar(graf('2.197')).kost);
  a.equal(del('2.193','c').rättSvar,astar(graf('2.193')).kvar.join(', '));
  a.equal(del('2.198','b').rättSvar,astar(graf('2.198')).kvar.join(', '));
  a.equal(alt(del('2.195','b')),'Platsen '+astar(graf('2.195')).kvar.join(''));
});

test('värdera heuristiker (2.199–2.202): nivå A, ändrad h(n) och perfekt h(n) räknas om',()=>{
  const nya=['2.199','2.200','2.201','2.202','2.203','2.204','2.205'].map(q);
  a.equal(nya.reduce((s,u)=>s+u.spelDelar.length,0),29);
  for(const u of nya){a.equal(u.omr,+u.id.slice(2)<=202?'astar_varden':'viktade_vagar',u.id);
    a.ok(u.spelDelar.some(d=>d.niva==='A'&&d.traningsniva===4),u.id+' har A');
    a.ok((u.t.match(/Motivera/g)||[]).length<=1,u.id+' Motivera högst en gång'); // ”Varför …?” behöver inget ”Motivera.” (2026-12-23)
    for(const d of u.spelDelar){a.equal(d.traningsniva<=2,d.niva==='E',u.id+d.etikett);a.equal(d.niva==='A',d.traningsniva===4);
      if(d.svarstyp==='alternativ')a.ok(d.alternativ.every(x=>x.txt.length>1&&x.kommentar.length>15),u.id+d.etikett);}}
  // 2.199: h₁(n) = fågelvägen ur figurens koordinater ges i tabellen; h₂ överskattar bara i B och missar vägen via B
  const g=graf('2.199'),d=dijkstra(g),rad=n=>[...q('2.199').t.matchAll(new RegExp('<td[^>]*>h'+n+'\\(n\\)</td>(.*?)</tr>','g'))][0][1].match(/>(\d+)</g).map(x=>+x.slice(1,-1));
  const noder=['S','A','B','C','D','M'],h1=rad('₁'),h2=rad('₂');
  a.deepEqual(noder.filter((n,i)=>h2[i]>d[n]),['B']);a.ok(noder.every((n,i)=>h1[i]<=d[n]));
  a.equal(del('2.199','a').rättSvar,d.B);a.equal(alt(del('2.199','b')),'Noden B');
  const med=hs=>astar({...g,h:Object.fromEntries(noder.map((n,i)=>[n,hs[i]]))});
  a.deepEqual([...del('2.199','c').rättSvar],[med(h2).v.join(', '),med(h2).kost]);a.ok(med(h1).kost<med(h2).kost);
  // 2.200: h(n) = 0 tar ut fler platser än fågelvägen men hittar samma väg
  const g0=graf('2.200'),noll=astar({...g0,h:Object.fromEntries(Object.keys(g0.h).map(n=>[n,0]))}),fa=astar(g0);
  a.equal(alt(del('2.200','a')),'Platsen '+noll.ut[1]);a.equal(del('2.200','b').rättSvar,noll.ut.length);
  a.equal(del('2.200','c').rättSvar,fa.ut.length);a.deepEqual(noll.v,fa.v);
  // 2.201: den perfekta heuristiken är kortaste vägen kvar; fågelvägen står i texten
  const gp=graf('2.201'),dp=dijkstra(gp),perf=astar({...gp,h:dp});
  a.equal(del('2.201','a').rättSvar,dp.B);a.equal(del('2.201','b').rättSvar,perf.ut.join(', '));
  const fagel=Object.fromEntries([...q('2.201').t.match(/Fågelvägen till M är ([^.]*) km/)[1].matchAll(/(\w) (\d+)/g)].map(m=>[m[1],+m[2]]));
  for(const n in fagel)a.ok(fagel[n]<=dp[n],n);
  a.equal(del('2.201','c').rättSvar,astar({...gp,h:fagel}).ut.length);
  // 2.202: 30 km i 90 km/h
  a.equal(del('2.202','a').rättSvar,30/90*60);
  a.deepEqual([...del('2.202','b').rättSvar].sort(),['Heuristik 1','Heuristik 3']);
});

test('när hittar metoden den kortaste vägen (2.203–2.205)',()=>{
  const g=graf('2.203'),bv=bfs(g,'M').v,dv=dfs(g,'M');
  const vk=(id,et,v)=>a.deepEqual([...del(id,et).rättSvar],[v.join(', '),graf(id).kost(v)],id+et);
  vk('2.203','a',bv);vk('2.203','b',dv);vk('2.203','c',astar(g,true).v);vk('2.203','d',astar(g).v);
  const kost=[bv,dv,astar(g,true).v].map(g.kost);a.ok(Math.min(...kost)>astar(g).kost);a.equal(new Set(kost).size,3);
  a.equal(dijkstra(g).S,astar(g).kost);
  const k1=graf('2.204',0),k2=graf('2.204',1);
  a.deepEqual(bfs(k1,'M').v,bfs(k2,'M').v);
  a.equal(del('2.204','a').rättSvar,k1.kost(bfs(k1,'M').v));a.equal(del('2.204','b').rättSvar,k2.kost(bfs(k2,'M').v));
  a.equal(del('2.204','c').rättSvar,dijkstra(k2).S);a.equal(dijkstra(k1).S,k1.kost(bfs(k1,'M').v));
  const g5=graf('2.205'),omv={...g5,gr_:n=>Object.keys(g5.gr[n]).sort().reverse()};
  vk('2.205','a',dfs(g5,'M'));vk('2.205','b',dfs(omv,'M'));a.equal(del('2.205','c').rättSvar,dijkstra(g5).S);
  a.equal(g5.kost(dfs(omv,'M')),dijkstra(g5).S);a.ok(g5.kost(dfs(g5,'M'))>dijkstra(g5).S);
});

test('billigaste väg på nivå E (2.206–2.217): alla vägar räknas om ur figurerna och tabellen',()=>{
  const ids=Array.from({length:12},(_,i)=>'2.'+(206+i)),U=ids.map(q);
  a.equal(U.reduce((s,u)=>s+u.spelDelar.length,0),32);
  a.equal(U.flatMap(u=>u.spelDelar).filter(d=>d.niva==='E').length,29,'nästan bara E');
  for(const u of U){a.equal(u.omr,'viktade_vagar');a.equal(u.familj,'Billigaste väg i grafer');
    for(const d of u.spelDelar){a.ok(['E','C'].includes(d.niva),u.id+d.etikett);a.equal(d.traningsniva<=2,d.niva==='E');}}
  const vägar=(g,s='S',m='M')=>{const ut=[];const rek=v=>{const n=v.at(-1);if(n===m){ut.push([g.kost(v),v.join(', ')]);return;}
    for(const x of g.gr_(n))if(!v.includes(x))rek([...v,x]);};rek([s]);return ut.sort((x,y)=>x[0]-y[0]);};
  const bäst=(g,s,m)=>{const v=vägar(g,s,m);a.ok(v[0][0]<v[1][0],'entydig billigaste väg');return v[0];};
  const vk=(id,et,g)=>a.deepEqual([...del(id,et).rättSvar].reverse(),bäst(g),id+et);
  for(const [id,et] of [['2.206','b'],['2.209','b'],['2.210','b'],['2.211','b'],['2.212','a'],['2.215','b'],['2.216','c']])vk(id,et,graf(id));
  a.equal(del('2.208','b').rättSvar,bäst(graf('2.208'))[0]);
  a.equal(del('2.208','c').rättSvar,bäst(graf('2.208'))[1].split(', ').length-2);
  a.equal(del('2.213','b').rättSvar,bäst(graf('2.213'))[0]);
  a.equal(del('2.213','c').rättSvar,bäst(graf('2.213'))[1].split(', ').length-2);
  a.equal(del('2.210','a').rättSvar,bäst(graf('2.210'),'S','C')[0]);
  a.deepEqual([...del('2.214','a').rättSvar],['A','B','C'].map(n=>bäst(graf('2.214'),'S',n)[0]));
  a.equal(del('2.214','b').rättSvar,bäst(graf('2.214'))[0]);
  a.equal(del('2.211','c').rättSvar,100-bäst(graf('2.211'))[0]);
  // ändrade grafer: stängd led, dyrare gång och ny stig
  const ändra=(g,f)=>{const gr={};for(const n in g.gr)for(const m in g.gr[n]){const c=f(n,m,g.gr[n][m]);if(c!=null)(gr[n]??={})[m]=c;}
    return {...g,gr,gr_:n=>Object.keys(gr[n]||{}).sort(),kost:v=>v.slice(1).reduce((s,n,i)=>s+gr[v[i]][n],0)};};
  const dm=ändra(graf('2.206'),(n,m,c)=>[n,m].sort().join('')==='DM'?null:c);
  a.deepEqual([...del('2.206','c').rättSvar].reverse(),bäst(dm));
  const bm=ändra(graf('2.212'),(n,m,c)=>[n,m].sort().join('')==='BM'?c+6:c);
  a.deepEqual([...del('2.212','b').rättSvar].reverse(),bäst(bm));
  const g15=graf('2.215');g15.gr.S.D=10;g15.gr.D.S=10;a.equal(del('2.215','c').rättSvar,bäst(g15)[0]);
  // vägar som frågan nämner
  a.equal(del('2.206','a').rättSvar,graf('2.206').kost(['S','A','C','M']));
  a.equal(del('2.208','a').rättSvar,graf('2.208').kost(['S','A','B','M']));
  a.equal(del('2.211','a').rättSvar,graf('2.211').kost(['S','A','M']));
  a.equal(del('2.213','a').rättSvar,graf('2.213').kost(['S','C','D','M']));
  a.equal(del('2.215','a').rättSvar,graf('2.215').kost(['S','A','M']));
  a.equal(del('2.216','a').rättSvar,graf('2.216').kost(['S','A','C','M']));
  const g7=graf('2.207'),v7=[...q('2.207').t.matchAll(/<td[^>]*>Väg (\d)<\/td><td[^>]*>([^<]*)<\/td>/g)].map(m=>g7.kost(m[2].split(' → ')));
  a.deepEqual(v7,[15,12,14]);a.equal(alt(del('2.207','a')),'Väg 2');a.equal(del('2.207','b').rättSvar,Math.min(...v7));
  a.equal(del('2.207','c').rättSvar,v7[0]-v7[1]);a.equal(v7[1],bäst(g7)[0]);
  // 2.217: grafen ur tabellen
  const gr={};for(const m of q('2.217').t.matchAll(/<td[^>]*>(\w) och (\w)<\/td><td[^>]*>(\d+)<\/td>/g)){(gr[m[1]]??={})[m[2]]=+m[3];(gr[m[2]]??={})[m[1]]=+m[3];}
  const g17={gr,gr_:n=>Object.keys(gr[n]).sort(),kost:v=>v.slice(1).reduce((s,n,i)=>s+gr[v[i]][n],0)};
  a.equal(del('2.217','a').rättSvar,g17.kost(['S','A','M']));a.deepEqual([...del('2.217','b').rättSvar].reverse(),bäst(g17));
});
